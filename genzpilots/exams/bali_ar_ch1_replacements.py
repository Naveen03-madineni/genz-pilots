"""Ch 1 (Definitions): ten questions that could not be verified in the Bali Ch 1 text
were replaced by ten new items written from Ch 1 definitions (pages 18-53 of the OCR text).

Independently written. Not copied from the book. Not official DGCA papers.
"""

CH1_REMOVED_QUESTIONS = [
    "A displaced landing threshold changes which declared distance?",
    "A helicopter differs from a gyroplane because the helicopter:",
    "The operator of an aircraft is:",
    "An upper flight information region (UIR) is:",
    "Distress and urgency are different because:",
    "A runway incursion and a runway excursion are:",
    "A bird strike is:",
    "Which set correctly names types of flight plan?",
    "An ATC instruction differs from traffic information because the instruction:",
    "An AIRPROX is a situation in which, in the opinion of a pilot or of ATS personnel:"
]

BALI_AR_CH1_REPLACEMENTS = [
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "An Aeronautical Information Circular (AIC) is a notice that:",
        "options": [
            "Contains aeronautical information of a lasting character essential to air navigation",
            "Carries information that does not qualify for a NOTAM or for the AIP, but concerns flight safety, air navigation, or technical, administrative or legislative matters",
            "Lists only temporary changes to runway lighting",
            "Replaces the AIP whenever the AIP is out of date"
        ],
        "answer": 1,
        "explain": "An AIC covers information that is important but does not fit a NOTAM or the AIP. Information of a lasting character belongs in the AIP.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.5)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "The Aeronautical Information Publication (AIP) is a publication issued by, or with the authority of, a State that contains:",
        "options": [
            "Short-term warnings that expire within a few hours",
            "Only the weather forecasts for the aerodromes of that State",
            "Aeronautical information of a lasting character that is essential to air navigation",
            "Only the rules for foreign operators"
        ],
        "answer": 2,
        "explain": "The AIP is the permanent reference. Temporary or short-notice matters go elsewhere, such as NOTAM or an AIC.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.5)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "Aerodrome traffic means:",
        "options": [
            "Only aircraft parked on the apron",
            "Only aircraft that are on the runway",
            "All aircraft within 100 NM of the aerodrome",
            "All traffic on the manoeuvring area of an aerodrome and all aircraft flying in the vicinity of the aerodrome"
        ],
        "answer": 3,
        "explain": "An aircraft is in the vicinity of an aerodrome when it is in, entering or leaving the aerodrome traffic circuit.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.4)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "Air-taxiing is the movement of a helicopter or VTOL aircraft:",
        "options": [
            "Above the surface of an aerodrome, normally in ground effect and at a ground speed normally less than 37 km/h (20 kt)",
            "On the surface of the aerodrome with its wheels or skids touching the ground",
            "At cruise altitude above 500 ft AGL across the aerodrome",
            "Only while hovering out of ground effect with no forward speed"
        ],
        "answer": 0,
        "explain": "Air-taxiing is low-level movement above the surface, normally in ground effect and slower than 37 km/h (20 kt). Ground taxiing keeps the aircraft on the surface.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.8)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "In the definitions, a large aeroplane is an aeroplane with a maximum certificated take-off mass of:",
        "options": [
            "Over 2 000 kg",
            "Over 9 000 kg",
            "Over 5 700 kg",
            "Over 12 000 kg"
        ],
        "answer": 2,
        "explain": "The dividing line in the definition is a maximum certificated take-off mass of over 5 700 kg.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.22)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "An airborne collision avoidance system (ACAS) is an aircraft system that is based on:",
        "options": [
            "Primary radar echoes from the aerodrome radar, relayed to the cockpit",
            "Secondary surveillance radar (SSR) transponder signals, and works independently of ground-based equipment to advise the pilot of conflicting aircraft that have SSR transponders",
            "A ground-based conflict alert that the controller passes by radio",
            "Weather radar returns from cloud ahead of the aircraft"
        ],
        "answer": 1,
        "explain": "ACAS listens to SSR transponder signals. It works independently of ground equipment, but it only sees aircraft that carry a transponder.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.7)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "Aerodrome elevation is the elevation of:",
        "options": [
            "The highest point of the landing area",
            "The aerodrome reference point only",
            "The threshold of the runway in use",
            "The lowest point of the manoeuvring area"
        ],
        "answer": 0,
        "explain": "Aerodrome elevation is taken at the highest point of the landing area, not the lowest point and not the apron.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.4)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "For aeronautical purposes, visibility is:",
        "options": [
            "The lesser of those two distances",
            "The average of the day distance and the night distance",
            "The greater of two distances: the greatest distance at which a suitable black object near the ground can be seen against a bright background, and the greatest distance at which lights of about 1 000 candelas can be seen against an unlit background",
            "Only the distance at which runway centre line lights can be seen"
        ],
        "answer": 2,
        "explain": "The definition takes the greater of the two distances. They differ with the extinction coefficient and the background illumination.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.36)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "A distress phase is a situation in which:",
        "options": [
            "Apprehension exists as to the safety of an aircraft and its occupants",
            "There is reasonable certainty that an aircraft and its occupants are threatened by grave and imminent danger, or require immediate assistance",
            "Doubt exists as to the safety of an aircraft and its occupants",
            "An aircraft has landed at its alternate aerodrome"
        ],
        "answer": 1,
        "explain": "Distress means grave and imminent danger or a need for immediate help. Apprehension for safety is the alert phase, and doubt is the uncertainty phase.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.15)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    },
    {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": "During a flight by a student pilot-in-command, if the flight instructor manipulates the flight controls, the flight is deemed to be:",
        "options": [
            "A dual instructional flight",
            "A solo flight",
            "An aerial work flight",
            "A flight with no pilot-in-command"
        ],
        "answer": 0,
        "explain": "A student pilot-in-command acts under the observation of an instructor. If the instructor manipulates the controls, the flight counts as dual instructional.",
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text (printed p.33)",
        "source_note": "Original Genz Pilots item. Written after studying the definitions chapter. Not a printed question from that book.",
        "joshi_topic": "Bali 16th ed. Ch 1 definitions"
    }
]
