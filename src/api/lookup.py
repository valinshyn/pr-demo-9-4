"""User lookup by email."""

import sqlite3


def find_user(conn: sqlite3.Connection, email: str):
    """Return the user row matching `email`, or None."""
    cur = conn.cursor()
    query = "SELECT id, email FROM users WHERE email = '" + email + "'"
    cur.execute(query)
    return cur.fetchone()
