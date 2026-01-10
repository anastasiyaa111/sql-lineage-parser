import pytest
from src.parser import RepoParser

def test_simple_dependency(temp_sql_folder):
    """Проверяем простую связь: raw.users -> mart.users"""
    parser = RepoParser(temp_sql_folder)
    result = parser.scan()
    
    target_node = next((n for n in result['nodes'] if n['id'] == 'mart.users'), None)
    assert target_node is not None, "Target node mart.users not found"
    
    edge = next((e for e in result['edges'] if e['to'] == 'mart.users'), None)
    assert edge is not None
    assert edge['from'] == 'raw.users'

def test_cte_handling(temp_sql_folder):
    """Проверяем, что CTE игнорируется, а реальные таблицы находятся"""
    parser = RepoParser(temp_sql_folder)
    result = parser.scan()
    
    assert any(n['id'] == 'mart.report' for n in result['nodes'])
    
    sources = [e['from'] for e in result['edges'] if e['to'] == 'mart.report']
    
    assert 'raw.users' in sources, "Parser missed raw.users inside CTE!"
    assert 'raw.orders' in sources, "Parser missed raw.orders in JOIN!"
    
    cte_node = next((n for n in result['nodes'] if n['id'] == 'cte_users'), None)
    assert cte_node is None, "CTE should not be in the graph nodes!"

def test_clean_name_method():
    """Юнит-тест для метода очистки имен"""
    parser = RepoParser(".")
    
    assert parser.clean_name('raw.users AS u') == 'raw.users'
    assert parser.clean_name('"public"."users"') == 'public.users'
    assert parser.clean_name("users(id int)") == 'users'
