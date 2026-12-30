import sqlite3

FILE = "tools.db"


def connect():
    connection = sqlite3.connect(FILE)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():
    write("CREATE TABLE IF NOT EXISTS tools (id INTEGER PRIMARY KEY, name TEXT, lent_to TEXT, due TEXT)")


def rows(sql, *values):
    connection = connect()
    try:
        return [dict(row) for row in connection.execute(sql, values)]
    finally:
        connection.close()


def write(sql, *values):
    connection = connect()
    try:
        with connection:
            connection.execute(sql, values)
    finally:
        connection.close()
