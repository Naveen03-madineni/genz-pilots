"""Replacements for Air Regulations chapters 5, 6 and 7.

Questions whose answers were not on that chapter's body pages were removed.
The new items are original wording from those pages. Printed question pages were not used.
"""


def item(chapter, title, stem, options, answer, explain):
    return {
        "chapter": chapter,
        "chapter_title": title,
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the chapter body. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH5_REMOVED = [
    "Transition altitude is where you:",
    "Below the transition altitude, at and above the transition level, and in the layer between them, vertical position is expressed as:",
    "In the cruising-level table, RVSM separation from FL290 to FL410 is:",
    "A QFE passed for the circuit, in a State that uses it, gives:",
    "If you reach a clearance limit such as a holding fix and have no onward clearance, you:",
    "Transfer of control and transfer of communication:",
    "Before an ATC unit transfers you, coordination normally means:",
    "Aerodrome flight information service (AFIS), where it is provided instead of a tower:",
]

CH6_REMOVED = [
    "Wake turbulence separation is greater when a light aircraft follows a:",
    "Above the RVSM band, same-direction and opposite-direction cruising gaps become:",
    "Composite separation is:",
    "Lateral separation based on RNAV or RNP:",
    "ICAO wake-turbulence categories by maximum certificated take-off mass put HEAVY, MEDIUM and LIGHT at:",
    "On a surveillance approach, the usual ICAO distance wake minima behind a HEAVY are:",
    "Two aircraft on reciprocal tracks at the same level:",
    "A departure wake-turbulence minimum of 2 minutes is applied when a LIGHT or MEDIUM takes off behind a HEAVY, or a LIGHT behind a MEDIUM, from:",
    "When a MEDIUM or LIGHT departs from an intermediate point of the same runway behind a HEAVY, or a LIGHT behind a MEDIUM, the wake interval is:",
    "A heading passed by radar is a:",
    "Loss of the surveillance picture means ATC will:",
    "A LIGHT aircraft landing behind a MEDIUM or HEAVY, non-radar, should expect a time interval on the order of:",
    "Same-direction tracks differ from crossing tracks in the separation table because:",
    "A pilot who considers a vector or a level unsafe:",
    "Wake turbulence behind a departing HEAVY is worst for a following LIGHT aircraft when the HEAVY is:",
    "A combined height-and-distance minimum may be smaller than each full minimum, but:",
    "On the controller's screen, the level sent by the transponder is accepted when it is within:",
]

CH7_REMOVED = [
    "On final, a typical reason ATC increases spacing is:",
    "Simultaneous operations on parallel runways need, among other things:",
    "In the circuit, a typical tower tool to keep aircraft apart is:",
    "A go-around from short final is used, among other reasons, to:",
    "Land and hold short (LAHSO), where a State uses it, means:",
    "Reduced radar separation on final is only legal when:",
    "In the visual circuit, tower separation of arrivals is normally achieved by:",
    '"Number two, follow the Cherokee on base" means you:',
    "Land and hold short (LAHSO) is available only if:",
    "Simultaneous operations on parallel runways require:",
    "SOIA (simultaneous offset instrument approaches) to close parallel runways depends on:",
    "On intersecting runways, a landing aircraft and traffic using the crossing runway are separated by:",
    "A MEDIUM aircraft departing from the same point behind a HEAVY can expect a wake interval of about:",
    "A LIGHT aircraft departing from an intersection after a HEAVY has used the full runway should expect about:",
    "When the aircraft ahead goes around, the aircraft following on final should expect:",
    "In a mixed VFR and IFR circuit in Class D:",
    '"Continue approach" means:',
    "A touch-and-go or a low approach:",
    "After landing you are clear of the runway when:",
    "Dependent parallel approaches differ from independent ones in that:",
    "A pilot told to orbit, or to extend downwind, in the circuit:",
    "Wake spacing on final behind a HEAVY is there because:",
    "Opposite-direction operations on one runway:",
    "A helicopter using a parallel or opposite circuit:",
    "When two aircraft are on final and the first is a full-stop landing, the second needs enough spacing that:",
    "A formation arriving in the circuit:",
    '"Land after" the preceding aircraft, where a State uses that procedure, requires you to:',
    "A go-around from a mixed parallel operation should follow:",
    "Spacing behind a SUPER departure is:",
    "An aircraft on a runway vacated report that was premature:",
    'If tower tells you "go around", you:',
    "Circuit direction is part of separation because:",
]

T5 = "Ch 5 · Air traffic services"
T6 = "Ch 6 · Separation methods and minima"
T7 = "Ch 7 · Separation in the vicinity of aerodromes"

CH5_NEW = [
    item("ats", T5, "Class A and Class B, in the airspace-class table of this chapter, are marked:", [
        "As already in force at every Indian aerodrome",
        "Under consideration for implementation",
        "As classes that allow VFR with no radio",
        "As the classes used only outside ATS routes",
    ], 1, "The table footnote says implementation of Class A and Class B is under consideration. The rows themselves still describe IFR only in A, and IFR plus VFR in B, with all aircraft separated."),
    item("ats", T5, "In the class table, a VFR flight in Class D:", [
        "Is not subject to an ATC clearance and is separated from IFR",
        "Is subject to an ATC clearance, while the separation provided for that VFR flight is nil and traffic information is given",
        "Needs no radio and receives no traffic information",
        "Is forbidden",
    ], 1, "Class D VFR separation is shown as nil. The service is traffic information on IFR and on other VFR. The clearance column is Yes, and the speed limit is 250 kt IAS below 10,000 ft."),
    item("ats", T5, "Class E shall not be used for control zones. For VFR in Class E the table shows:", [
        "Separation from IFR, a clearance, and continuous two-way radio",
        "No separation, no ATC clearance, and no continuous two-way radio requirement, with traffic information as far as practical",
        "The same service as Class A",
        "Advisory service only",
    ], 1, "IFR in Class E is separated from other IFR and is subject to a clearance. VFR is the row with nil separation, radio No and clearance No."),
    item("ats", T5, "For an IFR flight that elects to use the advisory service in Class F, the chapter's prose says the flight plan and changes:", [
        "Must be cleared exactly as in Class A",
        "Are not subject to a clearance; the unit gives advice on essential traffic or a suggested course of action",
        "Cancel the need for any radio contact",
        "Are accepted only from VFR flights",
    ], 1, "The class table marks Class F IFR as subject to an ATC clearance. The later paragraph on advisory service says the flight plan is not cleared, because the unit only advises. Both lines are in the chapter."),
    item("ats", T5, "The speed limitation shown for Classes C, D, E, F and G is:", [
        "250 kt IAS below 3 050 m (10 000 ft) AMSL",
        "No speed limit at any level",
        "150 kt IAS inside every control zone",
        "Mach 0.80 below FL290",
    ], 0, "Class A and Class B show the speed limitation as not applicable. Where the transition altitude is below 3 600 m (10 000 ft), the table says FL100 should be used in place of 10 000 ft."),
    item("ats", T5, "The lateral limits of a control zone shall extend to at least:", [
        "9.3 km (5 NM) from the centre of the aerodrome or aerodromes concerned",
        "25 NM from the ARP in every case",
        "The FIR boundary",
        "1 NM from the threshold only",
    ], 0, "A control zone may include two or more aerodromes that sit close together. If no aerodrome traffic zone is notified, an area of 5 NM radius from the ARP up to 2 000 ft AGL is treated as the vicinity of the aerodrome."),
    item("ats", T5, "Where two ATS airspaces meet at a common level, a flight at that level is given the service of:", [
        "The more restrictive class",
        "The less restrictive class",
        "Class A in every case",
        "Whichever class the pilot requests",
    ], 1, "Class B is treated as less restrictive than Class A, and Class C as less restrictive than Class B."),
    item("ats", T5, "One alert-phase case in this chapter is an aircraft that has been cleared to land and:", [
        "Lands more than an hour early",
        "Fails to land within five minutes of the estimated time of landing, and communication has not been re-established",
        "Asks for a new QNH",
        "Is still more than 30 minutes from the FIR boundary",
    ], 1, "The uncertainty phase uses 30 minutes without communication, or 30 minutes after the estimate, when there is doubt. Distress includes fuel that will not reach safety, or a likely forced landing."),
]

CH6_NEW = [
    item("separation", T6, "Cruise climb in Indian FIRs:", [
        "Is the normal way to change level",
        "Is not permitted",
        "Is allowed only above FL410",
        "Replaces the 1 000 ft minimum",
    ], 1, "A level previously occupied may be given after the other aircraft reports vacating it, unless there is severe turbulence, both are in the same holding pattern, or performance would break the minimum."),
    item("separation", T6, "Lateral separation on VOR radials may be used when the tracks diverge by at least:", [
        "15 degrees and at least one aircraft is 15 NM or more from the facility",
        "5 degrees at any distance",
        "45 degrees and both aircraft are inside 5 NM",
        "90 degrees only",
    ], 0, "For an NDB the chapter uses at least 30 degrees, again with one aircraft 15 NM or more from the facility. 15 NM is also written as 28 km."),
    item("separation", T6, "GNSS-based track separation shall not be applied when:", [
        "Both aircraft are using GNSS",
        "The pilot reports a RAIM outage",
        "The tracks are the same",
        "The aircraft is below FL200",
    ], 1, "Before using it, the controller confirms the aircraft is navigating by GNSS and, where strategic lateral offsets are allowed, that an offset is not being applied."),
    item("separation", T6, "A five-minute longitudinal minimum on the same track may be used when the preceding aircraft is faster by at least:", [
        "10 kt",
        "37 km/h (20 kt) true airspeed",
        "40 kt indicated",
        "Mach 0.02, with no other condition",
    ], 1, "The cases include two departures from the same aerodrome, two aircraft that have reported over the same point, and a departure joining behind an en-route aircraft. Three minutes is the same idea when the leader is at least 40 kt faster."),
    item("separation", T6, "The DME or GNSS distance minimum drops from 20 NM to 10 NM when, among other cases:", [
        "The aircraft ahead is at least 20 kt faster",
        "Neither aircraft has DME",
        "The tracks differ by 90 degrees and no distance report is taken",
        "The aircraft are in the same holding pattern",
    ], 0, "Ten nautical miles is also the figure for climbing or descending on the same track, and for reciprocal tracks, when the chapter's conditions for that case are met."),
    item("separation", T6, "On reciprocal tracks, aircraft using on-track DME may be cleared to climb or descend through each other's level only after:", [
        "They are still estimated to meet, with no distance check",
        "It is positively established that they have passed each other and are at least 10 NM apart",
        "One pilot says the other is a few miles ahead",
        "Fifteen minutes have passed since the flight plan was filed",
    ], 1, "The same 10 NM idea is used with a collocated waypoint or the same GNSS waypoint."),
    item("separation", T6, "When only ADS-B is used in a non-radar environment, the horizontal minimum is:", [
        "5 NM within 60 NM of the ADS-B ground station, and 10 NM beyond 60 NM",
        "3 NM everywhere",
        "20 NM at all ranges",
        "The same as a 15-minute procedural gap",
    ], 0, "Radar uses 5 NM up to 60 NM from the radar head, 10 NM beyond that, and 3 NM from the radar head only where it is specifically authorised."),
    item("separation", T6, "With the Mach-number technique, turbojets on the same track, in level flight or climbing or descending, are separated by at least:", [
        "10 minutes, or the minimum that comes from the Mach difference on the routes where that is prescribed",
        "3 minutes in every case",
        "80 NM with no Mach condition",
        "1 minute after take-off",
    ], 0, "On same-direction tracks, 150 km (80 NM) RNAV distance with the Mach technique may be used instead of that 10-minute minimum."),
    item("separation", T6, "The performance-based longitudinal table in this chapter includes minima of:", [
        "50 NM and 30 NM on the same track when the RNP, RCP and RSP conditions for that row are met",
        "5 NM and 3 NM at every range",
        "15 minutes only, with no distance row",
        "A fixed 100 NM with no communication requirement",
    ], 0, "The rows also name reporting intervals. Crossing tracks can use the same table when the angle between the tracks is small enough for the rule."),
    item("separation", T6, "In this chapter, an RCP figure such as RCP 240 is:", [
        "A runway length in metres",
        "A time, in seconds, for an instruction to reach the aircraft and the acknowledgement to come back",
        "A wake category",
        "The number of nautical miles of radar separation",
    ], 1, "The examples given are RCP 10, 60, 120, 240 and 400. RSP 180, 240 and 400 are the surveillance times in the same part of the chapter."),
    item("separation", T6, "FMS or RNAV may be used to fly a conventional procedure when the flight manual allows it and:", [
        "The basic aid is switched off",
        "The procedure is monitored on the raw data of the basic aid, within the tolerances for that aid",
        "The aircraft is outside any ATS route",
        "No clearance is required",
    ], 1, "The authorisation has to be in the aircraft flight manual. The conventional aid remains the monitor."),
    item("separation", T6, "Essential traffic, in this chapter, is controlled traffic to which separation applies but which:", [
        "Is not, or will not be, separated by the appropriate minimum",
        "Has already landed",
        "Is flying outside the FIR",
        "Is separated by more than twice the minimum",
    ], 0, "Essential traffic information is passed to the controlled flights concerned whenever they are essential traffic to each other."),
    item("separation", T6, "A clearance to maintain own separation in VMC, in this chapter, is limited to:", [
        "Any class, at any level, at night",
        "Classes D and E, by day, at or below 10 000 ft, for a specified portion of the climb or descent",
        "Class A only",
        "The cruise, above FL290",
    ], 1, "The other pilot has to agree. Essential traffic information is passed, and an alternative instruction is given in case VMC cannot be kept."),
    item("separation", T6, "Same-track longitudinal separation of 15 minutes is the basic figure when navigation aids do not allow position and speed to be checked often. It is reduced to 10 minutes when:", [
        "Those aids do allow frequent determination of position and speed",
        "The aircraft are reciprocal",
        "One pilot is a student",
        "The flight is VFR in Class G",
    ], 0, "Crossing tracks at the same level use the same 15-minute and 10-minute pair. The 5-minute and 3-minute figures need the speed difference stated for those cases."),
    item("separation", T6, "Before GNSS lateral separation is used, the controller confirms that:", [
        "The aircraft is navigating using GNSS",
        "The transponder is on standby",
        "The pilot has cancelled IFR",
        "DME is unserviceable",
    ], 0, "Where strategic lateral offsets are authorised, the controller also confirms that an offset is not being applied. A pilot report of RAIM failure stops this separation."),
    item("separation", T6, "An aircraft may be cleared to a level another aircraft has just left when the second aircraft has reported vacating it, except when:", [
        "Severe turbulence is known, both aircraft are in the same holding pattern, or their performance could break the minimum",
        "The first aircraft is IFR",
        "The level is below FL100",
        "Both aircraft are on the same track more than 20 minutes apart",
    ], 0, "In those exception cases the clearance waits until the aircraft leaving the level reports at, or passing, another level that still has the required separation."),
    item("separation", T6, "Reciprocal tracks, for the longitudinal rules, are tracks whose angular difference is:", [
        "More than 135 degrees and less than 225 degrees",
        "Less than 45 degrees",
        "More than 315 degrees",
        "Exactly 90 degrees only",
    ], 0, "Same track is less than 45 degrees or more than 315 degrees. Crossing tracks are the intersecting tracks that are neither of those two."),
]

CH7_NEW = [
    item("sep-aerodrome", T7, "A departure clearance includes, when separation needs it:", [
        "Only the QNH",
        "Direction of take-off, the turn or heading, the level to keep, and the point or rate of a level change",
        "The passenger load and nothing else",
        "A clearance to land",
    ], 1, "Where a SID is published, the departing aircraft is normally cleared to follow that SID."),
    item("sep-aerodrome", T7, "One minute between departures is enough when the aircraft will fly tracks that:", [
        "Are the same for the next hour",
        "Diverge by at least 45 degrees immediately after take-off",
        "Cross at 10 degrees",
        "Are reciprocal on final",
    ], 1, "The divergence has to provide lateral separation straight after take-off. It is not the two-minute or five-minute case."),
    item("sep-aerodrome", T7, "Two minutes between departures on the same track applies when the preceding aircraft is:", [
        "40 kt or more faster than the one behind",
        "Slower than the one behind",
        "A helicopter on a different runway",
        "Still on the runway",
    ], 0, "Both aircraft have to intend to follow the same track. A climb through the preceding aircraft's level, with no vertical separation, is the five-minute case."),
    item("sep-aerodrome", T7, "Five minutes is required between departures on the same track while vertical separation does not exist if:", [
        "The following aircraft will climb through the level of the aircraft ahead",
        "Their tracks diverge by 45 degrees at once",
        "The leader is 40 kt faster and both stay level",
        "Both are making a visual approach",
    ], 0, "The five minutes has to be maintained or increased for as long as vertical separation is missing."),
    item("sep-aerodrome", T7, "While an arrival is on a full instrument approach, a departure may take off in any direction until the arrival:", [
        "Has started its procedure turn or the base turn onto final",
        "Is parked",
        "Files the flight plan",
        "Crosses the FIR boundary",
    ], 0, "After that turn has started, a take-off has to be at least 45 degrees off the reciprocal of the approach, and at least three minutes before the arrival is over the beginning of the instrument runway."),
    item("sep-aerodrome", T7, "On a straight-in approach, a departure in a direction at least 45 degrees off the reciprocal may take off until:", [
        "The arrival crosses a designated fix on the approach track, or until three minutes before the arrival is over the beginning of the instrument runway",
        "The arrival has landed and parked",
        "Fifteen minutes after the arrival's EOBT",
        "The tower closes",
    ], 0, "Any direction remains available until five minutes before the arrival is estimated over the instrument runway. The fix is set by the ATS authority after consulting operators."),
    item("sep-aerodrome", T7, "Near the aerodrome, the separation minima may be reduced when:", [
        "The aerodrome controller can see each aircraft continuously",
        "The pilots agree by text message after landing",
        "Visibility is below the circling minimum",
        "One aircraft is outside the FIR",
    ], 0, "A reduction is also allowed when each crew can see the other aircraft and reports that they can keep their own separation, or when the following crew reports the other aircraft in sight and that separation can be kept."),
    item("sep-aerodrome", T7, "A significant change in the take-off or climb-out area is passed to a departing aircraft:", [
        "Without delay, unless the aircraft is already known to have the information",
        "Only in the next ATIS letter",
        "After the aircraft has reached cruise",
        "Only if the pilot asks twice",
    ], 0, "The list includes surface wind, visibility, RVR, air temperature for a turbine-engine aircraft, thunderstorm or cumulonimbus, turbulence, wind shear, icing and severe mountain waves."),
    item("sep-aerodrome", T7, "Where STARs are established, an arriving aircraft is normally:", [
        "Cleared to follow the appropriate STAR, and told the expected approach and runway as early as possible",
        "Left to choose any runway",
        "Cleared for a visual approach with no further call",
        "Held at the FIR boundary with no time",
    ], 0, "After coordinating with approach, the area centre may clear the first arrival for the approach itself rather than to a holding fix."),
    item("sep-aerodrome", T7, "A visual approach, as defined in this chapter, is an IFR approach in which:", [
        "Part or all of the instrument procedure is not flown, and the approach is made by visual reference to the terrain",
        "The aircraft cancels IFR and joins the VFR circuit with no call",
        "Only an ILS is flown to minima",
        "The pilot ignores the runway",
    ], 0, "The pilot or the controller may start the request. Separation from other arriving and departing aircraft is still provided."),
    item("sep-aerodrome", T7, "The controller does not initiate a visual approach when:", [
        "There is reason to believe the crew does not know the aerodrome and the surrounding terrain",
        "The runway is the one in use",
        "The aircraft is IFR",
        "STARs are published",
    ], 0, "Traffic and the weather are considered before a visual approach is offered. Direct base or direct final needs a reasonable assurance that the visual approach and the landing can be finished."),
    item("sep-aerodrome", T7, "After a visual-approach clearance, terrain clearance is the responsibility of:", [
        "The pilot",
        "The controller alone, with no pilot duty",
        "The operator's dispatcher only",
        "The aircraft behind",
    ], 0, "The crew may ask for a visual approach when the runway is in sight and visual reference to the terrain can be kept, subject to the visibility and ceiling conditions in the chapter."),
    item("sep-aerodrome", T7, "For a crew request for a visual approach, ground visibility must not be below the higher of the non-precision minima or:", [
        "2 800 m for Category A and B aeroplanes",
        "800 m for every category",
        "5 km for Category A",
        "The take-off run available",
    ], 0, "Category C is 3 200 m and Category D is 3 600 m, again compared with the non-precision minima and the higher figure used. A runway with only a circling approach needs at least 5 km."),
    item("sep-aerodrome", T7, "A visual approach may be requested when the reported ceiling is:", [
        "At or above the level where the initial approach segment begins",
        "Below the circling MDA in every case",
        "Unknown",
        "Only given in flight levels",
    ], 0, "The alternative is the pilot reporting, at that level or during the procedure, that the weather should allow the visual approach and the landing to be completed."),
    item("sep-aerodrome", T7, "On a visual approach the pilot tells the controller at once if:", [
        "The weather gets worse and the terrain can no longer be kept in sight",
        "The ATIS letter changes by one",
        "The passenger list is updated",
        "Fuel is still above reserves",
    ], 0, "The same call is required if the crew cannot keep following the aircraft ahead, or if more spacing from that aircraft is needed."),
    item("sep-aerodrome", T7, "The approach control unit specifies the instrument approach. A crew that wants a different procedure:", [
        "May request it, and should be cleared for it when circumstances permit",
        "Must fly the first one named, with no request allowed",
        "Cancels IFR by changing the transponder only",
        "Holds for 30 minutes first",
    ], 0, "If the approach or the runway has to change from what was first stated, the crew is told without delay."),
    item("sep-aerodrome", T7, "Own separation in VMC near the aerodrome may be cleared when the aircraft asks, the other pilot agrees, the ATS authority allows it, and the flight is:", [
        "In Class D or E, by day, at or below 10 000 ft, on a stated part of the climb or descent",
        "In Class A at night",
        "Above FL290 in RVSM airspace",
        "On the ground",
    ], 0, "If VMC may not last, an alternative instruction is given. An IFR pilot who sees the weather failing tells ATC before entering IMC and follows that instruction."),
    item("sep-aerodrome", T7, "An expected approach time is worked out for an arrival that will be delayed by:", [
        "10 minutes or more",
        "1 minute",
        "Only more than 2 hours",
        "Any visual approach",
    ], 0, "It is passed as soon as practicable, preferably before the aircraft starts down from cruise. A revision goes out without delay if the time changes by 5 minutes or more."),
    item("sep-aerodrome", T7, "When a hold of 30 minutes or more is expected, the expected approach time is passed:", [
        "By the most expeditious means",
        "Only after landing",
        "In the next AIP amendment",
        "If the pilot files a written request",
    ], 0, "The holding fix that the time refers to is named as well, whenever the pilot would not otherwise know which fix is meant."),
    item("sep-aerodrome", T7, "Onward clearance time is:", [
        "The time an aircraft can expect to leave the holding fix at which it is being held",
        "The take-off time of the previous day",
        "The time the ATIS letter changes",
        "The time vertical separation becomes 2 000 ft",
    ], 0, "It is given as soon as practicable when the aircraft is held en route or at a fix that is not the initial approach fix. The crew is also told if more holding is expected at a later fix."),
    item("sep-aerodrome", T7, "A change in the serviceability of a visual or non-visual aid needed for take-off and climb is passed to a departure:", [
        "Without delay, unless the aircraft already has the information",
        "At the next scheduled met briefing only",
        "After the aircraft has left the FIR",
        "Only to the company office",
    ], 0, "The same prompt call covers aids needed for the approach and landing when an arrival has to be told."),
    item("sep-aerodrome", T7, "Information passed to an arrival, once it is on the approach frequency, includes as early as practicable:", [
        "The type of approach and the runway in use, plus the listed weather and any runway-surface warning",
        "Only the company parking stand",
        "The full flight-plan route of every other aircraft",
        "A new registration mark",
    ], 0, "Items the aircraft has already received are left out. A later change of approach or runway is passed without delay."),
    item("sep-aerodrome", T7, "Direct base or direct final may be given when:", [
        "There is reasonable assurance that the visual approach and the landing can be completed",
        "The ceiling is unknown and the runway is not in sight",
        "The aircraft is still in the cruise outside the FIR",
        "No separation from other traffic is required",
    ], 0, "A visual-approach clearance does not remove separation from other arriving and departing aircraft. The pilot still keeps terrain clearance."),
    item("sep-aerodrome", T7, "For a runway that has only a circling approach, a requested visual approach needs ground visibility of at least:", [
        "5 km",
        "800 m",
        "1 500 m",
        "The take-off distance",
    ], 0, "On other runways the test is the higher of the non-precision minima and 2 800 m, 3 200 m or 3 600 m by aircraft category."),
    item("sep-aerodrome", T7, "Category C and Category D aeroplanes, for a requested visual approach, use visibility figures of:", [
        "3 200 m and 3 600 m",
        "2 800 m and 2 800 m",
        "5 km and 8 km",
        "550 m and 300 m",
    ], 0, "Each figure is compared with the non-precision minima, and the higher one applies. Category A and B use 2 800 m in that comparison."),
    item("sep-aerodrome", T7, "The five-minute departure restriction against a straight-in arrival means no take-off:", [
        "In any direction inside the last five minutes before the arrival is estimated over the instrument runway",
        "At any time after the arrival files a flight plan",
        "Only when the tracks diverge by 45 degrees",
        "After the arrival has vacated the runway",
    ], 0, "A direction at least 45 degrees off the reciprocal can still be used until three minutes before that estimate, or until the arrival crosses the designated fix."),
    item("sep-aerodrome", T7, "Reduction of separation near the aerodrome because the following crew has the other aircraft in sight requires that crew to report:", [
        "That the other aircraft is in sight and that separation can be maintained",
        "Only the fuel remaining",
        "That they are ready for pushback",
        "A new destination",
    ], 0, "Another basis is that both crews can see each other and both report that they can keep their own separation, or that the aerodrome controller can see every aircraft the whole time."),
    item("sep-aerodrome", T7, "If an IFR flight cleared to keep its own separation finds that VMC will not last, the pilot:", [
        "Tells ATC before entering IMC and follows the alternative instruction",
        "Continues in cloud without a call",
        "Lands on any taxiway",
        "Cancels the flight plan by switching the transponder off",
    ], 0, "The clearance was only for a stated part of the climb or descent at or below 10 000 ft, in Class D or E, by day. Essential traffic information is still passed."),
    item("sep-aerodrome", T7, "A revised expected approach time is sent without delay when it differs from the time already passed by:", [
        "5 minutes or more",
        "30 seconds",
        "One hour exactly, and never sooner",
        "Only after the aircraft has landed",
    ], 0, "The first expected approach time is for a delay of 10 minutes or more. A hold expected to reach 30 minutes or more is passed by the quickest means."),
    item("sep-aerodrome", T7, "When an aircraft is held somewhere other than the initial approach fix, it is given:", [
        "An expected onward clearance time from that holding fix, as soon as practicable",
        "No time information",
        "A new nationality mark",
        "Clearance to climb in Class A with no call",
    ], 0, "Onward clearance time is the time the aircraft can expect to leave the fix where it is holding. Further holding at a later fix is also told to the crew."),
    item("sep-aerodrome", T7, "Significant weather that must be passed to a departure in the climb-out includes:", [
        "Wind shear, thunderstorm, moderate or severe icing, and severe mountain wave",
        "Only the destination ATIS of the next day",
        "The serial number of the certificate of registration",
        "A change of company logo",
    ], 0, "Surface wind, visibility, RVR and, for a turbine aircraft, air temperature are in the same list. The call is made without delay unless the aircraft already has it."),
    item("sep-aerodrome", T7, "The first arriving aircraft may be cleared by the area centre for the approach, rather than to a holding fix, when:", [
        "Approach control has been coordinated with",
        "The aircraft is still outside VHF range with no contact",
        "No runway is notified",
        "The crew refuses the STAR",
    ], 0, "Arrivals are otherwise normally cleared on the STAR where one is published, and they are told the approach type and the runway early."),
]

REPLACEMENTS = {
    "ats": list(zip(CH5_REMOVED, CH5_NEW)),
    "separation": list(zip(CH6_REMOVED, CH6_NEW)),
    "sep-aerodrome": list(zip(CH7_REMOVED, CH7_NEW)),
}
