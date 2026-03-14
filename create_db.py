import sqlite3
def create_db_tables():
    with open('create_tables.sql', 'r') as f:
        sql = f.read()
    with sqlite3.connect('goit-ds-hw-02.db') as con:
        cur = con.cursor()
        cur.executescript(sql)


