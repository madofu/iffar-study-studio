"""Camada de persistência multiusuário (Neon PostgreSQL na nuvem + SQLite local/testes) para o IFFar Study Studio."""

from __future__ import annotations

import contextlib
import hashlib
import hmac
import json
import logging
import os
import re
import secrets
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None

try:
    import psycopg2
    from psycopg2.extras import RealDictCursor
except ImportError:  # pragma: no cover
    psycopg2 = None
    RealDictCursor = None

logger = logging.getLogger("iffar_study.db")

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "study_progress.db"

if load_dotenv is not None and not os.environ.get("IFFAR_STUDY_SQLITE_PATH"):
    load_dotenv(BASE_DIR / ".env", override=False)

_INITIALIZED_TARGETS: set[str] = set()

PG_ENV_KEYS = (
    "IFFAR_STUDY_DATABASE_URL",
    "IFFAR_STUDY_POSTGRES_URL",
    "DATABASE_URL",
    "POSTGRES_URL",
)

USERNAME_RE = re.compile(r"^[a-z0-9._-]{3,40}$")
VALID_HIGHLIGHT_COLORS = {"yellow", "green", "blue", "pink"}
PBKDF2_ITERATIONS = 310_000


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algo, iter_str, salt_hex, dk_hex = stored_hash.split("$", 3)
        if algo != "pbkdf2_sha256":
            return False
        iterations = int(iter_str)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(dk_hex)
        computed = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
        return hmac.compare_digest(computed, expected)
    except Exception:
        return False


def _get_pg_url(db_path: Optional[Path] = None) -> str:
    """Retorna URL PostgreSQL válida quando não há db_path SQLite explícito."""
    if db_path is not None or os.environ.get("IFFAR_STUDY_SQLITE_PATH", "").strip():
        return ""
    for key in PG_ENV_KEYS:
        raw = os.environ.get(key, "").strip()
        if raw.startswith("postgres://"):
            return raw.replace("postgres://", "postgresql://", 1)
        if raw.startswith("postgresql://"):
            return raw
    return ""


def _resolve_sqlite_path(db_path: Optional[Path] = None) -> Path:
    if db_path is not None:
        return db_path
    override = os.environ.get("IFFAR_STUDY_SQLITE_PATH", "").strip()
    if override:
        return Path(override)
    return DB_PATH


def is_postgres_active(db_path: Optional[Path] = None) -> bool:
    return bool(_get_pg_url(db_path))


def _target_key(db_path: Optional[Path] = None) -> str:
    pg_url = _get_pg_url(db_path)
    if pg_url:
        return f"pg:{pg_url.split('@')[-1]}"
    return f"sqlite:{_resolve_sqlite_path(db_path).resolve()}"


def _adapt_sql(sql: str, is_pg: bool) -> str:
    return sql.replace("?", "%s") if is_pg else sql


@contextlib.contextmanager
def _open_raw_conn(db_path: Optional[Path] = None) -> Iterator[Tuple[Any, bool]]:
    pg_url = _get_pg_url(db_path)
    if pg_url:
        if psycopg2 is None:
            raise RuntimeError("psycopg2 não instalado para conexão PostgreSQL.")
        conn = psycopg2.connect(pg_url, cursor_factory=RealDictCursor, connect_timeout=10)
        try:
            yield conn, True
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
        return

    conn = sqlite3.connect(str(_resolve_sqlite_path(db_path)))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn, False
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


@contextlib.contextmanager
def get_conn(db_path: Optional[Path] = None) -> Iterator[Tuple[Any, bool]]:
    key = _target_key(db_path)
    if key not in _INITIALIZED_TARGETS:
        init_db(db_path)
    with _open_raw_conn(db_path) as pair:
        yield pair


def _exec(conn: Any, is_pg: bool, sql: str, params: Sequence[Any] = ()) -> Any:
    adapted = _adapt_sql(sql, is_pg)
    if is_pg:
        cur = conn.cursor()
        cur.execute(adapted, params)
        return cur
    return conn.execute(adapted, params)


def _fetchall(conn: Any, is_pg: bool, sql: str, params: Sequence[Any] = ()) -> List[Dict[str, Any]]:
    cur = _exec(conn, is_pg, sql, params)
    rows = cur.fetchall()
    if is_pg:
        cur.close()
    return [dict(r) for r in rows]


def _fetchone(conn: Any, is_pg: bool, sql: str, params: Sequence[Any] = ()) -> Optional[Dict[str, Any]]:
    cur = _exec(conn, is_pg, sql, params)
    row = cur.fetchone()
    if is_pg:
        cur.close()
    return dict(row) if row is not None else None


def _insert_returning_row(
    conn: Any,
    is_pg: bool,
    table: str,
    insert_sql: str,
    params: Sequence[Any],
) -> Dict[str, Any]:
    if is_pg:
        cur = _exec(conn, True, f"{insert_sql} RETURNING *", params)
        row = cur.fetchone()
        cur.close()
        return dict(row)
    cur = _exec(conn, False, insert_sql, params)
    row = _fetchone(conn, False, f"SELECT * FROM {table} WHERE id = ?", (cur.lastrowid,))
    return row or {}


def _ensure_column(conn: Any, is_pg: bool, table: str, column: str, ddl_type: str) -> None:
    if is_pg:
        cur = _exec(conn, True, f"ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {column} {ddl_type}")
        cur.close()
        return
    cols = [r["name"] for r in _fetchall(conn, False, f"PRAGMA table_info({table})")]
    if column not in cols:
        _exec(conn, False, f"ALTER TABLE {table} ADD COLUMN {column} {ddl_type}")


def _seed_user_defaults(conn: Any, is_pg: bool, user_id: int) -> None:
    defaults = {
        "daily_goal_minutes": "120",
        "theme": "dark",
        "cycle_index": "0",
        "reader_font_size": "16",
        "last_activity": "",
    }
    sql = (
        "INSERT INTO user_settings (user_id, key, value) VALUES (?, ?, ?) ON CONFLICT (user_id, key) DO NOTHING"
        if is_pg
        else "INSERT OR IGNORE INTO user_settings (user_id, key, value) VALUES (?, ?, ?)"
    )
    for k, v in defaults.items():
        cur = _exec(conn, is_pg, sql, (user_id, k, v))
        if is_pg:
            cur.close()


def init_db(db_path: Optional[Path] = None) -> None:
    key = _target_key(db_path)
    with _open_raw_conn(db_path) as (conn, is_pg):
        id_col = "SERIAL PRIMARY KEY" if is_pg else "INTEGER PRIMARY KEY AUTOINCREMENT"
        float_col = "DOUBLE PRECISION" if is_pg else "REAL"

        statements = [
            f"""
            CREATE TABLE IF NOT EXISTS users (
                id {id_col},
                username TEXT UNIQUE NOT NULL,
                display_name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'student',
                is_active INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS auth_sessions (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_settings (
                user_id INTEGER NOT NULL,
                key TEXT NOT NULL,
                value TEXT NOT NULL,
                PRIMARY KEY (user_id, key)
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id {id_col},
                user_id INTEGER NOT NULL DEFAULT 1,
                study_date TEXT NOT NULL,
                discipline TEXT NOT NULL,
                module_id TEXT DEFAULT '',
                duration_seconds INTEGER NOT NULL,
                mode TEXT DEFAULT 'livre',
                notes TEXT DEFAULT '',
                created_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_module_progress (
                user_id INTEGER NOT NULL,
                module_id TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                notes TEXT DEFAULT '',
                read_sections_json TEXT DEFAULT '[]',
                updated_at TEXT NOT NULL,
                PRIMARY KEY (user_id, module_id)
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS module_highlights (
                id {id_col},
                user_id INTEGER NOT NULL,
                module_id TEXT NOT NULL,
                section_id TEXT NOT NULL,
                quote TEXT NOT NULL,
                prefix TEXT DEFAULT '',
                suffix TEXT DEFAULT '',
                color TEXT NOT NULL DEFAULT 'yellow',
                note TEXT DEFAULT '',
                created_at TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS question_attempts (
                id {id_col},
                user_id INTEGER NOT NULL DEFAULT 1,
                question_id TEXT NOT NULL,
                discipline TEXT NOT NULL,
                module_id TEXT NOT NULL,
                selected_option TEXT NOT NULL,
                is_correct INTEGER NOT NULL,
                simulado_id INTEGER DEFAULT NULL,
                answered_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_bookmarks (
                user_id INTEGER NOT NULL,
                question_id TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (user_id, question_id)
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS simulados (
                id {id_col},
                user_id INTEGER NOT NULL DEFAULT 1,
                kind TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                correct_total INTEGER NOT NULL,
                correct_ti INTEGER NOT NULL,
                correct_leg INTEGER NOT NULL,
                correct_pt INTEGER NOT NULL,
                score_points {float_col} NOT NULL,
                approved INTEGER NOT NULL,
                duration_seconds INTEGER NOT NULL,
                details_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_plan_tasks (
                user_id INTEGER NOT NULL,
                task_id TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL,
                PRIMARY KEY (user_id, task_id)
            )
            """,
        ]

        for stmt in statements:
            cur = _exec(conn, is_pg, stmt)
            if is_pg:
                cur.close()

        # Migração idempotente para tabelas criadas antes do suporte multiusuário
        _ensure_column(conn, is_pg, "study_sessions", "user_id", "INTEGER NOT NULL DEFAULT 1")
        _ensure_column(conn, is_pg, "question_attempts", "user_id", "INTEGER NOT NULL DEFAULT 1")
        _ensure_column(conn, is_pg, "simulados", "user_id", "INTEGER NOT NULL DEFAULT 1")

        index_statements = [
            "CREATE INDEX IF NOT EXISTS idx_auth_sessions_user ON auth_sessions (user_id)",
            "CREATE INDEX IF NOT EXISTS idx_study_sessions_user_date ON study_sessions (user_id, study_date)",
            "CREATE INDEX IF NOT EXISTS idx_question_attempts_user_qid ON question_attempts (user_id, question_id)",
            "CREATE INDEX IF NOT EXISTS idx_module_highlights_user_mod ON module_highlights (user_id, module_id)",
        ]
        for stmt in index_statements:
            cur = _exec(conn, is_pg, stmt)
            if is_pg:
                cur.close()

        # Cria usuário administrador inicial automaticamente se a tabela estiver vazia
        existing_admin = _fetchone(conn, is_pg, "SELECT id FROM users ORDER BY id ASC LIMIT 1")
        if not existing_admin:
            admin_user = os.environ.get("ADMIN_USERNAME", "matheus").strip().lower() or "matheus"
            admin_name = os.environ.get("ADMIN_DISPLAY_NAME", "Matheus").strip() or "Matheus"
            admin_pass = os.environ.get("ADMIN_PASSWORD", "Iffar@2026").strip() or "Iffar@2026"
            now_str = datetime.now().isoformat(timespec="seconds")
            row = _insert_returning_row(
                conn,
                is_pg,
                "users",
                """
                INSERT INTO users (username, display_name, password_hash, role, is_active, created_at)
                VALUES (?, ?, ?, 'admin', 1, ?)
                """,
                (admin_user, admin_name, hash_password(admin_pass), now_str),
            )
            _seed_user_defaults(conn, is_pg, int(row["id"]))
        else:
            _seed_user_defaults(conn, is_pg, int(existing_admin["id"]))

    _INITIALIZED_TARGETS.add(key)


# -------------------- Usuários e Autenticação --------------------

def _public_user(row: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": int(row["id"]),
        "username": row["username"],
        "display_name": row["display_name"],
        "role": row["role"],
        "is_active": bool(row["is_active"]),
        "created_at": row["created_at"],
    }


def authenticate_user(username: str, password: str, db_path: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    norm = (username or "").strip().lower()
    if not norm or not password:
        return None
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(conn, is_pg, "SELECT * FROM users WHERE username = ?", (norm,))
    if not row or not bool(row["is_active"]):
        return None
    if not verify_password(password, row["password_hash"]):
        return None
    return _public_user(row)


def create_auth_session(user_id: int, days: int = 30, db_path: Optional[Path] = None) -> str:
    token = secrets.token_urlsafe(32)
    now = datetime.now()
    now_str = now.isoformat(timespec="seconds")
    exp_str = (now + timedelta(days=days)).isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(
            conn,
            is_pg,
            "INSERT INTO auth_sessions (token, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)",
            (token, int(user_id), now_str, exp_str),
        )
        if is_pg:
            cur.close()
    return token


def get_user_by_token(token: str, db_path: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    if not token:
        return None
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(
            conn,
            is_pg,
            """
            SELECT u.*, s.expires_at
            FROM auth_sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token = ?
            """,
            (token,),
        )
        if not row:
            return None
        if not bool(row["is_active"]) or row["expires_at"] < now_str:
            cur = _exec(conn, is_pg, "DELETE FROM auth_sessions WHERE token = ?", (token,))
            if is_pg:
                cur.close()
            return None
    return _public_user(row)


def delete_auth_session(token: str, db_path: Optional[Path] = None) -> None:
    if not token:
        return
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(conn, is_pg, "DELETE FROM auth_sessions WHERE token = ?", (token,))
        if is_pg:
            cur.close()


def create_user(
    username: str,
    display_name: str,
    password: str,
    role: str = "student",
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    norm = (username or "").strip().lower()
    if not USERNAME_RE.match(norm):
        raise ValueError("Usuário deve ter 3 a 40 caracteres (letras minúsculas, números, ponto, hífen ou _).")
    clean_name = (display_name or "").strip()
    if len(clean_name) < 2:
        raise ValueError("Informe um nome com pelo menos 2 caracteres.")
    if len(password or "") < 6:
        raise ValueError("A senha deve ter no mínimo 6 caracteres.")
    clean_role = "admin" if role == "admin" else "student"
    now_str = datetime.now().isoformat(timespec="seconds")

    with get_conn(db_path) as (conn, is_pg):
        exists = _fetchone(conn, is_pg, "SELECT id FROM users WHERE username = ?", (norm,))
        if exists:
            raise ValueError(f"O usuário '{norm}' já existe.")
        row = _insert_returning_row(
            conn,
            is_pg,
            "users",
            """
            INSERT INTO users (username, display_name, password_hash, role, is_active, created_at)
            VALUES (?, ?, ?, ?, 1, ?)
            """,
            (norm, clean_name, hash_password(password), clean_role, now_str),
        )
        _seed_user_defaults(conn, is_pg, int(row["id"]))
    return _public_user(row)


def list_users_with_stats(db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        users = _fetchall(conn, is_pg, "SELECT * FROM users ORDER BY id ASC")
        sess = _fetchall(conn, is_pg, "SELECT user_id, duration_seconds FROM study_sessions")
        mods = _fetchall(conn, is_pg, "SELECT user_id, status FROM user_module_progress")
        atts = _fetchall(conn, is_pg, "SELECT user_id, question_id FROM question_attempts")

    sec_by_u: Dict[int, int] = {}
    for s in sess:
        uid = int(s["user_id"])
        sec_by_u[uid] = sec_by_u.get(uid, 0) + int(s["duration_seconds"])

    mods_by_u: Dict[int, int] = {}
    for m in mods:
        if m["status"] in ("completed", "reviewed"):
            uid = int(m["user_id"])
            mods_by_u[uid] = mods_by_u.get(uid, 0) + 1

    q_by_u: Dict[int, set[str]] = {}
    for a in atts:
        uid = int(a["user_id"])
        q_by_u.setdefault(uid, set()).add(a["question_id"])

    out = []
    for u in users:
        uid = int(u["id"])
        item = _public_user(u)
        item["study_minutes"] = round(sec_by_u.get(uid, 0) / 60, 1)
        item["completed_modules"] = mods_by_u.get(uid, 0)
        item["answered_questions"] = len(q_by_u.get(uid, set()))
        out.append(item)
    return out


def update_user(
    user_id: int,
    display_name: Optional[str] = None,
    password: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    db_path: Optional[Path] = None,
) -> Optional[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(conn, is_pg, "SELECT * FROM users WHERE id = ?", (int(user_id),))
        if not row:
            return None
        new_name = row["display_name"]
        if display_name is not None:
            clean = display_name.strip()
            if len(clean) < 2:
                raise ValueError("Nome deve ter pelo menos 2 caracteres.")
            new_name = clean
        new_hash = row["password_hash"]
        if password:
            if len(password) < 6:
                raise ValueError("A senha deve ter no mínimo 6 caracteres.")
            new_hash = hash_password(password)
        new_role = row["role"] if role not in ("admin", "student") else role
        new_active = int(row["is_active"]) if is_active is None else (1 if is_active else 0)

        cur = _exec(
            conn,
            is_pg,
            "UPDATE users SET display_name = ?, password_hash = ?, role = ?, is_active = ? WHERE id = ?",
            (new_name, new_hash, new_role, new_active, int(user_id)),
        )
        if is_pg:
            cur.close()
        if new_active == 0:
            cur2 = _exec(conn, is_pg, "DELETE FROM auth_sessions WHERE user_id = ?", (int(user_id),))
            if is_pg:
                cur2.close()
        updated = _fetchone(conn, is_pg, "SELECT * FROM users WHERE id = ?", (int(user_id),))
    return _public_user(updated) if updated else None


def delete_user(user_id: int, db_path: Optional[Path] = None) -> bool:
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        exists = _fetchone(conn, is_pg, "SELECT id FROM users WHERE id = ?", (uid,))
        if not exists:
            return False
        for tbl in (
            "auth_sessions",
            "user_settings",
            "study_sessions",
            "user_module_progress",
            "module_highlights",
            "question_attempts",
            "user_bookmarks",
            "simulados",
            "user_plan_tasks",
        ):
            cur = _exec(conn, is_pg, f"DELETE FROM {tbl} WHERE user_id = ?", (uid,))
            if is_pg:
                cur.close()
        cur = _exec(conn, is_pg, "DELETE FROM users WHERE id = ?", (uid,))
        deleted = cur.rowcount > 0
        if is_pg:
            cur.close()
    return deleted


def change_user_password(
    user_id: int,
    current_password: str,
    new_password: str,
    db_path: Optional[Path] = None,
) -> bool:
    if len(new_password or "") < 6:
        raise ValueError("A nova senha deve ter no mínimo 6 caracteres.")
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(conn, is_pg, "SELECT password_hash FROM users WHERE id = ?", (int(user_id),))
        if not row or not verify_password(current_password, row["password_hash"]):
            return False
        cur = _exec(
            conn,
            is_pg,
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (hash_password(new_password), int(user_id)),
        )
        if is_pg:
            cur.close()
    return True


# -------------------- Configurações por Usuário --------------------

def _parse_settings_rows(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    raw = {r["key"]: r["value"] for r in rows}
    last_activity: Optional[Dict[str, Any]] = None
    raw_last = raw.get("last_activity", "").strip()
    if raw_last:
        try:
            parsed = json.loads(raw_last)
            if isinstance(parsed, dict):
                last_activity = parsed
        except Exception:
            last_activity = None

    return {
        "daily_goal_minutes": int(raw.get("daily_goal_minutes", "120")),
        "theme": raw.get("theme", "dark"),
        "cycle_index": int(raw.get("cycle_index", "0")),
        "reader_font_size": int(raw.get("reader_font_size", "16")),
        "last_activity": last_activity,
    }


def get_settings(user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Any]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT key, value FROM user_settings WHERE user_id = ?", (int(user_id),))
    return _parse_settings_rows(rows)


def update_settings(payload: Dict[str, Any], user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Any]:
    allowed = {"daily_goal_minutes", "theme", "cycle_index", "reader_font_size", "last_activity"}
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        for k, v in payload.items():
            if k not in allowed or v is None:
                continue
            val_str = json.dumps(v, ensure_ascii=False) if k == "last_activity" and isinstance(v, dict) else str(v)
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO user_settings (user_id, key, value) VALUES (?, ?, ?) "
                "ON CONFLICT (user_id, key) DO UPDATE SET value = EXCLUDED.value",
                (uid, k, val_str),
            )
            if is_pg:
                cur.close()
        rows = _fetchall(conn, is_pg, "SELECT key, value FROM user_settings WHERE user_id = ?", (uid,))
    return _parse_settings_rows(rows)


# -------------------- Sessões de Estudo --------------------

def add_study_session(
    discipline: str,
    duration_seconds: int,
    module_id: str = "",
    mode: str = "livre",
    notes: str = "",
    study_date: Optional[str] = None,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    today_str = study_date or date.today().isoformat()
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        return _insert_returning_row(
            conn,
            is_pg,
            "study_sessions",
            """
            INSERT INTO study_sessions (user_id, study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (int(user_id), today_str, discipline, module_id or "", int(duration_seconds), mode, notes or "", now_str),
        )


def list_study_sessions(limit: int = 100, user_id: int = 1, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        return _fetchall(
            conn,
            is_pg,
            "SELECT * FROM study_sessions WHERE user_id = ? ORDER BY study_date DESC, id DESC LIMIT ?",
            (int(user_id), limit),
        )


def delete_study_session(session_id: int, user_id: int = 1, db_path: Optional[Path] = None) -> bool:
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(conn, is_pg, "DELETE FROM study_sessions WHERE id = ? AND user_id = ?", (session_id, int(user_id)))
        deleted = cur.rowcount > 0
        if is_pg:
            cur.close()
        return deleted


# -------------------- Progresso de Apostilas & Marca-Texto --------------------

def _normalize_module_progress_row(row: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(row)
    raw_secs = out.pop("read_sections_json", "[]") or "[]"
    try:
        parsed = json.loads(raw_secs)
        out["read_sections"] = parsed if isinstance(parsed, list) else []
    except Exception:
        out["read_sections"] = []
    return out


def set_module_progress(
    module_id: str,
    status: str,
    notes: Optional[str] = None,
    read_sections: Optional[List[str]] = None,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        existing = _fetchone(
            conn,
            is_pg,
            "SELECT notes, read_sections_json FROM user_module_progress WHERE user_id = ? AND module_id = ?",
            (uid, module_id),
        )
        final_notes = notes if notes is not None else (existing["notes"] if existing else "")
        final_secs_json = (
            json.dumps(list(dict.fromkeys(read_sections)), ensure_ascii=False)
            if read_sections is not None
            else (existing["read_sections_json"] if existing else "[]")
        )
        cur = _exec(
            conn,
            is_pg,
            """
            INSERT INTO user_module_progress (user_id, module_id, status, notes, read_sections_json, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT (user_id, module_id) DO UPDATE SET
                status = EXCLUDED.status,
                notes = EXCLUDED.notes,
                read_sections_json = EXCLUDED.read_sections_json,
                updated_at = EXCLUDED.updated_at
            """,
            (uid, module_id, status, final_notes, final_secs_json, now_str),
        )
        if is_pg:
            cur.close()
        row = _fetchone(
            conn,
            is_pg,
            "SELECT * FROM user_module_progress WHERE user_id = ? AND module_id = ?",
            (uid, module_id),
        )
    return _normalize_module_progress_row(row) if row else {}


def get_all_module_progress(user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT * FROM user_module_progress WHERE user_id = ?", (int(user_id),))
    return {r["module_id"]: _normalize_module_progress_row(r) for r in rows}


def list_module_highlights(module_id: str, user_id: int = 1, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        return _fetchall(
            conn,
            is_pg,
            "SELECT * FROM module_highlights WHERE user_id = ? AND module_id = ? ORDER BY id ASC",
            (int(user_id), module_id),
        )


def add_module_highlight(
    module_id: str,
    section_id: str,
    quote: str,
    prefix: str = "",
    suffix: str = "",
    color: str = "yellow",
    note: str = "",
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    clean_quote = (quote or "").strip()
    if len(clean_quote) < 2:
        raise ValueError("Selecione pelo menos 2 caracteres para destacar.")
    clean_color = color if color in VALID_HIGHLIGHT_COLORS else "yellow"
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        return _insert_returning_row(
            conn,
            is_pg,
            "module_highlights",
            """
            INSERT INTO module_highlights (user_id, module_id, section_id, quote, prefix, suffix, color, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(user_id),
                module_id,
                section_id,
                clean_quote[:1200],
                (prefix or "")[-80:],
                (suffix or "")[:80],
                clean_color,
                (note or "")[:500],
                now_str,
            ),
        )


def update_module_highlight(
    highlight_id: int,
    color: Optional[str] = None,
    note: Optional[str] = None,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Optional[Dict[str, Any]]:
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(conn, is_pg, "SELECT * FROM module_highlights WHERE id = ? AND user_id = ?", (highlight_id, uid))
        if not row:
            return None
        next_color = color if color in VALID_HIGHLIGHT_COLORS else row["color"]
        next_note = row["note"] if note is None else note[:500]
        cur = _exec(
            conn,
            is_pg,
            "UPDATE module_highlights SET color = ?, note = ? WHERE id = ? AND user_id = ?",
            (next_color, next_note, highlight_id, uid),
        )
        if is_pg:
            cur.close()
        return _fetchone(conn, is_pg, "SELECT * FROM module_highlights WHERE id = ? AND user_id = ?", (highlight_id, uid))


def delete_module_highlight(highlight_id: int, user_id: int = 1, db_path: Optional[Path] = None) -> bool:
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(
            conn,
            is_pg,
            "DELETE FROM module_highlights WHERE id = ? AND user_id = ?",
            (highlight_id, int(user_id)),
        )
        deleted = cur.rowcount > 0
        if is_pg:
            cur.close()
        return deleted


# -------------------- Questões, Bookmarks e Simulados --------------------

def record_question_attempt(
    question_id: str,
    discipline: str,
    module_id: str,
    selected_option: str,
    is_correct: bool,
    simulado_id: Optional[int] = None,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        return _insert_returning_row(
            conn,
            is_pg,
            "question_attempts",
            """
            INSERT INTO question_attempts
                (user_id, question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (int(user_id), question_id, discipline, module_id, selected_option, 1 if is_correct else 0, simulado_id, now_str),
        )


def _summarize_attempts(rows: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    summary: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        qid = r["question_id"]
        prev = summary.get(qid)
        attempts_count = (prev["attempts_count"] + 1) if prev else 1
        wrong_count = (prev["wrong_count"] + (0 if r["is_correct"] else 1)) if prev else (0 if r["is_correct"] else 1)
        summary[qid] = {
            "question_id": qid,
            "module_id": r.get("module_id", ""),
            "selected_option": r["selected_option"],
            "is_correct": bool(r["is_correct"]),
            "answered_at": r["answered_at"],
            "attempts_count": attempts_count,
            "wrong_count": wrong_count,
        }
    return summary


def get_latest_attempts_map(user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(
            conn,
            is_pg,
            "SELECT * FROM question_attempts WHERE user_id = ? ORDER BY id ASC",
            (int(user_id),),
        )
    return _summarize_attempts(rows)


def get_module_question_stats(
    module_id: str,
    total_module_questions: int,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(
            conn,
            is_pg,
            "SELECT question_id, module_id, selected_option, is_correct, answered_at "
            "FROM question_attempts WHERE user_id = ? AND module_id = ? ORDER BY id ASC",
            (int(user_id), module_id),
        )
    latest = _summarize_attempts(rows)
    answered = len(latest)
    correct = sum(1 for v in latest.values() if v["is_correct"])
    wrong = answered - correct
    acc = round((correct / answered) * 100, 1) if answered else 0.0
    return {
        "total": total_module_questions,
        "answered": answered,
        "correct": correct,
        "wrong": wrong,
        "accuracy_pct": acc,
    }


def toggle_bookmark(question_id: str, user_id: int = 1, db_path: Optional[Path] = None) -> bool:
    now_str = datetime.now().isoformat(timespec="seconds")
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(
            conn,
            is_pg,
            "SELECT question_id FROM user_bookmarks WHERE user_id = ? AND question_id = ?",
            (uid, question_id),
        )
        if row:
            cur = _exec(conn, is_pg, "DELETE FROM user_bookmarks WHERE user_id = ? AND question_id = ?", (uid, question_id))
            if is_pg:
                cur.close()
            return False
        cur = _exec(
            conn,
            is_pg,
            "INSERT INTO user_bookmarks (user_id, question_id, created_at) VALUES (?, ?, ?)",
            (uid, question_id, now_str),
        )
        if is_pg:
            cur.close()
        return True


def get_bookmarks(user_id: int = 1, db_path: Optional[Path] = None) -> List[str]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT question_id FROM user_bookmarks WHERE user_id = ?", (int(user_id),))
    return [r["question_id"] for r in rows]


def save_simulado_result(
    kind: str,
    total_questions: int,
    correct_total: int,
    correct_ti: int,
    correct_leg: int,
    correct_pt: int,
    score_points: float,
    approved: bool,
    duration_seconds: int,
    details: List[Dict[str, Any]],
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        row = _insert_returning_row(
            conn,
            is_pg,
            "simulados",
            """
            INSERT INTO simulados
                (user_id, kind, total_questions, correct_total, correct_ti, correct_leg, correct_pt,
                 score_points, approved, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                uid,
                kind,
                total_questions,
                correct_total,
                correct_ti,
                correct_leg,
                correct_pt,
                score_points,
                1 if approved else 0,
                duration_seconds,
                json.dumps(details, ensure_ascii=False),
                now_str,
            ),
        )
        sim_id = row["id"]
        for item in details:
            if item.get("selected_option"):
                cur = _exec(
                    conn,
                    is_pg,
                    """
                    INSERT INTO question_attempts
                        (user_id, question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        uid,
                        item["question_id"],
                        item["discipline"],
                        item["module_id"],
                        item["selected_option"],
                        1 if item["is_correct"] else 0,
                        sim_id,
                        now_str,
                    ),
                )
                if is_pg:
                    cur.close()
    out = dict(row)
    out["approved"] = bool(out["approved"])
    out["details"] = json.loads(out.pop("details_json"))
    return out


def list_simulados(limit: int = 20, user_id: int = 1, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(
            conn,
            is_pg,
            "SELECT * FROM simulados WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (int(user_id), limit),
        )
    res = []
    for r in rows:
        item = dict(r)
        item["approved"] = bool(item["approved"])
        item["details"] = json.loads(item.pop("details_json"))
        res.append(item)
    return res


def toggle_plan_task(task_id: str, done: bool, user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(
            conn,
            is_pg,
            """
            INSERT INTO user_plan_tasks (user_id, task_id, done, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (user_id, task_id) DO UPDATE SET done = EXCLUDED.done, updated_at = EXCLUDED.updated_at
            """,
            (uid, task_id, 1 if done else 0, now_str),
        )
        if is_pg:
            cur.close()
    return {"task_id": task_id, "done": bool(done), "updated_at": now_str}


def get_plan_tasks_map(user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, bool]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT task_id, done FROM user_plan_tasks WHERE user_id = ?", (int(user_id),))
    return {r["task_id"]: bool(r["done"]) for r in rows}


def compute_study_analytics(
    total_modules: int,
    total_questions: int,
    user_id: int = 1,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    today = date.today()
    today_iso = today.isoformat()
    uid = int(user_id)

    with get_conn(db_path) as (conn, is_pg):
        settings = _parse_settings_rows(
            _fetchall(conn, is_pg, "SELECT key, value FROM user_settings WHERE user_id = ?", (uid,))
        )
        sess_rows = _fetchall(
            conn,
            is_pg,
            "SELECT study_date, discipline, duration_seconds FROM study_sessions WHERE user_id = ?",
            (uid,),
        )
        mod_rows = _fetchall(
            conn,
            is_pg,
            "SELECT status FROM user_module_progress WHERE user_id = ?",
            (uid,),
        )
        attempt_rows = _fetchall(
            conn,
            is_pg,
            "SELECT question_id, discipline, module_id, selected_option, is_correct, answered_at "
            "FROM question_attempts WHERE user_id = ? ORDER BY id ASC",
            (uid,),
        )
        hl_row = _fetchone(
            conn,
            is_pg,
            "SELECT COUNT(*) AS cnt FROM module_highlights WHERE user_id = ?",
            (uid,),
        )

    daily_seconds: Dict[str, int] = {}
    discipline_seconds = {"ti": 0, "legislacao": 0, "portugues": 0}
    total_seconds = 0
    for r in sess_rows:
        d = r["study_date"]
        sec = int(r["duration_seconds"])
        daily_seconds[d] = daily_seconds.get(d, 0) + sec
        if r["discipline"] in discipline_seconds:
            discipline_seconds[r["discipline"]] += sec
        total_seconds += sec

    last_14_days = []
    for offset in range(13, -1, -1):
        day = today - timedelta(days=offset)
        iso = day.isoformat()
        mins = round(daily_seconds.get(iso, 0) / 60, 1)
        last_14_days.append(
            {
                "date": iso,
                "label": day.strftime("%d/%m"),
                "minutes": mins,
                "goal_met": mins >= settings["daily_goal_minutes"],
            }
        )

    streak_days = 0
    cursor = today if daily_seconds.get(today_iso, 0) > 0 else (today - timedelta(days=1))
    while daily_seconds.get(cursor.isoformat(), 0) > 0:
        streak_days += 1
        cursor -= timedelta(days=1)

    today_minutes = round(daily_seconds.get(today_iso, 0) / 60, 1)

    completed_modules = sum(1 for m in mod_rows if m["status"] in ("completed", "reviewed"))
    reviewed_modules = sum(1 for m in mod_rows if m["status"] == "reviewed")

    latest = _summarize_attempts(attempt_rows)
    answered_unique = len(latest)
    correct_unique = sum(1 for v in latest.values() if v["is_correct"])
    error_notebook_count = sum(1 for v in latest.values() if not v["is_correct"])
    accuracy_pct = round((correct_unique / answered_unique) * 100, 1) if answered_unique else 0.0

    latest_by_disc: Dict[str, Dict[str, bool]] = {"ti": {}, "legislacao": {}, "portugues": {}}
    for r in attempt_rows:
        if r["discipline"] in latest_by_disc:
            latest_by_disc[r["discipline"]][r["question_id"]] = bool(r["is_correct"])

    discipline_stats = {}
    for disc in ("ti", "legislacao", "portugues"):
        dmap = latest_by_disc[disc]
        ans = len(dmap)
        cor = sum(1 for ok in dmap.values() if ok)
        discipline_stats[disc] = {
            "answered": ans,
            "correct": cor,
            "accuracy_pct": round((cor / ans) * 100, 1) if ans else 0.0,
            "study_minutes": round(discipline_seconds[disc] / 60, 1),
        }

    exam_date = date(2027, 1, 31)
    days_remaining = max(0, (exam_date - today).days)

    return {
        "today": today_iso,
        "days_remaining": days_remaining,
        "daily_goal_minutes": settings["daily_goal_minutes"],
        "today_minutes": today_minutes,
        "today_progress_pct": min(100.0, round((today_minutes / max(1, settings["daily_goal_minutes"])) * 100, 1)),
        "total_study_minutes": round(total_seconds / 60, 1),
        "streak_days": streak_days,
        "total_highlights": int(hl_row["cnt"]) if hl_row else 0,
        "last_14_days": last_14_days,
        "modules": {
            "total": total_modules,
            "completed": completed_modules,
            "reviewed": reviewed_modules,
            "pct": round((completed_modules / max(1, total_modules)) * 100, 1),
        },
        "questions": {
            "total": total_questions,
            "answered": answered_unique,
            "correct": correct_unique,
            "error_notebook": error_notebook_count,
            "accuracy_pct": accuracy_pct,
        },
        "discipline_stats": discipline_stats,
        "settings": settings,
    }


def export_full_backup(user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, Any]:
    uid = int(user_id)
    with get_conn(db_path) as (conn, is_pg):
        return {
            "version": 1,
            "exported_at": datetime.now().isoformat(timespec="seconds"),
            "settings": _fetchall(conn, is_pg, "SELECT key, value FROM user_settings WHERE user_id = ?", (uid,)),
            "study_sessions": _fetchall(conn, is_pg, "SELECT * FROM study_sessions WHERE user_id = ?", (uid,)),
            "module_progress": _fetchall(conn, is_pg, "SELECT * FROM user_module_progress WHERE user_id = ?", (uid,)),
            "module_highlights": _fetchall(conn, is_pg, "SELECT * FROM module_highlights WHERE user_id = ?", (uid,)),
            "question_attempts": _fetchall(conn, is_pg, "SELECT * FROM question_attempts WHERE user_id = ?", (uid,)),
            "question_bookmarks": _fetchall(conn, is_pg, "SELECT * FROM user_bookmarks WHERE user_id = ?", (uid,)),
            "simulados": _fetchall(conn, is_pg, "SELECT * FROM simulados WHERE user_id = ?", (uid,)),
            "plan_tasks": _fetchall(conn, is_pg, "SELECT * FROM user_plan_tasks WHERE user_id = ?", (uid,)),
        }


def import_full_backup(data: Dict[str, Any], user_id: int = 1, db_path: Optional[Path] = None) -> Dict[str, int]:
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("Arquivo de backup inválido ou versão incompatível.")
    uid = int(user_id)

    with get_conn(db_path) as (conn, is_pg):
        for tbl in (
            "study_sessions",
            "user_module_progress",
            "module_highlights",
            "question_attempts",
            "user_bookmarks",
            "simulados",
            "user_plan_tasks",
        ):
            cur = _exec(conn, is_pg, f"DELETE FROM {tbl} WHERE user_id = ?", (uid,))
            if is_pg:
                cur.close()

        for s in data.get("settings", []):
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO user_settings (user_id, key, value) VALUES (?, ?, ?) "
                "ON CONFLICT (user_id, key) DO UPDATE SET value = EXCLUDED.value",
                (uid, s["key"], str(s["value"])),
            )
            if is_pg:
                cur.close()
        for r in data.get("study_sessions", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO study_sessions (user_id, study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    uid,
                    r["study_date"],
                    r["discipline"],
                    r.get("module_id", ""),
                    int(r["duration_seconds"]),
                    r.get("mode", "livre"),
                    r.get("notes", ""),
                    r["created_at"],
                ),
            )
            if is_pg:
                cur.close()
        for r in data.get("module_progress", []):
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO user_module_progress (user_id, module_id, status, notes, read_sections_json, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    uid,
                    r["module_id"],
                    r["status"],
                    r.get("notes", ""),
                    r.get("read_sections_json", "[]"),
                    r["updated_at"],
                ),
            )
            if is_pg:
                cur.close()
        for r in data.get("module_highlights", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO module_highlights (user_id, module_id, section_id, quote, prefix, suffix, color, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    uid,
                    r["module_id"],
                    r["section_id"],
                    r["quote"],
                    r.get("prefix", ""),
                    r.get("suffix", ""),
                    r.get("color", "yellow"),
                    r.get("note", ""),
                    r["created_at"],
                ),
            )
            if is_pg:
                cur.close()
        for r in data.get("question_attempts", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO question_attempts
                    (user_id, question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    uid,
                    r["question_id"],
                    r["discipline"],
                    r["module_id"],
                    r["selected_option"],
                    int(r["is_correct"]),
                    r.get("simulado_id"),
                    r["answered_at"],
                ),
            )
            if is_pg:
                cur.close()
        for r in data.get("question_bookmarks", []):
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO user_bookmarks (user_id, question_id, created_at) VALUES (?, ?, ?)",
                (uid, r["question_id"], r["created_at"]),
            )
            if is_pg:
                cur.close()
        for r in data.get("simulados", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO simulados
                    (user_id, kind, total_questions, correct_total, correct_ti, correct_leg, correct_pt,
                     score_points, approved, duration_seconds, details_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    uid,
                    r["kind"],
                    int(r["total_questions"]),
                    int(r["correct_total"]),
                    int(r["correct_ti"]),
                    int(r["correct_leg"]),
                    int(r["correct_pt"]),
                    float(r["score_points"]),
                    int(r["approved"]),
                    int(r["duration_seconds"]),
                    r["details_json"],
                    r["created_at"],
                ),
            )
            if is_pg:
                cur.close()
        for r in data.get("plan_tasks", []):
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO user_plan_tasks (user_id, task_id, done, updated_at) VALUES (?, ?, ?, ?)",
                (uid, r["task_id"], int(r["done"]), r["updated_at"]),
            )
            if is_pg:
                cur.close()

    return {
        "sessions": len(data.get("study_sessions", [])),
        "attempts": len(data.get("question_attempts", [])),
        "modules": len(data.get("module_progress", [])),
        "simulados": len(data.get("simulados", [])),
    }
