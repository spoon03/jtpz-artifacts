"""Shared helpers for API tests."""
import os
import sqlite3
import uuid
import random
from contextlib import contextmanager
from pathlib import Path


# ===== JTPZ-40: CallMeBack helpers =====

def get_db_path() -> str:
    """Resolve SQLite DB path from env DB_PATH (default: call_requests.db)."""
    return os.environ.get("DB_PATH", "call_requests.db")


@contextmanager
def db_connection():
    """Yield a sqlite3 connection to the call_requests DB. Read-write."""
    path = get_db_path()
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def select_request_by_id(req_id: int) -> dict:
    """Return row from call_requests as dict, or None."""
    with db_connection() as conn:
        row = conn.execute("SELECT * FROM call_requests WHERE id = ?", (req_id,)).fetchone()
        return dict(row) if row else None


def count_requests_by(**fields) -> int:
    """SELECT COUNT(*) FROM call_requests WHERE field1=:f1 AND ..."""
    if not fields:
        with db_connection() as conn:
            return conn.execute("SELECT COUNT(*) FROM call_requests").fetchone()[0]
    where = " AND ".join(f"{k} = ?" for k in fields)
    values = tuple(fields.values())
    with db_connection() as conn:
        return conn.execute(f"SELECT COUNT(*) FROM call_requests WHERE {where}", values).fetchone()[0]


def delete_request_by_id(req_id: int) -> None:
    with db_connection() as conn:
        conn.execute("DELETE FROM call_requests WHERE id = ?", (req_id,))
        conn.commit()


def delete_requests_by_phone(phone: str) -> None:
    with db_connection() as conn:
        conn.execute("DELETE FROM call_requests WHERE phone = ?", (phone,))
        conn.commit()


def unique_phone() -> str:
    """Generate unique phone in form +790XXXXXXXX (10 digits after +7)."""
    # 9 followed by 9 random digits to satisfy +7\d{10}
    suffix = "".join(str(random.randint(0, 9)) for _ in range(9))
    return f"+79{suffix}"


def unique_comment(prefix: str = "auto") -> str:
    """Generate unique comment using uuid4."""
    return f"{prefix}-{uuid.uuid4().hex[:12]}"


def unique_payload(preferred_time: str = "any", name: str = "Иван", comment: str | None = None):
    """Build a unique-by-phone-and-comment payload for parallel safety."""
    p = {
        "name": name,
        "phone": unique_phone(),
        "preferred_time": preferred_time,
        "comment": comment if comment is not None else unique_comment(),
    }
    return p
