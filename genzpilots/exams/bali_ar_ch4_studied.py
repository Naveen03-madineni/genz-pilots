"""Original Ch 4 questions written after reading the rules-of-the-air chapter.

Wording is original. The chapter's printed question pages are not copied.
Damaged table figures are not used. Each item was checked against a readable sentence.
"""


def aq(q, options, answer, explain):
    return {
        "chapter": "rules-air",
        "chapter_title": "Ch 4 · Rules of the air",
        "q": q,
        "options": options,
        "answer": answer,
        "explain": explain,
        "syllabus_objective": "Ch 4 rules of the air, checked against the 16th-edition text",
        "source_note": (
            "Original Genz Pilots item. Written after studying the rules of the air chapter. "
            "Not a printed question from that book."
        ),
        "joshi_topic": "Bali 16th ed. Ch 4 rules of the air",
    }


BALI_AR_CH4_STUDIED = [
    aq(
        "The pilot-in-command is responsible for operating the aircraft under the rules of the air:",
        [
            "Only while that pilot is the one manipulating the controls",
            "Whether or not that pilot is manipulating the controls, and may depart from the rules only when absolutely necessary for safety",
            "Only inside controlled airspace",
            "Only after ATC repeats the rule",
        ],
        1,
        "Responsibility does not depend on who has a hand on the controls. A departure is allowed only when it is absolutely necessary in the interests of safety. The pilot-in-command also has final authority as to the disposition of the aircraft while in command.",
    ),
    aq(
        "Before a flight away from the vicinity of an aerodrome, and before every IFR flight, pre-flight action includes:",
        [
            "A careful study of current weather reports and forecasts, fuel requirements, and an alternative if the flight cannot be completed as planned",
            "Only the destination ATIS",
            "A formation briefing",
            "Nothing, if a flight plan was filed yesterday",
        ],
        0,
        "The pilot-in-command must become familiar with all available information appropriate to the flight. For flights away from an aerodrome, and for all IFR flights, that study covers weather, fuel and an alternative course of action.",
    ),
    aq(
        "An aircraft shall not be flown over a congested city, town, settlement or open-air assembly, except for take-off or landing or with Director General permission, unless:",
        [
            "The height allows an emergency landing without undue hazard to persons or property on the surface",
            "It is above FL100 in every case",
            "The passengers agree",
            "It is a VFR flight",
        ],
        0,
        "The rule is about being able to land in an emergency without undue hazard. The Director General may, by a written order, permit aerial spraying, crop dusting or mining exploration at or above a height stated in that order.",
    ),
    aq(
        "Towing of one aircraft by another aircraft, in the Indian rule in this chapter, is:",
        [
            "Not permitted",
            "Permitted for any private flight",
            "Permitted inside a control zone only",
            "Required before every ferry flight",
        ],
        0,
        "The chapter states that towing of aircraft is not permitted in India. An object other than an aircraft may be towed only as the Director General prescribes, and with the relevant ATS information, advice or clearance.",
    ),
    aq(
        "Aerobatics must be finished at not less than 600 metres above the ground, and they are not to be flown:",
        [
            "Over a city, town, village or populous area, or within 2 NM of an aerodrome perimeter unless higher than 1 800 metres (6 000 ft)",
            "Anywhere outside controlled airspace",
            "Only above FL200",
            "With seat belts fastened",
        ],
        0,
        "Passengers must have consented, and each person must be secured by a safety belt. The pilot is licensed, or a trainee is accompanied by a licensed instructor. Aerobatics also must not be a hazard to other air traffic.",
    ),
    aq(
        "Civil aircraft flown in formation in India are:",
        [
            "Not permitted",
            "Permitted whenever the pilots agree on the radio",
            "Permitted inside Class G with no limit",
            "Required on every navigation exercise",
        ],
        0,
        "The chapter states that no civil aircraft shall be flown in formation in India. It then records the Annex 2 conditions, including pre-arrangement, but the Indian rule stated here is that civil formation flying is not permitted.",
    ),
    aq(
        "When two aircraft approach head-on and there is danger of collision:",
        [
            "Each alters heading to the right",
            "Each alters heading to the left",
            "The faster aircraft climbs",
            "Both maintain heading",
        ],
        0,
        "Each turns right. The aircraft that has the right of way maintains heading and speed. An aircraft required to keep out of the way does not pass over, under or in front of the other unless it passes well clear and takes account of wake turbulence.",
    ),
    aq(
        "When two aircraft converge at about the same level, the one that gives way is normally:",
        [
            "The aircraft that has the other on its right",
            "The aircraft that has the other on its left",
            "Always the glider",
            "Always the balloon",
        ],
        0,
        "Power-driven heavier-than-air aircraft still give way to airships, gliders and balloons. Airships give way to gliders and balloons. Gliders give way to balloons. Power-driven aircraft give way to an aircraft seen to be towing another aircraft or an object.",
    ),
    aq(
        "An overtaking aircraft approaches from the rear on a line forming an angle of less than 70 degrees. It keeps out of the way by:",
        [
            "Altering heading to the right, and it remains the overtaking aircraft until it is entirely past and clear",
            "Altering heading to the left and then climbing",
            "Calling the other aircraft and holding speed",
            "Passing under the other aircraft",
        ],
        0,
        "The aircraft being overtaken has the right of way. At night the overtaking aircraft is in a position where it cannot see either of the other aircraft's navigation lights. Climbing, descending or level flight does not remove the duty.",
    ),
    aq(
        "An aircraft taxiing on the manoeuvring area gives way to an aircraft taking off, and at a lit stop bar it:",
        [
            "Stops and holds, and continues only when the lights are switched off",
            "Crosses if no aircraft is visible",
            "Crosses after flashing the landing light",
            "Ignores the bar once taxi clearance was issued earlier",
        ],
        0,
        "It also stops and holds at every runway-holding position unless the aerodrome control tower authorises otherwise. Two aircraft taxiing head-on each stop or, where practicable, alter course to the right.",
    ),
    aq(
        "From sunset to sunrise, or in any other period the Director General prescribes, an aircraft in flight displays:",
        [
            "Anti-collision lights and navigation lights",
            "Landing lights only",
            "No lights, to avoid dazzle",
            "A red flare",
        ],
        0,
        "Other lights must not be likely to be mistaken for those lights. If anti-collision lights are fitted, they are also displayed outside that period, both in flight and when operating on the movement area. A pilot may switch off or reduce flashing lights that adversely affect duties or dazzle an outside observer.",
    ),
    aq(
        "Simulated instrument flight is allowed only when:",
        [
            "Fully functioning dual controls are installed and a qualified pilot occupies a control seat as safety pilot",
            "The student is alone and the autopilot is on",
            "The flight is outside Indian airspace",
            "ATC issues a formation clearance",
        ],
        0,
        "The safety pilot needs adequate vision forward and to each side. If that vision is not enough, a competent observer in communication with the safety pilot occupies a position that supplements it.",
    ),
    aq(
        "On or near an aerodrome, unless instructed otherwise, turns when approaching to land and after take-off are made:",
        [
            "To the left, and take-off and landing are made into wind unless safety, the runway or ATC makes another direction preferable",
            "To the right at every aerodrome",
            "Only after crossing the upwind end",
            "Away from the wind in every case",
        ],
        0,
        "The pilot also watches other traffic and conforms to or avoids the pattern. This applies whether or not the aircraft is inside an aerodrome traffic zone. If the tower is operating, the pilot keeps a listening watch, or watches for visual signals, and gets radio or visual authorisation before taxi, landing or take-off.",
    ),
    aq(
        "A flight plan for an intended flight is submitted at least 3 hours before EOBT, and not earlier than:",
        [
            "120 hours before EOBT",
            "30 minutes before EOBT",
            "24 hours before EOBT for every aeroplane",
            "The time of departure",
        ],
        0,
        "The readable rule is at least 180 minutes before estimated off-block time, and not earlier than 120 hours. A remotely piloted aircraft flight plan is submitted at least 24 hours before estimated time of departure. A delay of 15 minutes or more is notified to ATC.",
    ),
    aq(
        "If the fuel endurance or the total number of persons on board, as given before departure, is wrong at the time of departure, that is:",
        [
            "A significant change to the flight plan and must be reported",
            "Ignored once the flight plan is accepted",
            "Reported only after landing",
            "A reason to cancel the registration",
        ],
        0,
        "Changes to an IFR flight plan, or to a VFR flight operated as a controlled flight, are reported as soon as practicable. For other VFR flights, significant changes are also reported as soon as practicable.",
    ),
    aq(
        "Co-ordinated Universal Time is used in hours and minutes of the 24-hour day. Air traffic services clocks are kept within:",
        [
            "Plus or minus 30 seconds of UTC",
            "Plus or minus 5 minutes of UTC",
            "One hour of local time",
            "The aerodrome sunrise table",
        ],
        0,
        "A time check is obtained before a controlled flight and at other times when needed. Where time is used in data-link communications, it is accurate to within 1 second of UTC.",
    ),
    aq(
        "A controlled flight that deviates from track must:",
        [
            "Adjust heading forthwith to regain track as soon as practicable",
            "Wait for the next FIR boundary before turning",
            "Climb 1 000 ft and continue",
            "Cancel the flight plan",
        ],
        0,
        "A deviation from an ATC-assigned Mach number or indicated airspeed is reported to the ATS unit immediately. If the sustained Mach number or true airspeed varies from the current flight plan by 0.02 Mach or more, or by 10 kt TAS or more, the ATS unit is informed.",
    ),
    aq(
        "A VFR flight operated as a controlled flight, which cannot stay in VMC on its clearance, and which is inside a control zone, may:",
        [
            "Request authorisation to operate as a special VFR flight",
            "Continue in IMC without telling anyone",
            "Turn off the transponder",
            "Descend below the minimum height with no call",
        ],
        0,
        "The same paragraph also allows a request for an amended clearance to stay in VMC, continuing in VMC while leaving the airspace or landing at the nearest suitable aerodrome if no such clearance is available, or a request to continue under the instrument flight rules.",
    ),
    aq(
        "After a communication failure in IMC, in airspace where radar is used for control, the last assigned speed and level are maintained for:",
        [
            "7 minutes, counted from the later of reaching that level, setting transponder code 7600, or failing to report over a compulsory point",
            "20 minutes in every radar airspace",
            "2 minutes",
            "Until fuel exhaustion",
        ],
        0,
        "Where radar is not used, the period stated is 20 minutes after the aircraft fails to report over a compulsory reporting point. The level kept is the last assigned level or the minimum flight altitude if that is higher. Descent is then made at, or as close as possible to, the last acknowledged expected approach time, or the flight-plan ETA if no expected approach time was acknowledged.",
    ),
    aq(
        "Without an ATC clearance, a VFR flight shall not take off or land at an aerodrome inside a control zone, or enter the traffic zone or pattern, when:",
        [
            "The ceiling is less than 450 m (1 500 ft), or the ground visibility is less than 5 km",
            "The wind is calm",
            "The flight is below 500 ft in open country only",
            "The sun is more than 6 degrees above the horizon",
        ],
        0,
        "VFR is also limited, unless the ATS authority authorises otherwise, to operations at or below FL150, below transonic speed, and not more than 100 NM seaward from the shoreline inside controlled airspace.",
    ),
    aq(
        "Except for take-off, landing, or permission from the Director General, a VFR flight over a congested area is not flown below:",
        [
            "300 m (1 000 ft) above the highest obstacle within a radius of 600 m from the aircraft",
            "150 m above the highest building in the State",
            "The transition altitude",
            "FL50",
        ],
        0,
        "Elsewhere the minimum in this paragraph is 150 m (500 ft) above the ground or water. In level cruise above 900 m (3 000 ft) from the ground or water, a VFR flight uses a cruising level appropriate to the track.",
    ),
    aq(
        "Special VFR may be authorised to enter a control zone for landing, to depart, to cross, or to operate locally, when the ground visibility is not less than:",
        [
            "1 500 metres",
            "5 km for every aircraft including helicopters",
            "8 km",
            "500 metres",
        ],
        0,
        "Performance Class I and Class II helicopters may be authorised when the ground visibility is not less than 1 000 metres. The pilot states that class in field 18 and on the radio. These flights are flown only by a pilot who holds an instrument rating, an Assistant Flight Instructor rating, or a Flight Instructor rating. Authorisation needs the approach control unit and is handled individually.",
    ),
    aq(
        "An aircraft changes from IFR to VFR, when a flight plan was submitted, by:",
        [
            "Telling the ATS unit specifically that the IFR flight is cancelled, and passing the changes to the current flight plan",
            "Entering cloud and switching the transponder to 7600",
            "Cancelling IFR at the first moment VMC appears, even for a few seconds",
            "Leaving the frequency",
        ],
        0,
        "Meeting visual conditions is not by itself a reason to cancel IFR. The flight is not cancelled unless it is intended to continue for a reasonable time in uninterrupted visual meteorological conditions.",
    ),
    aq(
        "In this chapter, a flight by night is a flight performed between:",
        [
            "Half an hour after sunset and half an hour before sunrise",
            "Sunrise and sunset",
            "The time the runway lights are on",
            "FL100 and above only",
        ],
        0,
        "That is the sentence in the rules chapter. A person may guide an aircraft only if trained, qualified and approved by the DGCA as a signalman, and that person wears a distinctive fluorescent identification vest.",
    ),
    aq(
        "At and above 3 050 m (10 000 ft) AMSL, the VMC flight visibility in the table is:",
        [
            "8 km, and the aircraft stays 1 500 m horizontally and 300 m (1 000 ft) vertically from cloud",
            "5 km and clear of cloud",
            "1 500 m and in sight of the surface",
            "3 km with no cloud separation",
        ],
        0,
        "That row applies to airspace classes A to G. The Class A figures are for guidance only. They do not mean VFR is accepted in Class A. If the transition altitude is lower than 10 000 ft, FL100 is used in place of 10 000 ft.",
    ),
    aq(
        "Below 10 000 ft AMSL, but above 900 m (3 000 ft) AMSL or 300 m (1 000 ft) above the terrain, whichever is higher, VMC flight visibility is:",
        [
            "5 km, with 1 500 m horizontal and 300 m (1 000 ft) vertical distance from cloud",
            "8 km",
            "Clear of cloud with no visibility figure",
            "1 000 m",
        ],
        0,
        "This is the middle band in the VMC table, for classes A to G. The higher band, at and above 10 000 ft, is the one that requires 8 km.",
    ),
    aq(
        "At and below 900 m (3 000 ft) AMSL, or 300 m (1 000 ft) above the terrain, whichever is higher, classes F and G require the aircraft to be:",
        [
            "Clear of cloud and with the surface in sight, with a flight visibility of 5 km",
            "8 km from cloud vertically",
            "In instrument meteorological conditions",
            "Above FL150",
        ],
        0,
        "In that same low band, classes A to E keep 5 km visibility and 1 500 m horizontal and 1 000 ft vertical distance from cloud. For classes F and G the cloud rule is clear of cloud and in sight of the surface.",
    ),
    aq(
        "For airspace F and G in India, in the band at and below 900 m (3 000 ft) AMSL or 300 m (1 000 ft) above the terrain, whichever is higher:",
        [
            "Flight visibility may be reduced to not less than 3 000 m, and helicopters may be permitted down to 1 000 m flight visibility",
            "Visibility may be reduced to zero",
            "8 km remains compulsory for every helicopter",
            "VFR is forbidden",
        ],
        0,
        "This India note is narrower than the general helicopter note. The general note, where the ATS authority prescribes it, allows helicopters down to 1 500 m flight visibility when the speed still lets the pilot see traffic or obstacles in time.",
    ),
    aq(
        "Below FL290, an IFR flight on a magnetic track of 000 to 179 degrees uses:",
        [
            "An odd cruising level, and a VFR flight on that track uses an odd level plus 500 ft",
            "An even cruising level",
            "Any level ATC does not mention",
            "FL290 only",
        ],
        0,
        "On a track of 180 to 359 degrees the IFR level is even, and the VFR level is even plus 500 ft. Below FL290, IFR flights in the same direction are separated by 2 000 ft and in the reciprocal direction by 1 000 ft. IFR and VFR are separated by 500 ft.",
    ),
    aq(
        "In RVSM airspace from FL290 to FL410, VFR cruising levels are:",
        [
            "Not available",
            "Odd plus 500 ft",
            "The same as the IFR levels",
            "Allowed above FL410 only inside RVSM",
        ],
        0,
        "The table marks VFR as not available in and above RVSM airspace. From FL290 to FL410 the RVSM separation is 2 000 ft in the same direction and 1 000 ft in the reciprocal direction. Above the RVSM band that separation doubles.",
    ),
    aq(
        "The radiotelephony distress signal in this chapter is the spoken word MAYDAY. It means:",
        [
            "Grave and imminent danger threatens, and immediate assistance is requested",
            "The aircraft is changing from IFR to VFR",
            "The aircraft is ready for start-up",
            "A routine position report is due",
        ],
        0,
        "The same meaning is carried by SOS in Morse, a data-link message with the intent of MAYDAY, red rockets or shells fired one at a time at short intervals, and a parachute flare showing a red light. An aircraft in distress may still use any means available to attract attention and make its position known.",
    ),
]
