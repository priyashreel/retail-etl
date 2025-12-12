import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("sales.db")

if not DB_PATH.exists():
    print("ERROR: sales.db not found at", DB_PATH.resolve())
    print("Please run the pipeline from src: cd src && python pipeline.py")
    raise SystemExit(1)

conn = sqlite3.connect(str(DB_PATH))
cur = conn.cursor()

# List tables
print("== Tables in sales.db ==")
cur.execute("SELECT name, type FROM sqlite_master WHERE type IN ('table','view')")
rows = cur.fetchall()
for r in rows:
    print("-", r[0])

# Show schema for each important table
for table in ("clean_sales", "daily_summary"):
    print("\n== Checking table:", table, "==")
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,))
    if cur.fetchone() is None:
        print(f"Table '{table}' NOT FOUND.")
    else:
        print(f"Schema for '{table}':")
        cur.execute(f"PRAGMA table_info({table})")
        for col in cur.fetchall():
            cid, name, dtype, notnull, dflt, pk = col
            print(f"  - {name} ({dtype})  pk={pk} notnull={notnull}")
        print(f"\nFirst 10 rows from '{table}':")
        df = pd.read_sql(f"SELECT * FROM {table} LIMIT 10", conn)
        if df.empty:
            print("  (no rows)")
        else:
            print(df.to_string(index=False))

conn.close()