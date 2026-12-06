"""Tiny SQLite layer: saves every prediction, then reads it back for the page.

SQLite is a database stored in one file (marks.db), so there is nothing to install.
"""

import sqlite3

from config import DB_PATH, HISTORY_LIMIT, LEADERBOARD_LIMIT


def init_db():
    """Create the table on first start (does nothing if it already exists)."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            hours REAL,
            attendance REAL,
            previous REAL,
            marks REAL,
            result TEXT
        )"""
    )
    conn.commit()
    conn.close()


def save_prediction(name, hours, attendance, previous, marks, result):
    """Insert one prediction row."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO predictions (name, hours, attendance, previous, marks, result)"
        " VALUES (?, ?, ?, ?, ?, ?)",  # the ? marks keep user input safe from SQL injection
        (name, hours, attendance, previous, marks, result),
    )
    conn.commit()
    conn.close()


def _select(sql, params):
    """Run a SELECT and return the rows as a list of dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts: row["marks"]
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_history(limit=HISTORY_LIMIT):
    """Return the latest predictions, newest first."""
    return _select("SELECT * FROM predictions ORDER BY id DESC LIMIT ?", (limit,))


def get_leaderboard(limit=LEADERBOARD_LIMIT):
    """Return the highest predicted marks, best first."""
    return _select("SELECT * FROM predictions ORDER BY marks DESC LIMIT ?", (limit,))
