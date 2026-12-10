"""Original Ch 2 questions written after reading the organisations chapter.

Wording is original. The chapter's printed question pages are not copied.
Each item was checked against the 16th-edition text of that chapter.
"""


def aq(q, options, answer, explain):
    return {
        "chapter": "organisations",
        "chapter_title": "Ch 2 · International organisations & conventions",
        "q": q,
        "options": options,
        "answer": answer,
        "explain": explain,
        "syllabus_objective": "Ch 2 organisations, checked against the 16th-edition text",
        "source_note": (
            "Original Genz Pilots item. Written after studying the organisations chapter. "
            "Not a printed question from that book."
        ),
        "joshi_topic": "Bali 16th ed. Ch 2 organisations",
    }


BALI_AR_CH2_STUDIED = [
    aq(
        "Under the Chicago Convention, aircraft used in military, customs and police services are:",
        [
            "Civil aircraft, because they are operated by a State",
            "Deemed to be State aircraft, and the Convention applies only to civil aircraft",
            "Exempt from every national law",
            "Required to follow Article 6 scheduled-service permission only",
        ],
        1,
        "Article 3 limits the Convention to civil aircraft. Military, customs and police aircraft are State aircraft. A State aircraft of one contracting State does not fly over or land in another State without authorisation.",
    ),
    aq(
        "Article 5 and Article 6 of the Chicago Convention differ because:",
        [
            "Scheduled international services need the State's special permission, while non-scheduled flights have a right to fly across or in and to stop for non-traffic purposes, subject to the State's conditions",
            "Both kinds of flight may operate with no permission of any kind",
            "Only non-scheduled flights need permission",
            "Article 6 deals with cabotage and Article 5 deals with pilotless aircraft",
        ],
        0,
        "Non-scheduled flights may still be required to land, to follow prescribed routes, or to get special permission. A scheduled international air service over or into a contracting State needs that State's permission.",
    ),
    aq(
        "Cabotage, in Article 7, is the right of a State to refuse another State's aircraft permission to:",
        [
            "Fly across without landing",
            "Pick up passengers, mail or cargo in its territory for hire and carry them to another point in the same territory",
            "Land for fuel only",
            "Carry its own nationality marks",
        ],
        1,
        "That is carriage for reward between two points inside the same State. A contracting State also agrees not to grant that privilege exclusively to one other State or airline.",
    ),
    aq(
        "An aircraft that can be flown without a pilot may fly without a pilot over a contracting State only when:",
        [
            "It stays above FL100",
            "That State has given special authorisation, and the flight is controlled so it does not endanger civil aircraft",
            "It is registered anywhere",
            "The operator files a repetitive flight plan",
        ],
        1,
        "Article 8 requires special authorisation and terms. The State must also see that such flights in regions open to civil aircraft are controlled so they do not create a danger.",
    ),
    aq(
        "Over the high seas, the rules of the air in force are:",
        [
            "The rules of the State of Registry only",
            "Those established under the Chicago Convention",
            "The rules of the State of the operator only",
            "The rules of the nearest FIR, even when they differ from the Convention",
        ],
        1,
        "Article 12 requires each State to keep its rules as uniform as possible with the Convention. Over the high seas, the rules in force are the rules established under the Convention.",
    ),
    aq(
        "An aircraft cannot be validly registered in more than one State. Its nationality is:",
        [
            "The State of the Operator",
            "The State in which it is registered",
            "Always the State of Manufacture",
            "The State it is flying over",
        ],
        1,
        "Article 17 gives the aircraft the nationality of the State of Registry. Article 18 forbids valid dual registration, though registration may be moved from one State to another under that State's own law.",
    ),
    aq(
        "Fuel, oil, spare parts, regular equipment and aircraft stores kept on board an aircraft flying to, from or across a State are:",
        [
            "Always charged import duty on landing",
            "Exempt from customs duty, inspection fees and similar charges, and the aircraft itself is admitted temporarily free of duty",
            "Seized under Article 27",
            "Taxed at twice the rate charged to national aircraft",
        ],
        1,
        "Article 24 is the customs-duty rule. It covers the aircraft on a temporary admission and those items that remain on board.",
    ),
    aq(
        "After an accident in another contracting State involving death, serious injury, or a serious technical defect, the State of Registry:",
        [
            "Must conduct the inquiry itself",
            "Is given the opportunity to appoint observers, and receives the report and findings",
            "Loses all rights once the aircraft has landed",
            "Is forbidden to see the report",
        ],
        1,
        "Article 26 places the inquiry with the State where the accident occurred, as far as its law allows, using ICAO recommended procedure. The State of Registry may appoint observers and must be sent the report and findings.",
    ),
    aq(
        "An aircraft of a contracting State engaged in international navigation must carry, among other documents:",
        [
            "Only the insurance certificate",
            "Its certificate of airworthiness, the licences of the crew, a radio station licence if it has radio, a passenger list if it carries passengers, and a cargo manifest if it carries cargo",
            "The Chicago Convention text",
            "A cabotage permit in every case",
        ],
        1,
        "Those are the documents named in Article 29. The certificate of airworthiness and the crew licences are issued or rendered valid by the State of Registry.",
    ),
    aq(
        "A contracting State may refuse to recognise, for flights over its own territory:",
        [
            "Every foreign licence",
            "Certificates and licences that another State granted to that first State's own nationals",
            "A certificate of registration",
            "Any licence issued by the State of Registry",
        ],
        1,
        "Article 32 reserves that refusal for licences granted to a State's own nationals by another contracting State. Article 33 otherwise requires recognition of certificates and licences of the State of Registry when they meet at least the minimum standards under the Convention.",
    ),
    aq(
        "If a State cannot comply with an International Standard, or does not amend its rules after a Standard is amended, it must notify ICAO. For an amendment, notice to the Council is due within:",
        [
            "60 days of adoption of the amendment",
            "Three years",
            "24 hours",
            "The next Assembly only",
        ],
        0,
        "Article 38 requires immediate notification of differences. When a Standard is amended, a State that does not make the matching change notifies the Council within sixty days, or says what action it proposes. The Council then tells the other States.",
    ),
    aq(
        "ICAO became a specialised agency of the United Nations in 1947. Its highest body is the Assembly, which:",
        [
            "Meets at least once every three years, with one vote for each contracting State",
            "Meets every month and is limited to 36 States",
            "Is appointed by the Secretary General",
            "Has no vote for the larger States",
        ],
        0,
        "The Assembly is the highest body. The Council is 36 contracting States elected by the Assembly. The Council elects its President. The Secretary General is appointed by the Council.",
    ),
    aq(
        "The Air Navigation Commission has:",
        [
            "19 members appointed by the Council",
            "193 members, one from each ICAO State",
            "5 members elected by pilots",
            "36 members, the same as the Council",
        ],
        0,
        "The Council appoints the 19 members of the Air Navigation Commission. The Committee on Unlawful Interference has 15 members, also appointed by the Council.",
    ),
    aq(
        "ICAO headquarters is in Montreal. International Standards are:",
        [
            "Material whose uniform application is recognised as necessary for the safety or regularity of international air navigation",
            "Optional notes that States may ignore with no notification",
            "Only regional supplementary procedures",
            "Company operations manuals",
        ],
        0,
        "Recommended Practices are material whose uniform application is desirable for safety, regularity or efficiency. Annexes 2, 6, 7 and 8 contain Standards and no Recommended Practices. The other 15 Annexes contain both.",
    ),
    aq(
        "Procedures for Air Navigation Services (PANS) are approved by the Council for worldwide use because they are mainly:",
        [
            "Operating procedures not yet ready to be Standards, or material too detailed and too often amended to sit in an Annex",
            "Binding national Acts",
            "Regional procedures for one ICAO region only",
            "Differences filed under Article 38",
        ],
        0,
        "Regional Supplementary Procedures have a similar status, but the Council approves them only for the region concerned. Technical manuals give guidance that amplifies the Standards, Recommended Practices and PANS.",
    ),
    aq(
        "India ratified the International Air Services Transit Agreement. That agreement covers:",
        [
            "The first freedom, to fly across without landing, and the second freedom, to land for non-traffic purposes",
            "The third, fourth and fifth freedoms",
            "Cabotage inside India",
            "Only State aircraft",
        ],
        0,
        "Those two are the technical freedoms, for scheduled international air services. The International Air Transport Agreement, which adds the third, fourth and fifth freedoms, was not ratified by India.",
    ),
    aq(
        "The third freedom and the fourth freedom are:",
        [
            "Fly across without landing, and land for fuel",
            "Set down traffic taken on in the aircraft's own State, and pick up traffic destined for the aircraft's own State",
            "Cabotage and pilotless flight",
            "Rights that exist only for non-scheduled flights",
        ],
        1,
        "Third freedom: put down passengers, mail and cargo taken on in the State of the aircraft's nationality. Fourth freedom: take on passengers, mail and cargo destined for that State. Fifth freedom carries traffic between two other contracting States.",
    ),
    aq(
        "For the Tokyo Convention of 1963, an aircraft is in flight, for the scope of the Convention, from:",
        [
            "The moment power is applied for take-off until the landing run ends",
            "Door closure until the first cruise level",
            "Pushback until the parking brake is set",
            "Engine start until engine shutdown only",
        ],
        0,
        "That is the Convention's own definition for when it applies. The commander's restraint powers use a different interval: from all external doors being closed after embarkation until a door is opened for disembarkation.",
    ),
    aq(
        "Under the Tokyo Convention, the aircraft commander may require other crew members to help restrain a person, but passengers:",
        [
            "Must help whenever the commander orders it",
            "May be requested or authorised to help, and may also act without that authority if immediate action is necessary to protect the aircraft or people",
            "May never touch another person",
            "Have the same police powers as the State of Registry",
        ],
        1,
        "The commander may impose reasonable restraint to protect safety, keep order, or deliver the person to the authorities. Crew assistance may be required. Passenger assistance may be requested, not required.",
    ),
    aq(
        "The Hague Convention of 1970 and the Montreal Convention of 1971 divide the subject this way:",
        [
            "Hague deals with unlawful seizure of aircraft, and Montreal 1971 deals with other unlawful acts against the safety of civil aviation",
            "Both deal only with passenger tickets",
            "Hague deals with customs duty and Montreal deals with registration marks",
            "Neither was ratified by India",
        ],
        0,
        "Hague requires severe punishment and extradition of hijackers. Montreal 1971 covers violence on board, destroying an aircraft in service, planting a device, damaging a navigation facility, and false communications that endanger an aircraft in flight. India ratified both, and also the 1988 Montreal Protocol and the 1991 convention on marking plastic explosives.",
    ),
    aq(
        "The Montreal Protocol of 1988 extended the unlawful-acts rules to:",
        [
            "Offences at an aerodrome serving international civil aviation, including attacks on people, airport facilities, aircraft not in service, and airport services",
            "Only offences over the high seas",
            "Customs duty on fuel",
            "Pilot licensing",
        ],
        0,
        "The 1991 Montreal convention, signed on 1 March 1991, is about marking plastic explosives so they can be detected. It is a different convention from the 1971 safety convention.",
    ),
    aq(
        "The Warsaw Convention of 1929, as described in this chapter, unifies rules on:",
        [
            "Documents for passengers, baggage and cargo, the airline's financial liability, and which courts may hear a claim",
            "Rules of the air over the high seas",
            "Aircraft registration marks",
            "Search and rescue regions",
        ],
        0,
        "It applies to international carriage of people, luggage or goods for reward, and also to free carriage by an air transport undertaking. It does not apply to carriage under a postal convention. Of the later instruments listed with it, the chapter says India has ratified the Warsaw Convention and the Hague Protocol of 1955.",
    ),
    aq(
        "The Rome Convention of 1952 deals with damage by an aircraft to persons or property on the ground. In this chapter, India:",
        [
            "Has not ratified it",
            "Has ratified it and made the operator's liability unlimited",
            "Applies it only to State aircraft",
            "Replaced it with the Tokyo Convention",
        ],
        0,
        "The convention makes the operator liable for that surface damage, limits the sum by the weight of the aircraft, and requires insurance. It replaced the 1933 Rome Convention and the 1938 Brussels Protocol. The chapter states that India has not ratified it.",
    ),
    aq(
        "The Ministry of Civil Aviation, at Rajiv Gandhi Bhavan, administers the Aircraft Act, 1934 and the Aircraft Rules, 1937. The DGCA's work includes:",
        [
            "Registration of civil aircraft, airworthiness, licensing of pilots and air traffic controllers, aerodrome certification, and air operator certificates",
            "Only airport shops and car parks",
            "Railway accident inquiry",
            "Customs duty at seaports",
        ],
        0,
        "DGCA is the safety regulator. It also enforces civil aviation rules, coordinates with ICAO, and investigates accidents and incidents. The Ministry has administrative control over DGCA, the Bureau of Civil Aviation Security, and other listed bodies.",
    ),
    aq(
        "The Airports Authority of India was formed on 1 April 1995 by merging:",
        [
            "The International Airports Authority of India and the National Airports Authority",
            "DGCA and BCAS",
            "Air India and Indian Airlines only",
            "ICAO and the Ministry",
        ],
        0,
        "AAI develops and runs airports and civil enclaves, manages Indian airspace as accepted by ICAO, and provides ATS, CNS aids, visual aids, and aeronautical information such as the AIP and NOTAMs at airports under its jurisdiction.",
    ),
]
