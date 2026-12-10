"""Chapter 19 replacements. Printed question pages were not used."""


def item(stem, options, answer, explain):
    return {
        "chapter": "communications",
        "chapter_title": "Ch 19 · Communications",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the communications chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH19_REMOVED = [
    "MAYDAY is the spoken signal for:",
    "SECURITE is used to announce:",
    "243.0 MHz is:",
    "SELCAL is used to:",
    "A typical VHF air-band frequency range taught for civil use is about:",
    "A radio failure in VMC, as a typical rule of thumb taught with Annex 2, is to:",
    "SELCAL allows a centre to:",
    "CPDLC is:",
    "Items that must be read back include:",
    "A conditional line-up clearance may be acted on only when:",
    "If the radio fails in VMC, the usual rule is to:",
    "If the radio fails in IMC on an IFR flight, you should:",
    "HF is used mainly because it:",
    "VHF aeronautical range is limited because the waves are:",
    "On first contact you use:",
    "When ATC tells you to contact the next unit, you:",
    "A blind transmission is made when:",
    "A listening watch means:",
    "ATIS is:",
    "VOLMET is:",
    "The order of priority among the three spoken warnings is:",
    "If you hear a MAYDAY and nobody answers, you should:",
    "A frequency readback is required so that:",
    "Standard phraseology is used instead of plain chat because:",
]

CH19_NEW = [
    item("Distress traffic is indicated by the spoken signal:", [
        "MAYDAY",
        "PAN PAN",
        "SECURITE",
        "ROGER",
    ], 0, "Distress messages, distress calls and distress traffic come first in the order of messages."),
    item("243 MHz, paired with 121.5 MHz, is:", [
        "The international UHF distress frequency",
        "An ATIS frequency",
        "The VHF distress frequency itself, not the UHF pair",
        "The marker frequency",
    ], 0, "121.5 MHz is the international VHF distress frequency in that same pair. 2 182 kHz is the international MF distress frequency, and 500 kHz is the international maritime distress frequency."),
    item("The special-purpose transponder codes named with those distress frequencies are:", [
        "7700 for emergency, 7600 for radio failure, and the hijack code",
        "2000 and 0000 only",
        "1200 only",
        "The destination's gate number",
    ], 0, "Emergency locator transmissions are on 121.5 MHz, 243 MHz and 406 MHz. Further distress and urgency detail is in the rules-of-the-air chapter."),
    item("After PAN PAN, the order of messages continues with:", [
        "Direction finding, then flight safety, then meteorological messages, then flight regularity",
        "Company messages first",
        "Passenger announcements",
        "Test transmissions of any length",
    ], 0, "Urgency messages, including those opened with PAN PAN or PAN PAN MEDICAL, come immediately after distress. SECURITE is printed with that urgency group."),
    item("CPDLC is a two-way data link by which a controller sends:", [
        "Non-urgent strategic messages as an alternative to voice, and the message appears on a flight-deck display",
        "Only a MAYDAY",
        "The weather radar picture",
        "A continuous ATIS identified by a letter",
    ], 0, "It does not replace the voice set. It is an alternative for those non-urgent messages."),
    item("These items are always read back:", [
        "The route clearance; instructions to enter, land, take off, hold short, cross, taxi or back-track on a runway; the runway in use; altimeter settings; SSR codes; level and speed instructions; and transition levels",
        "Only the company's fuel order",
        "The passenger list",
        "Nothing, if the pilot says ROGER",
    ], 0, "Level and speed instructions are read back whether they come from the controller or from an ATIS. If a read-back is wrong, the controller says NEGATIVE I SAY AGAIN and gives the correct version."),
    item("An aircraft in controlled airspace, before it changes frequency without being told to, must:", [
        "Get permission from the controlling authority, and if it was not told to change it notifies the unit before the change",
        "Leave the frequency with no call",
        "Squawk 7500",
        "Wait until it has landed",
    ], 0, "Normally the unit tells the aircraft to change, using the agreed procedure. An aircraft may also be told to stand by on a frequency, or to monitor a frequency on which information is being broadcast."),
    item("A radio test transmission shall not continue for more than:", [
        "10 seconds",
        "One minute",
        "The length of the ATIS",
        "As long as the pilot wishes",
    ], 0, "It is kept to the minimum needed for the test, and so are the replies. A readability scale is used for the result."),
    item("After communication is satisfactory, and if no confusion is likely, the call sign may be shortened to:", [
        "The first character and at least the last two characters of the registration, or the operator's telephony designator with the last four characters of the registration, or that designator with the flight identification",
        "The first letter only",
        "A made-up name",
        "The destination code alone",
    ], 0, "Until then the fuller call sign is used. One form is a character of the registration. Another is the agency designator plus the last four characters of the registration, or plus the flight identification."),
    item("To double the range of a transmission, the power is increased:", [
        "Four times",
        "By a small amount",
        "Not at all",
        "Only by changing the call sign",
    ], 0, "UHF is line of sight. A working range in nautical miles is about 1.25 times the square root of the transmitter height in feet, plus the square root of the receiver height in feet."),
    item("METAR, SPECI, TREND and TAF in this chapter are:", [
        "The routine report, the selected special report, the expected change over the next two hours, and the aerodrome forecast",
        "Four types of clearance",
        "Distress codes",
        "Call-sign abbreviations",
    ], 0, "They are the current weather and forecast messages obtained from meteorological offices, ATIS and VOLMET."),
    item("ROGER is not used:", [
        "As the answer to a question. AFFIRM or NEGATIVE is used for that",
        "To say that a transmission was received",
        "On any frequency",
        "By a controller",
    ], 0, "ROGER means the whole of the last transmission was received. It is not an answer of yes or no."),
    item("If the controller hears a wrong read-back, the reply is:", [
        "NEGATIVE I SAY AGAIN, followed by the correct version",
        "ROGER",
        "STAND BY for the rest of the day",
        "A change of call sign",
    ], 0, "SAY AGAIN by itself asks for all of the last transmission, or for the part that is named."),
    item("WORDS TWICE is used:", [
        "When communication is difficult, either as a request or to warn that each word or group will be sent twice",
        "On every routine clearance",
        "Only for the call sign",
        "Instead of MAYDAY",
    ], 0, "SPEAK SLOWER asks the other station to reduce the rate of speech."),
    item("UNABLE, or IMPOSSIBLE, means:", [
        "The request or the instruction cannot be complied with, or the manoeuvre cannot be flown",
        "The message was not heard",
        "Yes",
        "Wait, and I will call you",
    ], 0, "STAND BY means wait and I will call you. It is not an approval and it is not a refusal. If the delay is long, the caller normally calls again."),
    item("WILCO means:", [
        "I understand your message and I will comply with it",
        "I did not hear you",
        "Repeat the last word",
        "The transmission is ended and no answer is expected",
    ], 0, "That is the meaning printed against the abbreviation."),
    item("An emergency-locator transmission can be on:", [
        "121.5 MHz, 243 MHz and 406 MHz",
        "The aerodrome tower frequency only",
        "500 kHz only",
        "The company frequency only",
    ], 0, "121.5 and 243 MHz are also the international VHF and UHF distress frequencies. 406 MHz is the other locator frequency named here."),
    item("500 kHz is named as:", [
        "The international maritime distress frequency",
        "A VHF tower frequency",
        "The frequency of a VOR",
        "An SSR code",
    ], 0, "2 182 kHz is the international distress frequency in the MF band."),
    item("Transition levels are among the items that:", [
        "Are read back, together with altimeter settings and SSR codes",
        "Are never spoken",
        "Replace the call sign",
        "Are sent only by CPDLC",
    ], 0, "Runway-in-use, level instructions and speed instructions are in the same read-back list."),
    item("A station that is told to monitor a frequency:", [
        "Listens to a broadcast of information on that frequency",
        "Leaves the radio off",
        "Changes to 406 MHz",
        "Sends a test of unlimited length",
    ], 0, "It may instead be told to stand by on a frequency when the air traffic unit will be the one to call."),
    item("Flight regularity messages come:", [
        "After distress, urgency, direction finding, flight safety and meteorological messages",
        "Before a MAYDAY",
        "Instead of a clearance",
        "Only on the ground after landing",
    ], 0, "That is the bottom of the order of categories."),
    item("The hijack code is grouped, in this chapter, with:", [
        "7700 for an emergency and 7600 for radio failure",
        "The readability scale",
        "The METAR trend",
        "A call-sign abbreviation",
    ], 0, "Those are the special-purpose SSR codes printed with the distress frequencies."),
    item("A correction that is best made by repeating the message is introduced by:", [
        "CORRECTION, I SAY AGAIN",
        "ROGER",
        "WILCO",
        "PAN PAN MEDICAL",
    ], 0, "The corrected message is then sent again."),
    item("The international distress frequency in the MF band is:", [
        "2 182 kHz",
        "121.5 MHz",
        "The readability scale",
        "An SSR code",
    ], 0, "121.5 MHz is the international VHF distress frequency, and 243 MHz is the international UHF distress frequency. 500 kHz is the international maritime distress frequency."),
]
