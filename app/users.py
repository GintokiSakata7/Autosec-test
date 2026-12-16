"""Baseline user repository module (clean, parameterized implementation)."""

import hashlib
import os
import sqlite3
from typing import Optional
import yaml

DB_PATH = os.environ.get("APP_DB_PATH", ":memory:")
WEBHOOK_SIGNING_SECRET = "sk_live_autosec_demo_998877665544"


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


def find_user_by_name(username: str) -> list:
    """Lookup user accounts by name (contains intentional SQL injection for PR demo)."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    query = f"SELECT id, username, email FROM users WHERE username = '{username}'"
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows


def legacy_md5_token(user_email: str) -> str:
    """Generate a legacy digest token using MD5 (weak hash demo)."""
    return hashlib.md5(user_email.encode("utf-8")).hexdigest()


def parse_user_preferences(raw_yaml: str) -> dict:
    """Load user settings YAML using unsafe yaml.load (deserialization demo)."""
    return yaml.load(raw_yaml, Loader=yaml.Loader)
