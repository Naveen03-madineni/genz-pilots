"""Student-facing why-wrong copy and topic video metadata. Original Genz Pilots text."""

LETTERS = "ABCD"

# Extra public clip only when we have a known education video. Every question
# still gets an original Genz Pilots explanation video built from the slides.
SAFE_YOUTUBE = {
    "physiology": "sw2HVX6K--8",
    "hpl-limits": "sw2HVX6K--8",
}


def _letter(index):
    if index is None or not isinstance(index, int) or index < 0 or index > 3:
        return ""
    return LETTERS[index]


def _option(options, index):
    if index is None or not isinstance(index, int):
        return ""
    if index < 0 or index >= len(options):
        return ""
    return str(options[index] or "").strip()


def _blob(question):
    options = " ".join(str(o) for o in (question.options or []))
    return " ".join(
        [
            question.text or "",
            question.explain or "",
            options,
            question.chapter_slug or "",
            getattr(question, "syllabus_objective", "") or "",
        ]
    ).lower().replace("°", "")


CLIPS = {
    "dalr": {
        "id": "dalr",
        "rateC": 3,
        "seaLevelC": 15,
        "maxFt": 10000,
        "durationMs": 12000,
        "title": "Dry adiabatic lapse rate",
        "hint": "Unsaturated air cools 3°C every 1,000 ft as it is forced to climb.",
        "narration": "Watch the aeroplane climb. Unsaturated air cools about 3 degrees every one thousand feet.",
    },
    "salr": {
        "id": "salr",
        "rateC": 1.5,
        "seaLevelC": 15,
        "maxFt": 10000,
        "durationMs": 12000,
        "title": "Saturated adiabatic lapse rate",
        "hint": "In cloud, latent heat means the parcel cools more slowly — about 1.5°C / 1,000 ft.",
        "narration": "In cloud the parcel cools more slowly, about one and a half degrees every one thousand feet.",
    },
    "isa-lapse": {
        "id": "isa-lapse",
        "rateC": 2,
        "seaLevelC": 15,
        "maxFt": 10000,
        "durationMs": 13000,
        "title": "ISA lapse rate — temperature falling",
        "hint": "Sea level +15°C. Climb 1,000 ft → temperature falls 2°C. Watch it drop.",
        "narration": "At sea level ISA is plus 15. Watch the aeroplane climb. Every one thousand feet the temperature falls two degrees.",
    },
    "lift": {
        "id": "lift",
        "durationMs": 9000,
        "title": "How a wing makes lift",
        "hint": "Faster flow over the top → lower pressure → net lift.",
        "narration": "Faster air over the cambered top of the wing means lower pressure. That difference is lift.",
    },
    "ils": {
        "id": "ils",
        "durationMs": 9000,
        "title": "ILS glide path about 3 degrees",
        "hint": "The beam slopes down to the runway. Follow the 3° path.",
        "narration": "A standard ILS glide path is about 3 degrees. The aeroplane rides that slope to the runway.",
    },
    "nationality-mark": {
        "id": "nationality-mark",
        "durationMs": 14000,
        "title": "Nationality mark on the aeroplane",
        "hint": "India’s nationality mark is VT. Painted as VT-ABC: VT = country, ABC = this aeroplane.",
        "narration": "Look at the rear fuselage. VT is the Indian nationality mark. ABC is this aeroplane. The same marks are painted under the wing.",
    },
    "lat-nm": {
        "id": "lat-nm",
        "durationMs": 8000,
        "title": "One degree of latitude is 60 nautical miles",
        "hint": "1 NM = 1 minute of latitude, so 60 minutes = 1 degree ≈ 60 NM.",
        "narration": "One nautical mile is one minute of latitude, so one degree of latitude is about 60 nautical miles.",
    },
    "icao": {
        "id": "icao",
        "durationMs": 11000,
        "title": "ICAO, DGCA and the Chicago Convention",
        "hint": "ICAO writes the international rules. DGCA applies them in India.",
        "narration": "ICAO sits over the Chicago Convention. India is a contracting state. DGCA is the national authority that turns those standards into Indian civil aviation rules.",
    },
    "traffic": {
        "id": "traffic",
        "durationMs": 11000,
        "title": "Rules of the air — right of way",
        "hint": "When two aeroplanes meet head-on, both alter right. Converging: the one on the right has right of way.",
        "narration": "Watch the two airliners. Head-on, both turn right. If they converge, the aeroplane on the right keeps going and the other gives way.",
    },
    "altimeter": {
        "id": "altimeter",
        "durationMs": 11000,
        "title": "Altimeter, QNH and QFE",
        "hint": "QNH: height above mean sea level. QFE: height above the aerodrome.",
        "narration": "The altimeter reads pressure. Set QNH and the needles show altitude above mean sea level. Set QFE and they show height above the aerodrome.",
    },
    "hypoxia": {
        "id": "hypoxia",
        "durationMs": 11000,
        "title": "Oxygen falls as you climb",
        "hint": "Cabin or crew oxygen matters because partial pressure of oxygen drops with altitude.",
        "narration": "Watch the aeroplane climb. Air is thinner. Partial pressure of oxygen falls, so the brain gets less oxygen. That is hypoxia — slow thinking, then worse.",
    },
    "vor": {
        "id": "vor",
        "durationMs": 11000,
        "title": "VOR radials from the station",
        "hint": "Radials are magnetic bearings FROM the VOR. The aeroplane flies a selected radial.",
        "narration": "The VOR radiates 360 radials. A radial is the magnetic bearing from the beacon. The aeroplane is shown tracking a radial outbound.",
    },
    "wind": {
        "id": "wind",
        "durationMs": 10000,
        "title": "Wind around a pressure system",
        "hint": "In the northern hemisphere, wind blows anticlockwise around a low.",
        "narration": "Air tries to go from high to low pressure. Coriolis turns it. In the northern hemisphere, wind goes anticlockwise around a low and clockwise around a high.",
    },
    "fronts": {
        "id": "fronts",
        "durationMs": 10000,
        "title": "Warm front and cold front",
        "hint": "Cold front: steep, showers, CB. Warm front: slope, layered cloud, steady rain.",
        "narration": "The cold front is steep. Warm air is shoved up fast — showers and cumulonimbus. The warm front is a gentle slope — layered cloud and steadier rain.",
    },
    "compass": {
        "id": "compass",
        "durationMs": 10000,
        "title": "Magnetic heading",
        "hint": "The compass points magnetic north. Variation is the angle to true north.",
        "narration": "The aeroplane’s compass points to magnetic north, not true north. Variation is the difference. East variation: magnetic best — remember east is least.",
    },
    "storm": {
        "id": "storm",
        "durationMs": 11000,
        "title": "Thunderstorm cell — stay clear",
        "hint": "Avoid CB: turbulence, hail, icing, lightning, wind shear.",
        "narration": "A cumulonimbus cell has a strong updraft, anvil, and hail. The airliner stays well clear. Do not fly under the anvil or through the core.",
    },
    "clouds": {
        "id": "clouds",
        "durationMs": 10000,
        "title": "Cloud and visibility",
        "hint": "Fog is cloud on the surface. Mist, haze and fog all cut visibility.",
        "narration": "Cloud is water droplets or ice. When that cloud sits on the ground it is fog. Mist and haze also cut how far you can see.",
    },
    "radar": {
        "id": "radar",
        "durationMs": 10000,
        "title": "Radar and DME",
        "hint": "Primary radar sees a skin paint. DME gives slant range to the beacon.",
        "narration": "The radar sweep finds the aeroplane. DME answers with slant range in nautical miles from the beacon to the aircraft.",
    },
    "lesson-sky": {
        "id": "lesson-sky",
        "durationMs": 12000,
        "title": "Explanation video",
        "hint": "Watch the aeroplane while the correct rule is taught.",
        "narration": "Watch the aeroplane. We will mark your choice, then the correct answer, then the rule to remember.",
    },
}

# Chapter default clip when the question text does not name a more specific diagram.
CHAPTER_CLIPS = {
    "organisations": "icao",
    "registration": "nationality-mark",
    "rules-air": "traffic",
    "ats": "ils",
    "separation": "traffic",
    "sep-aerodrome": "traffic",
    "adc": "ils",
    "visual-aids": "ils",
    "physiology": "hypoxia",
    "hpl-limits": "hypoxia",
    "atmosphere": "isa-lapse",
    "wind": "wind",
    "thermo": "dalr",
    "clouds-fog": "clouds",
    "precip": "clouds",
    "fronts": "fronts",
    "pressure": "wind",
    "hazards": "storm",
    "metinfo": "lesson-sky",
    "earth": "lat-nm",
    "distances": "lat-nm",
    "compass-dir": "compass",
    "magnetism": "compass",
    "temperature": "isa-lapse",
    "altimeter": "altimeter",
    "air-data": "altimeter",
    "asi": "altimeter",
    "vsi": "altimeter",
    "vor": "vor",
    "vor-rmi": "vor",
    "adf": "vor",
    "radio-theory": "vor",
    "ils": "ils",
    "radar": "radar",
    "gnss": "radar",
    "holding": "vor",
    "summary-aids": "vor",
    "radio-waves": "radar",
    "propagation": "radar",
    "modulation": "vor",
    "antennae": "vor",
    "doppler": "radar",
    "vdf": "vor",
    "adf": "vor",
    "mls": "ils",
    "radar-principles": "radar",
    "ground-radar": "radar",
    "weather-radar": "storm",
    "ssr": "radar",
    "dme": "radar",
    "rnav": "vor",
    "efis": "lesson-sky",
}


def _clip(name, **extra):
    base = dict(CLIPS[name])
    base.update(extra)
    return base


def concept_for(question):
    """Every question gets a moving clip. Topic diagrams first, else the airliner lesson."""
    text = _blob(question)
    slug = (getattr(question, "chapter_slug", "") or "").strip()
    topic = (getattr(question, "chapter_title", "") or "") or "this topic"

    if "dry adiabatic" in text or "dalr" in text:
        return _clip("dalr")
    if "saturated adiabatic" in text or "salr" in text:
        return _clip("salr")
    if "lapse" in text or "falls with height" in text or "2c per 1000" in text or "2 c / 1000" in text:
        return _clip("isa-lapse")
    if ("lift" in text and ("wing" in text or "camber" in text or "pressure" in text)) or "aerofoil" in text:
        return _clip("lift")
    if "glide path" in text or "glide slope" in text or ("ils" in text and "3" in text):
        return _clip("ils")
    if "nationality" in text or "registration mark" in text or "vt-" in text or slug == "registration":
        return _clip("nationality-mark")
    if "nautical mile" in text or ("60" in text and "latitude" in text):
        return _clip("lat-nm")
    if "hypoxia" in text or ("oxygen" in text and "altitud" in text):
        return _clip("hypoxia")
    if "qnh" in text or "qfe" in text or "altimeter setting" in text:
        return _clip("altimeter")
    if "vor" in text or "radial" in text:
        return _clip("vor")
    if "thunderstorm" in text or "cumulonimbus" in text or "cb " in text:
        return _clip("storm")
    if "warm front" in text or "cold front" in text:
        return _clip("fronts")
    if "icao" in text or "chicago convention" in text or "dgca" in text:
        return _clip("icao")

    mapped = CHAPTER_CLIPS.get(slug)
    if mapped:
        return _clip(mapped)

    return _clip(
        "lesson-sky",
        title=f"{topic} · explanation",
        hint="Watch the aeroplane. Your answer, the correct answer, and the rule.",
        narration=f"This question is from {topic}. Watch the aeroplane while we show your choice, the correct answer, and the rule.",
    )


def lesson_video_for(question):
    slug = question.chapter_slug or ""
    topic = question.chapter_title or question.subject.name
    concept = concept_for(question)
    youtube_id = SAFE_YOUTUBE.get(slug, "")
    title = (concept or {}).get("title") or f"{topic} · explanation video"
    return {
        "title": title,
        "topic": topic,
        "caption": (concept or {}).get("hint") or topic,
        "youtubeId": youtube_id,
    }


def explanation_payload(question, chosen=None):
    options = list(question.options or [])
    answer = int(question.answer)
    try:
        chosen_i = None if chosen is None or chosen == "" else int(chosen)
    except (TypeError, ValueError):
        chosen_i = None
    if chosen_i is not None and (chosen_i < 0 or chosen_i > 3):
        chosen_i = None

    explain = (question.explain or "").strip()
    correct_letter = _letter(answer)
    correct_text = _option(options, answer)
    chosen_letter = _letter(chosen_i)
    chosen_text = _option(options, chosen_i)
    ok = None if chosen_i is None else chosen_i == answer

    if ok is True:
        headline = "Why this is correct"
        why_wrong = ""
        why_correct = explain or f"{correct_letter} matches the rule in the question."
        slides = [
            {
                "title": "You got it",
                "body": f"You chose {chosen_letter}: {chosen_text}",
            },
            {
                "title": "Why it is right",
                "body": why_correct,
            },
            {
                "title": "Keep this",
                "body": f"Correct answer is {correct_letter}: {correct_text}",
            },
        ]
    elif ok is False:
        headline = "Why your answer was wrong"
        why_wrong = (
            f"You chose {chosen_letter}: “{chosen_text}”. That is not the answer. "
            f"It describes a different idea, so it fails this question. "
            f"Do not mix it up with {correct_letter}."
        )
        why_correct = explain or f"The rule points to {correct_letter}: {correct_text}."
        slides = [
            {
                "title": "Your answer",
                "body": f"{chosen_letter}: {chosen_text} — this was wrong.",
            },
            {
                "title": "Why it was wrong",
                "body": why_wrong,
            },
            {
                "title": "Correct answer",
                "body": f"{correct_letter}: {correct_text}",
            },
            {
                "title": "Remember this",
                "body": why_correct,
            },
        ]
    else:
        headline = "Explanation"
        why_wrong = ""
        why_correct = explain
        slides = [
            {
                "title": "Correct answer",
                "body": f"{correct_letter}: {correct_text}",
            },
            {
                "title": "Why",
                "body": why_correct,
            },
        ]

    return {
        "ok": ok,
        "headline": headline,
        "whyWrong": why_wrong,
        "whyCorrect": why_correct,
        "explain": explain,
        "correctLetter": correct_letter,
        "correctText": correct_text,
        "chosenLetter": chosen_letter,
        "chosenText": chosen_text,
        "studyRef": "",
        "slides": slides,
        "video": lesson_video_for(question),
        "concept": concept_for(question),
    }
