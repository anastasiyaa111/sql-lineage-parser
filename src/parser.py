import sqlglot
from sqlglot import exp
from pathlib import Path

class RepoParser:
    def __init__(self, folder_path):
        self.folder = Path(folder_path)
        
    def clean_name(self, sql_str):
        if not sql_str: return None
        return sql_str.split()[0].split('(')[0].replace('"', '').replace("'", "")

    def scan(self):
        nodes_dict = {}
        edges_set = set()

        files = list(self.folder.glob("*.sql"))
        
        for f in files:
            with open(f, "r", encoding="utf-8") as file:
                sql_code = file.read()
            
            try:
                statements = sqlglot.parse(sql_code)
            except:
                continue

            for parsed in statements:
                target = None
                create = parsed.find(exp.Create)
                insert = parsed.find(exp.Insert)
                
                if create:
                    target = self.clean_name(create.this.sql())
                elif insert:
                    target = self.clean_name(insert.this.sql())
                
                if not target:
                    continue

                node_code = parsed.sql() 
                if target not in nodes_dict:
                    nodes_dict[target] = {"id": target, "label": target, "group": "target", "code": node_code}
                else:
                    nodes_dict[target]["group"] = "target"
                    nodes_dict[target]["code"] = node_code

                cte_names = set()
                for cte in parsed.find_all(exp.CTE):
                    if cte.alias:
                        cte_names.add(cte.alias)
                
                for table in parsed.find_all(exp.Table):
                    source = self.clean_name(table.sql())
                    
                    if not source: continue
                    if source == target: continue          
                    
                    if source in cte_names: 
                        continue       
                
                    if source not in nodes_dict:
                        nodes_dict[source] = {"id": source, "label": source, "group": "source", "code": "-- Source table"}
                    
                    if (source, target) not in edges_set:
                        if source not in cte_names:
                            edges_set.add((source, target))

        edges = [{"from": s, "to": t, "arrows": "to"} for (s, t) in edges_set]
        return {"nodes": list(nodes_dict.values()), "edges": edges}
