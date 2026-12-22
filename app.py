"""
IFFar Study Studio — API FastAPI Multiusuário (Neon Postgres + Vercel).
Concurso IFFar Edital nº 406/2026 (FUNDATEC) — Analista de TI (Desenvolvedor Python).
"""

from __future__ import annotations

import logging
import random
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException, Query, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

import database as db
from data.content import (
    ALL_MODULES,
    ALL_QUESTIONS,
    CYCLE_BLOCKS,
    DISCIPLINES,
    EXAM_INFO,
    MODULES_BY_ID,
    QUESTIONS_BY_ID,
    STUDY_WEEKS,
    get_questions_count_by_module,
)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
SESSION_COOKIE = "iffar_study_session"

logger = logging.getLogger("iffar_study.api")

try:
    db.init_db()
except Exception:
    logger.exception("Falha na inicialização inicial do banco; será tentada novamente na primeira requisição.")

app = FastAPI(
    title="IFFar Study Studio API",
    description="Plataforma multiusuário de estudos para Analista de TI (Python) — IFFar 2026 / FUNDATEC",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def disable_api_caching(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
    return response


# -------------------- Dependências de Autenticação --------------------

def _extract_token(request: Request) -> str:
    cookie_tok = request.cookies.get(SESSION_COOKIE, "").strip()
    if cookie_tok:
        return cookie_tok
    auth_hdr = request.headers.get("authorization", "").strip()
    if auth_hdr.lower().startswith("bearer "):
        return auth_hdr[7:].strip()
    return ""


def get_current_user(request: Request) -> Dict[str, Any]:
    token = _extract_token(request)
    user = db.get_user_by_token(token) if token else None
    if not user:
        raise HTTPException(status_code=401, detail="Sessão expirada ou não autenticada. Faça login.")
    return user


def require_admin(user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Acesso restrito ao administrador.")
    return user


# -------------------- Schemas Pydantic --------------------

class LoginPayload(BaseModel):
    username: str = Field(min_length=2, max_length=60)
    password: str = Field(min_length=3, max_length=128)


class ChangePasswordPayload(BaseModel):
    current_password: str = Field(min_length=3, max_length=128)
    new_password: str = Field(min_length=6, max_length=128)


class AdminCreateUserPayload(BaseModel):
    username: str = Field(min_length=3, max_length=40)
    display_name: str = Field(min_length=2, max_length=80)
    password: str = Field(min_length=6, max_length=128)
    role: str = Field(default="student", pattern="^(admin|student)$")


class AdminUpdateUserPayload(BaseModel):
    display_name: Optional[str] = Field(default=None, min_length=2, max_length=80)
    password: Optional[str] = Field(default=None, min_length=6, max_length=128)
    role: Optional[str] = Field(default=None, pattern="^(admin|student)$")
    is_active: Optional[bool] = None


class SettingsUpdate(BaseModel):
    daily_goal_minutes: Optional[int] = Field(default=None, ge=15, le=720)
    theme: Optional[str] = Field(default=None, pattern="^(light|dark)$")
    cycle_index: Optional[int] = Field(default=None, ge=0, le=9)
    reader_font_size: Optional[int] = Field(default=None, ge=13, le=22)
    last_activity: Optional[Dict[str, Any]] = None


class SessionCreate(BaseModel):
    discipline: str = Field(pattern="^(ti|legislacao|portugues)$")
    module_id: str = ""
    duration_seconds: int = Field(ge=10, le=43200)
    mode: str = Field(default="livre", max_length=32)
    notes: str = Field(default="", max_length=400)
    study_date: Optional[str] = None


class ModuleProgressUpdate(BaseModel):
    status: str = Field(pattern="^(pending|in_progress|completed|reviewed)$")
    notes: Optional[str] = Field(default=None, max_length=2000)
    read_sections: Optional[List[str]] = None


class HighlightCreatePayload(BaseModel):
    section_id: str = Field(min_length=1, max_length=80)
    quote: str = Field(min_length=2, max_length=1200)
    prefix: str = Field(default="", max_length=120)
    suffix: str = Field(default="", max_length=120)
    color: str = Field(default="yellow", pattern="^(yellow|green|blue|pink)$")
    note: str = Field(default="", max_length=500)


class HighlightUpdatePayload(BaseModel):
    color: Optional[str] = Field(default=None, pattern="^(yellow|green|blue|pink)$")
    note: Optional[str] = Field(default=None, max_length=500)


class QuestionAnswerPayload(BaseModel):
    selected_option: str = Field(pattern="^[ABCD]$")


class SimuladoGeneratePayload(BaseModel):
    kind: str = Field(default="completo", pattern="^(completo|rapido|erros)$")
    prioritize_unanswered: bool = True


class SimuladoSubmitPayload(BaseModel):
    kind: str = Field(default="completo", pattern="^(completo|rapido|erros)$")
    duration_seconds: int = Field(ge=1, le=21600)
    question_ids: List[str] = Field(min_length=1, max_length=60)
    answers: Dict[str, str] = Field(default_factory=dict)


class PlanTaskUpdate(BaseModel):
    done: bool


# -------------------- Rotas Públicas & Autenticação --------------------

@app.get("/api/health")
def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "storage": "neon_postgres" if db.is_postgres_active() else "sqlite",
        "auth": True,
        "modules": len(ALL_MODULES),
        "questions": len(ALL_QUESTIONS),
    }


@app.get("/api/auth/me")
def auth_me(request: Request) -> Dict[str, Any]:
    token = _extract_token(request)
    user = db.get_user_by_token(token) if token else None
    if not user:
        return {"authenticated": False, "user": None}
    return {"authenticated": True, "user": user}


@app.post("/api/auth/login")
def auth_login(payload: LoginPayload, request: Request, response: Response) -> Dict[str, Any]:
    user = db.authenticate_user(payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos.")
    token = db.create_auth_session(user["id"])
    is_https = request.url.scheme == "https" or request.headers.get("x-forwarded-proto") == "https"
    response.set_cookie(
        key=SESSION_COOKIE,
        value=token,
        httponly=True,
        samesite="lax",
        secure=is_https,
        max_age=30 * 24 * 3600,
        path="/",
    )
    return {"authenticated": True, "user": user, "token": token}


@app.post("/api/auth/logout")
def auth_logout(request: Request, response: Response) -> Dict[str, Any]:
    token = _extract_token(request)
    if token:
        db.delete_auth_session(token)
    response.delete_cookie(key=SESSION_COOKIE, path="/")
    return {"authenticated": False}


@app.post("/api/auth/change-password")
def auth_change_password(
    payload: ChangePasswordPayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    try:
        ok = db.change_user_password(user["id"], payload.current_password, payload.new_password)
    except ValueError as ex:
        raise HTTPException(status_code=400, detail=str(ex)) from ex
    if not ok:
        raise HTTPException(status_code=400, detail="Senha atual incorreta.")
    return {"updated": True}


# -------------------- Gestão de Usuários (Somente Admin) --------------------

@app.get("/api/admin/users")
def admin_list_users(_: Dict[str, Any] = Depends(require_admin)) -> List[Dict[str, Any]]:
    return db.list_users_with_stats()


@app.post("/api/admin/users")
def admin_create_user(
    payload: AdminCreateUserPayload,
    _: Dict[str, Any] = Depends(require_admin),
) -> Dict[str, Any]:
    try:
        created = db.create_user(payload.username, payload.display_name, payload.password, payload.role)
    except ValueError as ex:
        raise HTTPException(status_code=400, detail=str(ex)) from ex
    return {"user": created}


@app.patch("/api/admin/users/{user_id}")
def admin_update_user(
    user_id: int,
    payload: AdminUpdateUserPayload,
    admin: Dict[str, Any] = Depends(require_admin),
) -> Dict[str, Any]:
    if user_id == admin["id"] and payload.is_active is False:
        raise HTTPException(status_code=400, detail="Você não pode desativar o próprio usuário administrador.")
    try:
        updated = db.update_user(
            user_id=user_id,
            display_name=payload.display_name,
            password=payload.password,
            role=payload.role,
            is_active=payload.is_active,
        )
    except ValueError as ex:
        raise HTTPException(status_code=400, detail=str(ex)) from ex
    if not updated:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return {"user": updated}


@app.delete("/api/admin/users/{user_id}")
def admin_delete_user(
    user_id: int,
    admin: Dict[str, Any] = Depends(require_admin),
) -> Dict[str, Any]:
    if user_id == admin["id"]:
        raise HTTPException(status_code=400, detail="Você não pode excluir o próprio usuário administrador.")
    deleted = db.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return {"deleted": True}


# -------------------- Dashboard & Configurações --------------------

@app.get("/api/bootstrap")
def bootstrap(user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    uid = user["id"]
    analytics = db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid)
    mod_prog = db.get_all_module_progress(user_id=uid)
    q_counts = get_questions_count_by_module()
    modules_summary = []
    for m in ALL_MODULES:
        mp = mod_prog.get(m["id"], {})
        modules_summary.append(
            {
                "id": m["id"],
                "discipline": m["discipline"],
                "discipline_label": m["discipline_label"],
                "order": m["order"],
                "title": m["title"],
                "subtitle": m["subtitle"],
                "priority": m["priority"],
                "estimated_minutes": m["estimated_minutes"],
                "sections_count": len(m["sections"]),
                "read_sections_count": len(mp.get("read_sections", [])),
                "questions_count": q_counts.get(m["id"], 0),
                "status": mp.get("status", "pending"),
                "updated_at": mp.get("updated_at", ""),
            }
        )

    plan_tasks_map = db.get_plan_tasks_map(user_id=uid)
    weeks_with_state = []
    for w in STUDY_WEEKS:
        tasks = [{**t, "done": plan_tasks_map.get(t["id"], False)} for t in w["tasks"]]
        weeks_with_state.append({**w, "tasks": tasks})

    return {
        "user": user,
        "exam": EXAM_INFO,
        "disciplines": DISCIPLINES,
        "cycle_blocks": CYCLE_BLOCKS,
        "analytics": analytics,
        "modules": modules_summary,
        "weeks": weeks_with_state,
        "recent_sessions": db.list_study_sessions(limit=25, user_id=uid),
        "recent_simulados": db.list_simulados(limit=10, user_id=uid),
    }


@app.patch("/api/settings")
def patch_settings(
    payload: SettingsUpdate,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    return db.update_settings(payload.model_dump(exclude_none=True), user_id=user["id"])


# -------------------- Sessões de Estudo (Cronômetro) --------------------

@app.get("/api/sessions")
def get_sessions(
    limit: int = Query(default=100, ge=1, le=500),
    user: Dict[str, Any] = Depends(get_current_user),
) -> List[Dict[str, Any]]:
    return db.list_study_sessions(limit=limit, user_id=user["id"])


@app.post("/api/sessions")
def create_session(
    payload: SessionCreate,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    uid = user["id"]
    session = db.add_study_session(
        discipline=payload.discipline,
        duration_seconds=payload.duration_seconds,
        module_id=payload.module_id,
        mode=payload.mode,
        notes=payload.notes,
        study_date=payload.study_date,
        user_id=uid,
    )
    if payload.duration_seconds >= 1200:
        cur = db.get_settings(user_id=uid)["cycle_index"]
        db.update_settings({"cycle_index": (cur + 1) % len(CYCLE_BLOCKS)}, user_id=uid)
    analytics = db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid)
    return {"session": session, "analytics": analytics}


@app.delete("/api/sessions/{session_id}")
def remove_session(
    session_id: int,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    uid = user["id"]
    deleted = db.delete_study_session(session_id, user_id=uid)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sessão não encontrada.")
    return {
        "deleted": True,
        "analytics": db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid),
    }


# -------------------- Apostilas (Módulos) e Marca-Texto --------------------

@app.get("/api/modules")
def list_modules(
    discipline: Optional[str] = None,
    q: Optional[str] = None,
    user: Dict[str, Any] = Depends(get_current_user),
) -> List[Dict[str, Any]]:
    mod_prog = db.get_all_module_progress(user_id=user["id"])
    q_counts = get_questions_count_by_module()
    query_low = (q or "").strip().lower()
    items = []
    for m in ALL_MODULES:
        if discipline and discipline != "all" and m["discipline"] != discipline:
            continue
        if query_low:
            blob = " ".join(
                [
                    m["title"],
                    m["subtitle"],
                    " ".join(m.get("edital_items", [])),
                    " ".join(s["heading"] + " " + s["body_md"] for s in m["sections"]),
                ]
            ).lower()
            if query_low not in blob:
                continue
        mp = mod_prog.get(m["id"], {})
        items.append(
            {
                "id": m["id"],
                "discipline": m["discipline"],
                "discipline_label": m["discipline_label"],
                "order": m["order"],
                "title": m["title"],
                "subtitle": m["subtitle"],
                "priority": m["priority"],
                "estimated_minutes": m["estimated_minutes"],
                "sections_count": len(m["sections"]),
                "read_sections_count": len(mp.get("read_sections", [])),
                "questions_count": q_counts.get(m["id"], 0),
                "status": mp.get("status", "pending"),
                "updated_at": mp.get("updated_at", ""),
            }
        )
    return items


@app.get("/api/modules/{module_id}")
def get_module_detail(
    module_id: str,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    mod = MODULES_BY_ID.get(module_id)
    if not mod:
        raise HTTPException(status_code=404, detail="Apostila não encontrada.")
    uid = user["id"]
    prog = db.get_all_module_progress(user_id=uid).get(module_id, {})
    attempts = db.get_latest_attempts_map(user_id=uid)
    mod_questions = [
        {**q, "last_attempt": attempts.get(q["id"])}
        for q in ALL_QUESTIONS
        if q["module_id"] == module_id
    ]
    q_total = len(mod_questions)
    return {
        **mod,
        "questions_count": q_total,
        "module_questions": mod_questions,
        "status": prog.get("status", "pending"),
        "notes": prog.get("notes", ""),
        "read_sections": prog.get("read_sections", []),
        "updated_at": prog.get("updated_at", ""),
        "highlights": db.list_module_highlights(module_id, user_id=uid),
        "module_stats": db.get_module_question_stats(module_id, q_total, user_id=uid),
    }


@app.get("/api/flashcards")
def get_flashcards(
    discipline: Optional[str] = None,
    module_id: Optional[str] = None,
    _: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    cards: List[Dict[str, Any]] = []
    for mod in ALL_MODULES:
        if discipline and discipline != "all" and mod["discipline"] != discipline:
            continue
        if module_id and module_id != "all" and mod["id"] != module_id:
            continue
        for idx, g in enumerate(mod.get("glossary", []), start=1):
            cards.append(
                {
                    "id": f"fc-g-{mod['id']}-{idx}",
                    "kind": "Conceito / Glossário",
                    "discipline": mod["discipline"],
                    "module_id": mod["id"],
                    "module_title": mod["title"],
                    "front": g["term"],
                    "hint": f"Tradução / ideia em {mod['discipline_label']}",
                    "back_title": g["pt"],
                    "back_body": g["meaning"],
                }
            )
        for sec in mod.get("sections", []):
            cq = sec.get("check_question") or {}
            if cq.get("prompt") and cq.get("answer"):
                cards.append(
                    {
                        "id": f"fc-c-{sec['id']}",
                        "kind": "Teste Relâmpago",
                        "discipline": mod["discipline"],
                        "module_id": mod["id"],
                        "module_title": mod["title"],
                        "front": cq["prompt"],
                        "hint": sec["heading"],
                        "back_title": "Resposta explicada",
                        "back_body": cq["answer"],
                    }
                )
    return {"total": len(cards), "items": cards}


@app.put("/api/modules/{module_id}/progress")
def update_module_prog(
    module_id: str,
    payload: ModuleProgressUpdate,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    if module_id not in MODULES_BY_ID:
        raise HTTPException(status_code=404, detail="Apostila não encontrada.")
    uid = user["id"]
    prog = db.set_module_progress(
        module_id=module_id,
        status=payload.status,
        notes=payload.notes,
        read_sections=payload.read_sections,
        user_id=uid,
    )
    return {
        "progress": prog,
        "analytics": db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid),
    }


@app.post("/api/modules/{module_id}/highlights")
def create_highlight(
    module_id: str,
    payload: HighlightCreatePayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    if module_id not in MODULES_BY_ID:
        raise HTTPException(status_code=404, detail="Apostila não encontrada.")
    try:
        hl = db.add_module_highlight(
            module_id=module_id,
            section_id=payload.section_id,
            quote=payload.quote,
            prefix=payload.prefix,
            suffix=payload.suffix,
            color=payload.color,
            note=payload.note,
            user_id=user["id"],
        )
    except ValueError as ex:
        raise HTTPException(status_code=400, detail=str(ex)) from ex
    return {"highlight": hl}


@app.patch("/api/highlights/{highlight_id}")
def patch_highlight(
    highlight_id: int,
    payload: HighlightUpdatePayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    hl = db.update_module_highlight(
        highlight_id=highlight_id,
        color=payload.color,
        note=payload.note,
        user_id=user["id"],
    )
    if not hl:
        raise HTTPException(status_code=404, detail="Marcação não encontrada.")
    return {"highlight": hl}


@app.delete("/api/highlights/{highlight_id}")
def remove_highlight(
    highlight_id: int,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    deleted = db.delete_module_highlight(highlight_id=highlight_id, user_id=user["id"])
    if not deleted:
        raise HTTPException(status_code=404, detail="Marcação não encontrada.")
    return {"deleted": True}


# -------------------- Banco de Questões --------------------

@app.get("/api/questions")
def list_questions(
    discipline: Optional[str] = None,
    module_id: Optional[str] = None,
    difficulty: Optional[str] = None,
    status: Optional[str] = None,
    q: Optional[str] = None,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    uid = user["id"]
    attempts = db.get_latest_attempts_map(user_id=uid)
    bookmarks = set(db.get_bookmarks(user_id=uid))
    query_low = (q or "").strip().lower()

    results = []
    for item in ALL_QUESTIONS:
        if discipline and discipline != "all" and item["discipline"] != discipline:
            continue
        if module_id and module_id != "all" and item["module_id"] != module_id:
            continue
        if difficulty and difficulty != "all" and item["difficulty"].lower() != difficulty.lower():
            continue

        att = attempts.get(item["id"])
        is_bookmarked = item["id"] in bookmarks

        if status == "unanswered" and att is not None:
            continue
        if status == "wrong" and (att is None or att["is_correct"]):
            continue
        if status == "correct" and (att is None or not att["is_correct"]):
            continue
        if status == "bookmarked" and not is_bookmarked:
            continue

        if query_low:
            blob = " ".join(
                [item["topic"], item["stem"], item["explanation"], " ".join(item["options"].values())]
            ).lower()
            if query_low not in blob:
                continue

        mod = MODULES_BY_ID.get(item["module_id"])
        results.append(
            {
                **item,
                "module_title": mod["title"] if mod else item["module_id"],
                "bookmarked": is_bookmarked,
                "last_attempt": att,
            }
        )

    return {
        "total": len(results),
        "items": results,
    }


@app.post("/api/questions/{question_id}/answer")
def answer_question(
    question_id: str,
    payload: QuestionAnswerPayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    q = QUESTIONS_BY_ID.get(question_id)
    if not q:
        raise HTTPException(status_code=404, detail="Questão não encontrada.")
    uid = user["id"]
    is_correct = payload.selected_option == q["answer"]
    attempt = db.record_question_attempt(
        question_id=q["id"],
        discipline=q["discipline"],
        module_id=q["module_id"],
        selected_option=payload.selected_option,
        is_correct=is_correct,
        user_id=uid,
    )
    return {
        "question_id": q["id"],
        "selected_option": payload.selected_option,
        "correct_option": q["answer"],
        "is_correct": is_correct,
        "explanation": q["explanation"],
        "attempt": attempt,
        "analytics": db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid),
    }


@app.post("/api/questions/{question_id}/bookmark")
def toggle_question_bookmark(
    question_id: str,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    if question_id not in QUESTIONS_BY_ID:
        raise HTTPException(status_code=404, detail="Questão não encontrada.")
    bookmarked = db.toggle_bookmark(question_id, user_id=user["id"])
    return {"question_id": question_id, "bookmarked": bookmarked}


# -------------------- Simulado Oficial IFFar / FUNDATEC --------------------

def _pick_balanced(pool: List[Dict], count: int, attempts: Dict[str, Dict], prioritize_unanswered: bool) -> List[Dict]:
    if not prioritize_unanswered:
        chosen = pool[:]
        random.shuffle(chosen)
        return chosen[:count]

    unanswered = [q for q in pool if q["id"] not in attempts]
    wrong = [q for q in pool if q["id"] in attempts and not attempts[q["id"]]["is_correct"]]
    correct = [q for q in pool if q["id"] in attempts and attempts[q["id"]]["is_correct"]]
    random.shuffle(unanswered)
    random.shuffle(wrong)
    random.shuffle(correct)
    ordered = unanswered + wrong + correct
    return ordered[:count]


@app.post("/api/simulado/generate")
def generate_simulado(
    payload: SimuladoGeneratePayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    attempts = db.get_latest_attempts_map(user_id=user["id"])

    if payload.kind == "erros":
        wrong_pool = [q for q in ALL_QUESTIONS if q["id"] in attempts and not attempts[q["id"]]["is_correct"]]
        if not wrong_pool:
            raise HTTPException(
                status_code=400,
                detail="Seu Caderno de Erros está vazio. Responda algumas questões primeiro.",
            )
        random.shuffle(wrong_pool)
        selected = wrong_pool[:20]
        duration_limit = max(20, len(selected) * 3) * 60
    else:
        ti_pool = [q for q in ALL_QUESTIONS if q["discipline"] == "ti"]
        leg_pool = [q for q in ALL_QUESTIONS if q["discipline"] == "legislacao"]
        pt_pool = [q for q in ALL_QUESTIONS if q["discipline"] == "portugues"]

        if payload.kind == "completo":
            pt_sel = _pick_balanced(pt_pool, 10, attempts, payload.prioritize_unanswered)
            leg_sel = _pick_balanced(leg_pool, 15, attempts, payload.prioritize_unanswered)
            ti_sel = _pick_balanced(ti_pool, 25, attempts, payload.prioritize_unanswered)
            duration_limit = 210 * 60
        else:
            pt_sel = _pick_balanced(pt_pool, 4, attempts, payload.prioritize_unanswered)
            leg_sel = _pick_balanced(leg_pool, 6, attempts, payload.prioritize_unanswered)
            ti_sel = _pick_balanced(ti_pool, 10, attempts, payload.prioritize_unanswered)
            duration_limit = 80 * 60

        selected = pt_sel + leg_sel + ti_sel

    sanitized = []
    for idx, q in enumerate(selected, start=1):
        mod = MODULES_BY_ID.get(q["module_id"])
        sanitized.append(
            {
                "number": idx,
                "id": q["id"],
                "discipline": q["discipline"],
                "module_id": q["module_id"],
                "module_title": mod["title"] if mod else q["module_id"],
                "topic": q["topic"],
                "difficulty": q["difficulty"],
                "style_tag": q["style_tag"],
                "stem": q["stem"],
                "options": q["options"],
            }
        )

    return {
        "kind": payload.kind,
        "duration_limit_seconds": duration_limit,
        "total_questions": len(sanitized),
        "questions": sanitized,
    }


@app.post("/api/simulado/submit")
def submit_simulado(
    payload: SimuladoSubmitPayload,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    uid = user["id"]
    correct_ti = 0
    correct_leg = 0
    correct_pt = 0
    total_ti = 0
    total_leg = 0
    total_pt = 0
    details: List[Dict[str, Any]] = []

    for qid in payload.question_ids:
        q = QUESTIONS_BY_ID.get(qid)
        if not q:
            continue
        sel = payload.answers.get(qid, "")
        is_ok = bool(sel) and sel == q["answer"]

        if q["discipline"] == "ti":
            total_ti += 1
            if is_ok:
                correct_ti += 1
        elif q["discipline"] == "legislacao":
            total_leg += 1
            if is_ok:
                correct_leg += 1
        elif q["discipline"] == "portugues":
            total_pt += 1
            if is_ok:
                correct_pt += 1

        details.append(
            {
                "question_id": q["id"],
                "discipline": q["discipline"],
                "module_id": q["module_id"],
                "topic": q["topic"],
                "stem": q["stem"],
                "options": q["options"],
                "selected_option": sel,
                "correct_option": q["answer"],
                "is_correct": is_ok,
                "explanation": q["explanation"],
            }
        )

    total_q = len(details)
    correct_total = correct_ti + correct_leg + correct_pt

    if payload.kind == "completo" and total_q == 50:
        score_points = float(2 * correct_total)
        approved = (
            score_points >= 50.0
            and correct_ti >= 5
            and correct_leg >= 2
            and correct_pt >= 2
        )
    else:
        score_points = round((correct_total / max(1, total_q)) * 100.0, 2)
        approved = score_points >= 50.0

    saved = db.save_simulado_result(
        kind=payload.kind,
        total_questions=total_q,
        correct_total=correct_total,
        correct_ti=correct_ti,
        correct_leg=correct_leg,
        correct_pt=correct_pt,
        score_points=score_points,
        approved=approved,
        duration_seconds=payload.duration_seconds,
        details=details,
        user_id=uid,
    )

    if payload.duration_seconds >= 60:
        db.add_study_session(
            discipline="ti",
            duration_seconds=payload.duration_seconds,
            module_id="",
            mode=f"simulado_{payload.kind}",
            notes=f"Simulado {payload.kind}: {correct_total}/{total_q} acertos ({score_points:.1f} pts)",
            user_id=uid,
        )

    return {
        "simulado": saved,
        "breakdown": {
            "ti": {"correct": correct_ti, "total": total_ti, "min_required": 5 if payload.kind == "completo" else 0},
            "legislacao": {"correct": correct_leg, "total": total_leg, "min_required": 2 if payload.kind == "completo" else 0},
            "portugues": {"correct": correct_pt, "total": total_pt, "min_required": 2 if payload.kind == "completo" else 0},
        },
        "analytics": db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid),
    }


@app.get("/api/simulados")
def get_simulados(user: Dict[str, Any] = Depends(get_current_user)) -> List[Dict[str, Any]]:
    return db.list_simulados(limit=25, user_id=user["id"])


# -------------------- Plano de 6 Semanas & Backup --------------------

@app.put("/api/plan/tasks/{task_id}")
def update_plan_task(
    task_id: str,
    payload: PlanTaskUpdate,
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    return db.toggle_plan_task(task_id, payload.done, user_id=user["id"])


@app.get("/api/backup/export")
def export_backup(user: Dict[str, Any] = Depends(get_current_user)) -> JSONResponse:
    return JSONResponse(
        content=db.export_full_backup(user_id=user["id"]),
        headers={"Content-Disposition": 'attachment; filename="iffar_study_backup.json"'},
    )


@app.post("/api/backup/import")
def import_backup(
    payload: Dict[str, Any],
    user: Dict[str, Any] = Depends(get_current_user),
) -> Dict[str, Any]:
    uid = user["id"]
    try:
        counts = db.import_full_backup(payload, user_id=uid)
    except ValueError as ex:
        raise HTTPException(status_code=400, detail=str(ex)) from ex
    return {
        "imported": counts,
        "analytics": db.compute_study_analytics(len(ALL_MODULES), len(ALL_QUESTIONS), user_id=uid),
    }


# -------------------- Frontend Estático --------------------

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
    app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static_root")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8765, reload=False)
