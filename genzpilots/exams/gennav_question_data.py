"""General Navigation practice from the two Genz Pilots chapter PDFs."""
import json
from pathlib import Path

GENNAV_CHAPTERS = [
    {"id": "gn-solar", "name": "1 · The solar system", "part": "general"},
    {"id": "gn-earth", "name": "2 · The Earth", "part": "general"},
    {"id": "gn-projections", "name": "3 · Projections", "part": "general"},
    {"id": "gn-convergency", "name": "4 · Convergency", "part": "general"},
    {"id": "gn-time", "name": "5 · Time", "part": "general"},
    {"id": "gn-compass", "name": "6 · Compass and directions", "part": "general"},
    {"id": "gn-distances", "name": "7 · Distances on the Earth", "part": "general"},
    {"id": "gn-magnetism", "name": "8 · Magnetism and compasses", "part": "general"},
    {"id": "gn-dr", "name": "9 · Dead reckoning", "part": "general"},
    {"id": "gn-pressure", "name": "10 · DR elements and pressure", "part": "general"},
    {"id": "gn-temperature", "name": "11 · Temperature", "part": "general"},
    {"id": "gn-elements", "name": "12 · Measurement of elements", "part": "general"},
    {"id": "gn-inflight", "name": "13 · In-flight navigation", "part": "general"},
    {"id": "gn-mass-balance", "name": "14 · Mass and balance", "part": "general"},
    {"id": "gn-performance", "name": "15 · Performance", "part": "general"},
    {"id": "gn-flight-plan", "name": "16 · Flight planning and monitoring", "part": "general"},
]

# Chapters 1-3 in the source PDF print only part of the answer table.
# These letters are the answers to the questions whose key line was not printed.
MISSING_KEYS = {
    "gn-solar": {
        1: "B", 2: "B", 9: "B", 10: "B", 11: "B", 12: "A", 19: "B", 20: "A",
        21: "B", 22: "B", 29: "A", 30: "B", 31: "B", 32: "B", 39: "B", 40: "B",
        41: "B", 42: "C", 49: "A", 50: "A",
    },
    "gn-earth": {
        1: "B", 2: "C", 9: "B", 10: "B", 11: "B", 12: "B", 19: "B", 20: "B",
        21: "B", 22: "B", 29: "B", 30: "A", 31: "B", 32: "C", 39: "A", 40: "A",
        41: "C", 42: "B", 49: "B", 50: "B", 51: "C", 52: "B", 59: "B", 60: "C",
    },
    "gn-projections": {
        1: "A", 2: "D", 3: "B", 4: "A", 5: "A", 11: "A", 12: "B", 13: "B",
        14: "C", 15: "B", 16: "A", 17: "B", 18: "A", 19: "A", 20: "A", 26: "A",
        27: "A", 28: "A", 29: "A", 30: "A", 31: "A", 32: "A", 33: "A", 34: "A",
        35: "A", 41: "A", 42: "A", 43: "A", 44: "A", 45: "A", 46: "A", 47: "A",
        48: "A", 49: "A", 50: "A", 56: "A", 57: "A", 58: "A", 59: "A", 60: "A",
        61: "A", 62: "A", 63: "A", 64: "A", 65: "A", 71: "A", 72: "A", 73: "A",
        74: "A", 75: "A",
    },
}


def _letter_index(letter):
    return ord(letter) - ord("A")


def load_gennav_questions():
    path = Path(__file__).resolve().parent / "data" / "gennav_question_bank.json"
    chapters = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for chapter in chapters:
        missing = MISSING_KEYS.get(chapter["chapter"], {})
        for item in chapter["questions"]:
            options = list(item["options"])
            answer = item["answer"]
            explain = item.get("explain") or ""
            if answer is None:
                answer = _letter_index(missing[item["n"]])
            # Use the worked calculation when a printed correction disagrees with the options.
            if chapter["chapter"] == "gn-time" and item["n"] == 47:
                answer = options.index("45°E")
                explain = "LMT is 3 hours ahead of GMT, so the longitude is 45°E."
            if chapter["chapter"] == "gn-time" and item["n"] == 80:
                answer = options.index("1910")
                explain = "37°30′W is 2 h 30 min behind UTC. 2140 − 0230 = 1910."
            if chapter["chapter"] == "gn-compass" and item["n"] == 78:
                options = ["111°", "099°", "121°", "107°"]
                answer = 3
                explain = "TH 110° − 7°E = MH 103°. Deviation 4°W gives CH 107°."
            if chapter["chapter"] == "gn-compass" and item["n"] == 80:
                answer = options.index("222°")
                explain = "CH 225° + 3°E = MH 228°. Variation 6°W gives TH 222°."
            if chapter["chapter"] == "gn-compass" and item["n"] == 82:
                answer = options.index("016°")
                explain = "TH 005° + 9°W = MH 014°. Deviation 2°W gives CH 016°."
            if chapter["chapter"] == "gn-compass" and item["n"] == 84:
                options = ["169°", "187°", "179°", "197°"]
                answer = 2
                explain = "CH 178° − 4°W = MH 174°. Variation 5°E gives TH 179°."
            correct = options[answer]
            rows.append(
                {
                    "chapter": chapter["chapter"],
                    "chapter_title": chapter["title"],
                    "q": item["q"],
                    "options": options,
                    "answer": answer,
                    "explain": explain or f"Correct answer: {correct}.",
                    "difficulty": "medium",
                    "syllabus_objective": chapter["title"],
                    "source_note": (
                        "Genz Pilots General Navigation practice. Independently prepared. "
                        "Not an official DGCA paper and not copied from a textbook."
                    ),
                    "needs_review": False,
                    "review_flag": "",
                }
            )
    return rows


GENNAV_QUESTIONS = load_gennav_questions()
