"""All database code lives here, so app.py has no SQL in it."""

import os
import sqlite3
from contextlib import closing

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")


def connect():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # lets us write user["email"], not user[2]
    return conn


def create_table():
    with closing(connect()) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                name          TEXT NOT NULL,
                email         TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


def add_user(name, email, password_hash):
    """Save a new user. Return False if the email is already used."""
    with closing(connect()) as conn:
        try:
            # The ? marks keep user input separate from the SQL,
            # which prevents SQL injection.
            conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, password_hash),
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:  # the UNIQUE rule on email failed
            return False


def get_user_by_email(email):
    with closing(connect()) as conn:
        return conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()


def get_user_by_id(user_id):
    with closing(connect()) as conn:
        return conn.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()
