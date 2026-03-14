import sqlite3
def apply_queries_db():
    with open('queries.sql', 'r') as f:
        sql = f.read()
    with sqlite3.connect('goit-ds-hw-02.db') as con:
        cur = con.cursor()
        cur.executescript(sql)

