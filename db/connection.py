from pg8000.native import Connection
from pprint import pprint

# Create your create_conn function to return a database connection object    #

def create_conn():
    db = Connection(
        "postgres",
        database = "postgres",
        password = "postgres"
    )
    return db

# Create a close_db function that closes a passed database connection object #

def close_db(db):
    db.close()
    