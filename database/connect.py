from sqlite3 import connect
def get_connect():
    return connect("database.db")


