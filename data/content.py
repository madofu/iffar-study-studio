"""Agregador central de apostilas (com enriquecimento pedagógico/bilíngue), questões e plano de estudos."""

from __future__ import annotations

from typing import Dict, List, Optional

from data.apostilas_legislacao import APOSTILAS_LEGISLACAO
from data.apostilas_portugues import APOSTILAS_PORTUGUES
from data.apostilas_ti import APOSTILAS_TI
from data.pedagogia_legislacao import GLOSSARIO_LEGISLACAO, SECOES_LEGISLACAO
from data.pedagogia_portugues import GLOSSARIO_PORTUGUES, SECOES_PORTUGUES
from data.pedagogia_ti import GLOSSARIO_TI, SECOES_TI
from data.plan_data import CYCLE_BLOCKS, STUDY_WEEKS
from data.questoes_legislacao import QUESTOES_LEGISLACAO
from data.questoes_portugues import QUESTOES_PORTUGUES
from data.questoes_ti import QUESTOES_TI
from data.schema import DISCIPLINES, EXAM_INFO

_ALL_GLOSSARIOS: Dict[str, List[Dict]] = {
    **GLOSSARIO_TI,
    **GLOSSARIO_LEGISLACAO,
    **GLOSSARIO_PORTUGUES,
}

_ALL_SECOES_PEDAGOGIA: Dict[str, Dict] = {
    **SECOES_TI,
    **SECOES_LEGISLACAO,
    **SECOES_PORTUGUES,
}


def _enrich_module(mod: Dict) -> Dict:
    enriched_sections = []
    for sec in mod["sections"]:
        extra = _ALL_SECOES_PEDAGOGIA.get(sec["id"], {})
        enriched_sections.append(
            {
                **sec,
                "easy_explanation": extra.get("easy_explanation", ""),
                "check_question": extra.get("check_question"),
            }
        )
    return {
        **mod,
        "glossary": _ALL_GLOSSARIOS.get(mod["id"], []),
        "sections": enriched_sections,
    }


ALL_MODULES: List[Dict] = [
    _enrich_module(m) for m in (APOSTILAS_TI + APOSTILAS_LEGISLACAO + APOSTILAS_PORTUGUES)
]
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
