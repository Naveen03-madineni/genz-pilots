"""Meteorology practice bank taken from the Genz Pilots question PDF."""
import json
from pathlib import Path

PDF_CHAPTERS = [
    {"id": "atmosphere", "name": "1 · Atmosphere", "joshi": "Atmosphere"},
    {"id": "thunderstorms", "name": "2 · Thunderstorms", "joshi": "Thunderstorms"},
    {"id": "precip", "name": "3 · Precipitation", "joshi": "Precipitation"},
    {"id": "ice-accretion", "name": "4 · Ice accretion", "joshi": "Ice accretion"},
    {"id": "circulation", "name": "5 · General circulation", "joshi": "General circulation"},
    {"id": "optical", "name": "6 · Optical phenomena", "joshi": "Optical phenomena"},
    {"id": "wind", "name": "7 · Winds", "joshi": "Winds"},
    {
        "id": "temp-pressure",
        "name": "8 · Temperature and atmospheric pressure",
        "joshi": "Temperature and atmospheric pressure",
    },
    {"id": "altimetry", "name": "9 · Altimeter", "joshi": "Altimeter"},
    {
        "id": "density-humidity",
        "name": "10 · Humidity and air density",
        "joshi": "Humidity and air density",
    },
    {"id": "climate", "name": "11 · Climatology of India", "joshi": "Climatology of India"},
    {"id": "visibility", "name": "12 · Visibility and fog", "joshi": "Visibility and fog"},
    {"id": "clouds", "name": "13 · Vertical motion and clouds", "joshi": "Vertical motion and clouds"},
    {
        "id": "fronts",
        "name": "14 · Air masses, fronts and western disturbances",
        "joshi": "Air masses, fronts and western disturbances",
    },
    {"id": "stability", "name": "15 · Stability and instability", "joshi": "Stability and instability"},
    {
        "id": "metinfo",
        "name": "16 · Aerodrome METAR, SPECI and trend codes",
        "joshi": "Aerodrome METAR, SPECI and trend codes",
    },
]


def _spread_first_chapter(rows):
    """Chapter 1 in the PDF is keyed entirely to A. Share the correct text across A-D."""
    slot = 0
    updated = []
    for row in rows:
        if row["chapter"] != "atmosphere" or len(row["options"]) != 4:
            updated.append(row)
            continue
        target = slot % 4
        slot += 1
        correct = row["options"][row["answer"]]
        others = [option for index, option in enumerate(row["options"]) if index != row["answer"]]
        options = others[:]
        options.insert(target, correct)
        item = dict(row)
        item["options"] = options
        item["answer"] = target
        updated.append(item)
    return updated


def load_pdf_questions():
    path = Path(__file__).resolve().parent / "data" / "met_pdf_bank.json"
    rows = json.loads(path.read_text(encoding="utf-8"))
    return _spread_first_chapter(rows)
