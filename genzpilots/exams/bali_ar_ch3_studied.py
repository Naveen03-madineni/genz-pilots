"""Original Ch 3 questions written after reading the nationality and registration chapter.

Wording is original. The chapter's printed question pages are not copied.
Each item was checked against the 16th-edition text of that chapter.
"""


def aq(q, options, answer, explain):
    return {
        "chapter": "registration",
        "chapter_title": "Ch 3 · Nationality and registration marks",
        "q": q,
        "options": options,
        "answer": answer,
        "explain": explain,
        "syllabus_objective": "Ch 3 registration marks, checked against the 16th-edition text",
        "source_note": (
            "Original Genz Pilots item. Written after studying the nationality and registration chapter. "
            "Not a printed question from that book. chapter-match"
        ),
        "joshi_topic": "Bali 16th ed. Ch 3 registration marks",
    }


BALI_AR_CH3_STUDIED = [
    aq(
        "Annex 7 nationality marks are chosen from the nationality symbols in the radio call signs that:",
        [
            "Each operator invents for its fleet",
            "The ITU allocates to the State of Registry",
            "ICAO issues separately from any radio plan",
            "Are always three numbers",
        ],
        1,
        "The State picks its nationality mark from the symbols in the call signs the ITU has allocated to it. The same Annex also sets how letters and numbers are used, and where they are placed on lighter-than-air and heavier-than-air aircraft.",
    ),
    aq(
        "A common mark, for two or more States carrying out joint operations, comes from the block the ITU allotted beginning:",
        [
            "4YA",
            "VT",
            "AT",
            "SOS",
        ],
        0,
        "The chapter states that the ITU allotted symbols from 4YA for common marks used in joint operations. VT is India's civil nationality mark, not a common mark.",
    ),
    aq(
        "The certificate of registration must be:",
        [
            "Kept only in the operator's office",
            "Carried in the aircraft at all times",
            "Shown only at the first flight of the year",
            "Replaced by the insurance certificate",
        ],
        1,
        "Annex 7 requires the aircraft to be registered and gives States a sample certificate. That certificate is carried in the aircraft at all times.",
    ),
    aq(
        "The identification plate is inscribed with at least the nationality or common mark and the registration mark. It is made of:",
        [
            "Paper, kept in the flight manual",
            "Fireproof metal or another fireproof material, fixed in a prominent position near the main entrance",
            "Paint only, with no plate",
            "A plastic card carried by the pilot",
        ],
        1,
        "On an unmanned free balloon the plate is fixed conspicuously on the outside of the payload. On a remotely piloted aircraft it is near the main entrance or compartment, or on the outside if there is no entrance or compartment.",
    ),
    aq(
        "A registration mark assigned by the State of Registry is:",
        [
            "Letters, numbers, or both, of 1 to 5 characters",
            "Always exactly two letters",
            "A six-digit number in every State",
            "The same as the flight number",
        ],
        0,
        "It may be letters, numbers, or a combination, and it is 1 to 5 characters. The State of Registry or the common-mark registering authority assigns it. India's own civil mark uses three letters after VT.",
    ),
    aq(
        "Letter combinations used as a registration mark must not be ones that can be confused with:",
        [
            "The five-letter groups of the International Code of Signals, Q-code groups beginning with Q, SOS, or urgent signals such as XXX, PAN and TTT",
            "Any word in English",
            "The aircraft type name",
            "The departure aerodrome designator",
        ],
        0,
        "Those groups already have a meaning in signalling. A registration mark that looks like SOS, a Q code, or an urgency signal would be unsafe.",
    ),
    aq(
        "On a heavier-than-air aircraft, the nationality and registration marks on the wings must be at least:",
        [
            "50 cm high",
            "20 cm high",
            "1 metre high",
            "The same size as the airline logo",
        ],
        0,
        "The wing marks are at least 50 cm high. The marks on the fuselage, or equivalent structure, and on the vertical tail are also at least 50 cm, and the characters in each group are the same height.",
    ),
    aq(
        "For an unmanned free balloon, the size of the marks is decided by:",
        [
            "The State of Registry, taking account of the size of the payload",
            "A fixed height of 50 cm, the same as other lighter-than-air aircraft",
            "The pilot at each launch",
            "The aerodrome operator",
        ],
        0,
        "Other lighter-than-air aircraft use marks at least 50 cm high. Unmanned free balloons are the exception: the State of Registry sets the measurements for the payload the plate is fixed to.",
    ),
    aq(
        "In India, the authority that registers an aircraft and grants the certificate of registration is:",
        [
            "The Central Government",
            "The aerodrome operator",
            "ICAO headquarters",
            "The insurance company",
        ],
        0,
        "The Central Government registers the aircraft and issues the certificate. The Director General keeps the register of aircraft registered in India. That register is open to public inspection and is also on the DGCA website.",
    ),
    aq(
        "A certificate of registration for a leased aircraft must also show:",
        [
            "Only the paint scheme",
            "The validity of the lease, and the name, nationality and address of both the lessor and the lessee",
            "The passenger list",
            "The MEL",
        ],
        1,
        "Every certificate shows the type, constructor's number, year of manufacture, marks, owner, usual station, date of registration and period of validity. A lease adds the lease period and the parties.",
    ),
    aq(
        "DGCA may cancel an Indian registration when the certificate of airworthiness has expired for:",
        [
            "Five years or more",
            "Thirty days",
            "One flight",
            "Any period, with no other ground required",
        ],
        0,
        "Other grounds include a registration that breaks the rules, false information, the aircraft being more suitably registered elsewhere, destruction or permanent withdrawal, the public interest, and a lease that has expired or been terminated.",
    ),
    aq(
        "The ITU allotted India the nationality symbols AT to AW. Civil aircraft registered in India are marked:",
        [
            "VT, then a hyphen, then three letters, for example VT-EPC",
            "AT, then a hyphen, then three letters",
            "4YA, then a hyphen, then the type",
            "IN, then five numbers",
        ],
        0,
        "India still uses the pre-Independence civil mark VT, in Roman characters and without ornamentation. The chapter's Air Force example is written VU-AWB. An unmanned aircraft uses U followed by six letters or numbers, for example UB67DFC.",
    ),
    aq(
        "Nationality and registration marks on an Indian aircraft must be:",
        [
            "Painted or fixed so they are equally permanent, kept clean and visible, and also put with the owner's name and address on the owner's nameplate",
            "Written in pencil on the panel",
            "Shown only inside the cabin",
            "Changed by the pilot for each flight",
        ],
        0,
        "The form is the one the Director General specifies. The marks stay clean and visible. The owner's nameplate carries the marks together with the registered owner's full name and address.",
    ),
    aq(
        "The name of an aircraft, or the owner's name and emblem, may be displayed only when:",
        [
            "The size, place, shape and colour do not hide the nationality and registration marks or get confused with them",
            "They replace the nationality mark",
            "They are larger than the registration mark",
            "The aircraft is a State aircraft",
        ],
        0,
        "Other advertisements, signs and lettering are not allowed on the outside unless the rules or the Director General permit them. An aircraft that is not a State aircraft must not carry a mark reserved for State aircraft.",
    ),
    aq(
        "National flags or national colours on an aircraft must be displayed so that:",
        [
            "They are distinct and are not likely to be confused with military markings",
            "They cover the registration mark",
            "They match a military aircraft exactly",
            "They replace VT",
        ],
        0,
        "Flags and colours are allowed when they stay distinct from military markings. They must not make the aircraft look like a military aircraft.",
    ),
    aq(
        "In a lease, the lessor and the lessee are:",
        [
            "The party that furnishes the aircraft, and the party that uses it",
            "The pilot and the cabin crew",
            "The State of Registry and ICAO",
            "The insurer and the passenger",
        ],
        0,
        "A lease is an agreement to furnish an aircraft for hire, for a set period or a set number of flights. The lessee operator must hold the economic and operating authority, keep operational control, and provide the crew, ground staff, dispatch and ground facilities.",
    ),
    aq(
        "An aircraft-leasing company at GIFT City must be:",
        [
            "Registered with the IFSC and approved by the IFSCA",
            "Approved only by the local aerodrome",
            "A part of ICAO",
            "Registered in Montreal",
        ],
        0,
        "GIFT City, at Gandhinagar in Gujarat, is India's first International Financial Services Centre, set up under the Special Economic Zone Act, 2005. An IFSC serves customers outside the domestic economy. The IFSCA regulates financial products, services and institutions there.",
    ),
]
