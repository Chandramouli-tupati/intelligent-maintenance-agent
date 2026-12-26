import sqlite3
from pathlib import Path


def get_connection():
    database_path = (
        Path(__file__).resolve().parent
        / "database"
        / "complaint_management.db"
    )

    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    return sqlite3.connect(database_path)


def initialize_database():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS COMPLAINTS_DATA (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            COMPLAINT TEXT NOT NULL,
            CATEGORY TEXT NOT NULL,
            PRIORITY TEXT NOT NULL,
            CREATED_AT TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """

        cursor.execute(create_table_query)
        connection.commit()

    finally:
        connection.close()


def save_complaint(complaint, category, priority):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        insert_query = """
        INSERT INTO COMPLAINTS_DATA
        (COMPLAINT, CATEGORY, PRIORITY)
        VALUES (?, ?, ?)
        """

        cursor.execute(
            insert_query,
            (complaint, category, priority)
        )

        connection.commit()

    finally:
        connection.close()