# SQL Lineage Explorer

**Интерактивный инструмент для визуализации Data Lineage в SQL-хранилищах (Greenplum, PostgreSQL, ClickHouse).**

Парсит файлы миграций SQL, используя AST (Abstract Syntax Tree) анализ, и строит граф зависимостей данных.

*   **AST-парсинг**: В отличие от простых regex-решений, инструмент использует библиотеку `sqlglot` для глубокого семантического анализа SQL. Он корректно обрабатывает:
    *   CTE (Common Table Expressions) и вложенные подзапросы.
    *   CREATE TABLE AS, INSERT INTO и определения VIEW.
    *   Схемы данных.
*   **Умная дедупликация**: Автоматически разрешает алиасы CTE и self-joins, предотвращая дублирование узлов на графе.
*   **Интерактивный UI**: Поиск по графу и просмотр исходного кода таблиц "на лету". Возможность просматривать зависимости искомой таблицы.

## Quickstart

1.  **Клонируйте репозиторий:**
    ```bash
    git clone https://github.com/anastasiyaa111/sql-lineage-parser.git
    cd sql-lineage-explorer
    ```

2.  **Установите зависимости:**
    ```bash
    make install
    # Или через poetry напрямую: poetry install
    ```

3.  **Запустите приложение:**
    ```bash
    make run
    # Или: poetry run python app.py
    ```

4.  **Откройте в браузере:**
    Перейдите по адресу [http://localhost:5000](http://localhost:5000).

##  Тестирование

Проект покрыт юнит-тестами, проверяющими логику парсера на сложных SQL-сценариях (вложенные CTE, множественные джойны).

```bash
make test
```

## Пример использвования
![Demo Screenshot](assets/demo_graph.jpeg)
## Лицензия 
Распространяется под лицензией MIT. Подробнее см. в файле LICENSE.