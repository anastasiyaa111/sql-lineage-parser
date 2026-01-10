import pytest
import os
import shutil
from pathlib import Path

@pytest.fixture
def temp_sql_folder(tmp_path):
    """
    Создает временную папку и наполняет её тестовым SQL.
    Возвращает путь к этой папке.
    """
    d = tmp_path / "sql_test_data"
    d.mkdir()
    
    p1 = d / "simple.sql"
    p1.write_text("""
        CREATE TABLE mart.users AS 
        SELECT * FROM raw.users;
    """, encoding="utf-8")
    
    p2 = d / "complex.sql"
    p2.write_text("""
        CREATE TABLE mart.report AS
        WITH cte_users AS (
            SELECT id FROM raw.users
        )
        SELECT u.id, o.amount 
        FROM cte_users u
        JOIN raw.orders o ON u.id = o.user_id;
    """, encoding="utf-8")
    
    return d
