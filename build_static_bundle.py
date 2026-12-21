"""Gera static/data/bundle.json com todas as 18 apostilas, 150 questões e plano para deploy estático na Vercel."""

from __future__ import annotations

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from data.content import (  # noqa: E402
    ALL_MODULES,
    ALL_QUESTIONS,
    CYCLE_BLOCKS,
    DISCIPLINES,
    EXAM_INFO,
    STUDY_WEEKS,
)


def build_bundle() -> Path:
    out_path = BASE_DIR / "static" / "data" / "bundle.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "exam": EXAM_INFO,
        "disciplines": DISCIPLINES,
        "cycle_blocks": CYCLE_BLOCKS,
        "weeks": STUDY_WEEKS,
        "modules": ALL_MODULES,
        "questions": ALL_QUESTIONS,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return out_path


if __name__ == "__main__":
    dest = build_bundle()
    size_kb = dest.stat().st_size / 1024
    print(f"BUNDLE_OK: {dest} ({size_kb:.1f} KB)")
