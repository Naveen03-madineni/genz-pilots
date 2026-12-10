"""Chapter 11 replacements. Printed question pages were not used.

These stems were not on the search-and-rescue body, or the chosen answer
did not match that body. The new items are written from those pages.
"""


def item(stem, options, answer, explain):
    return {
        "chapter": "search-rescue",
        "chapter_title": "Ch 11 · Search and rescue",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the search and rescue chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH11_REMOVED = [
    "The distress phase (DETRESFA) means:",
    "If you see another aircraft in distress and you can help without throwing away your own safety:",
    "Closing or cancelling a flight plan on arrival matters because:",
    "The international radio distress frequency 121.5 MHz is used for:",
    "The three SAR emergency phases in order of increasing seriousness are:",
    "A Rescue Coordination Centre (RCC) is:",
    "A rescue coordination centre (RCC) is the unit that:",
    "A rescue sub-centre (RSC):",
    "A search and rescue region (SRR) is:",
    "The primary VHF distress frequency is:",
    "243 MHz is:",
    "Satellites stopped processing 121.5 MHz distress beacons, so:",
    "The uncertainty phase is declared when:",
    "The alert phase means:",
    "The distress phase means:",
    "Registering the 406 MHz beacon's identity against the aircraft matters because:",
    "When ditching is unavoidable, a useful aim is to:",
    "An alerting post is:",
    "A SITREP is:",
    "Who declares what, in an emergency, is best stated as:",
    "An ELT is designed to:",
    "The on-scene coordinator (OSC) is:",
    "If you hear a distress call and you can help without endangering your own aircraft, you:",
    "The most useful information you can pass at the start of a MAYDAY is:",
    "An overdue aircraft whose communications have been silent for the required time is initially:",
    "A GNSS-encoded 406 MHz beacon helps SAR because:",
    "You do not test an ELT by activating it in flight because:",
    "When a search is in progress, other aircraft near the area should:",
    "The last known position used to start a search comes from:",
]

CH11_NEW = [
    item("Search and rescue cover that a State arranges inside its own territory is to be available:", [
        "In daylight only",
        "On a 24-hour basis",
        "Only after a flight plan is closed",
        "Only when a military unit asks",
    ], 1, "The same duty covers prompt assistance to persons in distress."),
    item("Search and rescue regions over the high seas, or over areas whose sovereignty is not settled, are fixed by:", [
        "Each airline's operations manual",
        "Regional air navigation agreements",
        "The aerodrome operator alone",
        "A NOTAM that lasts one day",
    ], 1, "Neighbouring search and rescue regions are drawn so that they do not overlap and so that they meet."),
    item("Neighbouring search and rescue regions are drawn so that they:", [
        "Overlap by one FIR",
        "Do not overlap, and so that they are contiguous",
        "Cover only the land inside one State",
        "Stop at the coastline",
    ], 1, "Each region is the area in which that State provides the service."),
    item("Over land in the Indian search and rescue regions, the coordinating body is:", [
        "The National Maritime SAR Board",
        "The National Aeronautical Search and Rescue Coordination Committee, chaired by the Secretary, Ministry of Civil Aviation",
        "A flying club at the nearest aerodrome",
        "The airport health organisation",
    ], 1, "Oceanic cover is a separate board, chaired by the Director General of the Coast Guard."),
    item("Search and rescue over Indian oceanic areas is coordinated by:", [
        "The National Maritime SAR Board, chaired by the Director General of the Coast Guard",
        "The Ministry of Railways",
        "Each aircraft operator for its own flights only",
        "The customs aerodrome officer",
    ], 0, "That cover includes the oceanic parts of the Kolkata, Mumbai and Chennai flight information regions."),
    item("The Indian aeronautical search and rescue region follows:", [
        "The Indian flight information region boundary, except the part of that region over Bhutan",
        "The coastline only",
        "A circle of 100 NM around Delhi",
        "State boundaries on the ground",
    ], 0, "The service also covers Indian territory, including territorial waters, and high-seas areas whose search and rescue duty has been given to India."),
    item("Airports Authority of India runs aeronautical rescue coordination centres at:", [
        "Delhi, Mumbai, Kolkata and Chennai",
        "Bangalore and Lucknow only",
        "Port Blair only",
        "Every district headquarters",
    ], 0, "Those centres cover the four flight information regions."),
    item("The maritime rescue coordination centres for the high-seas part of this service are at:", [
        "Mumbai, Chennai and Port Blair",
        "Delhi, Kolkata and Guwahati",
        "Lucknow and Bangalore",
        "Jaipur and Ahmedabad",
    ], 0, "Those centres are published in the national maritime search and rescue manual."),
    item("A search and rescue aircraft is to carry a homing device that works on:", [
        "The distress frequencies",
        "The on-scene frequency only, with no distress-frequency homing",
        "406 MHz only",
        "2182 kHz only",
    ], 0, "The same aircraft must also be able to talk on the aeronautical distress frequency and on the on-scene frequencies."),
    item("When a search and rescue aircraft is used over the sea, it carries a copy of:", [
        "The International Code of Signals",
        "The ground-to-air visual signal table only",
        "A list of rescue-coordination-centre telephone numbers only",
        "The distress message format only",
    ], 0, "That copy is for talking to ships when voice alone is not enough. The aircraft must also be able to communicate with vessels."),
    item("Many ships can talk to an aircraft on:", [
        "2182 kHz, 4125 kHz and 121.5 MHz",
        "121.5 MHz only, with no maritime MF frequencies",
        "406 MHz only",
        "500 kHz only",
    ], 0, "121.5 MHz in particular may not be listened to by ships as a routine watch."),
    item("Food and water dropped to survivors is marked by:", [
        "Blue streamers on the containers",
        "Red streamers, which mark medical supplies",
        "Yellow streamers, which mark blankets and protective clothing",
        "Black streamers, which mark miscellaneous equipment",
    ], 0, "The containers are the ones that hold that survival equipment."),
    item("The first aircraft to reach an accident, if it is not itself a search and rescue aircraft, should:", [
        "Leave at once so that it does not clutter the area",
        "Take charge of the other aircraft on the scene until the first search and rescue aircraft arrives",
        "Close its own flight plan and continue",
        "Orbit at the flight-plan altitude and stay silent",
    ], 1, "A pilot who can stay also keeps the craft in sight, fixes its position, and passes what he can to a rescue coordination centre or to an air traffic services unit."),
    item("A pilot who intercepts a distress transmission should, if it is feasible:", [
        "Acknowledge it, record the position if one was given, take a bearing, and tell a rescue coordination centre or an air traffic services unit",
        "Change the transponder to 2000 and leave the frequency",
        "Wait until the destination aerodrome opens",
        "Cancel the flight plan of the aircraft in distress",
    ], 0, "While waiting for instructions, that pilot may, at his own discretion, go to the position given in the transmission."),
    item("To point a ship toward a craft in distress, the aircraft first:", [
        "Circles the ship at least once",
        "Crosses the ship's wake and leaves",
        "Climbs above the cloud and holds",
        "Switches the landing lights off",
    ], 0, "It then crosses close ahead at low height, attracts attention by rocking the wings, by opening and closing the throttle, or by changing the propeller pitch, and flies off in the direction the ship should go. Repeating that sequence means the same thing."),
    item("An aircraft tells a ship that its help is no longer needed by:", [
        "Crossing the ship's wake close astern at low height, and rocking the wings, working the throttle, or changing the propeller pitch",
        "Circling the ship three times at cruise level",
        "Flying the reciprocal of the ship's heading at high level",
        "Dropping a red flare on the bow",
    ], 0, "That sequence is the opposite of the 'follow me' direction signal."),
    item("A ship shows that it has understood an aircraft's direction signal by:", [
        "Hoisting the code pennant of vertical red and white stripes, flashing the letter T in Morse, or turning to follow the aircraft",
        "Hoisting a blue and white checkered flag",
        "Flashing the letter N in Morse",
        "Stopping and dropping anchor",
    ], 0, "The checkered flag N, or the letter N flashed in Morse, means the ship cannot comply."),
    item("A ground-to-air symbol laid by survivors is to be at least:", [
        "2.5 m (8 ft) long",
        "30 cm long",
        "50 m long",
        "The length of the wreckage",
    ], 0, "Make the symbol contrast with the ground. Fabric, parachute cloth, wood, stones, trampling, or oil can all be used. Radio, flares, smoke or reflected light can be used to draw the eye to it."),
    item("If an aircraft does not rock its wings by day, or flash its lights twice by night, after a ground signal, that means:", [
        "The ground signal was not understood",
        "The search is finished",
        "The aircraft is short of fuel",
        "The survivors should move the symbol",
    ], 0, "Those two signals are how the aircraft says the ground signal has been understood. At night, landing lights are used, or the navigation lights if there are no landing lights."),
    item("India's satellite search-and-rescue system, using COSPAS-SARSAT, works on 406 MHz with a location that is normally:", [
        "Within 5 km",
        "Within 50 NM only after a voice report",
        "Accurate to one metre",
        "Available only inside a control zone",
    ], 0, "It listens for that frequency over the Indian search and rescue region and over the regions of the neighbouring States listed for this programme."),
    item("The two Indian local user terminals for this satellite system are at:", [
        "Bangalore and Lucknow",
        "Port Blair and Goa",
        "Mumbai and Chennai only",
        "Delhi and Kolkata only",
    ], 0, "The Indian Mission Control Centre is at Bangalore."),
    item("A 406 MHz alert that the Bangalore mission control centre receives is passed to the rescue coordination centres:", [
        "Automatically, over the AFS network",
        "Only by a telephone call the next morning",
        "Only if the pilot also sends a MAYDAY",
        "By publishing an AIC",
    ], 0, "That centre is linked to the centres at Mumbai, Delhi, Kolkata and Chennai, and it also coordinates with other mission control centres."),
    item("India's present search-and-rescue arrangement with a neighbouring government is with:", [
        "Bhutan",
        "Every State in the Asia-Pacific region, with no further formality",
        "No other State",
        "The aerodrome of departure only",
    ], 0, "A unit of another State that needs to enter Indian territory for search and rescue sends a request that sets out the mission and why it is needed."),
    item("A rescue unit lays the symbol LLL to tell an aircraft:", [
        "The operation is completed",
        "Nothing has been found",
        "Medical help is required",
        "Proceed in the direction of the arrow",
    ], 0, "LL means all the people have been found. A row of three crosses means only some have been found."),
    item("The rescue-unit symbol XX means:", [
        "We cannot continue and we are returning to base",
        "We have found everyone",
        "Require a doctor",
        "Yes",
    ], 0, "NN means nothing has been found and the search will go on."),
    item("Survivors who lay an arrow on the ground are saying:", [
        "We are proceeding in the direction the arrow shows",
        "We need a doctor",
        "The answer is no",
        "The search aircraft should land here",
    ], 0, "V still means they need assistance, X means they need medical assistance, Y means yes and N means no."),
    item("Besides the aeronautical centres, search and rescue in India can also call on:", [
        "Other central and state bodies, including the police, All India Radio, the armed forces, airlines and flying clubs, when they are needed",
        "Only the aircraft that filed the flight plan",
        "Only the customs officer at the destination",
        "No one outside Airports Authority of India",
    ], 0, "Railways, the mercantile marine, port trusts and district officers are in the same list."),
    item("Search and rescue over Indian airspace, leaving out the oceanic areas, is coordinated by:", [
        "Airports Authority of India, with the other search and rescue agencies",
        "The Coast Guard alone",
        "The pilot of the overdue aircraft",
        "The operator's handling agent",
    ], 0, "The oceanic parts of the Kolkata, Mumbai and Chennai regions stay with the Coast Guard."),
    item("Each search and rescue unit is to be equipped so that it can:", [
        "Locate the scene promptly and give adequate help there",
        "Replace the aerodrome fire service at every airport",
        "Issue an en-route clearance",
        "Close the flight plan of every aircraft in the region",
    ], 0, "An aircraft used on that work must be able to communicate on the distress and on-scene frequencies."),
]
