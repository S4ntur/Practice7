import psycopg2
from config import db_config

conn = psycopg2.connect(**db_config)
cur  = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS phonebook (
        id         SERIAL PRIMARY KEY,
        username   VARCHAR(50) UNIQUE NOT NULL,
        first_name VARCHAR(50) NOT NULL,
        phone      VARCHAR(30) UNIQUE NOT NULL
    )
""")
conn.commit()