"""Technical General practice from the chapter-wise 500 MCQ PDF bank."""
import json
from pathlib import Path

TG_PDF_CHAPTERS = [
    {"id": "tg-mechanics", "name": "1 · Basic Mechanics and Aerodynamics"},
    {"id": "tg-applied-aero", "name": "2 · Applied Aerodynamics and High-Lift Devices"},
    {"id": "tg-piston", "name": "3 · Piston Engines"},
    {"id": "tg-propeller", "name": "4 · Propeller Theory"},
    {"id": "tg-jet", "name": "5 · Jet Engines"},
    {"id": "tg-high-speed", "name": "6 · High-Speed Aerodynamics"},
    {"id": "tg-systems", "name": "7 · Aircraft Systems"},
    {"id": "tg-structures", "name": "8 · Aircraft Structures and Flight Controls"},
    {"id": "tg-stability", "name": "9 · Stability, Control and Flight Mechanics"},
    {"id": "tg-limitations", "name": "10 · Aircraft Limitations and Emergency Equipment"},
]


def load_tg_questions():
    path = Path(__file__).resolve().parent / "data" / "tg_question_bank.json"
    chapters = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for chapter in chapters:
        rows.extend(chapter["questions"])
    return rows


TG_PDF_QUESTIONS = load_tg_questions()
