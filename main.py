from seed import fill_data
from create_db import create_db_tables
from sql_queries import apply_queries_db

if __name__ == "__main__":
    create_db_tables()
    fill_data()
    apply_queries_db()
