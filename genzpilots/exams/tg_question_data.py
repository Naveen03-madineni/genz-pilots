"""Technical General practice from the chapter-wise theory and calculation PDF banks."""
import json
from pathlib import Path

TG_PDF_CHAPTERS = [
    {"id": "tg-mechanics", "name": "1 · Basic Mechanics and Aerodynamics", "part": "theory"},
    {"id": "tg-applied-aero", "name": "2 · Applied Aerodynamics and High-Lift Devices", "part": "theory"},
    {"id": "tg-piston", "name": "3 · Piston Engines", "part": "theory"},
    {"id": "tg-propeller", "name": "4 · Propeller Theory", "part": "theory"},
    {"id": "tg-jet", "name": "5 · Jet Engines", "part": "theory"},
    {"id": "tg-high-speed", "name": "6 · High-Speed Aerodynamics", "part": "theory"},
    {"id": "tg-systems", "name": "7 · Aircraft Systems", "part": "theory"},
    {"id": "tg-structures", "name": "8 · Aircraft Structures and Flight Controls", "part": "theory"},
    {"id": "tg-stability", "name": "9 · Stability, Control and Flight Mechanics", "part": "theory"},
    {"id": "tg-limitations", "name": "10 · Aircraft Limitations and Emergency Equipment", "part": "theory"},
]

TG_CALC_CHAPTERS = [
    {"id": "tg-calculations", "name": "Calculations", "part": "calculations", "featured": True},
    {"id": "tg-calc-mechanics", "name": "1 · Basic Mechanics and Aerodynamics", "part": "calculations"},
    {"id": "tg-calc-applied-aero", "name": "2 · Applied Aerodynamics and High-Lift Devices", "part": "calculations"},
    {"id": "tg-calc-piston", "name": "3 · Piston Engines", "part": "calculations"},
    {"id": "tg-calc-propeller", "name": "4 · Propeller Theory", "part": "calculations"},
    {"id": "tg-calc-jet", "name": "5 · Jet Engines", "part": "calculations"},
    {"id": "tg-calc-high-speed", "name": "6 · High-Speed Aerodynamics", "part": "calculations"},
    {"id": "tg-calc-systems", "name": "7 · Aircraft Systems", "part": "calculations"},
    {"id": "tg-calc-structures", "name": "8 · Aircraft Structures and Flight Controls", "part": "calculations"},
    {"id": "tg-calc-stability", "name": "9 · Stability, Control and Flight Mechanics", "part": "calculations"},
    {"id": "tg-calc-limitations", "name": "10 · Aircraft Limitations and Emergency Equipment", "part": "calculations"},
]

TG_PARTS = [
    {
        "id": "theory",
        "name": "Technical General",
        "blurb": "Chapter-wise theory: aerodynamics, engines, systems, stability and limitations",
    },
    {
        "id": "calculations",
        "name": "Calculations",
        "blurb": "Mathematical calculation practice for each Technical General chapter",
    },
]


def _load_bank(filename):
    path = Path(__file__).resolve().parent / "data" / filename
    chapters = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for chapter in chapters:
        rows.extend(chapter["questions"])
    return rows


TG_PDF_QUESTIONS = _load_bank("tg_question_bank.json")
TG_CALC_QUESTIONS = _load_bank("tg_calc_question_bank.json")
