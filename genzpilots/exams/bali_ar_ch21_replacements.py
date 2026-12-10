"""Chapter 21 replacements. Printed question pages were not used."""


def item(stem, options, answer, explain):
    return {
        "chapter": "facilitation",
        "chapter_title": "Ch 21 · Facilitation",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the facilitation chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH21_REMOVED = [
    "Disinsection of an aircraft, where a State requires it, is to:",
    "Health documents (yellow fever, etc.) on an international flight are a:",
    "Inadmissible passengers are mainly a:",
    "Passports and visas are:",
    "Disinsection of an aircraft is:",
    "Disinfection differs from disinsection because disinfection is aimed at:",
    "An inadmissible person is someone who:",
    "A deportee is:",
    "Customs control covers:",
    "Immigration control is about:",
    "A yellow-fever certificate is required when:",
    "During a public-health emergency of international concern, ICAO expects operators to:",
    "Quarantine may be imposed on:",
    "Embarkation and disembarkation cards, where a State still uses them, are:",
    "Hold baggage is identified so that:",
    "Mishandled baggage is:",
    "Advance passenger information is sent so that:",
    "Transit passengers who stay in the transit area:",
    "A person with a disability is facilitated by:",
    "Aircraft stores such as bonded bar items are:",
    "Agricultural quarantine is concerned with:",
    "The gen dec is normally available:",
    "Unaccompanied baggage may be carried only if:",
    "Health documents do not replace:",
    "A State may refuse entry and still require the operator to:",
    "Crew visas, where they are required, are:",
    "Disinsection residue and procedures should be:",
    "Baggage that is offloaded because the passenger does not travel is a:",
]

CH21_NEW = [
    item("When a State requires a general declaration, the information is limited to:", [
        "The elements set out in Annex 9, and it is accepted in electronic or paper form",
        "Any extra cargo fields the operator adds",
        "The passenger seating plan",
        "A free-text note only",
    ], 0, "The same limit applies on the occasions when a general declaration is required. A passenger manifest is not normally required."),
    item("If a State wants the cargo manifest on paper, it:", [
        "Accepts the form shown in Annex 9",
        "Designs its own layout each flight",
        "Refuses any manifest",
        "Accepts only a verbal list",
    ], 0, "A written declaration of stores remaining on board is not required. A list of unaccompanied or mishandled baggage is not required either."),
    item("A written declaration of mail is limited to:", [
        "The form or forms prescribed in the Acts of the Universal Postal Union",
        "Any airline form",
        "The passenger manifest",
        "A note on the flight plan only",
    ], 0, "The operator is not required to hand the public authorities more than three copies of these documents at entry or departure."),
    item("If the aircraft is not embarking or disembarking passengers, and is not loading or unloading cargo or mail:", [
        "The related documents are not required, if a suitable note is made on the general declaration",
        "A full passenger manifest is still mandatory",
        "The cargo manifest must still be filed in triplicate",
        "The flight cannot use a customs aerodrome",
    ], 0, "That note goes on the general declaration."),
    item("Crew member certificates are issued so that:", [
        "The crew licence can stay a document of qualification, while the certificate is the identification card",
        "The certificate replaces the pilot licence",
        "The certificate is a visa for any country for a year",
        "Passengers can use the same card",
    ], 0, "States facilitate the application process for crew based in their territory. A record of each certificate issued, suspended or withdrawn is kept in a secure electronic database."),
    item("A visa is waived for crew who present a crew member certificate when they:", [
        "Arrive in a duty status on an international flight, and seek temporary entry in order to join their assigned flight",
        "Arrive as passengers on holiday",
        "Hold any company ID, with no certificate",
        "Are leaving the State permanently",
    ], 0, "States should also waive the visa when those crew arrive on another operator, or by another means of transport, to join the assigned flight."),
    item("Foreign technical staff who are urgently needed to make an aircraft airworthy are:", [
        "Admitted temporarily, without delay",
        "Refused until a visa is issued in their home State",
        "Treated as inbound cargo",
        "Required to hold a crew member certificate",
    ], 0, "The aircraft is one that cannot continue for a technical reason. The staff belong to a foreign operator that flies to or through the State."),
    item("Machine-readable travel documents should carry biometric data:", [
        "In a contactless integrated-circuit chip, as specified for those documents",
        "Only as a rubber stamp",
        "In the pilot's logbook",
        "On the general declaration instead",
    ], 0, "Automated border control, where a State uses it, should check the document through the ICAO public key directory, match the biometrics, and query Interpol's stolen and lost travel documents database."),
    item("An international flight into, from or over India is subject to:", [
        "The Indian rules on civil aviation, immigration, customs, passport and health, which follow Annex 9",
        "Annex 17 only",
        "No national rules if the operator is foreign",
        "The rules of the State of Registry only",
    ], 0, "Every aircraft entering or leaving India also complies with the immigration, customs, quarantine and health rules in force."),
    item("The first landing in India, and the final departure from India, are made at:", [
        "An international aerodrome, unless the flight is allowed to use a notified customs aerodrome",
        "Any licensed airstrip",
        "The nearest air force base",
        "A domestic aerodrome with no customs",
    ], 0, "The international aerodromes are those listed in AIP India. An international flight may not pick up passengers or load at one place in India and set them down at another place in India."),
    item("A flight shall not leave India until:", [
        "Immigration and customs have cleared it on the general declaration",
        "The passengers have bought duty-free goods",
        "A passenger manifest has been refused",
        "The crew visas have been stamped for a year",
    ], 0, "The general declaration is the document used for that clearance."),
    item("No customs duty is charged on an aircraft that is not registered in India, and is brought in for a flight to or across India, if:", [
        "It is not going to be registered in India, it will be removed within six months, and the person in charge makes a written declaration to the Customs Collector on arrival",
        "It stays for more than a year",
        "It is imported for permanent use",
        "No declaration is made",
    ], 0, "The relief is for that temporary admission, not for an aircraft that is being imported to stay."),
    item("The flight-routing column of the general declaration lists:", [
        "The origin, every en-route stop, and the destination",
        "Only the destination",
        "The alternate aerodromes only",
        "The company routes for the season",
    ], 0, "The form also carries the nationality and registration marks, the flight number, the departure and arrival, the number of crew, and the passengers on that stage."),
    item("The health part of the general declaration covers:", [
        "Persons on board with an illness other than airsickness or the effects of an accident, including fever, cough, chills or diarrhoea, and any other condition that may spread disease",
        "Only airsickness",
        "The crew's licence medicals",
        "The catering load",
    ], 0, "It also asks for the disinsecting or sanitary treatment carried out during the flight, or the most recent treatment if none was done on the flight. The authorised agent or the pilot-in-command signs it."),
    item("A passenger manifest identifies the flight by:", [
        "Nationality and registration marks, flight number, date, and the places of embarkation and disembarkation",
        "The seat map only",
        "The duty-free list",
        "The crew licences",
    ], 0, "The cargo manifest is the matching document for the cargo."),
    item("Goods imported into India by air are cleared by customs:", [
        "Except goods inside the duty-free allowance",
        "Only if they are cargo, never passenger baggage",
        "Only at a domestic aerodrome",
        "Never, if the passenger walks the green channel with dutiable goods",
    ], 0, "The green channel is for passengers with no dutiable goods. The red channel is for passengers who have dutiable goods."),
    item("Airline crew, on arrival and on departure, declare to customs:", [
        "Currency, gold ornaments and electronic goods in their possession",
        "Only their licences",
        "Nothing, because they are crew",
        "The passenger list",
    ], 0, "The declaration has to be correct."),
    item("A passenger leaving India may take out:", [
        "Bona fide baggage, and needs a customs export certificate for high-value items and jewellery",
        "Any goods, with no customs clearance",
        "Cargo that was not presented to customs",
        "Another passenger's hold baggage",
    ], 0, "Departing passengers are cleared by customs."),
    item("Transit passengers in India are:", [
        "Kept in the customs area, watched so they do not hand anything to another person, and not allowed outside the airport building",
        "Free to leave the airport and re-enter",
        "Cleared as if they were entering for a long stay",
        "Exempt from all watch",
    ], 0, "Customs keeps that watch."),
    item("Cargo, including unaccompanied baggage, that is to be exported by air is presented to customs:", [
        "Not less than four working hours before the scheduled departure, so it can be examined",
        "After the aircraft has pushed back",
        "Only if the captain asks",
        "Not later than 30 minutes before departure",
    ], 0, "It is presented far enough ahead for the examination before the flight it is booked on."),
    item("Controls on the issue of a crew member certificate include:", [
        "A background check and confirmation that the person is employed, before the certificate is issued",
        "A fee paid by the passengers",
        "No check, because the person is in uniform",
        "Approval by the destination hotel",
    ], 0, "Blank cards are controlled, and the people who issue the certificates are accountable. The holder can examine the data held, and have an error corrected, at no cost."),
    item("Where operators issue their own crew identity cards, those cards should:", [
        "Follow the same layout as the visual zone of the machine-readable crew member certificate",
        "Be a plain company badge with a first name only",
        "Replace the passport",
        "Be optional and in any format",
    ], 0, "That layout supports a machine check of identity and of the document."),
    item("States arrange, with the aircraft and airport operators, to:", [
        "Speed up the inspection of crew and their baggage at departure and on arrival",
        "Inspect crew only after the passengers have left the terminal",
        "Skip immigration for every crew member, with or without a certificate",
        "Inspect crew baggage in the destination city, not at the airport",
    ], 0, "That is the entry and departure procedure for crew and other operator personnel."),
    item("An aircraft operator's identity card for crew is not a substitute for:", [
        "The crew member certificate procedure the State runs, including the secure record of issue, suspension and withdrawal",
        "The passenger ticket",
        "The loadsheet",
        "The weather folder",
    ], 0, "The certificate is the document for which a visa can be waived when the crew member is joining a flight on duty."),
    item("The general declaration is signed by:", [
        "The authorised agent or the pilot-in-command, who states that the particulars are complete and true",
        "Every passenger",
        "The cabin crew only",
        "The customs collector, before the aircraft arrives",
    ], 0, "The declaration also says that all passengers have continued, or will continue, on the flight."),
    item("A notified customs aerodrome may be used, instead of an international aerodrome, when:", [
        "The flight is permitted to land or depart there",
        "The crew prefer it",
        "The aircraft is below 5 700 kg in every case",
        "No general declaration will be filed",
    ], 0, "Otherwise the first landing and the last departure are at an international aerodrome."),
    item("Persons on board who became ill and left the aircraft during the flight are:", [
        "Entered on the general declaration with the other illness details",
        "Omitted, because they are no longer on board",
        "Listed only on the cargo manifest",
        "Reported only if the illness was airsickness",
    ], 0, "Airsickness, and the effects of an accident, are the illnesses the form sets aside."),
    item("Three copies is the most a State may demand, at entry or departure, of:", [
        "The general declaration and the other documents named with it",
        "The flight crew licences",
        "The technical log",
        "The operations manual",
    ], 0, "Those documents are the ones the facilitation rules list for the public authorities."),
]
