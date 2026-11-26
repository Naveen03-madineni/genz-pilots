"""Chapter 12 replacements. Printed question pages were not used.

These stems were not on the visual-aids body, or the chosen answer
did not match that body. The new items are written from those pages.
"""


def item(stem, options, answer, explain):
    return {
        "chapter": "visual-aids",
        "chapter_title": "Ch 12 · Visual aids for navigation",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the visual aids chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH12_REMOVED = [
    "Navigation lights on an aeroplane are arranged so that:",
    "An anti-collision light (beacon/strobe) is used to:",
    "A serviceable ELT is carried so that:",
    "GPWS / TAWS exists to warn of:",
    "TCAS / ACAS gives:",
    "Runway edge lights are normally:",
    "An illuminated red stop bar across a taxiway means:",
    "Flashing yellow runway-guard lights, often called wig-wags, warn that:",
    "Category II and III approach lighting adds, in the inner 300 m:",
    "REIL are:",
    "A windsock streams with the wind. For take-off you use it to:",
    "On an unpaved runway, the edges and threshold are often shown by:",
    "Obstacle lighting at night is commonly:",
    "The aiming-point marking on a precision runway is:",
    "Touchdown-zone markings are:",
    "White arrows on the pavement before a displaced threshold mean that portion is:",
    "At a runway holding-position marking of two solid and two dashed yellow lines, you hold:",
    "You may report runway vacated when:",
    "If aerodrome ground lights are glaring in mist, or too dim, you should:",
]

CH12_NEW = [
    item("On an instrument runway, the edge lights that may show yellow, as a caution near the far end, cover:", [
        "The last 600 m, or the last third of the runway, whichever is less",
        "The whole runway",
        "Only the first 300 m",
        "The stopway only",
    ], 0, "The rest of the edge lights are variable white. Between the start of the runway and a displaced threshold, the edge lights show red toward an approaching aircraft."),
    item("A stop bar is required at every runway-holding position that serves a taxiway when that runway is to be used in RVR conditions of less than:", [
        "350 m",
        "1500 m",
        "5 km",
        "800 m",
    ], 0, "The stop bar is switched by the air traffic service, manually or automatically."),
    item("Runway guard lights are there to warn a pilot, or a vehicle driver, that:", [
        "The aircraft or vehicle is about to enter a runway",
        "The glide path is high",
        "The aerodrome beacon has failed",
        "The taxiway edge lights are blue",
    ], 0, "Where stop bars are not provided, configuration A is required at a runway intersection used below 650 m RVR, and also between 650 m and 1 200 m RVR when the traffic is heavy."),
    item("On a Category II or III approach lighting system, the two side rows are:", [
        "Red barrettes, running 270 m from the threshold",
        "Green lights for the last 900 m",
        "Blue edge lights",
        "Yellow chevrons",
    ], 0, "The centre line of that system still runs, where possible, for 900 m from the threshold."),
    item("An aerodrome is to have at least:", [
        "One wind-direction indicator",
        "Four PAPIs on every taxiway",
        "A secondary power supply at every strip",
        "Two aerodrome beacons",
    ], 0, "A controlled aerodrome is also to have a signalling lamp."),
    item("Edge markers are required on an unpaved runway when:", [
        "The edges are not already obvious from the look of the surface against the ground around it",
        "The runway has a painted white centre line",
        "The code number is 4 and edge lights are on",
        "A PAPI is installed",
    ], 0, "Markers near a runway or taxiway are frangible and low enough to clear propellers and engine pods."),
    item("Medium-intensity obstacle lights are:", [
        "Type A flashing white, Type B flashing red, and Type C fixed red",
        "All steady green",
        "Blue on the left and white on the right",
        "Yellow chevrons only",
    ], 0, "Low-, medium- or high-intensity lights, or a mix of them, are used to show an object that must be lighted. Along a long object the lights are not more than 900 m apart."),
    item("An aiming-point marking is:", [
        "Two conspicuous stripes",
        "A yellow chevron across the whole runway",
        "A row of blue edge lights",
        "The runway designation number only",
    ], 0, "It is required at each approach end of a paved instrument runway of code 2, 3 or 4. On a runway with a visual approach slope system, the marking starts at the origin of that slope."),
    item("A touchdown-zone marking is made of:", [
        "Pairs of rectangular markings, placed symmetrically about the centre line, the number of pairs depending on the landing distance available",
        "One yellow arrow on the centre line",
        "Blue edge markers only",
        "The closed-runway cross",
    ], 0, "It is required in the touchdown zone of a paved precision-approach runway of code 2, 3 or 4."),
    item("Arrows painted on the runway before a permanently displaced threshold show:", [
        "The part of the runway that lies before that threshold",
        "The aiming point",
        "A taxiway holding bay",
        "The clearway",
    ], 0, "If the threshold is only temporarily displaced, the earlier markings are covered, except the centre line, which is turned into arrows."),
    item("Where a taxiway meets a non-instrument or non-precision runway, the runway-holding position marking is:", [
        "Pattern A",
        "A white threshold bar",
        "A yellow chevron",
        "A location sign only",
    ], 0, "On a precision runway, a single holding position is also pattern A. If there are two or three, the one closest to the runway is pattern A and the ones farther out are pattern B. From 26 November 2026 the sizes used are pattern A2 or B2."),
    item("An isolated aircraft parking position should be not less than:", [
        "100 m from other parking stands, buildings or public areas",
        "10 m from the terminal",
        "The width of the taxiway",
        "30 m from the runway edge on every runway",
    ], 0, "It is for an aircraft that is known or believed to be the subject of unlawful interference, or that otherwise needs to be kept away from normal activity. The tower is told which areas are suitable."),
    item("Take-off distance available is:", [
        "The take-off run available plus the clearway, if a clearway is provided",
        "The landing distance only",
        "The stopway by itself",
        "The runway width",
    ], 0, "Take-off run available is the length of runway declared suitable for the ground run of a take-off. Accelerate-stop distance available is that run plus the stopway, if one is provided. Landing distance available is the length declared suitable for the ground run of a landing."),
    item("A runway or taxiway that is permanently closed to all aircraft shows:", [
        "A closed marking, and its normal markings are removed",
        "A PAPI set to all white",
        "Green threshold lights left on",
        "A wind-direction indicator only",
    ], 0, "Lights on a closed runway or taxiway are not left on, except what maintenance needs. A short closure can rely on an air traffic warning instead of the marking."),
    item("Yellow chevrons are painted before a threshold when the paved surface there is longer than 60 m and:", [
        "It is not suitable for the normal movement of aircraft",
        "It is the touchdown zone",
        "It is a rapid-exit taxiway",
        "It carries the runway designation",
    ], 0, "The chevrons point toward the runway and each is 0.9 m wide across the stroke."),
    item("Runway threshold lights on a non-instrument or non-precision runway are at least:", [
        "Six lights",
        "Two lights",
        "A single flashing beacon",
        "One light every 300 m",
    ], 0, "Those lights, and the wing-bar lights, are fixed unidirectional lights showing green toward the approach. A wing bar has at least five lights and reaches at least 10 m out from the line of the edge lights."),
    item("An identification beacon shows:", [
        "Flashing green at a land aerodrome and flashing yellow at a water aerodrome",
        "Steady red at every aerodrome",
        "Alternating white and red at a land aerodrome",
        "Blue flashes on a taxiway",
    ], 0, "The identification characters are sent in the international Morse code. An aerodrome beacon, which is a different light, flashes 20 to 30 times a minute: white only, or white alternating with green at a land aerodrome and with yellow at a water aerodrome."),
    item("Taxiway centre-line lights on an exit taxiway show:", [
        "Alternate green and yellow, from near the runway centre line out to the edge of the ILS or MLS sensitive area, or to the lower edge of the inner transitional surface, whichever is farther from the runway",
        "Steady blue",
        "Red only",
        "White then red like a runway centre line",
    ], 0, "On a taxiway that is not an exit, the centre-line lights are green, and they are meant to be seen by an aircraft on or near that taxiway."),
    item("Runway entrance lights, where they are installed, are red lights that mean:", [
        "It is unsafe to enter or cross the runway",
        "The aircraft is cleared to line up",
        "The glide path is correct",
        "The taxiway is closed for the night",
    ], 0, "Take-off hold lights are the red lights at the threshold which mean it is unsafe to start the take-off roll. They come on by themselves when the system sees a conflict."),
]
