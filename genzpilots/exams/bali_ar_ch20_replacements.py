"""Chapter 20 replacements. Printed question pages were not used."""


def item(stem, options, answer, explain):
    return {
        "chapter": "accident",
        "chapter_title": "Ch 20 · Accident and incident",
        "q": stem,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": (
            "Original Genz Pilots item. Written from the accident and incident chapter. "
            "Not a printed question from that book. chapter-match"
        ),
    }


CH20_REMOVED = [
    "After an accident, wreckage should generally be:",
    "The PIC\u2019s duty after an accident, when able, includes:",
    "A serious incident is investigated because:",
    "Cockpit voice and flight data recorders after an accident are:",
    "Notification of an accident should be made:",
    "An accident, as distinct from an incident, involves:",
    "Mandatory reporting of accidents and serious incidents applies to:",
    "Cockpit voice recordings are protected so that:",
    "The investigator-in-charge is:",
    "An accredited representative is appointed by:",
    "ADREP is:",
    "A go-team is:",
    "The first duty of the PIC after an accident on the ground is:",
    "If dangerous goods were on board an aircraft that has crashed, the PIC or the operator must:",
    "Crew statements to the investigator should be:",
    "A safety recommendation from an investigation is:",
    "Securing an accident site includes:",
    "The operator cooperates with the investigation by:",
    "The State of the Operator and the State of Registry are notified because:",
    "Photographs of the untouched wreckage matter because:",
    "A pilot who suspects an accident was caused by a particular component should:",
    "Family and media questions about why the aircraft crashed are answered by:",
    "An incident that is not serious is still worth reporting when:",
    "After an accident the PIC still has to:",
]

CH20_NEW = [
    item("States that may take part in an Annex 13 investigation include the States of:", [
        "Occurrence, Registry, Operator, Design and Manufacture",
        "The passengers only",
        "The fuel supplier only",
        "The aerodrome restaurant",
    ], 0, "The Annex states their rights and responsibilities. The final report goes to the appropriate States and to ICAO, in one of ICAO's working languages."),
    item("A State that was asked for information, facilities or experts, and that provided them, may:", [
        "Appoint an accredited representative to take part in the investigation",
        "Stop the investigation",
        "Publish the cause before the report",
        "Remove the recorders for a company inquiry",
    ], 0, "The entitlement follows from giving that help to the State that is conducting the investigation."),
    item("The State of the Operator's Annex 13 duties apply when the aircraft is leased, chartered or interchanged and:", [
        "That State is not the State of Registry, and it carries out some or all of the Registry's functions under the Annex",
        "The flight is a private flight in any case",
        "The aircraft is below 5 700 kg only",
        "No investigation is opened",
    ], 0, "Otherwise the specifications follow accidents and incidents wherever they occurred, unless a provision says otherwise."),
    item("When the aircraft's maximum mass is over 100 000 kg, the State of Design and the State of Manufacture, after a request to take part:", [
        "Tell the State of Occurrence so that their representative can be present",
        "Take over the investigation from the State of Occurrence",
        "Have no role",
        "Send the report only to the operator",
    ], 0, "The State in which the accident took place is the one that starts the investigation under Annex 13."),
    item("For a manned aircraft, the accident period runs from:", [
        "The time a person boards with the intention of flight until all such persons have disembarked",
        "Engine start until engine shutdown only",
        "Take-off until touchdown only",
        "The filing of the flight plan until landing",
    ], 0, "For an unmanned aircraft it runs from when the aircraft is ready to move for the purpose of flight until it comes to rest at the end of the flight and the primary propulsion system is shut down."),
    item("An injury is fatal, for this definition, when death results:", [
        "Within thirty days of the date of the accident",
        "Within 48 hours",
        "Only if it is immediate",
        "Within seven days",
    ], 0, "Injuries from natural causes, self-inflicted injuries, injuries inflicted by other persons, and injuries to stowaways hiding outside the areas normally available to passengers and crew, are excepted."),
    item("A serious injury includes:", [
        "Hospitalisation for more than 48 hours, starting within seven days of the injury",
        "Any bruise",
        "A simple fracture of a finger only",
        "Airsickness",
    ], 0, "It also includes a fracture of any bone other than the simple fractures the definition excepts, which the text begins with fingers, a laceration causing severe haemorrhage or nerve or muscle damage, injury to an internal organ, second or third degree burns, and verified exposure to infectious substances or injurious radiation."),
    item("Damage counts as an accident when it:", [
        "Adversely affects the structural strength, performance or flight characteristics",
        "Is limited to one tyre",
        "Is a small dent in the skin",
        "Is a hole in the radome from a bird",
    ], 0, "The definition excepts, among other things, a single engine including its cowlings, propellers, antennas, tyres, brakes, wheels, fairings, panels, landing gear, doors, windscreens, small dents or punctures in the skin, and minor damage to rotor blades, including hail or bird-strike holes in the radome."),
    item("An aircraft is missing when:", [
        "The wreckage has not been located and the official search has been terminated",
        "It is ten minutes late",
        "Radio contact is lost for one minute",
        "It diverts",
    ], 0, "The accident definition also covers an aircraft that is completely inaccessible, as well as fatal or serious injury and the damage case."),
    item("A serious incident is an incident in which:", [
        "The circumstances indicate a high probability of an accident",
        "Any delay is recorded",
        "The flight is cancelled before boarding",
        "A passenger complains about the meal",
    ], 0, "The same boarding-to-disembarking period applies. The printed examples are guidance and are not a complete list."),
    item("A significant incident is one in which:", [
        "An accident or a serious incident could have occurred if the risk had not been kept inside safety margins",
        "The aircraft is destroyed",
        "A person dies within thirty days",
        "The wreckage cannot be found",
    ], 0, "That is a lower step than a serious incident, which already indicates a high probability of an accident."),
    item("An air traffic incident, in this chapter, is:", [
        "A serious occurrence related to the provision of air traffic services, for example faulty procedures, non-compliance, or a failure of ground facilities",
        "Any delay at the gate",
        "A passenger medical case only",
        "A bird on the aerodrome fence",
    ], 0, "A pilot reports an incident of major significance on the air-ground frequency during the flight, so the facts can be established at once."),
    item("After landing, an air traffic incident report form is sent:", [
        "As promptly as possible, and in any case within 24 hours, to the Director General of Civil Aviation, attention Director Air Safety, with a copy to the Executive Director (ATM) of the Airports Authority of India",
        "Only if someone asks a year later",
        "To the passengers",
        "After the next C of A renewal",
    ], 0, "The initial radio report gives the aircraft identification, the type of incident, for example an aircraft proximity, and the incident details."),
    item("Notice of an accident or incident is sent by the pilot-in-command, or if the pilot-in-command cannot, by the owner, operator or hirer:", [
        "As soon as reasonably practicable, and in any case not later than 24 hours after becoming aware of it",
        "Within seven days by ordinary post only",
        "Only after the final report",
        "Only if the aircraft is foreign",
    ], 0, "It goes to the Aircraft Accident Investigation Bureau and the Director General of Civil Aviation by the quickest means. If it happened in India, the District Magistrate and the officer in charge of the nearest police station are also informed, including the place."),
    item("The same notification is also sent to the Aircraft Accident Investigation Bureau by:", [
        "The aerodrome operator, the air traffic services in charge, and the DGCA where that applies",
        "The passengers only",
        "The insurer only",
        "No other person",
    ], 0, "In India the Director General of the Aircraft Accident Investigation Bureau institutes and conducts the investigation, whatever the aircraft's registration."),
    item("The investigator-in-charge of an accident or a serious incident that must be notified has:", [
        "Unhampered access to the wreckage and to flight recorders and air traffic records, and unrestricted control so the examination is not delayed",
        "Access only after the operator has finished its own inquiry",
        "No control over the wreckage",
        "Authority only over the passenger list",
    ], 0, "The aircraft and its contents are not removed or interfered with except by a person acting under the authority of the Director General, AAIB."),
    item("Search and rescue may move the aircraft or its contents only so far as is necessary to:", [
        "Extricate people or animals, prevent destruction by fire or another cause, or prevent damage or obstruction to the public, to air navigation, or to other transport",
        "Start the repair",
        "Return it to the operator the same day",
        "Clear the site for the next departure in every case",
    ], 0, "If the aircraft is wrecked on water, it may be moved to a place of safety to the extent the search and rescue requires."),
    item("Passenger and crew luggage may be taken off after it has been photographed and weighed, under the supervision of:", [
        "A police officer, a magistrate, an officer of the Aircraft Accident Investigation Bureau, or a person authorised by the Director General, AAIB",
        "Any passenger",
        "The cabin crew alone, with no record",
        "The fuel company",
    ], 0, "Goods need the supervision and agreement of an AAIB officer or a person authorised by the Director General, AAIB. Mail is removed under a police officer, a magistrate, an officer of Posts and Telegraphs, or an AAIB officer."),
    item("Cockpit voice and airborne image recordings shall not be used for:", [
        "Disciplinary, civil, administrative or criminal proceedings against employees, operational personnel or organisations",
        "The accident investigation",
        "Nothing; they may be played in any court as a first step",
        "Identifying the aircraft",
    ], 0, "The investigator-in-charge still has access to the flight recorders for the investigation."),
    item("A forced landing is an incident, as is:", [
        "Landing in an unairworthy condition, having to return to the aerodrome of departure, or the aircraft's position becoming unknown for any period",
        "A normal arrival",
        "A death within thirty days, which is an accident",
        "A missing aircraft whose search has ended",
    ], 0, "An incident is also damage or injury that does not meet the accident definition, or any case in which the safety of the aircraft, its occupants, or other people or property is jeopardised."),
    item("Examples that are likely to be serious incidents include:", [
        "A near collision that needed an avoidance manoeuvre, a fire or smoke that was put out, and a fuel emergency declared by the pilot",
        "A late boarding only",
        "A change of parking stand",
        "A normal go-around in good weather with no other event",
    ], 0, "Also listed are a take-off or landing on a closed, occupied or unassigned runway, flight-crew incapacitation, and a runway incursion of severity A. Doc 9870 is the manual on runway-incursion severity."),
    item("Take-off and landing incidents that are given as serious-incident examples include:", [
        "Undershooting, overrunning, and running off the side of the runway",
        "A normal landing in the touchdown zone",
        "Vacating at the first taxiway",
        "A go-around above decision height with no other event",
    ], 0, "System failures or weather that caused, or could have caused, difficulty in controlling the aircraft are in the same list."),
    item("The national rules used with Annex 13 in this chapter are:", [
        "The Aircraft (Investigation of Accidents and Incidents) Rules, 2017, and CAR Section 5, Air Safety, Series C, Part I, effective 26 February 2020",
        "The Aircraft Rules on registration marks only",
        "Annex 12 only",
        "The wake-turbulence table",
    ], 0, "The purpose stated at the start of the chapter is to identify causes so that the occurrence is not repeated."),
    item("An uncontained turbine-engine failure that is not itself an accident is listed as:", [
        "A typical example of a serious incident",
        "A normal incident that need not be reported",
        "Outside the accident period",
        "A facilitation matter",
    ], 0, "The same list includes structural failures and multiple system malfunctions that seriously affect the operation, and the release of a slung load or other external load."),
]
