"""Replacements for Air Regulations chapters 8, 9 and 10.

Kept questions already matched the chapter body. These replace the ones that did not.
Wording is original. Printed question pages were not used.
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


T8 = "Ch 8 · Aerodrome control"
T9 = "Ch 9 · ATS surveillance"
T10 = "Ch 10 · Aeronautical information services"

CH8_REMOVED = [
    "ICAO Annex 14 is mainly about:",
    "A runway declared distance TORA is:",
    "A taxiway is:",
    "Runway threshold markings show, among other things:",
    "Aerodrome Rescue and Fire Fighting (RFF) category is chosen from:",
    "A conditional clearance such as ‘behind the landing 737, line up’ is used only when:",
    "Stop-bar lights at a holding point, when lit red, mean:",
    "A conditional line-up, such as \"behind the landing Airbus, line up and wait behind\", may be accepted only if:",
    "A lit red stop bar at a runway holding point means:",
    "The runway-holding position is marked so that you stop:",
    "An intersection take-off:",
    "If you abandon the take-off you call:",
    "A missed-approach instruction from ATC is flown by:",
    "With radio failure, a steady green light to an aircraft in flight means:",
    "A steady green light to an aircraft on the ground means:",
    "A series of green flashes means:",
    "A steady red light means:",
    "A series of red flashes means:",
    "A series of white flashes to an aircraft on the ground means:",
    "You acknowledge tower light signals by:",
    "Before taxi, at an aerodrome that broadcasts ATIS, you:",
    "A pushback approval:",
    "A helicopter cleared to hover-taxi or air-taxi:",
    "Preventing a runway incursion on your own aircraft includes:",
    "If you are unsure whether your take-off clearance was for you, you:",
    "Runway-holding positions for Category II and III operations are:",
    "A red pyrotechnic, or a red flare, from the aerodrome means:",
    "Helicopters air-taxiing among parked aeroplanes:",
    "If the radio fails on the ground after you have been cleared to taxi, you:",
    "Sterile cockpit and a good lookout at the holding point matter because:",
    "An instruction \"hold position\" on the manoeuvring area means:",
]

CH9_REMOVED = [
    "If ATC says ‘stop squawk ident’ you should:",
    "Squawk 7700 is used for:",
    "‘Radar contact lost’ means you should:",
    "Primary surveillance radar (PSR) works by:",
    "Mode A provides:",
    "Mode C reports:",
    "Mode S improves on Mode A/C because it:",
    "\"Squawk ident\" asks you to:",
    "Code 7000 is:",
    "Squawk 7500 means:",
    "Squawk 7600 means:",
    "ADS-B In differs from ADS-B Out because In:",
    "A radar vector is an ATC heading. You comply:",
    "If radar service is terminated or radar contact is lost, you:",
    "A TCAS resolution advisory (RA):",
    "The special position identification (SPI) pulse is:",
    "Mode S extended squitter is:",
    "Enhanced Mode S surveillance (EHS) downlinks:",
    "A discrete Mode A code assigned by ATC:",
    "Radar vectoring for a visual approach ends with the pilot responsible for:",
    "A 24-bit Mode S address is:",
    "Conspicuity codes do not authorise you to:",
]

CH10_REMOVED = [
    "Pre-flight information should include, as a minimum idea:",
    "The Q line of a NOTAM carries:",
    "NOTAM series letters (A, B and so on):",
    "AIS and the meteorological service differ in that:",
    "A SIGMET is:",
    "A proper NOTAM check before flight covers:",
    "A NOTAM whose end time is marked EST:",
    "If your departure is delayed for a long time, the PIB should be:",
    "Volcanic ash can generate both:",
    "The scope in the NOTAM qualifiers tells a system:",
    "Who is responsible for obtaining the pre-flight aeronautical information?",
    "A NOTAM that is not yet effective:",
    "An integrated pre-flight briefing is expected to include:",
    "If a NOTAM and the AIP page disagree and the NOTAM is current, you:",
]

CH8_NEW = [
    item("adc", T8, "An aerodrome control tower issues clearances to prevent collisions between:", [
        "En-route aircraft in different FIRs only",
        "Circuit traffic, aircraft on the manoeuvring area, aircraft taking off and landing, and aircraft and vehicles or obstructions on that area",
        "Aircraft in Class A only",
        "Departures that are already above FL100",
    ], 1, "The watch is visual, and in low visibility it is backed up by an ATS surveillance system when one is available. Other aerodromes inside the same control zone are coordinated so the circuits do not conflict."),
    item("adc", T8, "The ground controller is normally responsible for:", [
        "Traffic on the manoeuvring area except the runways",
        "The approach sequence outside the zone",
        "Oceanic clearances",
        "Issuing the AIP",
    ], 0, "The aerodrome controller handles the runway and aircraft flying in the tower's area. Clearance delivery handles start-up and the ATC clearance for departing IFR flights. Simultaneous parallel runways can have one aerodrome controller each."),
    item("adc", T8, "The tower alerts the rescue and fire-fighting service when:", [
        "An accident has occurred on or near the aerodrome, safety may be impaired, the crew asks, or the tower considers it necessary",
        "The ATIS letter changes",
        "A VFR flight files a plan",
        "The QNH is below 1013 hPa",
    ], 0, "That alerting duty sits with the aerodrome control tower. It is separate from the later priority given to emergency vehicles on the ground."),
    item("adc", T8, "Before asking for start-up or push-back, the pilot confirms that:", [
        "The steps or aerobridge are removed and the doors are closed",
        "The aircraft is already lined up",
        "The landing clearance has been copied",
        "The transponder is on 7500",
    ], 0, "With the start-up request the pilot also gives the total number of persons on board, including the crew, and says the seat check is complete."),
    item("adc", T8, "The departure order is normally taken from:", [
        "The taxi sequence and the sequence at the holding point, unless a VIP movement or other traffic requires a change",
        "The order in the printed flight guide only",
        "Whichever aircraft calls last",
        "The aircraft with the highest passenger load",
    ], 0, "A second aircraft can expect delay if it pushes back beside another aircraft that is already pushing. Take-off can also wait while separation is built against traffic on the same track or an overflight at the requested level."),
    item("adc", T8, "An engine run-up on the runway in use:", [
        "Needs authorisation from aerodrome control",
        "Is always allowed at the holding point with no call",
        "Replaces the take-off clearance",
        "Is required before every landing",
    ], 0, "A run-up in the holding pan, or at a runway-holding position that is clear of the runway in use, may be made with aerodrome control's approval."),
    item("adc", T8, "To keep runway occupancy short, cockpit checks should be finished:", [
        "Before line-up, as far as possible, and the take-off run should be able to start as soon as the clearance is issued",
        "Only after the aircraft is rolling",
        "During the landing roll",
        "After the aircraft has vacated",
    ], 0, "A pilot who cannot do that tells ATC before taxi starts. A landing aircraft that vacates promptly lets the tower keep the minimum spacing on final."),
    item("adc", T8, "Cruise climb, and transonic or supersonic flight, in this chapter:", [
        "Cruise climb is not permitted in Indian FIRs, and transonic and supersonic flight are not permitted over Indian airspace",
        "Are the normal departure method",
        "Are allowed above FL290 only",
        "Replace the need for a take-off clearance",
    ], 0, "Both limits are stated with the take-off and landing procedures in the aerodrome-control chapter."),
    item("adc", T8, "Aircraft may taxi on the runway in use when it expedites traffic and:", [
        "It will not delay or risk any other aircraft",
        "The runway lights are off",
        "No clearance is required",
        "A landing aircraft is inside 1 NM",
    ], 0, "If the tower cannot see, visually or on surveillance, that a vacating or crossing aircraft is clear, the pilot reports vacated only when the whole aircraft is beyond the runway-holding position."),
    item("adc", T8, "Without prior permission from ATC, the pilot-in-command:", [
        "Shall not hold on the runway in use",
        "May stop on the runway to complete the checklist",
        "May line up while another aircraft is landing",
        "Need not tell ATC about a back-track",
    ], 0, "Only one aircraft is cleared to land on the runway in use at a time, except a military formation. A back-track for departure is notified before taxi begins."),
    item("adc", T8, "An aircraft shall not be held closer to the runway in use than:", [
        "The runway-holding position, and it shall not line up and hold while another aircraft is landing until that aircraft has passed the intended holding point",
        "The runway edge itself",
        "The apron",
        "The far end of the clearway",
    ], 0, "At the holding position shown for a runway of 900 m or more, the distance from the runway edge is 50 m. Where the runway is less than 900 m, that distance is 30 m."),
    item("adc", T8, "Before taxi for take-off, and except for items already received, the tower gives, in order:", [
        "Runway, surface wind and its variations, QNH and QFE when required or requested, air temperature for a turbine aircraft, visibility if below 10 km or the RVR, and the correct time",
        "Only the parking stand",
        "The destination alternate and nothing else",
        "A landing clearance",
    ], 0, "Before take-off the tower adds significant changes in wind, temperature and visibility or RVR, and significant weather in the take-off and climb-out, unless the aircraft already has it."),
    item("adc", T8, "Before an aircraft enters the circuit or starts the approach, the tower gives:", [
        "The runway, the surface wind and significant variations, and the QNH, plus the QFE when that is the local practice or the pilot asks",
        "Only the en-route NOTAMs",
        "A new squawk and no weather",
        "The FIR boundary estimate",
    ], 0, "Items the aircraft has already received are left out. Essential local traffic is then any aircraft, vehicle or person on or near the manoeuvring area, or traffic near the aerodrome, that may be a hazard."),
    item("adc", T8, "If the tower sees an obstruction on the runway after a take-off or landing clearance:", [
        "The aircraft is told what it is and where it is; a take-off that has not started to roll is cancelled; a landing aircraft is told to go around",
        "The clearance is left in force and the obstruction is ignored",
        "Only the next aircraft is told, after landing",
        "The runway lights are switched off with no radio call",
    ], 0, "The obstructions named include a runway incursion by an aircraft or a vehicle, and animals or flocks of birds."),
    item("adc", T8, "A pilot who is unsure of the aircraft's position on the manoeuvring area:", [
        "Stops at once and tells ATS, including the last known position",
        "Continues to the nearest runway",
        "Shuts the radio off",
        "Takes off to resolve the doubt",
    ], 0, "If the pilot can tell that the aircraft is on a runway, the call still goes at once. The aircraft then vacates onto a suitable taxiway as quickly as possible, unless ATS says otherwise, and stops."),
    item("adc", T8, "A vehicle driver who is unsure of position on the manoeuvring area:", [
        "Tells ATS, including the last known position, vacates to a safe distance unless told otherwise, and then stops",
        "Drives onto the runway to be seen",
        "Waits for the next ATIS",
        "Follows the nearest aircraft",
    ], 0, "If the tower learns that an aircraft or a vehicle is lost, it acts at once to protect other traffic and to help that aircraft or vehicle find its position."),
    item("adc", T8, "When the pilot-in-command is responsible for wake-turbulence avoidance, the tower:", [
        "Advises the aircraft of the expected wake hazard, as far as practicable",
        "Says nothing about wake",
        "Cancels every landing behind a light aircraft",
        "Issues a lower QNH instead",
    ], 0, "Where wake-turbulence separation minima apply, the controller applies those minima. The advice covers the case in which avoidance is left with the pilot."),
    item("adc", T8, "Information on the movement area that is passed to arriving and departing aircraft includes:", [
        "Work on or beside the movement area, a rough surface, snow, slush, ice, water or chemicals, snow banks, parked aircraft, and failure of visual aids or of the power supply",
        "Only the company schedule",
        "The passenger manifest",
        "The next AIRAC date and nothing else",
    ], 0, "The same list covers other temporary hazards. It is passed to both arrivals and departures."),
    item("adc", T8, "While low-visibility procedures are in force, persons and vehicles on the manoeuvring area:", [
        "Are kept to the essential minimum, and the ILS sensitive area is protected during Category II or III operations",
        "May move freely across the localiser",
        "Are cleared onto the runway with no restriction",
        "Replace the need for a follow-me",
    ], 0, "Vehicles also stay a safe distance from aircraft that are taxiing. Emergency vehicles going to an aircraft in distress have priority over all other surface traffic."),
    item("adc", T8, "Flashing runway or taxiway lights mean:", [
        "Vacate the runway or taxiway and watch the tower for a light signal",
        "Cleared for take-off",
        "Line up and hold",
        "The aerodrome is closed for the day",
    ], 0, "That signal is used in an emergency, or when the ordinary signals have not been seen, on a runway or taxiway that has a lighting system."),
    item("adc", T8, "First in the tower's order of priority is:", [
        "An aircraft compelled to land without delay, for example with an engine failure, a serious fuel shortage, or a total communications failure",
        "A training circuit that has been booked",
        "The aircraft that filed first",
        "A departure that is ready at the holding point",
    ], 0, "Later in the same list come a live scramble, a medical flight, a VVIP flight, a search-and-rescue flight, and an aircraft diverting to this aerodrome because of weather or other conditions at its destination."),
    item("adc", T8, "VFR flights on and near the aerodrome may be suspended by:", [
        "The approach unit or the ACC, the aerodrome tower, or the appropriate ATS authority",
        "Only the operator's dispatcher",
        "Any pilot in the circuit",
        "The met office alone",
    ], 0, "The tower then holds VFR departures, recalls local VFR flights or obtains approval for special VFR, tells approach or the ACC, and tells operators the reason when that is necessary or they ask."),
    item("adc", T8, "A clearance to enter the traffic circuit is used when:", [
        "The aircraft should follow the circuit, but the traffic does not yet allow a landing clearance",
        "The aircraft is still in the cruise outside the FIR",
        "Take-off clearance has just been issued",
        "The runway is closed",
    ], 0, "The aircraft may be told to join at any point in the circuit. An aircraft on an instrument approach is normally cleared to land straight in, unless it has to manoeuvre visually onto the landing runway."),
    item("adc", T8, "An aircraft landing, or in the final stages of an approach to land, normally has priority over:", [
        "An aircraft about to depart from the same runway or from an intersecting runway",
        "An aircraft that has declared a fuel emergency",
        "Every vehicle on the apron",
        "A flight already on the runway and rolling",
    ], 0, "Departures are normally cleared in the order in which they are ready, with changes allowed so that the largest number of departures is achieved with the least average delay."),
    item("adc", T8, "A departing aircraft is not normally allowed to start the take-off until:", [
        "Preceding landing aircraft are clear of the runway in use",
        "The next arrival is on a 10-mile final",
        "The ATIS is more than an hour old",
        "The aircraft has back-tracked without telling ATC",
    ], 0, "Take-off clearance itself is issued when there is reasonable assurance the separation will exist as the take-off begins, and it includes the runway designator."),
    item("adc", T8, "An immediate take-off clearance may be issued before the aircraft enters the runway. If the pilot accepts it:", [
        "The aircraft taxies onto the runway and takes off in one continuous movement",
        "The aircraft lines up and waits for a second clearance",
        "The landing clearance is cancelled",
        "The aircraft holds at the category II point",
    ], 0, "The ordinary take-off clearance is given when the aircraft is ready, at or approaching the departure runway, and the traffic allows it."),
    item("adc", T8, "A landing aircraft is not normally allowed to cross the threshold until:", [
        "The preceding departure has crossed the end of the runway or has started a turn, or preceding landing aircraft are clear",
        "The departure is still on the runway",
        "Five arrivals are on the runway together",
        "The tower has issued only a taxi clearance",
    ], 0, "A landing clearance needs reasonable assurance that separation will exist at the threshold, and it is not issued until a preceding landing aircraft has crossed the threshold. The clearance includes the runway designator."),
    item("adc", T8, "Aeronautical ground lights are operated:", [
        "From sunset to sunrise, and also from sunrise to sunset when the visibility is 5 000 m or less in India",
        "Only when the visibility is below 800 m",
        "Never by day",
        "Only for en-route navigation",
    ], 0, "They are also put on when a pilot asks, or at any other time the weather makes them desirable for safety. A visual approach slope indicator is on by day and by night whenever its runway is in use, whatever the visibility."),
    item("adc", T8, "Lights that are not needed for en-route navigation may be switched off when there is no operation, provided they can be:", [
        "Brought on at least one hour before the expected arrival",
        "Left off until the aircraft is on short final",
        "Replaced by a landing clearance",
        "Used only after the aircraft has landed",
    ], 0, "Runway lighting itself stays off when that runway is not being used for landing or take-off, except for inspection or maintenance. Where there is no ATC or no central light control, one runway stays lit for at least 15 minutes after take-off."),
    item("adc", T8, "Low-level wind shear, as described here, is a sustained change in wind velocity along the flight path from the surface to about:", [
        "1 500 ft",
        "FL290",
        "10 ft",
        "The tropopause",
    ], 0, "It changes faster than the aircraft can accelerate or decelerate. A pilot report is passed to later arrivals and departures until the condition is confirmed gone, or it is on the ATIS and the crew reports that ATIS designator. The report also goes to the met office."),
    item("adc", T8, "A hot spot is:", [
        "A place on the movement area that the aerodrome operator designates when necessary, and that is charted in the way Annex 4 requires",
        "The touchdown zone only",
        "A temporary NOTAM series",
        "The point where wake turbulence stops",
    ], 0, "The friction terms in the same part of the chapter come from compacted snow and ice and are not absolute values for every surface. When a runway is described in thirds, the first part is the first third seen in the landing direction."),
]

CH9_NEW = [
    item("surveillance", T9, "An ATS surveillance system, in this chapter, means:", [
        "ADS-B, primary radar, secondary radar, or a comparable ground system that can identify an aircraft",
        "A VHF direction finder only",
        "The flight plan address",
        "A lighted stop bar",
    ], 0, "Primary radar is used where the other surveillance systems alone would not meet the air traffic service requirement."),
    item("surveillance", T9, "SSR, including monopulse or Mode S, or MLAT, may be used alone for separation when:", [
        "Transponder carriage is mandatory in the area, and identification is established and maintained",
        "No aircraft has a transponder",
        "The flight is outside any FIR",
        "The radar is switched off",
    ], 0, "SSR information may also be used alone when identification is kept with discrete SSR codes. An aircraft with no transponder, or with a failed one, is separated by non-radar minima."),
    item("surveillance", T9, "ADS-C differs from ADS-B because ADS-C:", [
        "Sends position, altitude, speed, intent and meteorological data to a specific ATS unit or operator facility under a contract",
        "Is another name for primary radar",
        "Is broadcast to every aircraft with no contract",
        "Replaces the need for any radio",
    ], 0, "The contract sets what is sent and when. The aircraft can also send an ADS-C emergency report to an ATS unit that holds a contract with it."),
    item("surveillance", T9, "Radar headings given to an aircraft are:", [
        "Magnetic headings only",
        "True headings only",
        "Grid headings",
        "Left to the pilot to choose",
    ], 0, "Radar procedures are used in preference to non-radar procedures when the unit or the aircraft gains an operational advantage."),
    item("surveillance", T9, "The three radar services in this chapter are:", [
        "Radar control in controlled airspace, radar advisory in Class F, and radar flight information for an identified aircraft anywhere in the FIR",
        "Only a tower service",
        "Advisory in Class A and control in Class G",
        "A service that needs no radio",
    ], 0, "Each of those services needs direct two-way communication. Radar separation may still be applied between two identified aircraft when only one of them is in communication with the radar unit."),
    item("surveillance", T9, "Radar is used, among other purposes, to:", [
        "Improve the use of the airspace, reduce delays, vector departures and arrivals, and resolve conflicts",
        "Issue a certificate of registration",
        "Replace the flight plan",
        "Close a danger area with no NOTAM",
    ], 0, "It is also used to help navigation, to keep the flow going when an aircraft has a communication failure inside surveillance cover, and to see when an aircraft leaves its cleared route."),
    item("surveillance", T9, "In approach control, surveillance radar is used to:", [
        "Sequence traffic, vector an aircraft onto an interpreted approach aid, and fly a surveillance radar approach",
        "Issue start-up only",
        "Replace the aerodrome chart",
        "Measure the runway friction",
    ], 0, "For the tower, surveillance radar is an approach-monitor aid. Surface movement radar is used for traffic on the movement area."),
    item("surveillance", T9, "If a transponder that must be carried fails in flight, the aircraft:", [
        "Is normally allowed to continue to the next landing",
        "Must land at the nearest field in every case, with no ATC call",
        "Is given a new registration mark",
        "Switches to primary radar as if it were a transponder",
    ], 0, "If the failure is found before departure, ATC may specifically authorise the flight without a serviceable transponder when the request is in the flight plan."),
    item("surveillance", T9, "If identification is lost after a surveillance service has started:", [
        "The pilot is told, and separation goes back to non-surveillance minima",
        "The aircraft is assumed identified for the rest of the flight",
        "The squawk is changed to 7500",
        "The clearance is cancelled with no call",
    ], 0, "Identification is established before the service is given, and the pilot is told that it has been established."),
    item("surveillance", T9, "An aircraft may be identified on ADS-B by:", [
        "Recognising the aircraft identification in the ADS-B label, by transfer, or by watching it comply with TRANSMIT ADS-B IDENT",
        "A paper flight plan alone, with the display ignored",
        "The parking stand number",
        "The ATIS letter",
    ], 0, "SSR or MLAT identification can use the label, a verified discrete code, a Mode S identification, a transfer, a code change, or a squawk IDENT."),
    item("surveillance", T9, "A departing aircraft may be identified by correlating the radar return with the departure, provided this is done:", [
        "Within 1 NM of the end of the runway used",
        "Anywhere in the next FIR",
        "Only after the aircraft has landed",
        "Without looking at the display",
    ], 0, "The controller takes care not to confuse it with an aircraft holding overhead, overflying, or making a missed approach on an adjacent runway."),
    item("surveillance", T9, "A turn used to identify an aircraft on primary radar is a heading change of:", [
        "30 degrees or more, and only one radar return may match that turn",
        "5 degrees, with several returns matching",
        "Any amount, including a turn that leaves radar cover",
        "A change of squawk only",
    ], 0, "The turn must not take the aircraft outside radar cover or off the situation display. The same method can correlate the return with a manoeuvre the aircraft says it is already making."),
    item("surveillance", T9, "Procedural separation is applied when:", [
        "Surveillance fails, the aircraft is outside surveillance cover, or it is leaving that cover or entering the next FIR and surveillance is not transferred",
        "The aircraft has just been identified and is inside cover",
        "Both aircraft are on the same final inside 10 NM with radar working",
        "The pilot reports the ATIS letter",
    ], 0, "Surveillance separation is used only between identified aircraft, and only while there is reasonable assurance the identification will be kept. The Indian distance figures are the ones in the separation chapter."),
    item("surveillance", T9, "Unless a different minimum is prescribed, the ICAO horizontal surveillance minimum is:", [
        "9.3 km (5.0 NM), and it is not reduced below 5.6 km (3.0 NM), or below 4.6 km (2.5 NM) on the same final within 18.5 km (10 NM) of the threshold",
        "20 NM in every case",
        "1 NM on a reciprocal track",
        "15 minutes",
    ], 0, "The 3.0 NM reduction needs the radar, ADS-B or MLAT capability at that place. The 2.5 NM reduction is between succeeding aircraft established on the same final approach track, and only when the other conditions allow it."),
    item("surveillance", T9, "Below 10 000 ft, the speed control in this chapter is:", [
        "Not above 250 kt IAS, and an arrival within 15 NM of the aerodrome VOR/DME is not above 220 kt IAS",
        "Not above 150 kt at every level",
        "Mach 0.90 below FL100",
        "No limit unless the pilot asks",
    ], 0, "ATC may add further limits. When traffic allows, speed control is suspended with the phrase 'No speed restriction'."),
    item("surveillance", T9, "An arrival's surveillance service ends automatically when:", [
        "It is told to contact the tower, and it is given its position from touchdown before that change",
        "It files the flight plan",
        "It selects code 2000",
        "It leaves the stand",
    ], 0, "If the service is interrupted or ended for any other reason, an aircraft that was told it was receiving the service is told at once."),
    item("surveillance", T9, "Inside the Chennai, Delhi, Guwahati, Kolkata and Mumbai FIRs, a serviceable transponder is operated:", [
        "Throughout the flight, whether or not the aircraft is in airspace where SSR is used for ATS",
        "Only above FL290",
        "Only on the ground",
        "Only after the tower asks for IDENT",
    ], 0, "On the ground it is not operated, so that it does not clutter the display, except while entering the runway for take-off or until the runway has been vacated after landing."),
    item("surveillance", T9, "An aircraft that has not been assigned an SSR code, before it enters those Indian FIRs, squawks:", [
        "2000, and keeps that code until told otherwise",
        "7000",
        "7500",
        "0000 and standby",
    ], 0, "A departure from an aerodrome in those FIRs is given a code and keeps it until instructed otherwise. An international flight keeps the code it is already squawking. A domestic flight uses the last code it was given."),
    item("surveillance", T9, "Pressure-altitude read from Mode C or ADS-B is treated as accurate when it is within:", [
        "±200 ft in RVSM airspace and ±300 ft elsewhere, and the criterion is not set tighter than ±200 ft",
        "±1 000 ft in every case",
        "±50 ft, including geometric height",
        "Within ±500 ft in RVSM airspace",
    ], 0, "Geometric height is not used for separation. On first contact with a radar unit the pilot reports the level being maintained or passed, so the readout can be checked."),
    item("surveillance", T9, "If the Mode C or ADS-B level stays outside tolerance after the pilot has checked the pressure setting and confirmed the level, ATC may say:", [
        "STOP SQUAWK CHARLIE, WRONG INDICATION, or the equivalent stop for ADS-B altitude",
        "Squawk 7500",
        "Climb to FL600",
        "Cancel the flight plan by switching the radio off",
    ], 0, "While the readout is inside tolerance the pilot is not told that the check was made. The comparison is with the level the pilot reports on the radio."),
    item("surveillance", T9, "MLAT locates an aircraft from:", [
        "The time difference of arrival of its Mode A, C or S, military IFF, or ADS-B replies at several ground stations",
        "A single VOR radial",
        "The aircraft registration painted on the wing",
        "A barometric altimeter with no radio reply",
    ], 0, "It needs no extra equipment on the aircraft beyond those transponder replies. The stations are placed around the airport, and the small differences in arrival time give the position."),
    item("surveillance", T9, "Before surveillance separation is used, identification must be:", [
        "Established, and there must be reasonable assurance it will be maintained",
        "Optional if the aircraft is IFR",
        "Done only after landing",
        "Replaced by a verbal estimate with the radar switched off",
    ], 0, "Position symbols may be a PSR, SSR, ADS-B or MLAT symbol, a combined symbol, a PSR blip, or an SSR response."),
]

CH10_NEW = [
    item("ais", T10, "The object of the aeronautical information service is to ensure the flow of aeronautical data and information needed for:", [
        "The safety, regularity, economy and efficiency of the global air traffic management system",
        "Issuing pilot licences",
        "Separating aircraft by radar",
        "Setting the QNH",
    ], 0, "The standardised products named with that aim are the AIP, AIP amendments, AIP supplements, AICs, NOTAM and aeronautical charts."),
    item("ais", T10, "In India, the aeronautical information service, other than AICs, is provided by:", [
        "The Airports Authority of India, while AICs are published by the DGCA",
        "The met office alone",
        "Each operator for its own fleet",
        "ICAO headquarters for every Indian aerodrome",
    ], 0, "AIS headquarters is at Safdarjung Airport, New Delhi. International NOTAM offices are at Mumbai, Kolkata, Delhi and Chennai."),
    item("ais", T10, "A NOTAM is not issued for:", [
        "Routine maintenance on an apron or taxiway that does not affect the safe movement of aircraft",
        "A runway closure",
        "A navaid that is out of service",
        "Activation of a danger area",
    ], 0, "The same list includes temporary obstacles that do not affect safety, a partial lighting failure that does not affect operations, and parachuting in uncontrolled airspace under VFR at a promulgated site or inside a danger or prohibited area."),
    item("ais", T10, "Activation of an established danger, restricted or prohibited area, other than an emergency, requires at least:", [
        "Seven days' notice",
        "One hour's notice in every case",
        "No notice if the area is already charted",
        "A new AIP printed the same day",
    ], 0, "Where it is possible, at least 24 hours' notice is desirable. A NOTAM about an unserviceable aid or communication service gives an estimate of how long it will be out, or when service is expected back."),
    item("ais", T10, "Each NOTAM deals with:", [
        "One subject and one condition of that subject, and is numbered with a series letter, four digits, a stroke and the two-digit year",
        "Every change in the AIP for the month",
        "Only volcanic ash",
        "A pilot's licence number",
    ], 0, "A checklist of valid NOTAM is issued at least monthly. It also points to the latest AIP amendments, AIP supplements and the internationally distributed AICs."),
    item("ais", T10, "After an AIRAC effective date, the information is not changed again for at least 28 days unless:", [
        "The change is temporary and will not last for that whole period",
        "A pilot prefers the old procedure",
        "The ATIS letter changes",
        "The aircraft is below 10 000 ft",
    ], 0, "The common effective dates are 28 days apart, including 29 January 1996. Paper copies are sent at least 42 days ahead so that they reach users at least 28 days ahead. A major change should go out at least 56 days ahead."),
    item("ais", T10, "AIP Supplement pages are:", [
        "Coloured so they stand out, preferably yellow, and kept as the first item in the AIP part while any of the content is still valid",
        "Destroyed as soon as they are read",
        "Printed only in the AIP amendment colour and filed at the back",
        "Issued without a serial number",
    ], 0, "A supplement that replaces a NOTAM quotes that NOTAM's number. If the supplement is wrong, or its validity changes, a new supplement is published. A checklist of valid supplements comes out at least monthly."),
    item("ais", T10, "India's NOTAM series A contains:", [
        "Changes or unserviceabilities expected to last more than two hours, at places of direct importance to international operations, and it gets general international distribution",
        "Only domestic military airfields",
        "Information lasting less than 30 minutes at a local stand",
        "The monthly met summary",
    ], 0, "Series B is more than 30 minutes but less than two hours, sent only to adjacent stations. Series C is for places used by domestic flights and is not given a separate Series A international distribution."),
    item("ais", T10, "NOTAM series D and series G are:", [
        "Series D is military airfields used by civil flights, issued by Air Headquarters on a VVO broadcast; series G is general lasting information",
        "Both used only for snow reports",
        "The same series under two letters",
        "Reserved for AIC text",
    ], 0, "Each series starts again at 0001 at 0000 UTC on 1 January. A checklist of NOTAM current on the first of the month goes out on the AFTN, and a full summary is prepared once a year on 1 January."),
    item("ais", T10, "Pre-flight information at an international aerodrome includes:", [
        "The relevant parts of the Integrated Aeronautical Information Package, and maps and charts",
        "Only the passenger load sheet",
        "A new certificate of airworthiness",
        "The tower's light-signal table and nothing else",
    ], 0, "It may be limited to national publications and those of adjacent States if a complete library exists centrally and the aerodrome AIS unit can speak to that library directly. Current NOTAM and other urgent items are given in a plain-language PIB."),
    item("ais", T10, "After flight, a pilot reports without delay:", [
        "A visual or non-visual aid, or any other essential facility, that was unserviceable, and birds or wildlife that could hazard aircraft",
        "Only the block time",
        "The ATIS letter that was copied",
        "A request for a different squawk",
    ], 0, "The report goes to the authority responsible for that facility so the information can be distributed. The same prompt report covers wildlife on or around the airport."),
    item("ais", T10, "The digital data sets named in this chapter are:", [
        "The AIP data set, terrain, obstacles, aerodrome mapping, and instrument flight procedures",
        "Only a scanned NOTAM",
        "Passenger lists and load sheets",
        "Radar recordings",
    ], 0, "An electronic AIP should let the user display the AIP, the amendment, the supplement and the AIC on a screen and print them. NOTAM offices are connected to the AFS so that the messages can be printed."),
    item("ais", T10, "If no AIP amendment is published on the scheduled date:", [
        "A NIL notification is sent out in the monthly plain-language list of valid NOTAM",
        "The AIP is withdrawn",
        "Every NOTAM is cancelled",
        "AIRAC dates move to every 7 days",
    ], 0, "Permanent changes are AIP amendments with consecutive numbers, and each AIRAC amendment page shows its effective date. In India the printed amendment is by replacement pages, once a year, in April."),
    item("ais", T10, "An AIC is also originated to give:", [
        "A long-term forecast of a major change in legislation, regulations, procedures or facilities, or an explanation of a technical, legislative or administrative matter",
        "A short-notice runway closure",
        "The hourly weather",
        "A radar heading",
    ], 0, "That is in addition to information that does not belong in the AIP and does not need a NOTAM. AICs are printed, numbered by the calendar year, and a checklist of those still in force is issued at least once a year."),
]
