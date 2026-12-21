SUBJECTS = [
    {
        "slug": "air-regulations",
        "name": "Air Regulations",
        "code": "AR",
        "duration": 60,
        "blurb": "Original practice on DGCA Air Regulations syllabus headings. Not copied from R.K. Bali.",
    },
    {
        "slug": "air-navigation",
        "name": "Air Navigation",
        "code": "NAV",
        "duration": 60,
        "blurb": "General Navigation, Aircraft Instruments and Radio Navigation. Original practice, not official papers.",
    },
    {
        "slug": "meteorology",
        "name": "Aviation Meteorology",
        "code": "MET",
        "duration": 90,
        "blurb": "Original practice on DGCA Met syllabus headings. Not official papers and not copied from I.C. Joshi.",
    },
    {
        "slug": "tech-general",
        "name": "Technical General",
        "code": "TG",
        "duration": 20,
        "blurb": "Airframes, engines, systems and performance basics.",
    },
    {
        "slug": "radio-aids",
        "name": "Radio Aids & Instruments",
        "code": "RAI",
        "duration": 40,
        "blurb": "Radio Navigation practice: propagation, VDF, ADF, VOR, DME, ILS, radar and GNSS.",
    },
]

from exams.met_question_data import MET_CHAPTERS, MET_QUESTIONS

AR_CHAPTERS = [
    {"id": "definitions", "name": "Ch 1 · Definitions and abbreviations"},
    {"id": "organisations", "name": "Ch 2 · International organisations & conventions"},
    {"id": "registration", "name": "Ch 3 · Nationality and registration marks"},
    {"id": "rules-air", "name": "Ch 4 · Rules of the air"},
    {"id": "ats", "name": "Ch 5 · Air traffic services"},
    {"id": "separation", "name": "Ch 6 · Separation methods and minima"},
    {"id": "sep-aerodrome", "name": "Ch 7 · Separation near aerodromes"},
    {"id": "adc", "name": "Ch 8 · Aerodrome control procedures"},
    {"id": "surveillance", "name": "Ch 9 · ATS surveillance systems"},
    {"id": "ais", "name": "Ch 10 · Aeronautical information services"},
    {"id": "search-rescue", "name": "Ch 11 · Search and rescue"},
    {"id": "visual-aids", "name": "Ch 12 · Visual aids for navigation"},
    {"id": "ans-ops", "name": "Ch 13 · ANS procedures for aircraft operations"},
    {"id": "national-law", "name": "Ch 14 · National law"},
    {"id": "licensing", "name": "Ch 15 · Personnel licensing"},
    {"id": "airworthiness", "name": "Ch 16 · Airworthiness of aircraft"},
    {"id": "ops", "name": "Ch 17 · Operational procedures"},
    {"id": "special-ops", "name": "Ch 18 · Special ops and hazards"},
    {"id": "communications", "name": "Ch 19 · Communications"},
    {"id": "accident", "name": "Ch 20 · Accident and incident"},
    {"id": "facilitation", "name": "Ch 21 · Facilitation"},
    {"id": "security", "name": "Ch 22 · Security / unlawful interference"},
]

HF_CHAPTERS = [
    {"id": "hpl-limits", "name": "Ch 23 · Human performance and limitations"},
    {"id": "crm", "name": "Ch 24 · CRM, TEM and LOFT"},
    {"id": "psychology", "name": "Ch 25 · Aviation psychology"},
    {"id": "physiology", "name": "Ch 26 · Aviation physiology"},
]
AR_CHAPTERS.extend(HF_CHAPTERS)

TG_CHAPTERS = [
    {"id": "_all", "name": "All Technical General"},
]

RAI_CHAPTERS = [
    {"id": "_all", "name": "All Radio Aids & Instruments"},
    {"id": "radio-waves", "name": "Ch 1 · Properties of radio waves"},
    {"id": "propagation", "name": "Ch 2 · Radio propagation"},
    {"id": "modulation", "name": "Ch 3 · Modulation"},
    {"id": "antennae", "name": "Ch 4 · Antennae"},
    {"id": "doppler", "name": "Ch 5 · Doppler radar systems"},
    {"id": "vdf", "name": "Ch 6 · VHF direction finder (VDF)"},
    {"id": "adf", "name": "Ch 7 · ADF / NDB"},
    {"id": "vor", "name": "Ch 8 · VOR"},
    {"id": "ils", "name": "Ch 9 · ILS"},
    {"id": "mls", "name": "Ch 10 · Microwave landing system"},
    {"id": "radar-principles", "name": "Ch 11 · Radar principles"},
    {"id": "ground-radar", "name": "Ch 12 · Ground radar"},
    {"id": "weather-radar", "name": "Ch 13 · Airborne weather radar"},
    {"id": "ssr", "name": "Ch 14 · SSR"},
    {"id": "dme", "name": "Ch 15 · DME"},
    {"id": "rnav", "name": "Ch 16 · Area navigation (RNAV)"},
    {"id": "efis", "name": "Ch 17 · EFIS"},
    {"id": "gnss", "name": "Ch 18 · GNSS"},
]

# CAR Series B Part VI, 16 June 2011 — Air Navigation syllabus headings.
NAV_CHAPTERS = [
    {"id": "basics", "name": "1a · Basics of navigation", "part": "general"},
    {"id": "compasses", "name": "1b · Magnetism and compasses", "part": "instruments"},
    {"id": "charts", "name": "1c · Charts", "part": "general"},
    {"id": "dr", "name": "1d · Dead reckoning", "part": "general"},
    {"id": "inflight", "name": "1e · In-flight navigation", "part": "general"},
    {"id": "efis", "name": "1f · EFIS", "part": "instruments"},
    {"id": "fms", "name": "1g · Flight management system", "part": "instruments"},
    {"id": "gpws", "name": "1h · GPWS", "part": "instruments"},
    {"id": "tcas", "name": "1i · TCAS", "part": "instruments"},
    {"id": "mass-balance", "name": "2 · Mass and balance", "part": "general"},
    {"id": "takeoff", "name": "3 · Take-off and accelerate-stop", "part": "general"},
    {"id": "climb-cruise", "name": "3 · Climb and cruise", "part": "general"},
    {"id": "descent", "name": "3 · Descent and landing", "part": "general"},
    {"id": "flight-plan", "name": "4 · Flight planning and monitoring", "part": "general"},
    {"id": "radio-aids", "name": "4 · Radio navigation aids", "part": "radio"},
    {"id": "jet-plan", "name": "4 · Jet planning, PET, PSR and ETOPS", "part": "general"},
]

NAV_PARTS = [
    {
        "id": "general",
        "name": "General Navigation",
        "blurb": "Earth, charts, dead reckoning, performance and flight planning",
    },
    {
        "id": "instruments",
        "name": "Aircraft Instruments",
        "blurb": "Air data, altimeter, ASI, VSI, gyros, displays and calculations",
    },
    {
        "id": "radio",
        "name": "Radio Navigation",
        "blurb": "Radio aids, VOR, ADF, ILS, DME, radar and GNSS",
    },
]

NAV_SLUG_REMAP = {
    "solar-system": "basics",
    "earth": "basics",
    "convergency": "basics",
    "time": "basics",
    "compass-dir": "basics",
    "distances": "basics",
    "magnetism": "compasses",
    "projections": "charts",
    "dr-pressure": "dr",
    "temperature": "dr",
    "elements": "dr",
    "air-data": "dr",
    "altimeter": "dr",
    "asi": "dr",
    "vsi": "dr",
    "track-drift": "inflight",
    "gyro": "efis",
    "displays": "efis",
    "ins": "fms",
    "alt-alert": "gpws",
    "powerplant-inst": "climb-cruise",
    "performance": "takeoff",
    "flight-planning": "flight-plan",
    "radio-theory": "radio-aids",
    "adf": "radio-aids",
    "vor": "radio-aids",
    "vor-rmi": "radio-aids",
    "holding": "radio-aids",
    "ils": "radio-aids",
    "radar": "radio-aids",
    "gnss": "radio-aids",
    "summary-aids": "radio-aids",
}

AR_SLUG_REMAP = {
    "act-rules": "national-law",
    "icao": "organisations",
    "aerodromes": "adc",
    "equipment": "visual-aids",
    "dg": "special-ops",
}

_AR_TITLES = {c["id"]: c["name"] for c in AR_CHAPTERS}


def ar_chapter(text):
    t = text.lower()
    if any(k in t for k in ("search and rescue", "annex 12", "rescue coordination", "distress phase")):
        return "search-rescue", _AR_TITLES["search-rescue"]
    if any(k in t for k in ("annex 13", "accident", "incident investigation", "aaib")):
        return "accident", _AR_TITLES["accident"]
    if any(k in t for k in ("dangerous goods", "annex 18", "icao ti", "hazmat")):
        return "special-ops", _AR_TITLES["special-ops"]
    if any(k in t for k in ("intercept", "annex 17", "unlawful interference", "security")):
        return "security", _AR_TITLES["security"]
    if any(k in t for k in ("notam", "aip", "aeronautical information", "annex 15", "aixm")):
        return "ais", _AR_TITLES["ais"]
    if any(k in t for k in ("aerodrome", "annex 14", "runway strip", "taxiway", "atc tower height")):
        return "adc", _AR_TITLES["adc"]
    if any(
        k in t
        for k in (
            "air traffic service",
            "annex 11",
            "flight information service",
            "alerting service",
            "atc clearance",
            "control zone",
            "control area",
            "altimeter setting",
            "transition altitude",
        )
    ):
        return "ats", _AR_TITLES["ats"]
    if any(
        k in t
        for k in (
            "certificate of airworthiness",
            "c of a",
            "airworthiness",
            "minimum equipment list",
        )
    ):
        return "airworthiness", _AR_TITLES["airworthiness"]
    if any(k in t for k in ("nationality", "registration mark", "vt-", "certificate of registration")):
        return "registration", _AR_TITLES["registration"]
    if any(
        k in t
        for k in (
            "navigation light",
            "anti-collision",
            "instruments and equipment",
            "gpws",
            "tcas",
            "elt",
        )
    ):
        return "visual-aids", _AR_TITLES["visual-aids"]
    if any(
        k in t
        for k in (
            "annex",
            "chicago",
            "icao",
            "freedom of the air",
        )
    ):
        return "organisations", _AR_TITLES["organisations"]
    if any(
        k in t
        for k in (
            "licence",
            "license",
            "cpl",
            "atpl",
            "student pilot",
            "medical",
            "type rating",
            "elp",
            "alcohol",
            "log book",
        )
    ):
        return "licensing", _AR_TITLES["licensing"]
    if any(k in t for k in ("asda", "tora", "toda", "lda", "advisory airspace", "accepting unit")):
        return "definitions", _AR_TITLES["definitions"]
    if any(k in t for k in ("wake turbulence", "vertical separation", "longitudinal", "5 nm", "rvsm")):
        return "separation", _AR_TITLES["separation"]
    if any(k in t for k in ("mode a", "mode c", "ads-b", "squawk ident", "radar identification")):
        return "surveillance", _AR_TITLES["surveillance"]
    if any(k in t for k in ("papi", "runway edge light", "aerodrome beacon", "stop-bar", "stop bar")):
        return "visual-aids", _AR_TITLES["visual-aids"]
    if any(k in t for k in ("standard instrument departure", " sid", "star is", "descend via")):
        return "ans-ops", _AR_TITLES["ans-ops"]
    if any(k in t for k in ("say again", "selcal", "read-back", "read back", "118–137", "vhf air")):
        return "communications", _AR_TITLES["communications"]
    if any(k in t for k in ("annex 9", "facilitation", "gen dec", "general declaration", "disinsection")):
        return "facilitation", _AR_TITLES["facilitation"]
    if any(
        k in t
        for k in (
            "vfr",
            "ifr",
            "mayday",
            "pan pan",
            "transponder",
            "7700",
            "7600",
            "airspace",
            "class d",
            "class a",
            "flight plan",
            "semi-circular",
            "right of way",
            "rules of the air",
        )
    ):
        return "rules-air", _AR_TITLES["rules-air"]
    if any(
        k in t
        for k in (
            "emergency",
            "car in indian",
            "deviate",
            "ditching",
            "fuel remaining",
            "cabin crew",
            "documents",
        )
    ):
        return "ops", _AR_TITLES["ops"]
    return "national-law", _AR_TITLES["national-law"]


_HF_TITLES = {c["id"]: c["name"] for c in HF_CHAPTERS}


def hf_chapter(text):
    t = text.lower()
    if any(k in t for k in ("crm", "crew resource", "tem", "loft", "threat and error")):
        return "crm", _HF_TITLES["crm"]
    if any(k in t for k in ("bias", "psychology", "startle", "disorientation")):
        return "psychology", _HF_TITLES["psychology"]
    if any(k in t for k in ("hypoxia", "oxygen", "physiology", "carbon monoxide", "tuc", "useful consciousness")):
        return "physiology", _HF_TITLES["physiology"]
    return "hpl-limits", _HF_TITLES["hpl-limits"]


QUESTIONS = {
    "air-regulations": [
        {
            "q": "DGCA in India functions under which ministry?",
            "options": [
                "Ministry of Defence",
                "Ministry of Civil Aviation",
                "Ministry of Home Affairs",
                "Ministry of Shipping",
            ],
            "answer": 1,
            "explain": "The Directorate General of Civil Aviation is the civil aviation safety regulator under the Ministry of Civil Aviation.",
        },
        {
            "q": "ICAO Annex 1 primarily deals with:",
            "options": ["Rules of the Air", "Personnel Licensing", "Aerodromes", "Airworthiness"],
            "answer": 1,
            "explain": "Annex 1 covers Personnel Licensing for pilots, ATCOs, engineers and other aviation personnel.",
        },
        {
            "q": "A student pilot licence in India is issued under:",
            "options": ["Aircraft Rules, 1937", "The Aircraft Act, 1934, with no rules made under it", "A Civil Aviation Requirement by itself", "The Chicago Convention, as if it issued the Indian licence"],
            "answer": 0,
            "explain": "Licensing of aviation personnel is governed by the Aircraft Rules, 1937.",
        },
        {
            "q": "VFR flights generally remain clear of cloud by at least:",
            "options": ["100 ft vertically", "1000 ft vertically", "5000 ft vertically", "No separation needed"],
            "answer": 1,
            "explain": "ICAO VMC table (most classes, above about 1000 ft AGL): 1000 ft vertically and 1500 m horizontally from cloud. Low-level Class F/G can be ‘clear of cloud and in sight of the surface’ — always use the AIP table.",
        },
        {
            "q": "The international distress radio call is:",
            "options": ["PAN PAN", "SECURITE", "MAYDAY", "WILCO"],
            "answer": 2,
            "explain": "MAYDAY is the distress call. PAN PAN is urgency. SECURITE is safety information.",
        },
        {
            "q": "Who is ultimately responsible for the safe operation of an aircraft in flight?",
            "options": ["ATC", "Operator", "Pilot-in-Command", "DGCA inspector"],
            "answer": 2,
            "explain": "The Pilot-in-Command has final authority and responsibility for the safety of the flight.",
        },
        {
            "q": "A CPL holder must hold a medical certificate of at least:",
            "options": ["Class 3", "Class 2", "Class 1", "No medical required"],
            "answer": 2,
            "explain": "Commercial Pilot Licence privileges require a Class 1 medical certificate.",
        },
        {
            "q": "Airspace where IFR and VFR both fly, a radio watch is required, IFR are separated from IFR only, and VFR get traffic information, is:",
            "options": ["Class A", "Class B", "Class D", "Class G"],
            "answer": 2,
            "explain": "Class D: IFR separated from IFR; VFR get traffic info and must talk to ATC. Class B separates everyone. Class A is IFR only. Class G is uncontrolled.",
        },
        {
            "q": "The Aircraft Act of India was enacted in:",
            "options": ["1920", "1934", "1937", "1944"],
            "answer": 1,
            "explain": "The Aircraft Act, 1934 is the main parent law. Detailed licensing and operations sit in the Aircraft Rules, 1937.",
        },
        {
            "q": "Indian civil aircraft nationality mark is:",
            "options": ["VT", "AT", "IN", "AI"],
            "answer": 0,
            "explain": "India’s ICAO nationality mark is VT, shown on the registration (for example VT-ABC).",
        },
        {
            "q": "The Chicago Convention was signed in:",
            "options": ["1919", "1934", "1944", "1947"],
            "answer": 2,
            "explain": "The Convention on International Civil Aviation was signed at Chicago in 1944. ICAO grew from that convention.",
        },
        {
            "q": "ICAO Annex 2 contains:",
            "options": ["Personnel licensing", "Rules of the Air", "Aerodromes", "Accident investigation"],
            "answer": 1,
            "explain": "Annex 2 is Rules of the Air. Annex 1 is licensing, Annex 13 accidents, Annex 14 aerodromes.",
        },
        {
            "q": "ICAO Annex 13 deals with:",
            "options": ["Dangerous goods", "Facilitation", "Aircraft accident and incident investigation", "Units of measurement"],
            "answer": 2,
            "explain": "Annex 13 is Aircraft Accident and Incident Investigation.",
        },
        {
            "q": "Minimum age for a Student Pilot Licence in India is generally:",
            "options": ["14 years", "16 years", "18 years", "21 years"],
            "answer": 1,
            "explain": "SPL is typically issued from 16 years of age, subject to current Aircraft Rules and medical fitness.",
        },
        {
            "q": "Minimum age for issue of a CPL in India is:",
            "options": ["16 years", "17 years", "18 years", "21 years"],
            "answer": 2,
            "explain": "CPL is issued from 18 years. ATPL has a higher age requirement (normally 21).",
        },
        {
            "q": "An ATPL holder must normally be at least:",
            "options": ["18 years", "21 years", "23 years", "25 years"],
            "answer": 1,
            "explain": "Airline Transport Pilot Licence issue age is generally 21 years under the Aircraft Rules.",
        },
        {
            "q": "Passenger safety cards are documents provided:",
            "options": [
                "Only at the over-wing exits",
                "At every passenger seat, using symbols so the instructions are clear",
                "Only when a passenger asks for one",
                "In the cockpit, for the pilots to read out in full",
            ],
            "answer": 1,
            "explain": "The card sits at each passenger seat and uses symbols to keep the instructions short and clear.",
        },
        {
            "q": "Certificate of Airworthiness is issued by:",
            "options": ["AAI", "BCAS", "DGCA", "ICAO"],
            "answer": 2,
            "explain": "DGCA issues and oversees the Certificate of Airworthiness for Indian-registered aircraft.",
        },
        {
            "q": "Airport Authority of India (AAI) mainly provides:",
            "options": [
                "Pilot licences",
                "Air navigation services and many civil airports",
                "Aircraft C of A",
                "Medical Class 1 only",
            ],
            "answer": 1,
            "explain": "AAI develops/manages many airports and provides CNS/ATM services. Licensing of crew is DGCA.",
        },
        {
            "q": "BCAS is concerned with:",
            "options": ["Weather forecasts", "Aviation security", "Runway lighting design", "Pilot medicals"],
            "answer": 1,
            "explain": "The Bureau of Civil Aviation Security handles civil aviation security standards in India.",
        },
        {
            "q": "PAN PAN is used for:",
            "options": ["Distress (life in danger)", "Urgency (no immediate grave danger)", "Normal taxi", "ATIS request"],
            "answer": 1,
            "explain": "PAN PAN is urgency. MAYDAY is distress when grave and imminent danger exists.",
        },
        {
            "q": "A transponder code 7700 means:",
            "options": ["Radio failure", "Hijack", "Emergency", "VFR"],
            "answer": 2,
            "explain": "7700 emergency, 7600 radio failure, 7500 unlawful interference.",
        },
        {
            "q": "Transponder 7600 indicates:",
            "options": ["Emergency", "Radio communication failure", "Hijack", "Leaving controlled airspace"],
            "answer": 1,
            "explain": "7600 is the squawk for radio failure. 7500 is unlawful interference.",
        },
        {
            "q": "Which light is shown by an aircraft moving on the ground at night (typical nav lights)?",
            "options": [
                "Red on right, green on left",
                "Red on left, green on right, white at the rear",
                "White on both wingtips only",
                "Strobe only, no nav lights",
            ],
            "answer": 1,
            "explain": "Standard navigation lights: red port (left), green starboard (right), white tail.",
        },
        {
            "q": "Special VFR is typically used when:",
            "options": [
                "Flying above FL410",
                "VMC cannot be maintained in a control zone but ATC permits a special VFR clearance",
                "Oceanic crossing only",
                "The aircraft has no radio ever",
            ],
            "answer": 1,
            "explain": "Special VFR lets a VFR flight operate in a CTR in poorer than normal VMC, subject to ATC and minima.",
        },
        {
            "q": "A flight plan should be filed for:",
            "options": [
                "IFR flights and other flights as required by ATS / local rules",
                "Only international jets",
                "Never for VFR",
                "Only after landing",
            ],
            "answer": 0,
            "explain": "IFR flights file a flight plan. VFR also files when required (controlled airspace, international, or local ATS rules).",
        },
        {
            "q": "The semi-circular rule for IFR (magnetic track 000–179°) commonly uses:",
            "options": ["Even flight levels", "Odd flight levels", "Any level", "Only 1000 ft AGL"],
            "answer": 1,
            "explain": "In many ICAO semi-circular systems, easterly IFR tracks use odd thousands (e.g. FL 190, 210). Always apply the AIP in force.",
        },
        {
            "q": "An intercepted civil aircraft should, if possible:",
            "options": [
                "Ignore all signals",
                "Follow the intercepting aircraft’s instructions and attempt radio contact on 121.5 MHz",
                "Increase speed and descend immediately always",
                "Switch off transponder",
            ],
            "answer": 1,
            "explain": "Annex 2: follow the interceptor, try 121.5 MHz, tell ATS, and squawk 7700 unless otherwise instructed.",
        },
        {
            "q": "Log books of a professional pilot must be:",
            "options": [
                "Optional after CPL",
                "Maintained as required by Aircraft Rules and produced when demanded by DGCA",
                "Kept only by the airline, never by the pilot",
                "Destroyed after each month",
            ],
            "answer": 1,
            "explain": "Pilots must keep flying log books in the prescribed form and make them available for inspection.",
        },
        {
            "q": "Flying under the influence of alcohol is:",
            "options": [
                "Allowed below 0.1% if the PIC agrees",
                "Prohibited; bottle-to-throttle rules and fitness for duty apply",
                "Allowed on positioning flights only",
                "A matter only for cabin crew",
            ],
            "answer": 1,
            "explain": "Crew must not fly impaired. Operators and DGCA apply strict alcohol limits and duty fitness rules.",
        },
        {
            "q": "Dangerous goods on passenger aircraft are:",
            "options": [
                "Always freely carried in the cabin",
                "Regulated; only permitted items under the Technical Instructions / operator approval",
                "Banned in all forms including medical devices always",
                "Handled only by ATC",
            ],
            "answer": 1,
            "explain": "ICAO Annex 18 / Technical Instructions and operator procedures control what DG may be carried.",
        },
        {
            "q": "Search and Rescue is covered mainly by ICAO:",
            "options": ["Annex 9", "Annex 11", "Annex 12", "Annex 17"],
            "answer": 2,
            "explain": "Annex 12 is Search and Rescue. Annex 11 is ATS, Annex 17 security, Annex 9 facilitation.",
        },
        {
            "q": "A type rating is required when:",
            "options": [
                "Flying any single-engine trainer",
                "The aircraft is of a type for which the Rules require a type rating (typically complex / multi-crew types)",
                "Only for gliders",
                "Never in India",
            ],
            "answer": 1,
            "explain": "Aircraft Rules require type ratings for specified aeroplanes (e.g. many multi-engine jet types) before acting as PIC or copilot.",
        },
        {
            "q": "English Language Proficiency (ELP) for pilots is related to:",
            "options": [
                "ICAO language standards for radiotelephony",
                "Passing Class 12 English only",
                "ICAO language standards apply only to cabin crew",
                "METAR decoding only",
            ],
            "answer": 0,
            "explain": "ICAO requires operational English at a minimum level for international radiotelephony. DGCA endorses ELP on licences.",
        },
        {
            "q": "Cabin crew first-aid kits carried for 150 passengers number:",
            "options": ["1", "2", "3", "4"],
            "answer": 1,
            "explain": "Up to 100 passengers: one kit. From 101 to 199: two. From 200 to 299: three. From 300: four.",
        },
        {
            "q": "In an unforeseen operational emergency, flight time and flight duty period may be extended by not more than:",
            "options": [
                "Three hours of flight time and six hours of duty",
                "One hour of flight time and two hours of flight duty period",
                "Thirty minutes in total for both",
                "Two hours of flight time and four hours of flight duty period",
            ],
            "answer": 1,
            "explain": "Only one extra landing is allowed, so a diversion can finish the flight. Across any 28 days the extras stay within 4 hours of flight time and 8 hours of duty.",
        },
        {
            "q": "Night in aviation flying-hour rules is generally the period:",
            "options": [
                "1200 to 1400 local",
                "From the end of evening civil twilight to the beginning of morning civil twilight (as defined in the Rules)",
                "Only when runway lights are on",
                "Any time the sun is below 45°",
            ],
            "answer": 1,
            "explain": "Night is defined with reference to civil twilight in the Aircraft Rules / AIP, not merely ‘when it feels dark’.",
        },
        {
            "q": "Dangerous goods on an aircraft must be:",
            "options": [
                "Carried only if packed, declared and accepted as per the applicable DG regulations",
                "Carried without declaration if the quantity is small",
                "Allowed without paperwork if the PIC agrees verbally",
                "Carried only in the cockpit",
            ],
            "answer": 0,
            "explain": "DG carriage follows ICAO Technical Instructions / IATA and DGCA rules: identification, packing, marking, documentation and acceptance checks.",
        },
        {
            "q": "Markings that show where the fuselage can be broken into in an emergency are:",
            "options": [
                "Red or yellow, and outlined in white when the background needs the contrast",
                "Always green",
                "Blue, with no outline",
                "Left unmarked so they do not confuse the passengers",
            ],
            "answer": 0,
            "explain": "The colour is red or yellow. White is the outline, used when the colour would not stand out on its own.",
        },
        {
            "q": "A Minimum Equipment List (MEL) allows dispatch:",
            "options": [
                "With certain inoperative items only if the MEL and any conditions are followed",
                "With any defect if the weather is CAVOK",
                "Only for training flights",
                "Never — every system must always be serviceable",
            ],
            "answer": 0,
            "explain": "The MEL (from the MMEL, approved for the operator) lists defects that may be deferred, with procedures and time limits.",
        },
        {
            "q": "If the fuel remaining is the turbine final reserve, that reserve is planned as:",
            "options": [
                "15 minutes at cruise thrust",
                "30 minutes at holding speed, 1 500 ft above the destination, in standard conditions",
                "45 minutes at cruise",
                "15 minutes at holding speed above the alternate",
            ],
            "answer": 1,
            "explain": "For a piston aeroplane the final reserve is 45 minutes, at the speed and altitude the State of the Operator specifies.",
        },
        {
            "q": "Life rafts on an extended over-water flight must still carry everyone in an emergency if:",
            "options": [
                "The weather is below minima",
                "One raft, the one with the largest rated capacity, is lost",
                "The flight is by day",
                "Only half the seats are filled",
            ],
            "answer": 1,
            "explain": "The rafts need a survivor locator light and survival equipment for the route, plus at least two survival locator beacons on the distress frequencies.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When two aircraft are approaching head-on, each shall alter its heading to the:",
            "options": ["Left", "Right", "Climb", "The aircraft with the higher indicated airspeed"],
            "answer": 1,
            "explain": "Head-on or nearly so: both aircraft alter heading to the right to pass well clear.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When two aircraft are converging at about the same level, the one that has the other on its right shall:",
            "options": [
                "Maintain heading and speed always",
                "Give way",
                "Overtake on the left",
                "Descend immediately through cloud",
            ],
            "answer": 1,
            "explain": "Converging: give way to the aircraft on your right (except the usual order of priority for categories).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An overtaking aircraft shall pass the one being overtaken on the:",
            "options": ["Left", "Right", "Directly above only", "Directly below only"],
            "answer": 1,
            "explain": "Overtaking is passing by approaching from the rear. Alter heading to the right and keep well clear; the aircraft being overtaken has right of way.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft in flight or on the ground shall give way to aircraft that are:",
            "options": [
                "Parked only",
                "Landing or on final approach to land",
                "Parked on a remote stand with no intention of movement",
                "Filing a flight plan",
            ],
            "answer": 1,
            "explain": "Landing / final-approach aircraft have right of way over others in flight or on the movement area (distress still has priority).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When two aircraft are approaching to land, the one that is at the higher level shall:",
            "options": [
                "Always land first",
                "Give way to the lower aircraft (but not cut in front or overtake by descending)",
                "Ignore the circuit",
                "Use MAYDAY automatically",
            ],
            "answer": 1,
            "explain": "The higher aircraft gives way to the lower one on approach, without cutting in front or overtaking by using that descent.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Among these, which generally has right of way over a power-driven aeroplane?",
            "options": [
                "Another power-driven aeroplane always, regardless of position",
                "A glider",
                "A vehicle towing baggage only",
                "A power-driven aeroplane that is not towing",
            ],
            "answer": 1,
            "explain": "Typical order: balloons, then gliders, then airships, then power-driven aircraft. Powered aeroplanes give way to gliders (and to balloons/airships).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft in distress has:",
            "options": [
                "No special priority",
                "Priority over other aircraft",
                "Priority only after all airliners have landed",
                "Priority only in Class G",
            ],
            "answer": 1,
            "explain": "An aircraft in distress has the right of way over all other aircraft.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Except for take-off or landing (or as permitted), flight over a congested area shall not be below:",
            "options": [
                "100 ft above any house",
                "1000 ft above the highest obstacle within a 600 m radius",
                "5000 ft AGL always",
                "The circuit height of the nearest military field only",
            ],
            "answer": 1,
            "explain": "Standard minimum over congested areas: 1000 ft above the highest obstacle within 600 m, unless taking off, landing, or otherwise authorised.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Over other than congested areas, the usual minimum height (except take-off/landing or as permitted) is:",
            "options": [
                "50 ft above the surface",
                "500 ft above the surface or obstacle, as applicable",
                "Flight level 100",
                "No minimum exists",
            ],
            "answer": 1,
            "explain": "A common rule is not below 500 ft above the surface / obstacle except when necessary for take-off, landing, or specifically allowed operations.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A steady green light from the aerodrome control tower to an aircraft in flight means:",
            "options": [
                "Aerodrome unsafe, do not land",
                "Cleared to land",
                "Return for landing (come back to circuit)",
                "Give way to other aircraft and continue circling",
            ],
            "answer": 1,
            "explain": "Tower light signals in flight: steady green = cleared to land. Steady red = give way / continue circling. Red flashes = aerodrome unsafe.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A series of red flashes from the tower to an aircraft in flight means:",
            "options": [
                "Cleared to land",
                "Aerodrome unsafe, do not land",
                "Cleared to taxi",
                "Contact 121.5 and squawk 2000 always",
            ],
            "answer": 1,
            "explain": "Red flashes in flight: do not land, aerodrome unsafe. On the ground, red flashes mean taxi clear of the landing area.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A steady red light from the tower to an aircraft on the ground means:",
            "options": [
                "Cleared to take off",
                "Stop",
                "Taxi back to the gate immediately always",
                "Vacate the runway and continue taxi at speed",
            ],
            "answer": 1,
            "explain": "ICAO aerodrome light signals on the ground: steady red = stop. Steady green = cleared to take off. Flashing green = cleared to taxi.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flashing white light from the tower to an aircraft in flight typically means:",
            "options": [
                "Land at this aerodrome and proceed to the apron",
                "Distress, squawk 7700 only",
                "You must climb to FL410",
                "Radio failure is not happening",
            ],
            "answer": 0,
            "explain": "White flashes in flight: land at this aerodrome and proceed to the apron. White flashes on the ground: return to starting point on the aerodrome.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Anti-collision lights on an aircraft are displayed:",
            "options": [
                "Only in cloud",
                "By day and night whenever the aircraft is in operation, unless they adversely dazzle",
                "Never on the ground",
                "Only after FL100",
            ],
            "answer": 1,
            "explain": "Anti-collision lights are used whenever the aircraft is operating, day or night, unless they would cause glare that harms safety.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Navigation lights are required from sunset to sunrise (and as prescribed). Port is:",
            "options": [
                "Green on the left wing",
                "Red on the left wing, green on the right, white aft",
                "White on both wingtips",
                "Red on the right wing only",
            ],
            "answer": 1,
            "explain": "Port (left) red, starboard (right) green, white tail. That lets another pilot see your relative direction at night.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Class A airspace is typically:",
            "options": [
                "Uncontrolled; radio optional",
                "IFR only; ATC separation between all flights",
                "VFR only below 500 ft",
                "For balloons exclusively",
            ],
            "answer": 1,
            "explain": "Class A: IFR only, all flights separated by ATC. VFR is not permitted.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Class G airspace is:",
            "options": [
                "The most restrictive controlled class",
                "Uncontrolled; IFR and VFR possible, ATC does not provide separation as in controlled classes",
                "IFR only like Class A",
                "Closed to all civil flights always",
            ],
            "answer": 1,
            "explain": "Class G is uncontrolled. Traffic information may be available if you call FIS/ATC, but it is not a full ATC separation service.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A prohibited area is airspace where flight is:",
            "options": [
                "Allowed if you squawk 7000",
                "Not permitted except with specific permission of the authority",
                "Allowed below 200 ft only",
                "The same as a danger area",
            ],
            "answer": 1,
            "explain": "Prohibited (P): flight not allowed unless specially authorised. Restricted (R): allowed only under stated conditions. Danger (D): activity hazardous to flight may exist.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A danger area means:",
            "options": [
                "Flight is always a criminal offence",
                "Activities dangerous to flight may exist; the pilot assesses and complies with AIP/NOTAM advice",
                "The same as a prohibited area",
                "Only military jets may enter, never civil",
            ],
            "answer": 1,
            "explain": "Danger areas warn of hazards (firing, blasting). They are not automatically a total ban like a prohibited area; follow AIP, NOTAM and ATS.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "QNH set on the altimeter makes it read:",
            "options": [
                "Height above the aerodrome (zero on the field)",
                "Altitude above mean sea level when on the ground at that aerodrome it reads elevation",
                "Flight level always",
                "Density altitude only",
            ],
            "answer": 1,
            "explain": "QNH: altimeter reads altitude AMSL. On the aerodrome it should show published elevation. QFE reads height above the aerodrome (zero on the field).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When the altimeter is set to 1013.2 hPa (standard), it indicates:",
            "options": ["QFE height", "QNH altitude", "Flight level", "True altitude always, in all conditions"],
            "answer": 2,
            "explain": "Standard pressure setting is used for flight levels. QNH is for altitude, QFE for height above the datum aerodrome.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Civil formation flying in India, as stated in this chapter, is:",
            "options": [
                "Allowed when two aircraft meet by chance",
                "Not permitted",
                "Allowed only above FL410",
                "Required on every IFR flight",
            ],
            "answer": 1,
            "explain": "The chapter states that no civil aircraft shall be flown in formation in India.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Simulated instrument flight in a VFR aircraft generally requires:",
            "options": [
                "No extra person",
                "A safety pilot who can see and take control",
                "Only a hood, never a lookout",
                "ATC to fly the aircraft",
            ],
            "answer": 1,
            "explain": "When vision is restricted by a hood/screens, a safety pilot with adequate vision and access to controls is required (plus a second control set if needed).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Dropping objects from an aircraft is:",
            "options": [
                "Always allowed if the PIC likes",
                "Forbidden except as specifically permitted (and without endangering persons or property)",
                "Allowed over cities only",
                "Allowed only at night",
            ],
            "answer": 1,
            "explain": "Nothing may be dropped or sprayed that endangers people or property, except operations specifically allowed (e.g. approved dropping).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft taxiing on the manoeuvring area shall give way to aircraft that are:",
            "options": [
                "Parked on a remote stand with no intention of movement",
                "Taking off or about to take off, and landing or about to land",
                "Only helicopters on the apron",
                "Taxiing on a parallel taxiway and not yet entering the runway",
            ],
            "answer": 1,
            "explain": "Taxiing traffic gives way to aircraft taking off, landing, or in the process of doing so.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The international aeronautical emergency frequency is:",
            "options": ["123.45 MHz", "121.5 MHz", "243.0 kHz only for airliners", "118.0 MHz only"],
            "answer": 1,
            "explain": "121.5 MHz is the VHF emergency frequency. Interception and distress traffic try this frequency.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A transponder code 7500 means:",
            "options": ["Radio failure", "General emergency", "Unlawful interference (hijack)", "VFR conspicuity"],
            "answer": 2,
            "explain": "7500 unlawful interference, 7600 comms failure, 7700 emergency. Do not discuss the code on an open frequency if it would worsen the situation.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "VFR flight shall not be conducted unless the aircraft can remain in Visual Meteorological Conditions and the pilot can:",
            "options": [
                "Ignore other traffic",
                "See and avoid other aircraft and obstacles",
                "Fly only in Class A",
                "Remain in IMC throughout the flight",
            ],
            "answer": 1,
            "explain": "VFR is see-and-avoid in VMC. Cloud clearance and visibility minima depend on airspace class and altitude — apply AIP figures.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A marshaller with arms a little aside, palms facing backward, repeatedly moved upward-backward from shoulder height, means:",
            "options": ["Emergency stop", "Move ahead", "Cut engines", "Turn left 360°"],
            "answer": 1,
            "explain": "That ICAO marshalling signal is ‘move ahead’. Arms straight up is typically the stand/this-bay identification. Use the official signal chart.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Time used in ATS flight plans and ATC is normally:",
            "options": ["IST only", "UTC (Co-ordinated Universal Time)", "Local mean time of the departure aerodrome only", "Sunrise hours"],
            "answer": 1,
            "explain": "Aviation uses UTC so every unit worldwide shares one clock. Convert to IST (+5:30) only when you need local civil time.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The Rules of the Air apply to an aircraft:",
            "options": [
                "Only after the aircraft has been de-registered",
                "In flight and on the movement area of an aerodrome, as set out in Annex 2 / national law",
                "Only during the cruise phase of flight",
                "Only in Class A airspace",
            ],
            "answer": 1,
            "explain": "They apply in the air and on the aerodrome movement area. Over the high seas, ICAO Annex 2 is the standard; over a State, that State’s rules apply.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Before beginning a flight the commander shall become familiar with:",
            "options": [
                "Only the departure runway length",
                "All available information appropriate to the intended operation (weather, fuel, ATS, aerodromes)",
                "Only the destination ATIS, and no other AIS data",
                "Only the number of passengers booked",
            ],
            "answer": 1,
            "explain": "Pre-flight: weather, NOTAM/AIS, fuel, alternatives, ATS procedures and any other data needed for a safe flight.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft shall not be operated in a negligent or reckless manner so as to:",
            "options": [
                "Save fuel always",
                "Endanger life or property",
                "Cause a loss of separation",
                "Delay the following aircraft in the circuit",
            ],
            "answer": 1,
            "explain": "Reckless or negligent operation that endangers persons or property is prohibited under the general rules.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Acrobatic flight over a congested area of a city or over an open-air assembly of persons is:",
            "options": [
                "Always allowed below 500 ft",
                "Not permitted (except as specifically authorised)",
                "Allowed if the PIC has a CPL",
                "Allowed only at night",
            ],
            "answer": 1,
            "explain": "Aerobatics are restricted: not over congested areas or gatherings of people, and not in controlled airspace unless authorised.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Towing of aircraft or other objects is:",
            "options": [
                "Free for any private pilot at any time",
                "Allowed only in accordance with the applicable regulations / authorisation",
                "Allowed only above FL200",
                "Banned in all forms including glider towing worldwide",
            ],
            "answer": 1,
            "explain": "Tow operations (glider, banner, etc.) need the prescribed equipment, procedures and any required permission.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft shall not be flown so close to another as to create a:",
            "options": ["Fuel emergency", "Collision hazard", "Wake turbulence only", "A loss of radio contact only"],
            "answer": 1,
            "explain": "Collision avoidance is a core general rule: do not fly close enough to create a collision hazard; pass well clear.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "On water, when two aircraft are approaching head-on, each shall alter its course to:",
            "options": ["Port (left)", "Starboard (right)", "Astern", "Straight at each other"],
            "answer": 1,
            "explain": "Water rules follow the same idea as ships: head-on, alter to starboard so as to pass port-to-port.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flight plan shall be amended or a new delay sent if departure is delayed by:",
            "options": ["30 seconds", "15 minutes or more from the previously filed departure time", "12 hours", "One week"],
            "answer": 1,
            "explain": "The chapter says a proposed delay of 15 minutes or more is notified to ATC. The pilot-in-command amends the flight plan or files a new one and cancels the old one.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If the destination aerodrome has no ATS unit, the arrival report to close the flight plan is made:",
            "options": [
                "Never",
                "As soon as practicable to the nearest ATS unit, by the quickest means",
                "Only by post after a month",
                "Only if the weather was CAVOK",
            ],
            "answer": 1,
            "explain": "An open flight plan that is not closed can start unnecessary SAR. Report arrival promptly if ATS does not do it automatically.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A controlled flight shall maintain a listening watch on the appropriate ATC frequency and shall:",
            "options": [
                "Ignore clearances if busy",
                "Acknowledge and comply with ATC clearances, or advise if unable",
                "Change squawk randomly every minute",
                "Switch the radio off in cloud",
            ],
            "answer": 1,
            "explain": "Stay on frequency, read back essential parts, fly the clearance. If you cannot comply, say so immediately.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Except when necessary for take-off or landing, an IFR flight shall not be flown below the minimum flight altitude, or if none is published, not below:",
            "options": [
                "100 ft AGL everywhere",
                "2000 ft above the highest obstacle within 8 km in mountainous areas, and 1000 ft elsewhere (typical Annex 2 figures)",
                "The published transition altitude in all cases",
                "The circuit height of any nearby GA field",
            ],
            "answer": 1,
            "explain": "IFR minimum levels protect terrain. Mountainous: 2000 ft above the highest obstacle within 8 km (5 NM); otherwise 1000 ft. AIP may specify more.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "To change from IFR to VFR the pilot shall:",
            "options": [
                "Just switch off the transponder",
                "Cancel the IFR flight plan / advise ATS when able to continue in VMC under VFR",
                "Descend to 200 ft AGL always",
                "Squawk 7500",
            ],
            "answer": 1,
            "explain": "You cancel IFR with ATS when you can legally continue VFR in VMC. ATS then closes the IFR portion.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A series of green flashes from the tower to an aircraft in flight means:",
            "options": [
                "Aerodrome unsafe",
                "Return for landing (come back to the aerodrome)",
                "Stop immediately on the runway",
                "Squawk 7600 only",
            ],
            "answer": 1,
            "explain": "In-flight light signals: steady green = cleared to land; green flashes = return for landing; steady red = give way and continue circling.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flashing green light from the tower to an aircraft on the ground means:",
            "options": ["Stop", "Cleared to taxi", "Give way to other aircraft and continue circling", "Cleared to take off"],
            "answer": 1,
            "explain": "On the ground: flashing green = cleared to taxi. Steady green = cleared to take off. Steady red = stop.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flashing red light from the tower to an aircraft on the ground means:",
            "options": [
                "Cleared to take off",
                "Taxi clear of the landing area / runway",
                "Continue take-off roll",
                "Ignore landing traffic",
            ],
            "answer": 1,
            "explain": "Ground, red flashes: taxi clear of the landing area. In flight, red flashes: aerodrome unsafe, do not land.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A red pyrotechnic from the tower, notwithstanding any previous signal, means the aircraft:",
            "options": [
                "Must land immediately on that runway",
                "Must not land for the moment",
                "Must squawk 2000",
                "Must shut down ATS watch",
            ],
            "answer": 1,
            "explain": "A red flare/pyrotechnic: do not land for the time being, even if you had a landing clearance or green light earlier.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The radiotelephony distress message is spoken as MAYDAY. The equivalent Morse / visual distress group is:",
            "options": ["XXX", "SOS (··· ––– ···)", "TTT", "NIL"],
            "answer": 1,
            "explain": "Distress: MAYDAY / SOS. Urgency: PAN PAN / XXX. Use them only when the definitions fit.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If an aircraft is flying in, or about to enter, a restricted / prohibited / danger area without clearance, a series of projectiles bursting into red and green lights or stars means:",
            "options": [
                "You are cleared through the area",
                "You are about to enter a restricted, prohibited or danger area — leave / do not enter",
                "Land on the nearest taxiway",
                "Squawk 7000 and continue",
            ],
            "answer": 1,
            "explain": "That visual warning tells an unauthorised aircraft it is in or about to enter P/R/D airspace. Turn away and comply with ATS.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A typical VMC visibility at and above 10 000 ft AMSL (or FL100, as published) is:",
            "options": ["1500 m", "5 km", "8 km", "150 m"],
            "answer": 2,
            "explain": "Common ICAO table: ≥ 10 000 ft — 8 km visibility, 1500 m horizontal and 1000 ft vertical from cloud. Below that, 5 km is typical (airspace class can differ).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "VFR flight at night is:",
            "options": [
                "Automatically allowed in all airspace with no extra rules",
                "Allowed only if the State / AIP permits it and the prescribed conditions are met",
                "The same as SVFR inside Class A",
                "Banned worldwide with no exceptions",
            ],
            "answer": 1,
            "explain": "Night VFR is a State rule. In India follow DGCA/AIP: lighting, minima, airspace and any required rating or permission.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An IFR flight in controlled airspace shall, except as otherwise instructed, fly at a:",
            "options": [
                "Random height chosen by cabin crew",
                "Cruising level authorised by ATC, selected from the table of cruising levels as applicable",
                "Height of 500 ft AGL always",
                "VFR semicircular level only",
            ],
            "answer": 1,
            "explain": "In controlled airspace you fly the ATC-assigned IFR level. Outside, you still use the appropriate cruising-level table for your magnetic track.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If unlawful interference (hijack) is taking place or suspected, the crew should, if possible:",
            "options": [
                "Squawk 7600 only and leave the frequency",
                "Notify ATS, continue as practicable, and set transponder 7500 unless that worsens the situation",
                "Squawk 7600 only",
                "Leave the frequency without telling anyone",
            ],
            "answer": 1,
            "explain": "7500 is the hijack squawk. Tell ATS if you can. Follow operator procedures; do not broadcast details that put people at greater risk.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A time check for a controlled flight is obtained:",
            "options": [
                "From the aircraft GPS clock only, with no ATS check",
                "From ATS, before operating as a controlled flight and when needed in flight; times are UTC",
                "Only after landing",
                "Never, clocks are optional",
            ],
            "answer": 1,
            "explain": "Annex 2: obtain a time check from ATS before a controlled flight. All times are UTC, usually to the nearest minute.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unless otherwise authorised, a VFR flight shall not take off or land at an aerodrome in a control zone, or enter the ATZ/CTR circuit, when the ceiling is less than:",
            "options": ["100 ft", "1500 ft (typical) or visibility less than 5 km, unless special VFR is granted", "10 000 ft", "FL150"],
            "answer": 1,
            "explain": "Classic VFR in a CTR: ceiling at least 1500 ft and visibility 5 km, or a special VFR clearance if the State allows it.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Crew members shall not perform duties while under the influence of psychoactive substances that:",
            "options": [
                "Are permitted if taken more than 30 minutes before reporting",
                "Might impair human performance",
                "Are permitted on positioning flights only",
                "Are allowed if the sector is short",
            ],
            "answer": 1,
            "explain": "Drugs, alcohol and other psychoactive substances that impair performance are banned for crew on duty.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unless authorised by ATS, a VFR flight shall not be flown:",
            "options": [
                "In Class G below 500 ft ever",
                "Above FL 150, at transonic or supersonic speed, or more than 100 NM seaward from the shoreline in controlled airspace",
                "With a functioning radio",
                "In sight of the surface in Class G",
            ],
            "answer": 1,
            "explain": "Unless the ATS authority authorises it, VFR is not flown above FL150, at transonic or supersonic speed, or more than 100 NM seaward from the shoreline inside controlled airspace.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "VFR flights are not permitted in:",
            "options": ["Class G", "Class E", "Class A", "Class D"],
            "answer": 2,
            "explain": "Class A is IFR only. VFR (and SVFR) is not allowed there.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When two aircraft are approaching head-on on the manoeuvring area, each shall:",
            "options": [
                "Increase speed",
                "Stop or where practicable alter to the right so as to keep well clear",
                "Overtake on the left",
                "Extinguish all lights",
            ],
            "answer": 1,
            "explain": "Surface collision-avoidance: head-on, stop or alter right and pass well clear — the same ‘keep right’ idea as in the air.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A power-driven aircraft shall give way to an aircraft that is seen to be:",
            "options": [
                "Taxiing on a parallel taxiway in the opposite direction",
                "Towing another aircraft or object (and also to balloons, gliders and airships)",
                "On a published SID behind it",
                "Being overtaken on its right",
            ],
            "answer": 1,
            "explain": "Power-driven types give way to balloons, gliders, airships, and to aircraft seen to be towing. Distress and landing traffic still have their own priority.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A balloon generally has right of way over:",
            "options": [
                "Nothing; powered jets always go first",
                "Gliders, airships and power-driven aircraft",
                "Only vehicles on the apron",
                "Aircraft in distress",
            ],
            "answer": 1,
            "explain": "Category order: balloons, then gliders, then airships, then power-driven. Distress still overrides everyone.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Except as authorised, parachute descents shall not be made:",
            "options": [
                "Only over the sea",
                "Over a congested area of a city or an open-air assembly of persons",
                "In Class G at any time, ever",
                "From any aeroplane with a C of A",
            ],
            "answer": 1,
            "explain": "Parachuting over congested areas or crowds is not allowed unless the authority specifically permits the operation.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A vehicle on the manoeuvring area shall give way to:",
            "options": [
                "Parked baggage trolleys only",
                "Aircraft that are landing, taking off, taxiing or being towed",
                "Other vehicles only, never aircraft",
                "Pushback tugs only after sunset",
            ],
            "answer": 1,
            "explain": "Aircraft on the manoeuvring area have priority over vehicles. Vehicles also give way to towing parties.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Other lights shall not be displayed if they are likely to be mistaken for:",
            "options": [
                "Cabin reading lights",
                "The aircraft’s navigation lights",
                "Landing lights",
                "Cabin reading lights shone outward",
            ],
            "answer": 1,
            "explain": "Nav lights show your relative path. Do not show extra lights that an observer could mix up with red/green/white nav lights.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A steady green light from the tower to an aircraft on the ground means:",
            "options": [
                "Stop",
                "Cleared to take off",
                "Aerodrome unsafe",
                "Return to the apron only",
            ],
            "answer": 1,
            "explain": "Ground: steady green = cleared to take off. Flashing green = cleared to taxi. Steady red = stop.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A series of white flashes from the tower to an aircraft on the ground means:",
            "options": [
                "Cleared to take off",
                "Return to the starting point on the aerodrome",
                "Land immediately on the runway in use",
                "Squawk 7700",
            ],
            "answer": 1,
            "explain": "Ground, white flashes: go back to where you started on the aerodrome. In flight, white flashes mean land here and taxi to the apron.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The urgency signal (no immediate grave danger) by radiotelephony is PAN PAN. In Morse it is:",
            "options": ["SOS", "XXX", "MAYDAY", "RRR"],
            "answer": 1,
            "explain": "Urgency: PAN PAN / XXX. Distress: MAYDAY / SOS. SECURITE is for safety-of-navigation broadcasts.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flight plan for an intended flight is submitted:",
            "options": [
                "After landing only",
                "At least 3 hours before EOBT, and not earlier than 120 hours before EOBT",
                "Only if the visibility is below 1000 m",
                "Never for IFR",
            ],
            "answer": 1,
            "explain": "The chapter requires the flight plan at least 180 minutes before estimated off-block time, and not earlier than 120 hours. A remotely piloted aircraft plan is filed at least 24 hours before departure.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When a flight plan has already been filed, a proposed departure delay must be notified if it is:",
            "options": ["30 seconds", "15 minutes or more", "12 hours", "One week"],
            "answer": 1,
            "explain": "The chapter uses 15 minutes or more for a filed flight plan. It does not give a separate one-hour rule for an uncontrolled flight.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An IFR flight outside controlled airspace shall, when practicable:",
            "options": [
                "Switch off the transponder",
                "Maintain a listening watch on the appropriate ATS frequency and report position as required",
                "Fly a VFR level plus 500 ft even when an IFR cruising level is available",
                "Ignore the table of cruising levels",
            ],
            "answer": 1,
            "explain": "IFR still uses cruising-level tables and, where possible, monitors ATS and makes the required reports even outside controlled airspace.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Under the ICAO semi-circular table, an IFR flight on magnetic track 270° would normally cruise at:",
            "options": [
                "An odd flight level (e.g. FL 190)",
                "An even flight level (e.g. FL 180 or FL 200)",
                "Any VFR +500 ft level only",
                "Odd thousands of feet only",
            ],
            "answer": 1,
            "explain": "Tracks 000–179°: IFR odd thousands. Tracks 180–359°: IFR even thousands. 270° is westerly, so even FLs. VFR uses those levels plus 500 ft.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A VFR cruising level is typically:",
            "options": [
                "The same whole thousand as IFR on that track",
                "The IFR semicircular level plus 500 ft (e.g. FL 175 / 185 as published)",
                "The same IFR level for that track, with no 500 ft offset",
                "QFE height of 500 ft on all magnetic tracks",
            ],
            "answer": 1,
            "explain": "VFR uses the even/odd table offset by 500 ft so IFR and VFR are vertically staggered. Follow the AIP table in force (including RVSM).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "QFE set on the altimeter makes it read:",
            "options": [
                "Flight level",
                "Height above the aerodrome datum (approximately zero on that field)",
                "Altitude AMSL at all times, everywhere",
                "True altitude in a cold polar night always",
            ],
            "answer": 1,
            "explain": "QFE: height above the aerodrome. QNH: altitude AMSL. 1013.2 hPa: flight level.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A restricted area is airspace where flight is:",
            "options": [
                "Always a criminal hijack",
                "Allowed only under the conditions published for that area",
                "Identical to Class G",
                "Open to VFR but never to IFR",
            ],
            "answer": 1,
            "explain": "Restricted (R): enter only if you meet the published conditions or have a clearance. Prohibited (P) is a no-go unless specially authorised. Danger (D) warns of a hazard.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unless otherwise instructed, an intercepted aircraft should squawk:",
            "options": ["7000", "7700", "7000 until leaving controlled airspace", "0000"],
            "answer": 1,
            "explain": "Annex 2 interception: Mode A/C 7700 unless ATS or the interceptor tells you another code. Also try 121.5 MHz.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The PIC of a controlled flight shall, if the aircraft deviates from a clearance:",
            "options": [
                "Stay silent until landing",
                "Notify ATC as soon as possible and obtain an amended clearance if needed",
                "Squawk 7600 immediately in all cases",
                "Report the deviation only in the voyage report after the duty",
            ],
            "answer": 1,
            "explain": "If you leave the cleared route or level, tell ATC at once. Weather deviations still need a new clearance when you can get one.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Class C airspace provides ATC separation:",
            "options": [
                "To nobody",
                "Between IFR flights, and between IFR and VFR; VFR get traffic information on other VFR",
                "To VFR only, never IFR",
                "Only after sunset",
            ],
            "answer": 1,
            "explain": "Class C: IFR–IFR and IFR–VFR are separated. VFR–VFR get traffic information (and collision-avoidance advice on request, depending on the State).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Below 10 000 ft AMSL, a common VMC flight visibility (away from the ‘clear of cloud’ band) is:",
            "options": ["150 m", "800 m", "5 km", "50 km"],
            "answer": 2,
            "explain": "ICAO table: below 10 000 ft, 5 km visibility with 1500 m / 1000 ft from cloud in most classes. Low-level F/G may be clear of cloud with 5 km (or 1.5 km in some States — use AIP).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft shall not be taxied on the manoeuvring area unless the person at the controls:",
            "options": [
                "Is any passenger with a phone",
                "Is competent, is familiar with the aerodrome layout and radio, and has been authorised as required",
                "Has switched off all lights at night",
                "Keeps the transponder on 7500",
            ],
            "answer": 1,
            "explain": "Only a qualified, authorised person taxis. They must know the field, the signals and, where needed, two-way radio with ATC.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If two-way radio fails in VMC, a common first action is to:",
            "options": [
                "Enter cloud and continue IFR at random",
                "Continue in VMC, land at a suitable aerodrome, and report arrival by the quickest means",
                "Squawk 7500",
                "Switch off navigation lights in the circuit",
            ],
            "answer": 1,
            "explain": "Radio fail in VMC: stay VMC, land when you can, tell ATS you are down. Squawk 7600. IFR in IMC follows the last clearance / published procedures.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Lights displayed by an aircraft on the water at night include, in addition to the aircraft lights, lights required by:",
            "options": [
                "ICAO Annex 17 security lights only",
                "The International Regulations for Preventing Collisions at Sea, as applicable",
                "The railway signal code",
                "Annex 19 only",
            ],
            "answer": 1,
            "explain": "On water you show aviation lights and the seaplane / COLREGS lights so ships can see you.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft is overtaking when it approaches from the rear within less than:",
            "options": ["10° of the wingtip", "70° of the aircraft’s plane of symmetry", "180° of the nose", "360° in any direction"],
            "answer": 1,
            "explain": "Annex 2: overtaking is approaching from behind on a line forming less than 70° with the plane of symmetry. Pass on the right.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A helicopter is treated for right-of-way as:",
            "options": ["A balloon", "A power-driven aircraft", "Always the lowest priority, even in distress", "A glider"],
            "answer": 1,
            "explain": "Helicopters are power-driven heavier-than-air aircraft. They give way to balloons, gliders, airships and aircraft that are towing.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "On water, an aircraft being overtaken has right of way. The overtaking aircraft shall alter course to:",
            "options": ["Port", "Starboard", "Straight up", "Straight down"],
            "answer": 1,
            "explain": "Water overtaking: keep clear by altering to starboard, same keep-right idea as in the air.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A lighted stop bar at a taxi-holding position means the aircraft shall:",
            "options": [
                "Cross at high speed",
                "Stop and not cross until the stop bar is switched off (or ATC specifically clears you by another method)",
                "Ignore it at night",
                "Squawk 7600",
            ],
            "answer": 1,
            "explain": "Do not cross a lit stop bar. Wait until it is off and you have the taxi/line-up clearance that goes with it.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Class B airspace provides ATC separation:",
            "options": [
                "To IFR only",
                "Between all flights (IFR and VFR)",
                "To nobody; it is uncontrolled",
                "Only to balloons",
            ],
            "answer": 1,
            "explain": "Class B: IFR and VFR are both permitted and all aircraft are separated from each other.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Class E airspace typically:",
            "options": [
                "Is IFR only, like Class A",
                "Separates IFR from IFR; VFR is permitted and is not fully controlled like Class C/D",
                "Bans all civil flights",
                "Requires no altimeter ever",
            ],
            "answer": 1,
            "explain": "Class E: IFR get ATC separation from other IFR. VFR may fly without a clearance (except where a CTR/TMA rule says otherwise).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A steady red light from the tower to an aircraft in flight means:",
            "options": [
                "Cleared to land",
                "Give way to other aircraft and continue circling",
                "Aerodrome unsafe, do not land",
                "Return for landing",
            ],
            "answer": 1,
            "explain": "In flight: steady red = give way and keep circling. Red flashes = aerodrome unsafe. Steady green = cleared to land.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A marshaller crossing the arms above the head (or repeatedly crossing them) typically means:",
            "options": ["Move ahead", "Stop", "Start engines", "Take off"],
            "answer": 1,
            "explain": "Crossed arms is the stop / emergency-stop family of marshalling signals. Confirm on the ICAO chart for the exact gesture.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If anti-collision lights would dazzle the crew or people on the ground, the pilot:",
            "options": [
                "Must still leave them on at full intensity",
                "May switch them off or reduce intensity",
                "Must land immediately on a taxiway",
                "Must squawk 7700",
            ],
            "answer": 1,
            "explain": "Annex 2 allows anti-collision / flashing lights to be dimmed or switched off if they harm the flight or dazzle others.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Simulated instrument flight also requires, besides a safety pilot:",
            "options": [
                "No extra equipment",
                "Fully functioning dual controls (or a second control station as prescribed)",
                "Flight above FL410 only",
                "A balloon chase crew",
            ],
            "answer": 1,
            "explain": "Hood/screens plus a safety pilot on dual controls so the lookout pilot can take over at once.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Over the high seas, the Rules of the Air that apply are those of:",
            "options": [
                "The national rules of the State of first intended landing only",
                "ICAO Annex 2 (without exception as the international standard)",
                "Only the airline’s SMS manual",
                "Class G of the departure aerodrome only",
            ],
            "answer": 1,
            "explain": "On the high seas Annex 2 is the law of the air. Over a State, that State’s rules apply.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The PIC has final authority while in command. If a rule and a safety need conflict in an emergency, the PIC:",
            "options": [
                "Must never leave the rule",
                "May depart from the rule to the extent required for safety",
                "Must wait for a written DGCA letter in the air",
                "Hands control to cabin crew",
            ],
            "answer": 1,
            "explain": "Annex 2: the PIC may depart from the rules in an emergency, then report as required.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An interceptor rocking its wings from a position slightly ahead and usually to the left means:",
            "options": [
                "You may proceed; interception is finished",
                "You have been intercepted — follow me",
                "Land on the nearest taxiway now",
                "Squawk 2000 and free-call",
            ],
            "answer": 1,
            "explain": "Rocking wings (day) is the interceptor’s ‘follow me’. At night, irregular flashing of nav lights is used as well.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If the interceptor breaks away with a climbing turn of 90° or more, it typically means:",
            "options": [
                "Follow me to land",
                "You may proceed (interception completed)",
                "Descend immediately to 200 ft",
                "The aerodrome is closed",
            ],
            "answer": 1,
            "explain": "A climbing turn away is ‘you may proceed’. Learn the full interception signal table.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The intercepted aircraft acknowledges ‘follow me’ by:",
            "options": [
                "Switching the transponder off",
                "Flashing its navigation lights at irregular intervals, by day or night",
                "Firing a red flare only",
                "Descending in a spiral",
            ],
            "answer": 1,
            "explain": "The interceptor rocks its wings, from slightly ahead and normally to the left, to say follow me. The intercepted aircraft answers by flashing its navigation lights at irregular intervals. Rocking wings is not the intercepted aircraft’s reply.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "IFR means the flight is conducted in accordance with:",
            "options": [
                "Visual flight rules",
                "Instrument flight rules",
                "Glider winch rules only",
                "Visual flight rules only",
            ],
            "answer": 1,
            "explain": "IFR = instrument flight rules. VFR = visual flight rules. You may fly IFR in VMC; you may not fly VFR in IMC.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "IMC is meteorological conditions expressed in terms of visibility, distance from cloud and ceiling that are:",
            "options": [
                "Better than VMC",
                "Less than the minima specified for VMC",
                "Always CAVOK",
                "Used only for balloons",
            ],
            "answer": 1,
            "explain": "IMC = below VMC minima. Then you need IFR (and an instrument rating / suitable aircraft).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A controlled aerodrome is one at which:",
            "options": [
                "No ATS exists",
                "Air traffic control service is provided to aerodrome traffic",
                "Only UN flights may land",
                "VFR is banned at all times",
            ],
            "answer": 1,
            "explain": "If ATC is provided for aerodrome traffic, it is a controlled aerodrome — even if the surrounding airspace class varies.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The manoeuvring area of an aerodrome is:",
            "options": [
                "The passenger terminal shops",
                "Used for take-off, landing and taxiing, excluding aprons",
                "Aprons only, excluding runways and taxiways",
                "The passenger terminal building",
            ],
            "answer": 1,
            "explain": "Manoeuvring area = runways and taxiways used for take-off, landing and taxi, not the apron. Movement area = manoeuvring area + aprons.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unless otherwise prescribed, time in ATS messages is given to the nearest:",
            "options": ["Hour only", "Minute of UTC", "Week", "Season"],
            "answer": 1,
            "explain": "Hours and minutes of the 24-hour UTC day. Seconds are added only when needed.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A clearance to fly in controlled airspace does not relieve the PIC of:",
            "options": [
                "Responsibility only for passenger comfort",
                "Responsibility to avoid collision and to comply with the Rules of the Air",
                "Filing a flight plan only after landing",
                "The duty to follow the last clearance even if it would cause a collision",
            ],
            "answer": 1,
            "explain": "ATC separates as the class of airspace requires. The PIC still looks out, obeys RoA, and may have to manoeuvre for safety.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If a controlled flight cannot comply with a clearance, the PIC shall:",
            "options": [
                "Advise ATC only after landing",
                "Advise ATC and obtain an amended clearance",
                "Squawk 7500 always",
                "Leave the frequency",
            ],
            "answer": 1,
            "explain": "Unable = say so, then fly what you can legally fly until a new clearance is agreed.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Weather deviation from a cleared route should be:",
            "options": [
                "Hidden from ATC",
                "Requested / reported so ATC can issue a new clearance",
                "Done only below 500 ft AGL",
                "Done by switching off transponder",
            ],
            "answer": 1,
            "explain": "Ask early. If you must turn for weather before the clearance comes, tell ATC as soon as you can.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An IFR flight on magnetic track 090° (standard ICAO table) normally uses:",
            "options": ["Even flight levels", "Odd flight levels", "Only VFR +500", "QFE heights"],
            "answer": 1,
            "explain": "090° is in 000–179°, so IFR odd thousands (FL 90, 110, 190…). Confirm RVSM tables in the AIP.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "In RVSM airspace the normal vertical separation between IFR aircraft is:",
            "options": ["2000 ft in the same direction and 1000 ft in the reciprocal direction, from FL290 to FL410", "500 ft always", "10 000 ft", "No vertical separation"],
            "answer": 0,
            "explain": "The cruising-level table in this chapter states that RVSM separation from FL290 to FL410 is 2000 ft in the same direction and 1000 ft in the reciprocal direction. Above that band it doubles. VFR levels are not available in RVSM airspace.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A special VFR clearance, where the State allows it, is issued:",
            "options": [
                "In Class A at FL410",
                "In a control zone when weather is below normal VFR minima",
                "Only over the high seas",
                "Only to unmanned balloons",
            ],
            "answer": 1,
            "explain": "SVFR is a CTR tool: ATC lets a VFR flight in or out when ceiling/visibility are below the usual VFR figures, subject to extra minima.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "VFR flights shall not take off or land at a CTR aerodrome when ground visibility is less than 5 km unless:",
            "options": [
                "The PIC elects to enter without a clearance",
                "A special VFR clearance is obtained (if permitted)",
                "The aircraft is a jet",
                "The aircraft is a turbine aeroplane",
            ],
            "answer": 1,
            "explain": "Annex 2 VFR in a CTR: 5 km and 1500 ft ceiling, or SVFR if ATC and the State allow it.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Horizontal distance from cloud in the standard VMC table (most classes above the low-level band) is:",
            "options": ["150 m", "1500 m", "15 km", "1 ft"],
            "answer": 1,
            "explain": "Typical VMC: 1500 m horizontal and 1000 ft vertical from cloud, plus the visibility for that level.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Low-level Class F or G (at or below 3000 ft AMSL / 1000 ft AGL, as published) VMC may be:",
            "options": [
                "8 km and 2000 ft from cloud",
                "Clear of cloud and in sight of the surface, with the published visibility",
                "IMC by definition",
                "Class A minima",
            ],
            "answer": 1,
            "explain": "The bottom of the VMC table allows ‘clear of cloud and in sight of surface’ in F/G at low level. Visibility is still required (often 5 km; some States allow less for slow aircraft).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The international UHF emergency frequency (military guard) is:",
            "options": ["121.5 MHz", "243.0 MHz", "118.0 MHz", "500 kHz only for cabin PA"],
            "answer": 1,
            "explain": "Civil VHF distress is 121.5 MHz. 243.0 MHz is the UHF military equivalent. Interceptors may call on either.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If radio fails in IMC on an IFR flight, a typical procedure is to:",
            "options": [
                "Descend to 200 ft AGL and continue in cloud under VFR",
                "Squawk 7600 and continue in accordance with the last clearance / published radio-fail procedure",
                "Squawk 7500",
                "Orbit at the hold until fuel runs out with no plan",
            ],
            "answer": 1,
            "explain": "7600, then follow AIP radio-communication failure: last assigned route and level, or the published IFR fail profile, then land as planned.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An airship shall give way to:",
            "options": ["Power-driven aeroplanes only", "Gliders and balloons", "Helicopters only", "Nothing"],
            "answer": 1,
            "explain": "Airships give way to gliders and balloons. Power-driven aeroplanes give way to airships.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "When an aircraft is towing another, the combination is treated as:",
            "options": [
                "Two unrelated VFR flights with no extra care",
                "A less manoeuvrable flight; other power-driven aircraft give way",
                "A prohibited formation",
                "IFR in Class A automatically",
            ],
            "answer": 1,
            "explain": "Towing traffic has poor ability to get out of the way, so powered aircraft give way to it.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A glider shall give way to:",
            "options": ["Powered aeroplanes", "Balloons", "Helicopters only", "All jet traffic always"],
            "answer": 1,
            "explain": "Gliders give way only to balloons (and to distress / landing as the general rules require). Powered types give way to gliders.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Civil aircraft flown in formation in India are:",
            "options": [
                "Exempt from all ATC",
                "Treated as a normal flight with no extra rule",
                "Not permitted",
                "Allowed only above FL600",
            ],
            "answer": 2,
            "explain": "The chapter states that no civil aircraft shall be flown in formation in India.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Dropping or spraying from an aircraft is allowed only when:",
            "options": [
                "The PIC considers it operationally convenient",
                "It is authorised and does not endanger persons or property",
                "It is over a city centre at 200 ft",
                "It is at night with no lights",
            ],
            "answer": 1,
            "explain": "Agricultural / fire-fighting / authorised drops are exceptions. Random dropping is banned.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A person shall not be carried on the wings or undercarriage except:",
            "options": [
                "When carrying parachutists on commercial air transport without authorisation",
                "As specifically permitted (e.g. certain approved operations)",
                "On any flight below 3000 ft AGL",
                "Above FL200",
            ],
            "answer": 1,
            "explain": "Annex 2 protection of persons: no hanging on outside the aircraft unless a special authorised operation.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unmanned free balloons are classified as light, medium or heavy according to:",
            "options": [
                "The colour of the envelope",
                "Mass / payload as in Annex 2 Appendix 5",
                "The owner’s favourite FL",
                "The time of day only, not payload mass",
            ],
            "answer": 1,
            "explain": "Annex 2 Appendix 5 sets mass limits and extra rules (notification, lights, termination) for medium and heavy balloons.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A remotely piloted aircraft (RPAS) in international airspace generally needs:",
            "options": [
                "No rules at all",
                "Authorisation and compliance with the Rules of the Air like other aircraft",
                "A driving licence of the remote pilot only",
                "No authorisation if visual line of sight is maintained",
            ],
            "answer": 1,
            "explain": "RPAS are aircraft. Annex 2 Appendix 4: certificates, radio, and prior authorisation for the operation.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Aerodrome traffic means all traffic on the manoeuvring area and:",
            "options": [
                "All road traffic in the city",
                "Aircraft flying in the vicinity of the aerodrome",
                "Only IFR overflies of the FIR",
                "Passengers in the terminal",
            ],
            "answer": 1,
            "explain": "Aerodrome traffic = on the manoeuvring area plus aircraft in the circuit / vicinity of the field.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Unless signals or ATC say otherwise, an aeroplane joining the circuit should:",
            "options": [
                "Cut straight across final at 50 ft",
                "Conform with the traffic pattern in use",
                "Join against the landing direction",
                "Overfly the tower at 100 ft",
            ],
            "answer": 1,
            "explain": "Fit in with the established circuit (usually left-hand unless right-hand is published or instructed).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A right-hand circuit is flown when:",
            "options": [
                "The PIC prefers it on any runway",
                "It is prescribed or instructed for that aerodrome / runway",
                "The wind is calm",
                "It is always the world default",
            ],
            "answer": 1,
            "explain": "Default pattern is left-hand. Right-hand is used when published (terrain, noise, parallel runways) or when ATC says so.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft taxiing shall stop and hold at all lighted stop bars, and at holding points:",
            "options": [
                "Only after lining up, without a hold-short clearance",
                "Unless a clearance to cross / enter has been received",
                "Never; keep rolling",
                "Only in Class G",
            ],
            "answer": 1,
            "explain": "Hold-short until you are cleared onto the runway or across the bar. Read back runway-holding clearances.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Essential parts of an ATC clearance (route, level, runway, SSR code) should be:",
            "options": [
                "Guessed",
                "Read back",
                "Ignored if busy",
                "Written only after landing",
            ],
            "answer": 1,
            "explain": "Readback catches errors. If the readback is wrong, ATC will correct you.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A change from VFR to IFR is made by:",
            "options": [
                "Turning off the landing light",
                "Filing / requesting IFR and obtaining a clearance when required",
                "Descending below 500 ft",
                "Squawking 2000 only",
            ],
            "answer": 1,
            "explain": "You cannot just ‘declare IFR’ in controlled airspace without the IFR clearance. In uncontrolled airspace you still need to be qualified and equipped.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Closing a flight plan on arrival at an aerodrome with ATS is normally:",
            "options": [
                "The pilot’s letter to ICAO a year later",
                "Done automatically by ATS; still confirm if you are not sure",
                "Never required",
                "Only for balloons",
            ],
            "answer": 1,
            "explain": "At a controlled field ATS usually closes it. If you land at an uncontrolled field, you must report so SAR is not launched.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A transponder conspicuity / VFR code, where published (not 7500/7600/7700), is used:",
            "options": [
                "During hijack only",
                "When no other code has been assigned, as in the AIP",
                "Instead of navigation lights",
                "Only above FL600",
            ],
            "answer": 1,
            "explain": "AIP lists the local conspicuity code (often 7000 in Europe; India uses the codes in AIP ENR). Emergency codes stay 7500/7600/7700.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Mode C (or Mode S altitude) should be selected, when the transponder has it:",
            "options": [
                "Never, it confuses ATC",
                "Unless ATC tells you otherwise",
                "Only on the ground after shutdown",
                "Only in Class G",
            ],
            "answer": 1,
            "explain": "Altitude reporting is part of collision-avoidance and ATC. Switch Mode C off only if instructed (e.g. wrong altitude readout).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If two aircraft are converging on the water at right angles, the one that has the other on its own starboard side shall:",
            "options": [
                "Speed up",
                "Give way",
                "Turn towards the other",
                "Switch off lights",
            ],
            "answer": 1,
            "explain": "Water: give way to the aircraft on your starboard (right), as in COLREGS / Annex 2 water rules.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Aircraft on or in the vicinity of an aerodrome shall:",
            "options": [
                "Ignore other traffic if GPS is on",
                "Observe other aerodrome traffic for collision avoidance",
                "Always overfly the numbers at 50 ft opposite direction",
                "Taxi on the runway at their own discretion in IMC",
            ],
            "answer": 1,
            "explain": "See and avoid still applies in the circuit. Fit the pattern, look out, and follow lights or ATC.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A flashing green light to an aircraft in flight means:",
            "options": [
                "Cleared to land",
                "Return for landing",
                "Stop",
                "Aerodrome unsafe",
            ],
            "answer": 1,
            "explain": "In flight, green flashes = return for landing (come back). Steady green = cleared to land.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The distress signal may also be a series of:",
            "options": [
                "White landing-light clicks meaning ‘cleared to taxi’",
                "Red pyrotechnic lights, or SOS by any means",
                "Green flashes meaning ‘return to stand’",
                "White navigation lights flashed once",
            ],
            "answer": 1,
            "explain": "Distress can be MAYDAY, SOS, or red rockets/flares. Do not use them for a minor delay.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "SECURITÉ on the radio is used for:",
            "options": [
                "Distress (life in immediate danger)",
                "Safety-of-navigation or meteorological warning (no PAN/MAYDAY)",
                "Ordering fuel",
                "Reading back a squawk only",
            ],
            "answer": 1,
            "explain": "SECURITÉ = safety message (e.g. a navigation warning). PAN = urgency. MAYDAY = distress.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Before operating as a controlled flight you shall obtain a time check and also:",
            "options": [
                "A landing slot at every divert field in writing from ICAO",
                "An ATC clearance when one is required",
                "A written ICAO landing slot for every divert aerodrome",
                "A verbal weather guess from cabin crew",
            ],
            "answer": 1,
            "explain": "No entry into controlled airspace as IFR (or as required VFR) without the clearance, except as published for some VFR in E/G.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Position reports on a controlled flight are made:",
            "options": [
                "Never",
                "At designated points / as requested by ATC, unless radar identification makes them unnecessary",
                "Only after engine shutdown",
                "Only in Morse on 500 kHz",
            ],
            "answer": 1,
            "explain": "Compulsory reporting points exist on many routes. Under radar, ATC often says ‘omit position reports’.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "A cruising level is a level maintained during:",
            "options": [
                "The take-off roll only",
                "A significant portion of the flight (level flight segment)",
                "Refuelling on the stand",
                "Passenger boarding",
            ],
            "answer": 1,
            "explain": "Cruising level = the FL or altitude you fly in the cruise, chosen from the table or assigned by ATC.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "If two aircraft are on approaching headings on the water, each shall alter to starboard so that the other passes on its:",
            "options": ["Starboard side", "Port side", "Stern only", "Bow only"],
            "answer": 1,
            "explain": "Head-on on water: both turn starboard and pass port-to-port.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Night lighting of an aircraft in flight is required from sunset to sunrise or:",
            "options": [
                "Never in India",
                "Any other period prescribed by the authority",
                "Only in Class A",
                "Only above FL600",
            ],
            "answer": 1,
            "explain": "Annex 2: sunset–sunrise, plus any extra period the State publishes (fog, low sun, local AIP).",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "An aircraft on the movement area at night shall display:",
            "options": [
                "No lights, to save the battery",
                "Lights that show its presence and, when taxiing, its path, as prescribed",
                "Logo lights only, with navigation lights off",
                "Strobe lights aimed at the tower windows on purpose",
            ],
            "answer": 1,
            "explain": "Nav / taxi / anti-collision as fitted so others can see you on the ground after dark.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "Acrobatic flight in controlled airspace is:",
            "options": [
                "Always allowed if the PIC has a CPL",
                "Not permitted unless authorised by the competent authority / ATC as required",
                "Mandatory for all IFR arrivals",
                "The same as a normal circuit",
            ],
            "answer": 1,
            "explain": "Aerobatics need permission in controlled airspace and must not endanger people on the ground.",
        },
        {
            "chapter": "rules-air",
            "chapter_title": "Ch 4 · Rules of the air & signals",
            "q": "The intercepting aircraft circling the aerodrome, lowering gear and overflying the runway means:",
            "options": [
                "You may proceed on course",
                "Land at this aerodrome",
                "The field is closed",
                "Climb to FL410",
            ],
            "answer": 1,
            "explain": "That sequence is ‘land here’. Acknowledge by lowering your gear (if you can) and landing.",
        },
    ],
    "air-navigation": [
        {
            "q": "1 nautical mile is approximately:",
            "options": ["1000 m", "1609 m", "1852 m", "2000 m"],
            "answer": 2,
            "explain": "One nautical mile equals 1852 metres, based on one minute of latitude.",
        },
        {
            "q": "True heading + variation = ",
            "options": ["True track", "Magnetic heading", "Compass heading", "Grid heading"],
            "answer": 1,
            "explain": "Magnetic heading = True heading ± variation (East is least, West is best).",
        },
        {
            "q": "UTC is used in aviation because it:",
            "options": [
                "Matches IST always",
                "Gives a common world time reference",
                "Is the same as local sunset",
                "Is only for ATCs",
            ],
            "answer": 1,
            "explain": "Coordinated Universal Time (Zulu) is the worldwide aviation time standard.",
        },
        {
            "q": "On a mercator chart, rhumb lines appear as:",
            "options": ["Curves", "Straight lines", "Great circles", "Parabolas"],
            "answer": 1,
            "explain": "A Mercator projection shows rhumb lines (constant track) as straight lines.",
        },
        {
            "q": "If TAS is 120 kt and headwind is 20 kt, ground speed is:",
            "options": ["140 kt", "120 kt", "100 kt", "20 kt"],
            "answer": 2,
            "explain": "Ground speed = TAS − headwind component = 120 − 20 = 100 kt.",
        },
        {
            "q": "1 degree of latitude is approximately:",
            "options": ["10 NM", "60 NM", "100 NM", "360 NM"],
            "answer": 1,
            "explain": "1° of latitude ≈ 60 nautical miles.",
        },
        {
            "q": "Deviation is the error caused by:",
            "options": ["Earth’s magnetic field", "Aircraft magnetism", "Wind", "Coriolis"],
            "answer": 1,
            "explain": "Deviation is compass error due to magnetic fields in the aircraft. Variation is Earth’s magnetic field.",
        },
        {
            "q": "Great circle is the shortest distance between two points because it:",
            "options": [
                "Follows a constant heading",
                "Is a circle whose plane passes through Earth’s centre",
                "Follows a parallel of latitude",
                "Is always east-west",
            ],
            "answer": 1,
            "explain": "A great circle is the intersection of the Earth with a plane through its centre — the shortest path on a sphere.",
        },
    ],
    "meteorology": MET_QUESTIONS,
    "tech-general": [
        {
            "q": "Lift is produced mainly because of:",
            "options": [
                "Engine thrust only",
                "Pressure difference over the wing",
                "Landing gear doors",
                "Cabin pressurisation",
            ],
            "answer": 1,
            "explain": "Cambered aerofoils create lower pressure on the upper surface, producing a net lift force.",
        },
        {
            "q": "Four forces in steady, level, unaccelerated flight are:",
            "options": [
                "Lift, weight, thrust, drag",
                "Lift, torque, yaw, roll",
                "Thrust, fuel, oil, hydraulic",
                "Weight, inertia, magnetism, lift",
            ],
            "answer": 0,
            "explain": "In equilibrium, lift = weight and thrust = drag.",
        },
        {
            "q": "A stall occurs when:",
            "options": [
                "Engine RPM is idle",
                "Critical angle of attack is exceeded",
                "Flaps are retracted",
                "Fuel is low",
            ],
            "answer": 1,
            "explain": "Stall is an aerodynamic event at the critical angle of attack, independent of airspeed alone.",
        },
        {
            "q": "The purpose of ailerons is to control:",
            "options": ["Pitch", "Yaw", "Roll", "Thrust"],
            "answer": 2,
            "explain": "Ailerons provide roll (lateral) control. Elevator = pitch, rudder = yaw.",
        },
        {
            "q": "In a four-stroke piston engine, power is produced in the:",
            "options": ["Intake stroke", "Compression stroke", "Power (combustion) stroke", "Exhaust stroke"],
            "answer": 2,
            "explain": "Ignition of the mixture on the power stroke drives the piston down.",
        },
        {
            "q": "Flaps are used mainly to:",
            "options": [
                "Increase cruise TAS only",
                "Increase lift at lower speeds for take-off and landing",
                "Reduce fuel density",
                "Steer on ground only",
            ],
            "answer": 1,
            "explain": "Flaps increase camber (and often area), allowing slower approach and take-off speeds.",
        },
        {
            "q": "Centre of gravity must remain within limits because:",
            "options": [
                "It only affects paint scheme",
                "It affects stability and control",
                "ATC requires it for radio",
                "It changes magnetic variation",
            ],
            "answer": 1,
            "explain": "CG outside limits can make the aircraft unstable or uncontrollably heavy in pitch.",
        },
        {
            "q": "Detonation in a piston engine is:",
            "options": [
                "Normal smooth burning",
                "Explosive uncontrolled combustion",
                "A type of carb icing",
                "Magneto timing check",
            ],
            "answer": 1,
            "explain": "Detonation is violent explosion of the mixture, which can damage pistons and heads.",
        },
    ],
    "radio-aids": [
        {
            "chapter": "vor",
            "q": "A VOR provides:",
            "options": ["Distance only", "Bearing (radial) information", "Glide path only", "Weather radar"],
            "answer": 1,
            "explain": "VOR is a VHF omni-directional range giving magnetic radials from the station.",
        },
        {
            "chapter": "dme",
            "q": "DME measures distance by:",
            "options": [
                "Sound delay",
                "Time between interrogation and reply pulses",
                "ADF needle",
                "Compass rose",
            ],
            "answer": 1,
            "explain": "DME slant range is derived from the time delay of transponder replies.",
        },
        {
            "chapter": "ils",
            "q": "ILS localizer provides:",
            "options": ["Glide path", "Lateral guidance to the runway", "DME only", "TCAS"],
            "answer": 1,
            "explain": "Localizer gives left/right guidance. Glide slope gives vertical guidance.",
        },
        {
            "chapter": "ils",
            "q": "A typical ILS glide path angle is about:",
            "options": ["1°", "3°", "8°", "15°"],
            "answer": 1,
            "explain": "Standard ILS glide path is approximately 3 degrees.",
        },
        {
            "chapter": "adf",
            "q": "NDB information is displayed on:",
            "options": ["HSI only", "ADF indicator", "Altimeter", "Tachometer"],
            "answer": 1,
            "explain": "Non-Directional Beacon bearings are shown on the ADF (RMI/relative bearing indicator).",
        },
        {
            "chapter": "gnss",
            "q": "GPS accuracy depends on:",
            "options": [
                "Number and geometry of satellites in view",
                "ADF volume",
                "QNH only",
                "Fuel grade",
            ],
            "answer": 0,
            "explain": "Satellite geometry (DOP) and number of satellites strongly affect GNSS accuracy.",
        },
        {
            "chapter": "efis",
            "q": "The attitude indicator is gyroscopic and shows:",
            "options": ["Heading only", "Pitch and bank", "Turn rate only", "Airspeed"],
            "answer": 1,
            "explain": "The AI / artificial horizon displays aircraft pitch and roll attitude.",
        },
        {
            "chapter": "efis",
            "q": "Pitot blockage with open static source typically causes the ASI to:",
            "options": [
                "Read like an altimeter with altitude change",
                "Always read zero",
                "Show RPM",
                "Unaffected",
            ],
            "answer": 0,
            "explain": "A blocked pitot with trapped pressure makes ASI vary with altitude like an altimeter.",
        },
    ],
    "human-perf": [
        {
            "chapter": "physiology",
            "q": "Hypoxia is a deficiency of:",
            "options": ["Carbon dioxide", "Oxygen in the body", "Nitrogen", "Cabin heat"],
            "answer": 1,
            "explain": "Hypoxia is inadequate oxygen for body tissues, a major high-altitude risk.",
        },
        {
            "chapter": "physiology",
            "q": "Time of useful consciousness at 25,000 ft without oxygen is roughly:",
            "options": ["Several hours", "A few minutes", "One day", "Unaffected"],
            "answer": 1,
            "explain": "TUC at FL250 is on the order of 3–5 minutes, and much less at higher levels.",
        },
        {
            "chapter": "physiology",
            "q": "The most effective way to reduce spatial disorientation is to:",
            "options": [
                "Trust body sensations",
                "Rely on flight instruments",
                "Close both eyes",
                "Turn off the AI",
            ],
            "answer": 1,
            "explain": "Vestibular illusions are common in IMC; trained instrument scan is the defence.",
        },
        {
            "chapter": "physiology",
            "q": "Alcohol can remain a flight-safety factor because it:",
            "options": [
                "Never affects the inner ear",
                "Impairs judgement and can worsen hangover hypoxia-like effects",
                "Improves night vision",
                "Is required by DGCA before duty",
            ],
            "answer": 1,
            "explain": "Alcohol impairs judgement, coordination and vestibular function. Observe bottle-to-throttle rules.",
        },
        {
            "chapter": "crm",
            "q": "The “sterile cockpit” concept means:",
            "options": [
                "No passengers ever",
                "No non-essential talk during critical phases",
                "Cockpit must be washed daily",
                "Only captain may speak ever",
            ],
            "answer": 1,
            "explain": "During taxi, take-off, approach and landing, conversation is limited to flight duties.",
        },
        {
            "q": "Hyperventilation is often caused by:",
            "options": ["Anxiety and rapid breathing", "Too much oxygen always", "Low RPM", "QNE setting"],
            "answer": 0,
            "explain": "Stress-induced over-breathing blows off CO2 and can mimic hypoxia symptoms.",
        },
    ],
}

from exams.ar_extra_questions import AR_EXTRA_QUESTIONS
from exams.bali_ar_chapters import BALI_AR_QUESTIONS, BALI_HF_QUESTIONS
from exams.bali_hf_studied import BALI_HF_STUDIED
from exams.bali_ar_expand_a import BALI_AR_EXPAND_A
from exams.bali_ar_expand_b import BALI_AR_EXPAND_B
from exams.bali_ar_ch1_studied import BALI_AR_CH1_STUDIED
from exams.bali_ar_ch2_studied import BALI_AR_CH2_STUDIED
from exams.bali_ar_ch3_studied import BALI_AR_CH3_STUDIED
from exams.bali_ar_ch4_studied import BALI_AR_CH4_STUDIED
from exams.bali_nav_chapters import BALI_NAV_QUESTIONS
from exams.nav_dgca_syllabus import NAV_DGCA_QUESTIONS
from exams.nav_extra_questions import NAV_EXTRA_QUESTIONS
from exams.rai_extra_questions import RAI_EXTRA_QUESTIONS

QUESTIONS["air-regulations"].extend(AR_EXTRA_QUESTIONS)
QUESTIONS["air-regulations"].extend(BALI_AR_QUESTIONS)
QUESTIONS["air-regulations"].extend(BALI_AR_EXPAND_A)
QUESTIONS["air-regulations"].extend(BALI_AR_EXPAND_B)
QUESTIONS["air-regulations"].extend(BALI_AR_CH1_STUDIED)
QUESTIONS["air-regulations"].extend(BALI_AR_CH2_STUDIED)
QUESTIONS["air-regulations"].extend(BALI_AR_CH3_STUDIED)
QUESTIONS["air-regulations"].extend(BALI_AR_CH4_STUDIED)

# Ch 1: ten items that could not be verified in the Bali text were replaced (see bali_ar_ch1_replacements.py).
from exams.bali_ar_ch1_replacements import BALI_AR_CH1_REPLACEMENTS, CH1_REMOVED_QUESTIONS
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "definitions" and _q["q"] in CH1_REMOVED_QUESTIONS)
]
QUESTIONS["air-regulations"].extend(BALI_AR_CH1_REPLACEMENTS)

from exams.bali_ar_ch567_replacements import CH5_REMOVED, CH6_REMOVED, CH7_REMOVED, CH5_NEW, CH6_NEW, CH7_NEW
_removed_567 = {
    "ats": set(CH5_REMOVED),
    "separation": set(CH6_REMOVED),
    "sep-aerodrome": set(CH7_REMOVED),
}
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if _q.get("q") not in _removed_567.get(_q.get("chapter"), ())
]
QUESTIONS["air-regulations"].extend(CH5_NEW)
QUESTIONS["air-regulations"].extend(CH6_NEW)
QUESTIONS["air-regulations"].extend(CH7_NEW)

from exams.bali_ar_ch8910_replacements import (
    CH8_REMOVED, CH9_REMOVED, CH10_REMOVED, CH8_NEW, CH9_NEW, CH10_NEW,
)
_removed_8910 = {
    "adc": set(CH8_REMOVED),
    "surveillance": set(CH9_REMOVED),
    "ais": set(CH10_REMOVED),
}
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if _q.get("q") not in _removed_8910.get(_q.get("chapter"), ())
]
QUESTIONS["air-regulations"].extend(CH8_NEW)
QUESTIONS["air-regulations"].extend(CH9_NEW)
QUESTIONS["air-regulations"].extend(CH10_NEW)

from exams.bali_ar_ch4_replacements import CH4_REMOVED, CH4_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "rules-air" and _q.get("q") in set(CH4_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH4_NEW)

from exams.bali_ar_ch11_replacements import CH11_REMOVED, CH11_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "search-rescue" and _q.get("q") in set(CH11_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH11_NEW)

from exams.bali_ar_ch12_replacements import CH12_REMOVED, CH12_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "visual-aids" and _q.get("q") in set(CH12_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH12_NEW)

from exams.bali_ar_ch13_replacements import CH13_REMOVED, CH13_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "ans-ops" and _q.get("q") in set(CH13_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH13_NEW)

from exams.bali_ar_ch14_replacements import CH14_REMOVED, CH14_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "national-law" and _q.get("q") in set(CH14_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH14_NEW)

from exams.bali_ar_ch15_replacements import CH15_REMOVED, CH15_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "licensing" and _q.get("q") in set(CH15_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH15_NEW)

from exams.bali_ar_ch16_replacements import CH16_REMOVED, CH16_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "airworthiness" and _q.get("q") in set(CH16_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH16_NEW)

from exams.bali_ar_ch18_replacements import CH18_REMOVED, CH18_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "special-ops" and _q.get("q") in set(CH18_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH18_NEW)

from exams.bali_ar_ch19_replacements import CH19_REMOVED, CH19_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "communications" and _q.get("q") in set(CH19_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH19_NEW)

from exams.bali_ar_ch20_replacements import CH20_REMOVED, CH20_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "accident" and _q.get("q") in set(CH20_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH20_NEW)

from exams.bali_ar_ch21_replacements import CH21_REMOVED, CH21_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "facilitation" and _q.get("q") in set(CH21_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH21_NEW)

from exams.bali_ar_ch22_replacements import CH22_REMOVED, CH22_NEW
QUESTIONS["air-regulations"] = [
    _q for _q in QUESTIONS["air-regulations"]
    if not (_q.get("chapter") == "security" and _q.get("q") in set(CH22_REMOVED))
]
QUESTIONS["air-regulations"].extend(CH22_NEW)

QUESTIONS["human-perf"].extend(BALI_HF_QUESTIONS)
QUESTIONS["human-perf"].extend(BALI_HF_STUDIED)
for _hf_q in QUESTIONS["human-perf"]:
    if not _hf_q.get("chapter"):
        _hf_q["chapter"], _hf_q["chapter_title"] = hf_chapter(_hf_q["q"])

from exams.bali_hf_ch23_replacements import (
    CH23_REMOVED, CH23_NEW, CH24_REMOVED, CH24_NEW,
    CH25_REMOVED, CH25_NEW, CH26_REMOVED, CH26_NEW,
)
for _slug, _removed in (
    ("hpl-limits", CH23_REMOVED),
    ("crm", CH24_REMOVED),
    ("psychology", CH25_REMOVED),
    ("physiology", CH26_REMOVED),
):
    _drop = set(_removed)
    QUESTIONS["human-perf"] = [
        _q for _q in QUESTIONS["human-perf"]
        if not (_q.get("chapter") == _slug and _q.get("q") in _drop)
    ]
QUESTIONS["human-perf"].extend(CH23_NEW + CH24_NEW + CH25_NEW + CH26_NEW)
QUESTIONS["air-regulations"].extend(QUESTIONS.pop("human-perf"))
QUESTIONS["air-navigation"].extend(BALI_NAV_QUESTIONS)
QUESTIONS["air-navigation"].extend(NAV_EXTRA_QUESTIONS)
QUESTIONS["air-navigation"].extend(NAV_DGCA_QUESTIONS)
QUESTIONS["radio-aids"].extend(RAI_EXTRA_QUESTIONS)

from exams.inst_question_data import INST_CHAPTERS, INST_QUESTIONS

NAV_CHAPTERS.extend(INST_CHAPTERS)
QUESTIONS["air-navigation"].extend(INST_QUESTIONS)

from exams.radio_question_data import RADIO_PDF_CHAPTERS, RADIO_PDF_QUESTIONS

RAI_CHAPTERS[1:1] = RADIO_PDF_CHAPTERS
QUESTIONS["radio-aids"].extend(RADIO_PDF_QUESTIONS)

from exams.atpl_question_data import ATPL_CHAPTERS, ATPL_QUESTIONS, ATPL_SUBJECTS

SUBJECTS.extend(ATPL_SUBJECTS)
QUESTIONS.update(ATPL_QUESTIONS)
