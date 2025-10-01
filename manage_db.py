import sqlite3

con = sqlite3.connect("cyberforum.db")
cur = con.cursor()

cur.execute("""
    DELETE FROM company_records 
    WHERE recorded_at < "2025-08-23 18:30"
    """)
con.commit()
con.close()

