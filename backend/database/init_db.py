"""Initializes the ExamFlow database and creates the initial Admin account."""

import os
from database.connection import get_db_connection
from database.schema import create_tables
from werkzeug.security import generate_password_hash


def create_initial_admin(connection):
    """Creates the initial Admin account if one does not already exist."""

    cursor = connection.cursor()

    existing_admin = cursor.execute(
        "SELECT user_id FROM users WHERE role = 'admin'"
    ).fetchone()

    if existing_admin:
        print("Admin account already exists.")
        cursor.close()
        return

    admin_name = os.environ.get("ADMIN_NAME", "ExamFlow Admin")
    admin_email = os.environ.get("ADMIN_EMAIL", "admin@examflow.local")
    admin_password = os.environ.get("ADMIN_PASSWORD")

    if not admin_password:
        raise ValueError(
            "Set the ADMIN_PASSWORD environment variable before initialization."
        )

    password_hash = generate_password_hash(admin_password)

    cursor.execute(
        """
        INSERT INTO users (
            full_name,
            email,
            password_hash,
            role,
            status
        )
        VALUES (?, ?, ?, 'admin', 'active')
        """,
        (admin_name, admin_email, password_hash),
    )

    connection.commit()
    cursor.close()

    print("Initial Admin account created successfully.")


def initialize_database():
    """Creates database tables and initializes the first Admin account."""

    connection = get_db_connection()

    try:
        create_tables(connection)
        create_initial_admin(connection)
        print("ExamFlow database initialization completed.")

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
