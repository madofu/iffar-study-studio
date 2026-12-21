"""Camada de persistência híbrida (Neon PostgreSQL na nuvem + SQLite local/testes) para o IFFar Study Studio."""

from __future__ import annotations

import contextlib
import json
import logging
import os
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

if load_dotenv is not None:
    load_dotenv(BASE_DIR / ".env", override=False)

_INITIALIZED_TARGETS: set[str] = set()


PG_ENV_KEYS = (
    "IFFAR_STUDY_DATABASE_URL",
    "IFFAR_STUDY_POSTGRES_URL",
    "DATABASE_URL",
    "POSTGRES_URL",
)


def _get_pg_url(db_path: Optional[Path] = None) -> str:
    """Retorna URL PostgreSQL válida quando não há db_path SQLite explícito."""
    if db_path is not None:
        return ""
    for key in PG_ENV_KEYS:
        raw = os.environ.get(key, "").strip()
        if raw.startswith("postgres://"):
            return raw.replace("postgres://", "postgresql://", 1)
        if raw.startswith("postgresql://"):
            return raw
    return ""


def is_postgres_active(db_path: Optional[Path] = None) -> bool:
    return bool(_get_pg_url(db_path))


def _target_key(db_path: Optional[Path] = None) -> str:
    pg_url = _get_pg_url(db_path)
    if pg_url:
        return f"pg:{pg_url.split('@')[-1]}"
    return f"sqlite:{(db_path or DB_PATH).resolve()}"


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

    conn = sqlite3.connect(str(db_path or DB_PATH))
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


def init_db(db_path: Optional[Path] = None) -> None:
    key = _target_key(db_path)
    with _open_raw_conn(db_path) as (conn, is_pg):
        id_col = "SERIAL PRIMARY KEY" if is_pg else "INTEGER PRIMARY KEY AUTOINCREMENT"
        float_col = "DOUBLE PRECISION" if is_pg else "REAL"

        statements = [
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id {id_col},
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
            CREATE TABLE IF NOT EXISTS module_progress (
                module_id TEXT PRIMARY KEY,
                status TEXT NOT NULL DEFAULT 'pending',
                notes TEXT DEFAULT '',
                updated_at TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS question_attempts (
                id {id_col},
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
            CREATE TABLE IF NOT EXISTS question_bookmarks (
                question_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS simulados (
                id {id_col},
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
            CREATE TABLE IF NOT EXISTS plan_tasks (
                task_id TEXT PRIMARY KEY,
                done INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            )
            """,
            "CREATE INDEX IF NOT EXISTS idx_study_sessions_date ON study_sessions (study_date)",
            "CREATE INDEX IF NOT EXISTS idx_question_attempts_qid ON question_attempts (question_id)",
        ]

        for stmt in statements:
            cur = _exec(conn, is_pg, stmt)
            if is_pg:
                cur.close()

        defaults = {
            "daily_goal_minutes": "120",
            "theme": "light",
            "cycle_index": "0",
            "reader_font_size": "16",
            "last_activity": "",
        }
        for k, v in defaults.items():
            sql = (
                "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT (key) DO NOTHING"
                if is_pg
                else "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)"
            )
            cur = _exec(conn, is_pg, sql, (k, v))
            if is_pg:
                cur.close()

    _INITIALIZED_TARGETS.add(key)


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
        "theme": raw.get("theme", "light"),
        "cycle_index": int(raw.get("cycle_index", "0")),
        "reader_font_size": int(raw.get("reader_font_size", "16")),
        "last_activity": last_activity,
    }


def get_settings(db_path: Optional[Path] = None) -> Dict[str, Any]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT key, value FROM settings")
    return _parse_settings_rows(rows)


def update_settings(payload: Dict[str, Any], db_path: Optional[Path] = None) -> Dict[str, Any]:
    allowed = {"daily_goal_minutes", "theme", "cycle_index", "reader_font_size", "last_activity"}
    with get_conn(db_path) as (conn, is_pg):
        for k, v in payload.items():
            if k not in allowed or v is None:
                continue
            val_str = json.dumps(v, ensure_ascii=False) if k == "last_activity" and isinstance(v, dict) else str(v)
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO settings (key, value) VALUES (?, ?) "
                "ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value",
                (k, val_str),
            )
            if is_pg:
                cur.close()
        rows = _fetchall(conn, is_pg, "SELECT key, value FROM settings")
    return _parse_settings_rows(rows)


def add_study_session(
    discipline: str,
    duration_seconds: int,
    module_id: str = "",
    mode: str = "livre",
    notes: str = "",
    study_date: Optional[str] = None,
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
            INSERT INTO study_sessions (study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (today_str, discipline, module_id or "", int(duration_seconds), mode, notes or "", now_str),
        )


def list_study_sessions(limit: int = 100, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        return _fetchall(
            conn,
            is_pg,
            "SELECT * FROM study_sessions ORDER BY study_date DESC, id DESC LIMIT ?",
            (limit,),
        )


def delete_study_session(session_id: int, db_path: Optional[Path] = None) -> bool:
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(conn, is_pg, "DELETE FROM study_sessions WHERE id = ?", (session_id,))
        deleted = cur.rowcount > 0
        if is_pg:
            cur.close()
        return deleted


def set_module_progress(
    module_id: str,
    status: str,
    notes: Optional[str] = None,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        existing = _fetchone(conn, is_pg, "SELECT notes FROM module_progress WHERE module_id = ?", (module_id,))
        final_notes = notes if notes is not None else (existing["notes"] if existing else "")
        cur = _exec(
            conn,
            is_pg,
            """
            INSERT INTO module_progress (module_id, status, notes, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (module_id) DO UPDATE SET
                status = EXCLUDED.status,
                notes = EXCLUDED.notes,
                updated_at = EXCLUDED.updated_at
            """,
            (module_id, status, final_notes, now_str),
        )
        if is_pg:
            cur.close()
        row = _fetchone(conn, is_pg, "SELECT * FROM module_progress WHERE module_id = ?", (module_id,))
    return row or {}


def get_all_module_progress(db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT * FROM module_progress")
    return {r["module_id"]: r for r in rows}


def record_question_attempt(
    question_id: str,
    discipline: str,
    module_id: str,
    selected_option: str,
    is_correct: bool,
    simulado_id: Optional[int] = None,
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
                (question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (question_id, discipline, module_id, selected_option, 1 if is_correct else 0, simulado_id, now_str),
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
            "selected_option": r["selected_option"],
            "is_correct": bool(r["is_correct"]),
            "answered_at": r["answered_at"],
            "attempts_count": attempts_count,
            "wrong_count": wrong_count,
        }
    return summary


def get_latest_attempts_map(db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    """Retorna a última tentativa de cada questão + contagem total de tentativas."""
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT * FROM question_attempts ORDER BY id ASC")
    return _summarize_attempts(rows)


def toggle_bookmark(question_id: str, db_path: Optional[Path] = None) -> bool:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        row = _fetchone(conn, is_pg, "SELECT question_id FROM question_bookmarks WHERE question_id = ?", (question_id,))
        if row:
            cur = _exec(conn, is_pg, "DELETE FROM question_bookmarks WHERE question_id = ?", (question_id,))
            if is_pg:
                cur.close()
            return False
        cur = _exec(
            conn,
            is_pg,
            "INSERT INTO question_bookmarks (question_id, created_at) VALUES (?, ?)",
            (question_id, now_str),
        )
        if is_pg:
            cur.close()
        return True


def get_bookmarks(db_path: Optional[Path] = None) -> List[str]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT question_id FROM question_bookmarks")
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
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        row = _insert_returning_row(
            conn,
            is_pg,
            "simulados",
            """
            INSERT INTO simulados
                (kind, total_questions, correct_total, correct_ti, correct_leg, correct_pt,
                 score_points, approved, duration_seconds, details_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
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
                        (question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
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


def list_simulados(limit: int = 20, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT * FROM simulados ORDER BY id DESC LIMIT ?", (limit,))
    res = []
    for r in rows:
        item = dict(r)
        item["approved"] = bool(item["approved"])
        item["details"] = json.loads(item.pop("details_json"))
        res.append(item)
    return res


def toggle_plan_task(task_id: str, done: bool, db_path: Optional[Path] = None) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as (conn, is_pg):
        cur = _exec(
            conn,
            is_pg,
            """
            INSERT INTO plan_tasks (task_id, done, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT (task_id) DO UPDATE SET done = EXCLUDED.done, updated_at = EXCLUDED.updated_at
            """,
            (task_id, 1 if done else 0, now_str),
        )
        if is_pg:
            cur.close()
    return {"task_id": task_id, "done": bool(done), "updated_at": now_str}


def get_plan_tasks_map(db_path: Optional[Path] = None) -> Dict[str, bool]:
    with get_conn(db_path) as (conn, is_pg):
        rows = _fetchall(conn, is_pg, "SELECT task_id, done FROM plan_tasks")
    return {r["task_id"]: bool(r["done"]) for r in rows}


def compute_study_analytics(total_modules: int, total_questions: int, db_path: Optional[Path] = None) -> Dict[str, Any]:
    today = date.today()
    today_iso = today.isoformat()

    # Uma única conexão para todas as consultas (latência mínima na Neon!)
    with get_conn(db_path) as (conn, is_pg):
        settings = _parse_settings_rows(_fetchall(conn, is_pg, "SELECT key, value FROM settings"))
        sess_rows = _fetchall(conn, is_pg, "SELECT study_date, discipline, duration_seconds FROM study_sessions")
        mod_rows = _fetchall(conn, is_pg, "SELECT status FROM module_progress")
        attempt_rows = _fetchall(
            conn,
            is_pg,
            "SELECT question_id, discipline, selected_option, is_correct, answered_at FROM question_attempts ORDER BY id ASC",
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


def export_full_backup(db_path: Optional[Path] = None) -> Dict[str, Any]:
    with get_conn(db_path) as (conn, is_pg):
        return {
            "version": 1,
            "exported_at": datetime.now().isoformat(timespec="seconds"),
            "settings": _fetchall(conn, is_pg, "SELECT * FROM settings"),
            "study_sessions": _fetchall(conn, is_pg, "SELECT * FROM study_sessions"),
            "module_progress": _fetchall(conn, is_pg, "SELECT * FROM module_progress"),
            "question_attempts": _fetchall(conn, is_pg, "SELECT * FROM question_attempts"),
            "question_bookmarks": _fetchall(conn, is_pg, "SELECT * FROM question_bookmarks"),
            "simulados": _fetchall(conn, is_pg, "SELECT * FROM simulados"),
            "plan_tasks": _fetchall(conn, is_pg, "SELECT * FROM plan_tasks"),
        }


def import_full_backup(data: Dict[str, Any], db_path: Optional[Path] = None) -> Dict[str, int]:
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("Arquivo de backup inválido ou versão incompatível.")

    with get_conn(db_path) as (conn, is_pg):
        for tbl in (
            "study_sessions",
            "module_progress",
            "question_attempts",
            "question_bookmarks",
            "simulados",
            "plan_tasks",
        ):
            cur = _exec(conn, is_pg, f"DELETE FROM {tbl}")
            if is_pg:
                cur.close()

        for s in data.get("settings", []):
            cur = _exec(
                conn,
                is_pg,
                "INSERT INTO settings (key, value) VALUES (?, ?) "
                "ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value",
                (s["key"], str(s["value"])),
            )
            if is_pg:
                cur.close()
        for r in data.get("study_sessions", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO study_sessions (study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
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
                "INSERT INTO module_progress (module_id, status, notes, updated_at) VALUES (?, ?, ?, ?)",
                (r["module_id"], r["status"], r.get("notes", ""), r["updated_at"]),
            )
            if is_pg:
                cur.close()
        for r in data.get("question_attempts", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO question_attempts
                    (question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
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
                "INSERT INTO question_bookmarks (question_id, created_at) VALUES (?, ?)",
                (r["question_id"], r["created_at"]),
            )
            if is_pg:
                cur.close()
        for r in data.get("simulados", []):
            cur = _exec(
                conn,
                is_pg,
                """
                INSERT INTO simulados
                    (kind, total_questions, correct_total, correct_ti, correct_leg, correct_pt,
                     score_points, approved, duration_seconds, details_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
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
                "INSERT INTO plan_tasks (task_id, done, updated_at) VALUES (?, ?, ?)",
                (r["task_id"], int(r["done"]), r["updated_at"]),
            )
            if is_pg:
                cur.close()

    return {
        "sessions": len(data.get("study_sessions", [])),
        "attempts": len(data.get("question_attempts", [])),
        "modules": len(data.get("module_progress", [])),
        "simulados": len(data.get("simulados", [])),
    }
