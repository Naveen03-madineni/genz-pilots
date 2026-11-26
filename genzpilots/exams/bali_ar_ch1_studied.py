"""Original Ch 1 questions written after reading the definitions chapter.

Wording is original. Printed book questions are not copied.
Each item was checked against the 16th-edition definitions text.
"""


def aq(q, options, answer, explain):
    return {
        "chapter": "definitions",
        "chapter_title": "Ch 1 · Definitions and abbreviations",
        "q": q,
        "options": options,
        "answer": answer,
        "explain": explain,
        "syllabus_objective": "Ch 1 definitions, checked against the 16th-edition text",
        "source_note": (
            "Original Genz Pilots item. Written after studying the definitions chapter. "
            "Not a printed question from that book."
        ),
        "joshi_topic": "Bali 16th ed. Ch 1 definitions",
    }


BALI_AR_CH1_STUDIED = [
    aq(
        "Take-off run available (TORA) is:",
        [
            "Runway declared for the landing ground run",
            "Runway length declared available and suitable for the ground run of an aeroplane taking off",
            "TORA plus the clearway",
            "The stopway only",
        ],
        1,
        "TORA is the declared runway length you may use for the take-off ground run. It does not include clearway or stopway.",
    ),
    aq(
        "Take-off distance available (TODA) is TORA plus:",
        [
            "The stopway, if one is provided",
            "The clearway, if one is provided",
            "The runway strip",
            "The RESA",
        ],
        1,
        "TODA adds the clearway to TORA. The clearway is the area beyond the runway over which the aeroplane may make part of the initial climb.",
    ),
    aq(
        "Accelerate-stop distance available (ASDA) is TORA plus:",
        [
            "The clearway, if one is provided",
            "The stopway, if one is provided",
            "The displaced threshold",
            "The apron",
        ],
        1,
        "ASDA is the distance available to accelerate and then stop: TORA plus any stopway. A stopway is prepared so an aircraft can stop after a rejected take-off.",
    ),
    aq(
        "Landing distance available (LDA) is:",
        [
            "TORA plus the clearway",
            "The runway length declared available and suitable for the landing ground run",
            "The whole aerodrome boundary",
            "Always equal to TODA",
        ],
        1,
        "LDA is only the declared landing ground run. A displaced threshold shortens it even when pavement continues before the threshold.",
    ),
    aq(
        "A control zone (CTR), compared with a control area (CTA), starts from:",
        [
            "A specified limit above the earth",
            "The surface of the earth, up to a specified upper limit",
            "FL100 only",
            "The aerodrome beacon",
        ],
        1,
        "A CTR is controlled airspace from the surface upward. A CTA starts at a specified height above the earth, not necessarily from the ground.",
    ),
    aq(
        "A controlled flight is any flight that:",
        [
            "Files a flight plan only",
            "Is subject to an air traffic control clearance",
            "Stays in Class G",
            "Carries passengers",
        ],
        1,
        "The definition turns on an ATC clearance. A flight plan alone does not make the flight a controlled flight.",
    ),
    aq(
        "Calling an aerodrome “controlled” means:",
        [
            "A control zone must exist around it",
            "Air traffic control service is provided to aerodrome traffic",
            "Only IFR may use it",
            "It has an ILS",
        ],
        1,
        "A controlled aerodrome has ATC for aerodrome traffic. That label does not, by itself, mean a control zone exists.",
    ),
    aq(
        "A flight level is a surface of constant pressure related to:",
        [
            "QNH",
            "QFE",
            "1013.2 hPa",
            "The aerodrome elevation",
        ],
        2,
        "Flight levels use the 1013.2 hPa datum and are separated by set pressure intervals. QNH gives altitude. QFE gives height above the QFE datum.",
    ),
    aq(
        "Altitude, height and elevation differ mainly by the datum. Altitude is measured from:",
        [
            "Mean sea level",
            "A specified datum chosen locally, which is the definition of height",
            "The runway threshold only",
            "The 1013.2 hPa surface",
        ],
        0,
        "Altitude is vertical distance from mean sea level. Height uses a specified datum. Elevation is the vertical distance of a point on the earth from mean sea level.",
    ),
    aq(
        "For an aeroplane, flight time runs from:",
        [
            "Engine start until engine shutdown",
            "The first movement for the purpose of taking off until the aeroplane finally comes to rest at the end of the flight",
            "Lift-off until touchdown",
            "The time ATC issues the clearance",
        ],
        1,
        "Aeroplane flight time is block time: first move for take-off until the final stop. Helicopter flight time is from rotor start until the rotors stop.",
    ),
    aq(
        "The manoeuvring area of an aerodrome includes the surfaces used for take-off, landing and taxiing, and it excludes:",
        [
            "The runway",
            "The aprons",
            "The taxiways",
            "The runway-holding positions",
        ],
        1,
        "Aprons are outside the manoeuvring area. The movement area is the manoeuvring area plus the aprons.",
    ),
    aq(
        "An operator’s minimum equipment list (MEL) must be:",
        [
            "Less restrictive than the MMEL",
            "In conformity with the MMEL, or more restrictive",
            "Written by ATC for each flight",
            "The same document as the flight manual",
        ],
        1,
        "The operator writes the MEL from the master minimum equipment list. It may be tighter than the MMEL. It may not be looser.",
    ),
    aq(
        "Minimum sector altitude (MSA) gives at least 300 m (1 000 ft) clearance above objects inside a sector of:",
        [
            "10 NM radius",
            "25 NM (46 km) radius centred on a radio navigation aid",
            "5 NM from the threshold",
            "The FIR boundary",
        ],
        1,
        "MSA is the lowest altitude that keeps 1 000 ft above all objects in that 25 NM sector around the aid.",
    ),
    aq(
        "Night, unless the authority prescribes another sunset-to-sunrise period, is the time between:",
        [
            "Sunset and sunrise exactly",
            "The end of evening civil twilight and the beginning of morning civil twilight",
            "30 minutes after sunset and 30 minutes before sunrise in every State",
            "The time the runway lights are switched on",
        ],
        1,
        "Civil twilight ends in the evening, and begins in the morning, when the centre of the sun’s disc is 6 degrees below the horizon.",
    ),
    aq(
        "Instrument meteorological conditions (IMC) are conditions that are:",
        [
            "At or above the VMC minima",
            "Less than the minima specified for visual meteorological conditions, in visibility, distance from cloud and ceiling",
            "Any flight in cloud, even when VMC minima are met",
            "Only conditions inside a control zone",
        ],
        1,
        "IMC is defined as below the VMC minima. Those minima are expressed with visibility, distance from cloud and ceiling.",
    ),
    aq(
        "Ceiling is the height above ground or water of the base of the lowest cloud layer that is:",
        [
            "Any cloud at any height",
            "Below 6 000 m (20 000 ft) and covering more than half the sky",
            "Above FL200 only",
            "Reported only in a TAF",
        ],
        1,
        "A layer counts toward ceiling when its base is below 20 000 ft and it covers more than half the sky.",
    ),
    aq(
        "INCERFA and ALERFA are the code words for:",
        [
            "Uncertainty phase and alert phase",
            "Departure and arrival",
            "VFR and IFR",
            "Two kinds of NOTAM",
        ],
        0,
        "The chapter names INCERFA as the uncertainty phase: safety of the aircraft and its occupants is in doubt. ALERFA is the alert phase: there is apprehension for their safety. A distress phase is defined separately as grave and imminent danger, or a need for immediate assistance. The distress code word on this scan was not readable, so it is not used here.",
    ),
    aq(
        "A special VFR flight is:",
        [
            "Any VFR flight at night",
            "A VFR flight cleared by air traffic control to operate in meteorological conditions below VMC",
            "An IFR flight that cancels IFR",
            "A VFR flight that needs no clearance",
        ],
        1,
        "The readable sentence says it is a VFR flight, cleared by ATC, in weather below VMC. The words after “within” on this scan were not readable, so the question does not add a place.",
    ),
    aq(
        "An aircraft, engine, propeller or part is airworthy when it:",
        [
            "Has a fresh insurance certificate",
            "Conforms to its approved design and is in a condition for safe operation",
            "Is less than five years old",
            "Is on the movement area",
        ],
        1,
        "Airworthy means both things: it matches the approved design, and it is fit for safe operation.",
    ),
    aq(
        "Aerial work is a paid or commercial aircraft operation that:",
        [
            "Includes a scheduled airline service",
            "Does not include an air transport service",
            "Is only military flying",
            "Is only a private flight with no payment",
        ],
        1,
        "Aerial work covers industrial, commercial or other paid flying, but an air transport service is a separate kind of operation. General aviation is what remains after commercial air transport and aerial work.",
    ),
    aq(
        "The difference between an RNP specification and an RNAV specification is that RNP:",
        [
            "Does not use area navigation",
            "Requires on-board performance monitoring and alerting",
            "Is only a ground-based conventional route",
            "Forbids GNSS",
        ],
        1,
        "Both are navigation specifications based on area navigation. RNP adds the requirement to monitor performance and alert the crew. RNAV does not.",
    ),
    aq(
        "Near-parallel runways are non-intersecting runways whose extended centre lines converge or diverge by:",
        [
            "15 degrees or less",
            "More than 45 degrees",
            "Exactly 90 degrees",
            "Any angle, if both have ILS",
        ],
        0,
        "If the extended centre lines meet at 15 degrees or less, and the runways do not cross, they are near-parallel.",
    ),
    aq(
        "A serious incident is an incident in which:",
        [
            "A person is always fatally injured",
            "The circumstances show that an accident nearly occurred",
            "Only a delay happened",
            "The aircraft is missing",
        ],
        1,
        "A serious incident stops short of an accident, but the circumstances show an accident nearly happened. An accident itself involves fatal or serious injury, substantial aircraft damage, or the aircraft missing or inaccessible, between boarding with intent to fly and disembarking.",
    ),
    aq(
        "DME distance is:",
        [
            "Horizontal distance over the ground",
            "Slant range, the line-of-sight distance from the DME source to the aircraft antenna",
            "The length of the runway",
            "A time interval in minutes",
        ],
        1,
        "DME measures slant range, so the indicated distance is longer than the distance over the ground when the aircraft is overhead.",
    ),
    aq(
        "State of Registry and State of the Operator are:",
        [
            "The State on whose register the aircraft is entered, and the State where the operator’s principal place of business is located",
            "Always the same State",
            "The State of Design and the State of Manufacture",
            "The State that issued the last NOTAM",
        ],
        0,
        "Registry is the State of registration. The operator’s State is where the principal place of business is. If there is no such place, it is the State of the operator’s permanent residence. State of Manufacture is the State that oversees the organisation which did the final assembly.",
    ),
]
