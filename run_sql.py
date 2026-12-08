
import sqlite3

conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()

with open("04_trend.sql", "r") as file:
    sql_script = file.read()

queries = sql_script.split(";")

for number, query in enumerate(queries, start=1):
    if query.strip():
        cur.execute(query)
        rows = cur.fetchall()

        print("\n" + "=" * 45)
        print(f"QUERY {number}")
        print("=" * 45)

        if cur.description:
            print("Columns:", [column[0] for column in cur.description])

        print("Total rows:", len(rows))

        # Show all rows for small results.
        # Show only the first 5 rows for large results.
        if len(rows) <= 40:
            for row in rows:
                print(row)
        else:
            for row in rows[:5]:
                print(row)
            print("... remaining rows hidden")

conn.close()
