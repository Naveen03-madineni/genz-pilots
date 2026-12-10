"""Chapter 22 replacements. Printed question pages were not used."""


def item(stem, options, answer, explain):
    return {
        "chapter": "security",
        "chapter_title": "Ch 22 · Security / unlawful interference",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the security chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH22_REMOVED = [
    "An intercepted civil aircraft should, if possible:",
    "If you are intercepted by a military aircraft, you should:",
    "Unlawful interference (hijack) — a typical transponder code taught for that case is:",
    "A bomb threat in flight is handled, in principle, by:",
    "AVSEC means:",
    "Transponder code 7500 is used for:",
    "The reinforced cockpit door is:",
    "The sterile area of an aerodrome is:",
    "Airside differs from landside because airside is:",
    "The common liquids rule at passenger screening limits containers to:",
    "Passenger and cabin-baggage screening is done to:",
    "Hold baggage is screened so that:",
    "An unruly passenger is managed by:",
    "A bomb threat against an aircraft is handled by:",
    "A least-risk bomb location is:",
    "Access to the security-restricted area is by:",
    "The PIC security responsibility includes:",
    "If your aircraft is intercepted you should:",
    "Restricted articles and dangerous goods differ in that:",
    "A known consignor is:",
    "Cargo that is not from a known consignor and has not been screened is:",
    "An aircraft security search is done to:",
    "Crew identification in a restricted area should be:",
    "If a passenger tries to enter the flight deck in flight, the crew should:",
    "A suspicious bag with no owner at the gate is:",
    "Screening of staff is required because:",
    "After unlawful interference on the ground, the aircraft is:",
    "A threat against an aerodrome that closes the sterile area means:",
    "Intercepted aircraft that have understood the instruction to follow should:",
    "A prohibited article found in the cabin after boarding is:",
]

CH22_NEW = [
    item("Annex 17 was written after the rise in violent crime against aircraft in the late 1960s, and it deals in particular with:", [
        "Unlawful interference, and especially the unlawful seizure of aircraft",
        "Facilitation of customs forms",
        "Airworthiness certificates",
        "Search and rescue signals",
    ], 0, "An extraordinary ICAO Assembly in June 1970 called for specifications on unlawful interference. Operators remain primarily responsible for their passengers, assets and revenues, and their programmes have to fit the airports they use."),
    item("Until about 1985 the security standards concentrated on hijacking. Later amendments also cover:", [
        "Screening of passengers and cabin baggage, reconciliation of hold baggage, items left on board, courier services, and cargo and mail",
        "Only the colour of the crew uniform",
        "The flight-plan form",
        "Customs duty on fuel",
    ], 0, "A further amendment adds domestic operations, threat information, national quality control, access control, in-flight security and protection of the cockpit, code-sharing, and the management of the response."),
    item("Each Contracting State sets up an organisation, and the regulations and procedures, to safeguard civil aviation against unlawful interference, while also taking account of:", [
        "The safety, regularity and efficiency of flights",
        "The duty-free sales target",
        "The number of general declarations",
        "The wake-turbulence category only",
    ], 0, "Those measures protect passengers, crew, ground personnel and the public, and they must be able to respond quickly if the threat increases."),
    item("An aircraft that has landed after an unlawful seizure is:", [
        "Detained, unless letting it leave is justified in order to protect lives",
        "Refuelled and sent on at once in every case",
        "Handed to the passengers",
        "Ignored if the State of Registry is foreign",
    ], 0, "The State also takes measures for the safety of the passengers and crew until the journey can continue."),
    item("When an aircraft subjected to unlawful interference has landed, the landing is reported by the quickest means to:", [
        "The State of Registry and the State of the Operator",
        "Only the departure airport hotel",
        "The passengers' families, by the cabin crew, before any State is told",
        "No one, until the final report",
    ], 0, "Other relevant information also goes to those two States, to each State whose citizens were killed, injured or held as hostages, to each State whose citizens are known to be on board, and to ICAO."),
    item("Assistance to an aircraft subjected to unlawful seizure includes:", [
        "Navigation aids, air traffic services, and permission to land",
        "Permission to land, and nothing else",
        "Catering only",
        "A refusal to let it enter the airspace",
    ], 0, "That is the assistance the chapter names."),
    item("A potentially disruptive passenger is boarded:", [
        "Before the other passengers",
        "Last, with no other safeguard",
        "Only after the aircraft is airborne",
        "With the flight crew, on the flight deck",
    ], 0, "That is one of the extra safeguards for carrying such a passenger."),
    item("If screened passengers mix with people who have not been screened, after the screening point:", [
        "Those passengers and their cabin baggage are screened again before they board",
        "No further check is made",
        "Only the hold baggage is checked again",
        "The flight is cancelled in every case",
    ], 0, "The rule applies at airports serving international civil aviation."),
    item("A foreign police officer, security officer or bodyguard may carry a weapon for the protection of an aircraft in flight only if:", [
        "The State of embarkation has notified the State in which the weapon will be carried, and the airport of arrival, and the pilot-in-command has been told of the decision to allow it",
        "The officer shows a badge to the cabin crew and nothing else is required",
        "The weapon stays in the passenger's hand baggage with no notification",
        "The State of departure agrees with the passenger",
    ], 0, "The permission is conditional on that prior notification."),
    item("The Bureau of Civil Aviation Security is:", [
        "The body the Central Government set up for the regulatory and oversight functions of civil aviation security, headed by a Director General",
        "A department of the airport fire service",
        "The accident investigation bureau",
        "A passenger association",
    ], 0, "The Director General is appointed by notification in the Official Gazette."),
    item("The appropriate authority in India for Annex 17 is:", [
        "The Commissioner of Security (Civil Aviation), in the Bureau of Civil Aviation Security",
        "The Director General of Civil Aviation, for security programmes",
        "The Airport Director alone, for every airport including private ones",
        "The customs collector",
    ], 0, "Aircraft and airport security is governed by the Aircraft (Security) Rules, 2011. Aircraft and airports comply with the Commissioner's instructions."),
    item("The national civil aviation security programme is established and kept under review by:", [
        "The Commissioner of Security, consistent with Annex 17",
        "Each airline, with no State programme",
        "The pilot-in-command of each flight",
        "ICAO, as a document filed by the operator only",
    ], 0, "It safeguards civil aviation against unlawful interference and the threat, while taking account of safety, regularity and efficiency."),
    item("At Airports Authority of India airports, the security functions designated to the Authority are carried out through:", [
        "The Directorate of Security, with the Airport Director responsible at the airport",
        "The customs green channel",
        "The flight crew only",
        "The District Magistrate",
    ], 0, "Delhi, Mumbai, Cochin, Hyderabad and Bangalore are looked after by the security set-up of DIAL, MIAL, CIAL, HIAL and BIAL."),
    item("A security accident or security incident is reported immediately to the Commissioner by:", [
        "The aircraft operator, the aviation security group, the aerodrome operator, a regulated agent, and the owner or operator of a catering establishment",
        "Only the pilot, and only after landing abroad",
        "The passengers, on a website",
        "No one, unless there is an injury",
    ], 0, "The report is made as soon as the accident or incident occurs."),
    item("The Commissioner may investigate a security accident or incident by appointing:", [
        "An inquiry officer who is at least an Assistant Commissioner of Security",
        "Any cabin crew member",
        "The operator's sales office",
        "A passenger representative",
    ], 0, "The Commissioner orders that investigation."),
    item("Airline security programmes have to be:", [
        "Compatible with the programmes of the airports the airline uses",
        "Secret from the airport",
        "Limited to hijacking, with no screening",
        "A copy of the customs tariff",
    ], 0, "Annex 17 is there to coordinate the people involved in security. The operator's own programme is still the operator's responsibility."),
    item("In-flight security in the later amendment of Annex 17 includes:", [
        "Protection of the cockpit",
        "A second general declaration",
        "Waiver of crew visas",
        "The green customs channel",
    ], 0, "The same amendment covers access control and the screening rules for passengers and for cabin and hold baggage."),
    item("A State that receives an aircraft after an unlawful seizure also sends the other relevant facts to:", [
        "ICAO, and to States whose citizens were on board or were killed, injured or taken hostage",
        "Only the airline's insurer",
        "The departure hotel",
        "No other State",
    ], 0, "The State of Registry and the State of the Operator are told of the landing itself by the quickest means."),
    item("Departure of an aircraft that has landed after an unlawful seizure can be allowed when:", [
        "That departure is justified in order to protect lives",
        "The passengers ask to continue",
        "The fuel is paid",
        "Twenty-four hours have passed, in every case",
    ], 0, "Otherwise the aircraft is detained. The safety of the passengers and crew is provided for until the journey can continue."),
    item("The response arrangements a State keeps for unlawful interference must be able to:", [
        "Respond rapidly if the security threat increases",
        "Wait for the next Assembly before any change",
        "Cover facilitation documents only",
        "Replace air traffic control",
    ], 0, "The same organisation protects the safety of passengers, crew, ground staff and the public."),
    item("Baggage reconciliation and control of items left behind by disembarking passengers were added because:", [
        "The earlier standards had been aimed at hijacking rather than sabotage, an attack in flight, or an attack on a facility",
        "Customs duty had changed",
        "Crew certificates had been abolished",
        "General declarations were withdrawn",
    ], 0, "Screening of passengers and their cabin baggage was built up in the same period."),
    item("Code-sharing and other collaborative arrangements are covered in:", [
        "The later amendment of Annex 17, with the management of the response to unlawful interference",
        "Annex 9, as a customs form",
        "Annex 6, as an operations limitation only",
        "The airworthiness chapter",
    ], 0, "That amendment also extends provisions to domestic operations and to national quality control."),
    item("The Aircraft (Security) Rules that govern aircraft and airport security in India are the rules of:", [
        "2011",
        "1937",
        "1934",
        "1920",
    ], 0, "Under those rules the Commissioner of Security is the appropriate authority for Annex 17."),
    item("Private-airport security at Mumbai is the responsibility of:", [
        "MIAL",
        "The Directorate of Security of the Airports Authority, as if Mumbai were an Authority airport",
        "The customs collector",
        "The crew of the arriving aircraft",
    ], 0, "DIAL, CIAL, HIAL and BIAL cover Delhi, Cochin, Hyderabad and Bangalore."),
    item("A regulated agent reports a security incident to:", [
        "The Commissioner of Security, immediately",
        "The passenger, the next day",
        "Only the State of Registry, and only if the aircraft was seized",
        "No one, if catering was not involved",
    ], 0, "The aircraft operator, the aviation security group, the aerodrome operator and a catering operator have the same duty."),
    item("Navigation aids and air traffic services are part of the assistance given:", [
        "To an aircraft subjected to an act of unlawful seizure",
        "Only to an aircraft on a local training flight",
        "Instead of permission to land",
        "Only after the final security report",
    ], 0, "Permission to land is included with that assistance."),
    item("Re-screening is required when:", [
        "Passengers who have already been screened then mix with people who have not been screened",
        "The general declaration is filed",
        "The crew present a crew member certificate",
        "The aircraft is refuelled",
    ], 0, "Their cabin baggage is re-screened as well, before boarding."),
    item("The pilot-in-command is notified when:", [
        "A decision has been made to allow a weapon on board for the protection of the aircraft",
        "A passenger buys duty-free goods",
        "The cargo manifest is in the Annex 9 format",
        "The visa of a crew member is waived",
    ], 0, "That notification follows the notice from the State of embarkation to the State where the weapon will be carried and to the airport of arrival."),
    item("National quality control and the handling of threat information are:", [
        "Among the subjects of the later amendment of Annex 17",
        "Removed from Annex 17",
        "Part of the general declaration only",
        "Left entirely to each cabin crew member",
    ], 0, "Access control, and the measures for passengers and their cabin and hold baggage, are in that same amendment."),
    item("The Director General of the Bureau of Civil Aviation Security is appointed by:", [
        "The Central Government, by a notification in the Official Gazette",
        "The pilot-in-command of the first flight of the day",
        "ICAO, for each airport",
        "The customs collector",
    ], 0, "The Bureau carries out the regulatory and oversight work for civil aviation security."),
]
