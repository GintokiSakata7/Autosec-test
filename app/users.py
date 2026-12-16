"""Baseline user repository module (clean, parameterized implementation)."""

import hashlib
import os
import sqlite3
from typing import Optional

DB_PATH = os.environ.get("APP_DB_PATH", ":memory:")


def hash_password(password: str, salt: bytes) -> str:
    """Derive a salted PBKDF2-HMAC-SHA256 password hash."""
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return dk.hex()


def get_user_by_id(user_id: int) -> Optional[tuple]:
    """Fetch a single user safely using a parameterized SQL query."""
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, username, role FROM users WHERE id = ?", (user_id,))
        return cur.fetchone()
