import sqlite3
import os
from config import Config

# This function creates the database file automatically when first called.
def get_db_connection():
    """
    Establish and return a SQLite database connection.
    """

    database_directory = os.path.dirname(Config.DATABASE_PATH)

    os.makedirs(database_directory, exist_ok=True)

    connection = sqlite3.connect(Config.DATABASE_PATH, timeout=10)

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    # Return rows as dictionary-like objects
    connection.row_factory = sqlite3.Row

    return connection
