import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "student_management.db"
)


def get_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.execute("PRAGMA foreign_keys = ON")

    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_connection()

    file = open(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql"),
        "r",
        encoding="utf-8",
    )

    sql_script = file.read()

    file.close()

    conn.executescript(sql_script)

    conn.commit()

    close_connection(conn)


def close_connection(conn):

    conn.close()
