"""Chapter 13 replacements. Printed question pages were not used.

These stems were not on the aircraft-operations body, or the chosen answer
did not match that body. The new items are written from those pages.
"""


def item(stem, options, answer, explain):
    return {
        "chapter": "ans-ops",
        "chapter_title": "Ch 13 · ANS procedures for aircraft operations",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the aircraft operations chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH13_REMOVED = [
    "RVSM airspace lets suitably equipped aircraft use:",
    "If you cannot fly a SID climb gradient, you should:",
    "‘Hold as published’ means:",
    "An RNAV overlay of a conventional procedure is best understood as:",
    "The instruction to hold as published means:",
    "RVSM airspace provides 1 000 ft vertical separation:",
    "Above FL290, where RVSM is not in use, the vertical separation normally applied is:",
    "If RVSM height-keeping equipment fails, the first action is to:",
    "In an RVSM contingency where you cannot get a revised clearance before you must deviate, you should:",
    "Climbing through the transition altitude, you set:",
    "Cruising in the transition layer is:",
    "The usual order of instrument-approach fixes is:",
    "At an MDA or MDH on a non-precision approach you may:",
    "If you lose sight of the runway while circling, you should:",
    "Obstacle clearance in the visual circling area is of the order of:",
    "A continuous-descent final approach on a non-precision procedure is used so that you:",
    "Where a State or ATC publishes a speed limit below 10 000 ft, the figure commonly used is:",
    "The intermediate approach segment is mainly there to:",
    "Procedure altitudes on a STAR or approach are:",
    "If severe turbulence makes you unable to hold the RVSM level, you tell ATC:",
]

CH13_NEW = [
    item("Flight level zero is the pressure surface of:", [
        "1013.2 hPa",
        "QFE",
        "The aerodrome elevation",
        "29.92 inHg only when below the transition altitude",
    ], 0, "Above the transition altitude, height is stated as a flight level on that setting. At or below the transition altitude it is an altitude on QNH."),
    item("You change from altitude to a flight level:", [
        "At the transition altitude while climbing, and from a flight level to altitude at the transition level while descending",
        "At the top of climb only",
        "Only when you enter a holding pattern",
        "At 3 000 ft above the aerodrome in every State",
    ], 0, "The airspace between the transition level and the transition altitude is the transition layer. If no transition altitude has been set, an en-route flight is flown at a flight level."),
    item("A straight departure is one that:", [
        "Starts aligned with the runway centre line",
        "Turns more than 15° as soon as the aircraft leaves the ground",
        "Has no obstacle-clearance requirement",
        "Ends at the missed-approach point",
    ], 0, "A turn of more than 15° to avoid an obstacle makes it a turning departure. A turn is not assumed before 120 m (394 ft) above the aerodrome, or 90 m (295 ft) for a helicopter."),
    item("Unless a steeper gradient is published, the minimum procedure-design gradient is:", [
        "3.3 per cent",
        "1.0 per cent",
        "10 per cent",
        "The glide path of the ILS",
    ], 0, "A published gradient applies up to the stated height. After that, 3.3 per cent is taken to apply until the next phase of flight is clear of obstacles. The departure ends at a significant point."),
    item("A SID ends at:", [
        "The first en-route fix, facility or waypoint after the departure procedure",
        "The runway threshold",
        "The transition altitude",
        "The final approach fix",
    ], 0, "A departure procedure is established for each runway where instrument departures are expected. Where there is no track guidance, the omnidirectional method is used."),
    item("If you cannot follow the procedure that applies in normal conditions, you tell air traffic control:", [
        "As early as you can",
        "Only after you have landed",
        "By squawking 2000 and staying silent",
        "On the next day's occurrence report only",
    ], 0, "That notice covers a departure or a holding procedure you cannot fly as designed."),
    item("On a non-precision approach the optimum final descent is:", [
        "5.2 per cent, which is 3.0°",
        "10 per cent",
        "A level segment at the MDA",
        "1 000 ft per minute regardless of groundspeed",
    ], 0, "If a steeper path is required, the maximum is 6.5 per cent (3.7°) for Categories A and B, and 6.1 per cent (3.5°) for Categories C and D."),
    item("A precision final approach may begin:", [
        "Where the intermediate altitude meets the nominal glide path",
        "At the upwind end of the runway",
        "Only after the aircraft has circled",
        "At the en-route cruising level",
    ], 0, "On a 3° path, an intermediate height between 300 m (1 000 ft) and 900 m (3 000 ft) above the runway puts that meeting point about 6 km (3 NM) to 19 km (10 NM) from the threshold."),
    item("The maximum angle at which the initial approach may intercept the intermediate track is:", [
        "90° on a precision approach and 120° on a non-precision approach",
        "15° in every case",
        "45° on a precision approach and 10° on a non-precision approach",
        "Unlimited if the aircraft is in VMC",
    ], 0, "The initial segment is the manoeuvre from the en-route structure into the intermediate segment."),
    item("A continuous-descent final approach is flown:", [
        "As one descent, with no level-off, passing at or above the minimum height at any step-down fix, toward about 15 m (50 ft) above the threshold or the point where the flare starts",
        "Level at the MDA until the missed-approach point",
        "Only inside the marker, and then only in level flight",
        "At the procedure-design gradient of 3.3 per cent",
    ], 0, "The path may be flown with vertical navigation or by a descent rate the pilot calculates."),
    item("On a precision approach the missed approach is started not lower than:", [
        "The decision altitude or decision height",
        "The minimum sector altitude",
        "The transition level",
        "The minimum descent altitude used on a non-precision approach",
    ], 0, "On a non-precision approach it is started at the specified point, and not lower than the minimum descent altitude or height. Each instrument approach has only one missed approach, and that procedure states where it begins and the point or height where it ends."),
    item("If a non-precision procedure has a step-down fix, the two obstacle-clearance values mean:", [
        "The higher one is for the primary procedure, and the lower one applies only when the step-down fix has been identified",
        "The pilot may use either value at any time",
        "The lower one is for the missed approach only",
        "Both apply only to Category E",
    ], 0, "Without a final approach fix, the descent to the minimum descent altitude or height is made once the aircraft is established inbound on the final track."),
    item("The still-air time on the outbound leg of a holding entry is not more than:", [
        "One minute at or below 4 250 m (14 000 ft), and one and a half minutes above that",
        "Always three minutes",
        "Thirty seconds at every level",
        "The time printed on the en-route chart for the previous airway",
    ], 0, "Where DME is available, that outbound leg may be given as a distance instead of a time."),
    item("A holding pattern is entered by reference to:", [
        "Three sectors, with 5° of flexibility either side of the sector boundaries",
        "A left turn from any direction",
        "The wind only",
        "The missed-approach point",
    ], 0, "A parallel entry turns outbound on the reciprocal of the inbound track, then back toward the holding side to intercept the inbound track. Turns in the hold are made at 25° of bank or at a rate of 3° per second, whichever needs the smaller bank."),
    item("The circling area is drawn from arcs centred on each threshold. The radius allows for:", [
        "The aircraft category and its speed, a wind of 46 km/h (25 kt), and an average bank of 20°",
        "A fixed radius of 5 NM for every category",
        "The length of the clearway only",
        "The transition altitude",
    ], 0, "Circling is specified when terrain or the descent gradient keeps the final track outside the straight-in limits. Straight-in is used when the final track is within 30° of the runway centre line."),
    item("Aeroplane approach category is fixed from the threshold speed, which is:", [
        "The higher of 1.3 times the stall speed Vso and 1.23 times Vs1g, in the landing configuration at maximum certificated landing mass",
        "The cruise TAS",
        "The rotation speed",
        "The speed on the SID",
    ], 0, "In knots those bands are: A below 91, B 91 to 120, C 121 to 140, D 141 to 165, and E 166 to 210."),
    item("If there is unlawful interference in flight, the pilot tries to set the transponder to:", [
        "Mode A 7500, or 7700 instead if the circumstances call for it",
        "2000 and leave it there",
        "The code of the destination only",
        "Standby",
    ], 0, "If ATC asks the pilot to confirm 7500, the pilot either confirms it or does not answer. Silence is taken as confirmation that 7500 was not selected by mistake."),
    item("An aircraft that loses two-way communication sets the transponder to:", [
        "Mode A 7600",
        "Mode A 7500",
        "Mode A 2000",
        "Standby",
    ], 0, "A pilot in emergency sets 7700, unless ATC has already told the aircraft to use a particular code. In that case the pilot keeps the assigned code unless ATC says otherwise."),
    item("Pilots must not manoeuvre the aircraft on the strength of an ACAS traffic advisory alone. A traffic advisory is for:", [
        "Warning that a resolution advisory may follow, for situational awareness, and to help the pilot see the other aircraft",
        "An instruction that replaces an air traffic control clearance",
        "A command to climb 1 000 ft immediately",
        "Confirmation that the visual traffic is always the one that caused the alert",
    ], 0, "The aircraft seen outside may not be the one that caused the advisory, and the picture at night is easy to misread. ACAS itself uses transponder replies and does not depend on ground equipment."),
    item("Mode A and Mode C are used so that the ground station can obtain:", [
        "Identity and surveillance from Mode A, and pressure altitude as well as surveillance from Mode C",
        "Only the company call sign",
        "The fuel on board",
        "A weather radar picture",
    ], 0, "If the transponder fails after departure and carriage is mandatory, air traffic control tries to let the flight continue to the destination in accordance with the flight plan. The pilot should expect particular restrictions."),
]
