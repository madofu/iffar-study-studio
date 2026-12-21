"""Agregador central de apostilas, questões e plano de estudos."""

from __future__ import annotations

from typing import Dict, List, Optional

from data.apostilas_legislacao import APOSTILAS_LEGISLACAO
from data.apostilas_portugues import APOSTILAS_PORTUGUES
from data.apostilas_ti import APOSTILAS_TI
from data.plan_data import CYCLE_BLOCKS, STUDY_WEEKS
from data.questoes_legislacao import QUESTOES_LEGISLACAO
from data.questoes_portugues import QUESTOES_PORTUGUES
from data.questoes_ti import QUESTOES_TI
from data.schema import DISCIPLINES, EXAM_INFO

ALL_MODULES: List[Dict] = APOSTILAS_TI + APOSTILAS_LEGISLACAO + APOSTILAS_PORTUGUES
ALL_QUESTIONS: List[Dict] = QUESTOES_TI + QUESTOES_LEGISLACAO + QUESTOES_PORTUGUES

MODULES_BY_ID: Dict[str, Dict] = {m["id"]: m for m in ALL_MODULES}
QUESTIONS_BY_ID: Dict[str, Dict] = {q["id"]: q for q in ALL_QUESTIONS}


def get_module(module_id: str) -> Optional[Dict]:
    return MODULES_BY_ID.get(module_id)


def get_question(question_id: str) -> Optional[Dict]:
    return QUESTIONS_BY_ID.get(question_id)


def get_questions_count_by_module() -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for q in ALL_QUESTIONS:
        mid = q["module_id"]
        counts[mid] = counts.get(mid, 0) + 1
    return counts


__all__ = [
    "ALL_MODULES",
    "ALL_QUESTIONS",
    "MODULES_BY_ID",
    "QUESTIONS_BY_ID",
    "DISCIPLINES",
    "EXAM_INFO",
    "STUDY_WEEKS",
    "CYCLE_BLOCKS",
    "get_module",
    "get_question",
    "get_questions_count_by_module",
]
