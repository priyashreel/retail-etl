import sqlite3

def load_to_sql(df, table_name, db_name="sales.db"):
    # Connect to SQLite database (creates file if not present)
    conn = sqlite3.connect(db_name)

    # Write the dataframe into a SQL table
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    conn.close()
    print(f"Loaded into table: {table_name}")