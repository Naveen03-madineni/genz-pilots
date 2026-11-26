"""Chapter 14 replacements. Printed question pages were not used.

These stems were not on the national-law body, or the chosen answer
did not match that body. The new items are written from those pages.
"""


def item(stem, options, answer, explain):
    return {
        "chapter": "national-law",
        "chapter_title": "Ch 14 · National law",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the national law chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH14_REMOVED = [
    "DGCA in India functions under which ministry?",
    "The international distress radio call is:",
    "Who is ultimately responsible for the safe operation of an aircraft in flight?",
    "Airport Authority of India (AAI) mainly provides:",
    "BCAS is concerned with:",
    "Which light is shown by an aircraft moving on the ground at night (typical nav lights)?",
    "Night in aviation flying-hour rules is generally the period:",
    "If an Indian rule is more restrictive than an ICAO Standard, a pilot flying in India should:",
    "The DGCA functions under:",
    "An Aeronautical Information Circular is used for:",
    "The AIP India is:",
    "BCAS, as distinct from the DGCA, is responsible for:",
    "The AAIB in India is:",
    "The Airports Authority of India is mainly concerned with:",
    "A scheduled air transport service in India requires:",
    "An Indian operator of non-scheduled air transport needs:",
    "Documents an Indian aircraft must be able to produce for a flight include:",
    "Low flying that causes unnecessary danger to people or property is:",
    "An authority empowered to detain an aircraft may do so by:",
    "A penalty for breaking the Aircraft Rules is:",
    "For an aircraft registered in India, the Rules require keeping:",
    "Interfering with an aeronautical ground light, or showing a false light that can be mistaken for one, is:",
    "Nationality and registration marks on an Indian aircraft are:",
    "A direction in a CAR, once issued, is:",
]

CH14_NEW = [
    item("The Aircraft Act, 1934 extends to:", [
        "The whole of India, to Indian citizens wherever they are, and to aircraft registered in India",
        "Only flights inside a control zone",
        "Military aircraft only",
        "Foreign aircraft on the high seas, and to nobody else",
    ], 0, "The Aircraft Rules, 1937 have the same reach, unless a particular rule shows a different intention."),
    item("Nobody under 16 years of age may:", [
        "Have sole control of an aircraft in motion",
        "Sit in a passenger seat",
        "Hold a ticket on a scheduled flight",
        "Enter an aerodrome",
    ], 0, "Nobody else may let a person have that sole control unless he knows, or has reasonable cause to believe, that the person is 16 or older."),
    item("In commercial air transport, a pilot who has reached 65 years of age shall not act as:", [
        "Pilot-in-command or co-pilot",
        "A passenger",
        "A load planner on the ground",
        "An engineer who is not on the aircraft",
    ], 0, "From the age of 60, a pilot may act as pilot-in-command or co-pilot on such a flight only in a multi-crew aircraft, and only if the other pilot is under 60."),
    item("Every aircraft registered in India carries, in the cockpit and within reach:", [
        "The cockpit check list and the emergency check list specified by the Director General for that type",
        "A copy of the Aerodrome Manual only",
        "The passenger tickets",
        "A customs carnet in place of the check lists",
    ], 0, "Those lists are the ones the Director General has specified for the type."),
    item("A prisoner may be carried on an aircraft only:", [
        "Under a written permit from the Director General or from an officer the rule names",
        "If the commander agrees by radio",
        "On a domestic flight with no further formality",
        "When the passenger load is below half",
    ], 0, "The officers named include a Deputy Director General and the Director of Regulations and Information."),
    item("A remotely piloted aircraft of more than 250 grams all-up weight shall not be flown unless:", [
        "The Director General has allotted it a Unique Identification Number",
        "It stays inside a hangar",
        "It is marked VT",
        "The pilot holds an ATPL",
    ], 0, "A higher weight limit, when the Director General specifies one, brings a further restriction on flight."),
    item("The first landing in India on a journey from abroad is made at:", [
        "A customs aerodrome, unless the aircraft is forced to land earlier by accident, weather or another unavoidable cause",
        "Any licensed aerodrome the pilot prefers",
        "A military airfield only",
        "The aerodrome nearest the border",
    ], 0, "The Central Government may declare an aerodrome to be a customs aerodrome by a notification in the Official Gazette. That power sits in the Indian Aircraft Rules, 1920, which this chapter also sets out."),
    item("A private aircraft carrying passengers at night shall not be flown by a private pilot unless that pilot:", [
        "Holds a valid instrument rating",
        "Has a student pilot licence only",
        "Is under 16",
        "Has closed the flight plan",
    ], 0, "Public-transport and aerial-work aircraft, other than a microlight, a glider or a balloon, are flown by a person who holds the appropriate professional licence."),
    item("In an emergency, the dropping rule still allows the aircraft to drop:", [
        "Liquid fuel, and also cargo over an area where that does not put people or property outside the aircraft at risk",
        "Any cargo, anywhere",
        "Nothing at all, including fuel",
        "Only the life rafts, and only over a city",
    ], 0, "Apart from an emergency, the only things that may be dropped in ordinary flight are ballast of fine sand or water, and certain articles used for navigation or messages when that can be done without injuring anyone or damaging property."),
    item("A flight-crew log book is kept for not less than:", [
        "Five years after the date of the last entry",
        "Thirty days",
        "Until the next medical examination only",
        "One month",
    ], 0, "Entries are made in ink. The crew member certifies the flight time in that log book at least at the end of each calendar month."),
    item("No person shall wilfully or negligently:", [
        "Endanger or interfere with an aeronautical beacon or an aeronautical ground light that is established or maintained with the approval of the Central Government",
        "File a flight plan",
        "Carry a cockpit check list",
        "Use a customs aerodrome",
    ], 0, "The same prohibition covers a light shown from that beacon or ground light."),
    item("An aircraft shall not be flown, subject to the rule on state marks, unless it:", [
        "Has been registered, and bears its nationality and registration marks and the name and residence of the owner",
        "Is painted white",
        "Carries a prisoner",
        "Is flown by two pilots",
    ], 0, "The marks and the owner's name are affixed or painted on the aircraft in the manner the rules require."),
    item("Rule 7, which requires the documents to be carried, does not apply to:", [
        "Gliders",
        "Every aeroplane above 5 700 kg",
        "A scheduled flight",
        "An aircraft that has a certificate of airworthiness",
    ], 0, "Several other rules, including rule 15, do not apply to kites. An aircraft is not flown unless the documents the law of the State of Registry requires are on board."),
    item("An authority the Central Government has authorised may detain an aircraft if:", [
        "The intended flight would endanger persons or property, or the detention is needed to secure compliance with the Act or the rules",
        "The pilot asks for extra fuel",
        "The aerodrome beacon is green",
        "The log book is written in ink",
    ], 0, "A flight that would break the rules can also be stopped by a written direction to the pilot, or to the other person in charge for the time being."),
    item("A person who wilfully fails to comply with a direction issued under section 5A of the Aircraft Act:", [
        "May be imprisoned for a term of up to two years",
        "Loses the certificate of registration automatically and is not otherwise punishable",
        "May be fined only one rupee",
        "Is dealt with only by the operator's manual",
    ], 0, "That is the penalty the Act states for failing to comply with such a direction. Giving false information about dangerous goods is a separate offence under the Act."),
    item("On a scheduled air transport service, a regular place of landing or departure must be:", [
        "An aerodrome licensed or approved for that purpose",
        "Any open field",
        "A customs aerodrome in every case, including a domestic leg",
        "The pilot's home base only",
    ], 0, "The pilot, or the person in charge, does not use any other place as the regular landing or departure place."),
    item("A document which the rules do not require to be carried in the aircraft is produced:", [
        "Within seven days of the demand",
        "Only at the next C of A renewal",
        "Never",
        "Within seven years",
    ], 0, "Licences and the other documents the rules do require are produced when an authorised person asks for them."),
    item("The Director General's special directions, including those published as Civil Aviation Requirements, must be:", [
        "Not inconsistent with the Aircraft Act, 1934 or the rules",
        "Secret, and issued only to one operator",
        "Shorter than one page",
        "Limited to gliders",
    ], 0, "He may issue them through Notices to Airmen, the Aeronautical Information Publication, Aeronautical Information Circulars, notices to owners and engineers, or the Civil Aviation Requirements."),
    item("Airport health work at Indian airports, under the International Health Regulations, 2005, is done by:", [
        "The Airport Health Organisation, under the Directorate General of Health Services in the Ministry of Health and Family Welfare",
        "The aircraft commander alone",
        "The customs officer at every aerodrome, with no health organisation",
        "The flying club",
    ], 0, "That organisation arranges the core facilities those health regulations call for, and it deals with medical matters at airports."),
    item("No person on an aircraft may take alcohol or a drug in a way that:", [
        "Is likely to endanger the aircraft or any person, or to jeopardise good order and discipline on board",
        "Is served after landing",
        "Was prescribed a month earlier and has no effect",
        "Is locked in baggage that is not opened",
    ], 0, "Operating crew have a stricter rule: nothing intoxicating or psychoactive within twelve hours before the flight, nothing of that kind during the flight, and no detectable alcohol."),
    item("An aircraft registered abroad may use the other country's rules on registration, licensing, airworthiness and log books in place of the Indian parts:", [
        "Only where that country's regulations are based on standards at least equal to the minimum standards in the Annexes",
        "In every case, with no further condition",
        "Only if the aircraft is a glider",
        "Only inside a customs aerodrome",
    ], 0, "That substitution does not apply where the foreign regulations are below those minimum standards."),
    item("The Central Government may, by a notification in the Official Gazette:", [
        "Exempt an aircraft, or a class of aircraft, and a person or a class of persons, from all or any of the provisions of the Act",
        "Cancel the Chicago Convention",
        "Issue a type certificate for a foreign State",
        "Close every customs aerodrome",
    ], 0, "It may also direct that the provisions apply with stated modifications."),
    item("Before an aircraft is flown it must, among other conditions, have:", [
        "A valid certificate of airworthiness, or a special certificate of airworthiness, issued by the Director General",
        "A passenger list signed by customs",
        "A military serial",
        "An aerial-work permit in every case",
    ], 0, "If it does not meet those conditions it may fly only under a special flight permit issued by the Director General under rule 55A, and only within the conditions written on that permit."),
    item("Kites are outside a number of the operating rules, including:", [
        "Rules 5, 6, 7, 12, 15, 17 and 19, and most of Part III except rule 26",
        "The whole of the Aircraft Act",
        "The alcohol rule only",
        "No rule at all",
    ], 0, "Remotely piloted aircraft are also outside some of those rules, with the exceptions the rule itself lists."),
]
