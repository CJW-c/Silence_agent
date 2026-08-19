"""长期记忆：SQLite 存取，跨会话保留。sqlite3 是标准库，无新依赖。"""

import os
import sqlite3
from datetime import datetime

import config

DB_PATH = os.path.join(config.DATA_DIR, "memory.db")

def _conn() -> sqlite3.Connection:
    config.ensure_data_dirs()
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS memories ("
        " id INTEGER PRIMARY KEY AUTOINCREMENT,"
        " content TEXT NOT NULL,"
        " created_at TEXT NOT NULL)"
    )
    return conn

def save(content: str) -> str:
    with _conn() as conn:
        conn.execute(
            "INSERT INTO memories (content, created_at) VALUES (?, ?)",
            (content, datetime.now().isoformat(timespec="seconds")),
        )
    return f"已记住：{content}"
def load_recent(limit: int = 20) -> list[str]:
    """取最近 N 条记忆（记忆量大了以后可升级为向量检索）。"""
    with _conn() as conn:
        rows = conn.execute(
            "SELECT content FROM memories ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [r[0] for r in reversed(rows)]
