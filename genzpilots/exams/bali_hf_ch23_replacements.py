"""Chapters 23 to 26. Only questions that were not on that chapter's body."""


def item(chapter, title, stem, options, answer, explain):
    return {
        "chapter": chapter,
        "chapter_title": title,
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from this human-performance chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH23_REMOVED = [
    "Hyperventilation is often caused by:",
    "The most important limit on a pilot is often:",
    "A practical way to stay inside human limits on a long day is:",
]

CH23_NEW = [
    item(
        "hpl-limits",
        "Ch 23 · Human performance and limitations",
        "Across the years, accidents linked to human performance have been about:",
        [
            "Three out of four",
            "One in a hundred",
            "Almost none, once the aircraft is modern",
            "Only sabotage",
        ],
        0,
        "The same chapter gives the commercial rate, excluding sabotage and terrorism, as about one accident per million airport movements, and cites human factors in over 73 percent of accidents.",
    ),
    item(
        "hpl-limits",
        "Ch 23 · Human performance and limitations",
        "The most common form of aircraft accident named in this chapter is:",
        [
            "Controlled flight into terrain",
            "A bird strike on the radome",
            "A rejected take-off for a warning light",
            "A diversion for weather with no further event",
        ],
        0,
        "Most accidents are linked to deficiencies in human performance, including lookout, situation awareness, decisions, task organisation, communication, and failure to see a threat or an error.",
    ),
    item(
        "hpl-limits",
        "Ch 23 · Human performance and limitations",
        "Human factors draws on psychology for:",
        [
            "How people process information and make decisions",
            "The customs tariff",
            "The wake categories",
            "The design of the general declaration",
        ],
        0,
        "Sensory processes come from psychology and physiology. Body size and movement, for the layout of the flight deck, come from anthropometry and biomechanics. Chronobiology covers the body's rhythms.",
    ),
]

CH24_REMOVED = [
    "The “sterile cockpit” concept means:",
    "TEM (threat and error management) starts by:",
    "LOFT is:",
]

CH24_NEW = [
    item(
        "crm",
        "Ch 24 · CRM, TEM and LOFT",
        "Crew resource management grew into a full programme after:",
        [
            "The 1977 Tenerife accident, which showed that pilots had to manage the other crew, the procedures, the aircraft and themselves",
            "The first pressurized airliner",
            "The introduction of the general declaration",
            "A change in the customs channels",
        ],
        0,
        "That training, with line-oriented flight training, is how most operators meet the human-performance training requirement.",
    ),
    item(
        "crm",
        "Ch 24 · CRM, TEM and LOFT",
        "Threat and error management, in practice, is:",
        [
            "Thinking ahead so that errors and operational threats are predicted and avoided, and so that any that still occur are managed",
            "An attempt to remove every threat before dispatch",
            "A check ride scored on each pilot",
            "A ban on talk below 10 000 ft",
        ],
        0,
        "Threats and errors are accepted as part of operations. A threat comes from outside the crew's influence, and the crew still has to manage it.",
    ),
    item(
        "crm",
        "Ch 24 · CRM, TEM and LOFT",
        "A LOFT scenario is often built from:",
        [
            "Accident and incident reports, as a realistic starting point",
            "A list of unrelated manoeuvres used to pass or fail a pilot",
            "The passenger manifest",
            "A customs examination",
        ],
        0,
        "LOFT is non-jeopardy training: a full-mission simulation of line operations, with the weight on communication, management and leadership. It is not used to check an individual.",
    ),
]

CH25_REMOVED = [
    "A confirmation bias is when you:",
    "Startle on a GPWS or TCAS RA is best handled by:",
]

CH25_NEW = [
    item(
        "psychology",
        "Ch 25 · Aviation psychology",
        "Risk, when you are deciding, is weighed by:",
        [
            "How likely it is, and how serious the result would be",
            "How recently the aircraft was cleaned",
            "The number of passengers only",
            "Whether the destination has a green channel",
        ],
        0,
        "A decision is also pulled by previous experience, by how probable an outcome seems, and by whether the information matches what you expected. Good decisions are treated as one of the important parts of piloting.",
    ),
    item(
        "psychology",
        "Ch 25 · Aviation psychology",
        "If you are inexperienced and the pilot you are flying with starts something you believe is dangerous, you should:",
        [
            "Question that course of action at once",
            "Wait until after landing, so the other pilot is not disturbed",
            "Assume the more experienced pilot must be right",
            "Record it only in the technical log after shutdown",
        ],
        0,
        "Discussing the possible problems before the flight, when two pilots are together, makes a good decision more likely. A good pilot also accepts that there is more to learn.",
    ),
]

CH26_REMOVED = [
    "Time of useful consciousness at 25,000 ft without oxygen is roughly:",
    "The most effective way to reduce spatial disorientation is to:",
    "The most useful first action if you suspect carbon monoxide from the heater is:",
]

CH26_NEW = [
    item(
        "physiology",
        "Ch 26 · Aviation physiology",
        "At a typical jet altitude of 35 000 ft, the time of useful consciousness is about:",
        [
            "33 to 54 seconds, and about half of that at 40 000 ft",
            "A few minutes at every jet level",
            "Half an hour",
            "The same as the time needed to don a life jacket",
        ],
        0,
        "A rapid decompression can cut that time in half. The time also depends on how fast the pressure falls and on what the person is doing. Supplemental oxygen for the crew has to be immediately available.",
    ),
    item(
        "physiology",
        "Ch 26 · Aviation physiology",
        "A pilot who smokes can meet hypoxia at about:",
        [
            "7 000 ft, compared with about 10 000 ft for a non-smoker",
            "The same altitude as a non-smoker",
            "Only above 40 000 ft",
            "Sea level only, and never in the climb",
        ],
        0,
        "One packet of cigarettes a day can cut the oxygen-carrying capacity by about 5 to 8 percent, and a smoker is more open to carbon monoxide.",
    ),
    item(
        "physiology",
        "Ch 26 · Aviation physiology",
        "If carbon monoxide poisoning is suspected, you:",
        [
            "Open the cabin ventilators, consider oxygen if you have it, and land as soon as possible",
            "Close every ventilator so the cabin stays warm",
            "Continue to the destination and report it after parking",
            "Descend and then keep the heater on with no fresh air",
        ],
        0,
        "Do not fly again until a doctor has cleared you. Whenever cabin heat is used, fresh air has to be circulating. Carbon monoxide is colourless, odourless and tasteless, and haemoglobin takes it up far more readily than oxygen.",
    ),
]
