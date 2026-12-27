"""Small, transactional SQLite repository. All learner data is scoped to an owner."""

import hashlib
import json
import os
import secrets
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent


def now():
    return datetime.now(timezone.utc).isoformat()


def uid():
    return secrets.token_hex(16)


def encode(value):
    return json.dumps(value, ensure_ascii=False)


class Store:
    def __init__(self, path=None):
        self.path = str(path or os.getenv("VIVACODE_DB", BASE / "storage" / "vivacode.sqlite3"))
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        with self.connect() as db:
            db.executescript("""
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS sessions (
                    owner TEXT PRIMARY KEY, token_hash TEXT UNIQUE NOT NULL,
                    created_at TEXT NOT NULL, last_seen TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS drafts (
                    owner TEXT NOT NULL, exercise_id TEXT NOT NULL, code TEXT NOT NULL,
                    filename TEXT NOT NULL, stdin_input TEXT NOT NULL, revision INTEGER NOT NULL,
                    updated_at TEXT NOT NULL, PRIMARY KEY(owner, exercise_id)
                );
                CREATE TABLE IF NOT EXISTS jobs (
                    id TEXT PRIMARY KEY, owner TEXT NOT NULL, type TEXT NOT NULL,
                    exercise_id TEXT, code TEXT NOT NULL, stdin_input TEXT NOT NULL,
                    status TEXT NOT NULL, result TEXT NOT NULL DEFAULT '{}',
                    test_snapshot TEXT NOT NULL DEFAULT '[]', exercise_version TEXT,
                    grader_version TEXT NOT NULL, created_at TEXT NOT NULL,
                    started_at TEXT, finished_at TEXT
                );
                CREATE INDEX IF NOT EXISTS jobs_owner ON jobs(owner, exercise_id);
                CREATE TABLE IF NOT EXISTS submissions (
                    id TEXT PRIMARY KEY, owner TEXT NOT NULL, exercise_id TEXT NOT NULL,
                    job_id TEXT UNIQUE NOT NULL, idempotency_key TEXT NOT NULL,
                    request_hash TEXT NOT NULL, created_at TEXT NOT NULL,
                    UNIQUE(owner, exercise_id, idempotency_key)
                );
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY, owner TEXT NOT NULL, exercise_id TEXT,
                    title TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS conversations_owner ON conversations(owner);
                CREATE TABLE IF NOT EXISTS messages (
                    id TEXT PRIMARY KEY, conversation_id TEXT NOT NULL,
                    role TEXT NOT NULL, content TEXT NOT NULL, mode TEXT NOT NULL,
                    provider TEXT NOT NULL, sources TEXT NOT NULL DEFAULT '[]',
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS lesson_completions (
                    owner TEXT NOT NULL, lesson_id TEXT NOT NULL, completed_at TEXT NOT NULL,
                    PRIMARY KEY(owner, lesson_id)
                );
                CREATE TABLE IF NOT EXISTS hint_usage (
                    owner TEXT NOT NULL, exercise_id TEXT NOT NULL, level INTEGER NOT NULL,
                    created_at TEXT NOT NULL, PRIMARY KEY(owner, exercise_id, level)
                );
                CREATE TABLE IF NOT EXISTS vivas (
                    id TEXT PRIMARY KEY, owner TEXT NOT NULL, submission_id TEXT UNIQUE NOT NULL,
                    job_id TEXT NOT NULL, exercise_id TEXT NOT NULL, questions TEXT NOT NULL,
                    answers TEXT, result TEXT, status TEXT NOT NULL, provider TEXT NOT NULL,
                    created_at TEXT NOT NULL, updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS quiz_attempts (
                    id TEXT PRIMARY KEY, owner TEXT NOT NULL, quiz_id TEXT NOT NULL,
                    lesson_id TEXT NOT NULL, answers TEXT NOT NULL, result TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
            """)

    @contextmanager
    def connect(self):
        with self.lock:
            db = sqlite3.connect(self.path, timeout=15)
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA busy_timeout=15000")
            try:
                yield db
                db.commit()
            except BaseException:
                db.rollback()
                raise
            finally:
                db.close()

    def one(self, sql, args=()):
        with self.connect() as db:
            row = db.execute(sql, args).fetchone()
            return dict(row) if row else None

    def all(self, sql, args=()):
        with self.connect() as db:
            return [dict(row) for row in db.execute(sql, args).fetchall()]

    def execute(self, sql, args=()):
        with self.connect() as db:
            return db.execute(sql, args).rowcount

    def session(self, token=None):
        hashed = hashlib.sha256((token or "").encode()).hexdigest()
        found = self.one("SELECT owner FROM sessions WHERE token_hash=?", (hashed,)) if token else None
        if found:
            self.execute("UPDATE sessions SET last_seen=? WHERE owner=?", (now(), found["owner"]))
            return found["owner"], None
        raw = secrets.token_urlsafe(32)
        owner = uid()
        self.execute("INSERT INTO sessions VALUES (?,?,?,?)", (
            owner, hashlib.sha256(raw.encode()).hexdigest(), now(), now()))
        return owner, raw

    def recover(self):
        # A restarted API never awards a zero for an interrupted grading operation.
        self.execute(
            "UPDATE jobs SET status='system_error', result=?, finished_at=? "
            "WHERE status IN ('queued','running','cancelling')",
            (encode({"score": None, "verdict": "System Error", "stdout": "", "stderr": "",
                     "message": "Máy chủ đã khởi động lại. Hãy chạy hoặc nộp bài lại."}), now()))
