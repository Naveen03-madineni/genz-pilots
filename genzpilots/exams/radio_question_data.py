"""Radio Navigation practice from the Genz Pilots radio navigation PDF."""
import json
from pathlib import Path

RADIO_PDF_CHAPTERS = [
    {"id": "radio-pdf-propagation", "name": "1 · Radio propagation and basic principles"},
    {"id": "radio-pdf-vdf", "name": "2 · Ground D/F (VHF direction finding)"},
    {"id": "radio-pdf-adf", "name": "3 · ADF and NDB"},
    {"id": "radio-pdf-vor", "name": "4 · VOR and Doppler VOR"},
    {"id": "radio-pdf-dme", "name": "5 · DME"},
    {"id": "radio-pdf-ils", "name": "6 · ILS"},
    {"id": "radio-pdf-radar", "name": "7 · Basic radar principles and SSR"},
    {"id": "radio-pdf-gnss", "name": "8 · GPS / GLONASS (GNSS)"},
]


def load_radio_questions():
    path = Path(__file__).resolve().parent / "data" / "radio_question_bank.json"
    chapters = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for chapter in chapters:
        for item in chapter["questions"]:
            correct = item["options"][item["answer"]]
            rows.append(
                {
                    "chapter": chapter["chapter"],
                    "chapter_title": chapter["title"],
                    "q": item["q"],
                    "options": item["options"],
                    "answer": item["answer"],
                    "explain": f"Correct answer: {correct}.",
                    "difficulty": "medium",
                    "syllabus_objective": chapter["title"],
                    "source_note": (
                        "Genz Pilots radio navigation practice. Independently prepared. "
                        "Not an official DGCA paper and not copied from a textbook."
                    ),
                    "needs_review": False,
                    "review_flag": "",
                }
            )
    return rows


RADIO_PDF_QUESTIONS = load_radio_questions()
