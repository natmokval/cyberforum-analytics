import sqlite3

from parse_html import *

con = sqlite3.connect("cyberforum.db")
cur = con.cursor()

def run_skript(number_of_companies):
    mitglieder = many_number_companies_records(number_of_companies)
    for name, value in mitglieder.items():
        data = (name, value[0], value[1], value[2], value[3])
        cur.execute("""
        INSERT INTO company_records 
        (company_name, sector, year_of_foundation, permanent_employees, recorded_at)
        VALUES (?, ?, ?, ?, ?)
        """, data)
    con.commit()


con = sqlite3.connect("cyberforum.db")
cur = con.cursor()
run_skript(30)
con.close()
