"""Aircraft instruments practice from the Genz Pilots instruments PDF."""
import json
import re
from pathlib import Path

INST_CHAPTERS = [
    {"id": "inst-air-data", "name": "1 · Air data systems", "part": "instruments"},
    {"id": "inst-altimeter", "name": "2 · Altimeter", "part": "instruments"},
    {"id": "inst-asi", "name": "3 · Airspeed indicator", "part": "instruments"},
    {"id": "inst-vsi", "name": "4 · Vertical speed indicator", "part": "instruments"},
    {"id": "inst-gyro", "name": "5 · Gyroscope", "part": "instruments"},
    {"id": "inst-ins", "name": "6 · Inertial navigation", "part": "instruments"},
    {"id": "inst-alt-alert", "name": "7 · Altitude alert systems", "part": "instruments"},
    {"id": "inst-powerplant", "name": "8 · Powerplant and system instruments", "part": "instruments"},
    {"id": "inst-displays", "name": "9 · Electronic displays", "part": "instruments"},
    {"id": "inst-calculations", "name": "Calculations", "part": "instruments", "featured": True},
]

STOP = {
    "a", "an", "the", "of", "to", "in", "on", "for", "and", "or", "is", "are",
    "be", "by", "with", "from", "that", "this", "which", "what", "when", "if",
    "as", "at", "it", "its", "into", "than", "then", "usually", "normally",
}


def _words(text):
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in STOP and len(word) > 2}


def _is_fragment(option, correct, stem):
    if re.search(r"\d", option):
        return False
    words = option.split()
    low = option.lower()
    if len(words) >= 5 or len(option) >= 36:
        return False
    if any(token in low for token in (" only", " plus ", " and ", " minus ", "increase", "decrease", "times")):
        return False
    if len(_words(option) & _words(correct)) >= 2:
        return False
    # A short label is weak when the keyed answer is a full clause or action.
    if len(correct.split()) >= 4 and len(words) <= 3:
        return True
    if len(correct) >= len(option) + 16 and len(words) <= 3:
        return True
    return False


def _expand(fragment, stem):
    text = fragment.strip().rstrip(".")
    lowered = text[0].lower() + text[1:] if text else text
    stem_low = stem.lower()
    if " is to:" in stem_low or stem_low.rstrip().endswith("to:"):
        return f"Deal only with {lowered}"
    if "because" in stem_low or " may " in stem_low or "generally" in stem_low:
        return f"Respond only to {lowered}"
    if stem_low.rstrip().endswith(":") or " refers to" in stem_low or " represented by" in stem_low:
        return f"Only {lowered}"
    return f"A condition limited to {lowered}"


def _repair(questions):
    repaired = []
    for item in questions:
        options = list(item["options"])
        correct = options[item["answer"]]
        for index, option in enumerate(options):
            if index == item["answer"] or not _is_fragment(option, correct, item["q"]):
                continue
            options[index] = _expand(option, item["q"])
        seen = set()
        for index, option in enumerate(options):
            key = option.lower()
            if key in seen:
                options[index] = f"{option} in this case"
                key = options[index].lower()
            seen.add(key)
        updated = dict(item)
        updated["options"] = options
        repaired.append(updated)
    return repaired


def _spread(questions):
    spread = []
    for slot, item in enumerate(questions):
        options = list(item["options"])
        answer = item["answer"]
        correct = options[answer]
        others = [option for index, option in enumerate(options) if index != answer]
        target = slot % 4
        placed = others[:]
        placed.insert(target, correct)
        updated = dict(item)
        updated["options"] = placed
        updated["answer"] = target
        spread.append(updated)
    return spread


def _row(chapter, title, item, explain):
    return {
        "chapter": chapter,
        "chapter_title": title,
        "q": item["q"],
        "options": item["options"],
        "answer": item["answer"],
        "explain": explain,
        "difficulty": "medium",
        "syllabus_objective": title,
        "source_note": (
            "Genz Pilots aircraft instruments practice. Independently prepared. "
            "Not an official DGCA paper and not copied from a textbook."
        ),
        "needs_review": False,
        "review_flag": "",
    }


def load_instrument_questions():
    path = Path(__file__).resolve().parent / "data" / "inst_question_bank.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for topic in payload["theory"]:
        repaired = _spread(_repair(topic["questions"]))
        for item in repaired:
            correct = item["options"][item["answer"]]
            rows.append(
                _row(
                    topic["chapter"],
                    topic["title"],
                    item,
                    f"Correct answer: {correct}.",
                )
            )
    for item in payload["calculations"]:
        rows.append(
            _row(
                "inst-calculations",
                "Calculations",
                item,
                item.get("explain") or f"Correct answer: {item['options'][item['answer']]}.",
            )
        )
    return rows


INST_QUESTIONS = load_instrument_questions()
