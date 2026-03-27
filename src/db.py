import sqlite3

DB_PATH = "../database/project_tracker.db"

def get_connection():
    return sqlite3.connect(DB_PATH)