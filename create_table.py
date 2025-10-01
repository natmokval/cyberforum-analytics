import sqlite3


con = sqlite3.connect("cyberforum.db")
cur = con.cursor()

def create_table(cur):
    cur.execute("DROP TABLE IF EXISTS company_records")
    cur.execute("CREATE TABLE company_records(" \
    "id INTEGER PRIMARY KEY AUTOINCREMENT," \
    "company_name VARCHAR(512)," \
    "sector VARCHAR(255)," \
    "year_of_foundation INT," \
    "permanent_employees INT NULL," \
    "recorded_at datetime)")

create_table(cur)
con.commit

con.close()
