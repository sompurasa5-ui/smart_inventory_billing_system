import os
import psycopg2

def connection():
    con = psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASS"),
        port=os.environ.get("DB_PORT", "5432")
    )
    if con:
        print(">>>>> Connection Established")
    else:
        print(">>>>> Connection failed")
    return con
