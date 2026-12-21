"""Camada de persistência local em SQLite para o IFFar Study Studio."""

from __future__ import annotations

import contextlib
import json
import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "study_progress.db"


@contextlib.contextmanager
def get_conn(db_path: Optional[Path] = None) -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(str(db_path or DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Optional[Path] = None) -> None:
    with get_conn(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                study_date TEXT NOT NULL,
                discipline TEXT NOT NULL,
                module_id TEXT DEFAULT '',
                duration_seconds INTEGER NOT NULL,
                mode TEXT DEFAULT 'livre',
                notes TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS module_progress (
                module_id TEXT PRIMARY KEY,
                status TEXT NOT NULL DEFAULT 'pending',
                notes TEXT DEFAULT '',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS question_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question_id TEXT NOT NULL,
                discipline TEXT NOT NULL,
                module_id TEXT NOT NULL,
                selected_option TEXT NOT NULL,
                is_correct INTEGER NOT NULL,
                simulado_id INTEGER DEFAULT NULL,
                answered_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS question_bookmarks (
                question_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS simulados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kind TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                correct_total INTEGER NOT NULL,
                correct_ti INTEGER NOT NULL,
                correct_leg INTEGER NOT NULL,
                correct_pt INTEGER NOT NULL,
                score_points REAL NOT NULL,
                approved INTEGER NOT NULL,
                duration_seconds INTEGER NOT NULL,
                details_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS plan_tasks (
                task_id TEXT PRIMARY KEY,
                done INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            );
            """
        )

        defaults = {
            "daily_goal_minutes": "120",
            "theme": "light",
            "cycle_index": "0",
            "reader_font_size": "16",
        }
        for k, v in defaults.items():
            conn.execute(
                "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
                (k, v),
            )


def get_settings(db_path: Optional[Path] = None) -> Dict[str, Any]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT key, value FROM settings").fetchall()
    raw = {r["key"]: r["value"] for r in rows}
    return {
        "daily_goal_minutes": int(raw.get("daily_goal_minutes", "120")),
        "theme": raw.get("theme", "light"),
        "cycle_index": int(raw.get("cycle_index", "0")),
        "reader_font_size": int(raw.get("reader_font_size", "16")),
    }


def update_settings(payload: Dict[str, Any], db_path: Optional[Path] = None) -> Dict[str, Any]:
    allowed = {"daily_goal_minutes", "theme", "cycle_index", "reader_font_size"}
    with get_conn(db_path) as conn:
        for k, v in payload.items():
            if k in allowed and v is not None:
                conn.execute(
                    "INSERT INTO settings (key, value) VALUES (?, ?) "
                    "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                    (k, str(v)),
                )
    return get_settings(db_path)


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
    with get_conn(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO study_sessions (study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (today_str, discipline, module_id or "", int(duration_seconds), mode, notes or "", now_str),
        )
        row = conn.execute("SELECT * FROM study_sessions WHERE id = ?", (cur.lastrowid,)).fetchone()
    return dict(row)


def list_study_sessions(limit: int = 100, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM study_sessions ORDER BY study_date DESC, id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


def delete_study_session(session_id: int, db_path: Optional[Path] = None) -> bool:
    with get_conn(db_path) as conn:
        cur = conn.execute("DELETE FROM study_sessions WHERE id = ?", (session_id,))
        return cur.rowcount > 0


def set_module_progress(
    module_id: str,
    status: str,
    notes: Optional[str] = None,
    db_path: Optional[Path] = None,
) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as conn:
        existing = conn.execute(
            "SELECT notes FROM module_progress WHERE module_id = ?", (module_id,)
        ).fetchone()
        final_notes = notes if notes is not None else (existing["notes"] if existing else "")
        conn.execute(
            """
            INSERT INTO module_progress (module_id, status, notes, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(module_id) DO UPDATE SET
                status = excluded.status,
                notes = excluded.notes,
                updated_at = excluded.updated_at
            """,
            (module_id, status, final_notes, now_str),
        )
        row = conn.execute("SELECT * FROM module_progress WHERE module_id = ?", (module_id,)).fetchone()
    return dict(row)


def get_all_module_progress(db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT * FROM module_progress").fetchall()
    return {r["module_id"]: dict(r) for r in rows}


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
    with get_conn(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO question_attempts
                (question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (question_id, discipline, module_id, selected_option, 1 if is_correct else 0, simulado_id, now_str),
        )
        row = conn.execute("SELECT * FROM question_attempts WHERE id = ?", (cur.lastrowid,)).fetchone()
    return dict(row)


def get_latest_attempts_map(db_path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    """Retorna a última tentativa de cada questão + contagem total de tentativas."""
    with get_conn(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM question_attempts ORDER BY id ASC"
        ).fetchall()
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


def toggle_bookmark(question_id: str, db_path: Optional[Path] = None) -> bool:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as conn:
        row = conn.execute(
            "SELECT question_id FROM question_bookmarks WHERE question_id = ?",
            (question_id,),
        ).fetchone()
        if row:
            conn.execute("DELETE FROM question_bookmarks WHERE question_id = ?", (question_id,))
            return False
        conn.execute(
            "INSERT INTO question_bookmarks (question_id, created_at) VALUES (?, ?)",
            (question_id, now_str),
        )
        return True


def get_bookmarks(db_path: Optional[Path] = None) -> List[str]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT question_id FROM question_bookmarks").fetchall()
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
    with get_conn(db_path) as conn:
        cur = conn.execute(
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
        sim_id = cur.lastrowid
        # Registra também no histórico individual de questões (alimenta Caderno de Erros!)
        for item in details:
            if item.get("selected_option"):
                conn.execute(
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
        row = conn.execute("SELECT * FROM simulados WHERE id = ?", (sim_id,)).fetchone()
    out = dict(row)
    out["approved"] = bool(out["approved"])
    out["details"] = json.loads(out.pop("details_json"))
    return out


def list_simulados(limit: int = 20, db_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT * FROM simulados ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    res = []
    for r in rows:
        item = dict(r)
        item["approved"] = bool(item["approved"])
        item["details"] = json.loads(item.pop("details_json"))
        res.append(item)
    return res


def toggle_plan_task(task_id: str, done: bool, db_path: Optional[Path] = None) -> Dict[str, Any]:
    now_str = datetime.now().isoformat(timespec="seconds")
    with get_conn(db_path) as conn:
        conn.execute(
            """
            INSERT INTO plan_tasks (task_id, done, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(task_id) DO UPDATE SET done = excluded.done, updated_at = excluded.updated_at
            """,
            (task_id, 1 if done else 0, now_str),
        )
    return {"task_id": task_id, "done": bool(done), "updated_at": now_str}


def get_plan_tasks_map(db_path: Optional[Path] = None) -> Dict[str, bool]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT task_id, done FROM plan_tasks").fetchall()
    return {r["task_id"]: bool(r["done"]) for r in rows}


def compute_study_analytics(total_modules: int, total_questions: int, db_path: Optional[Path] = None) -> Dict[str, Any]:
    settings = get_settings(db_path)
    today = date.today()
    today_iso = today.isoformat()

    with get_conn(db_path) as conn:
        sess_rows = conn.execute("SELECT * FROM study_sessions").fetchall()
        mod_rows = conn.execute("SELECT * FROM module_progress").fetchall()

    # Minutos por dia (últimos 14 dias) e totais por disciplina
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

    # Streak de dias estudados (qualquer sessão > 0; conta a partir de hoje ou ontem se ainda não estudou hoje)
    streak_days = 0
    cursor = today if daily_seconds.get(today_iso, 0) > 0 else (today - timedelta(days=1))
    while daily_seconds.get(cursor.isoformat(), 0) > 0:
        streak_days += 1
        cursor -= timedelta(days=1)

    today_minutes = round(daily_seconds.get(today_iso, 0) / 60, 1)

    # Progresso de módulos
    completed_modules = sum(1 for m in mod_rows if m["status"] in ("completed", "reviewed"))
    reviewed_modules = sum(1 for m in mod_rows if m["status"] == "reviewed")

    # Desempenho em questões (última tentativa por questão única)
    latest = get_latest_attempts_map(db_path)
    answered_unique = len(latest)
    correct_unique = sum(1 for v in latest.values() if v["is_correct"])
    error_notebook_count = sum(1 for v in latest.values() if not v["is_correct"])
    accuracy_pct = round((correct_unique / answered_unique) * 100, 1) if answered_unique else 0.0

    # Desempenho por disciplina
    with get_conn(db_path) as conn:
        attempt_rows = conn.execute(
            "SELECT question_id, discipline, is_correct FROM question_attempts ORDER BY id ASC"
        ).fetchall()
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
    with get_conn(db_path) as conn:
        return {
            "version": 1,
            "exported_at": datetime.now().isoformat(timespec="seconds"),
            "settings": [dict(r) for r in conn.execute("SELECT * FROM settings").fetchall()],
            "study_sessions": [dict(r) for r in conn.execute("SELECT * FROM study_sessions").fetchall()],
            "module_progress": [dict(r) for r in conn.execute("SELECT * FROM module_progress").fetchall()],
            "question_attempts": [dict(r) for r in conn.execute("SELECT * FROM question_attempts").fetchall()],
            "question_bookmarks": [dict(r) for r in conn.execute("SELECT * FROM question_bookmarks").fetchall()],
            "simulados": [dict(r) for r in conn.execute("SELECT * FROM simulados").fetchall()],
            "plan_tasks": [dict(r) for r in conn.execute("SELECT * FROM plan_tasks").fetchall()],
        }


def import_full_backup(data: Dict[str, Any], db_path: Optional[Path] = None) -> Dict[str, int]:
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError("Arquivo de backup inválido ou versão incompatível.")

    with get_conn(db_path) as conn:
        conn.executescript(
            """
            DELETE FROM study_sessions;
            DELETE FROM module_progress;
            DELETE FROM question_attempts;
            DELETE FROM question_bookmarks;
            DELETE FROM simulados;
            DELETE FROM plan_tasks;
            """
        )
        for s in data.get("settings", []):
            conn.execute(
                "INSERT INTO settings (key, value) VALUES (?, ?) "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (s["key"], str(s["value"])),
            )
        for r in data.get("study_sessions", []):
            conn.execute(
                """
                INSERT INTO study_sessions (study_date, discipline, module_id, duration_seconds, mode, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (r["study_date"], r["discipline"], r.get("module_id", ""), int(r["duration_seconds"]),
                 r.get("mode", "livre"), r.get("notes", ""), r["created_at"]),
            )
        for r in data.get("module_progress", []):
            conn.execute(
                "INSERT INTO module_progress (module_id, status, notes, updated_at) VALUES (?, ?, ?, ?)",
                (r["module_id"], r["status"], r.get("notes", ""), r["updated_at"]),
            )
        for r in data.get("question_attempts", []):
            conn.execute(
                """
                INSERT INTO question_attempts
                    (question_id, discipline, module_id, selected_option, is_correct, simulado_id, answered_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (r["question_id"], r["discipline"], r["module_id"], r["selected_option"],
                 int(r["is_correct"]), r.get("simulado_id"), r["answered_at"]),
            )
        for r in data.get("question_bookmarks", []):
            conn.execute(
                "INSERT INTO question_bookmarks (question_id, created_at) VALUES (?, ?)",
                (r["question_id"], r["created_at"]),
            )
        for r in data.get("simulados", []):
            conn.execute(
                """
                INSERT INTO simulados
                    (kind, total_questions, correct_total, correct_ti, correct_leg, correct_pt,
                     score_points, approved, duration_seconds, details_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (r["kind"], int(r["total_questions"]), int(r["correct_total"]),
                 int(r["correct_ti"]), int(r["correct_leg"]), int(r["correct_pt"]),
                 float(r["score_points"]), int(r["approved"]), int(r["duration_seconds"]),
                 r["details_json"], r["created_at"]),
            )
        for r in data.get("plan_tasks", []):
            conn.execute(
                "INSERT INTO plan_tasks (task_id, done, updated_at) VALUES (?, ?, ?)",
                (r["task_id"], int(r["done"]), r["updated_at"]),
            )

    return {
        "sessions": len(data.get("study_sessions", [])),
        "attempts": len(data.get("question_attempts", [])),
        "modules": len(data.get("module_progress", [])),
        "simulados": len(data.get("simulados", [])),
    }
