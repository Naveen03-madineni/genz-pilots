const SUBJECTS = [
  {
    id: "air-regulations",
    name: "Air Regulations",
    code: "AR",
    duration: 20,
    blurb: "ICAO, Aircraft Act, CAR, licensing and rules of the air.",
  },
  {
    id: "air-navigation",
    name: "Air Navigation",
    code: "NAV",
    duration: 20,
    blurb: "Charts, compass, time, dead reckoning and radio nav.",
  },
  {
    id: "meteorology",
    name: "Aviation Meteorology",
    code: "MET",
    duration: 20,
    blurb: "Atmosphere, clouds, fronts, METAR, TAF and hazards.",
  },
  {
    id: "tech-general",
    name: "Technical General",
    code: "TG",
    duration: 20,
    blurb: "Airframes, engines, systems and performance basics.",
  },
  {
    id: "radio-aids",
    name: "Radio Aids & Instruments",
    code: "RAI",
    duration: 20,
    blurb: "VOR, NDB, ILS, GPS and cockpit instruments.",
  },
  {
    id: "human-perf",
    name: "Human Performance",
    code: "HPL",
    duration: 15,
    blurb: "Physiology, hypoxia, fatigue and CRM for DGCA.",
  },
];

const QUESTIONS = {
  "air-regulations": [
    {
      q: "DGCA in India functions under which ministry?",
      options: [
        "Ministry of Defence",
        "Ministry of Civil Aviation",
        "Ministry of Home Affairs",
        "Ministry of Shipping",
      ],
      answer: 1,
      explain: "The Directorate General of Civil Aviation is the civil aviation safety regulator under the Ministry of Civil Aviation.",
    },
    {
      q: "ICAO Annex 1 primarily deals with:",
      options: ["Rules of the Air", "Personnel Licensing", "Aerodromes", "Airworthiness"],
      answer: 1,
      explain: "Annex 1 covers Personnel Licensing for pilots, ATCOs, engineers and other aviation personnel.",
    },
    {
      q: "A student pilot licence in India is issued under:",
      options: ["Aircraft Rules, 1937", "Motor Vehicles Act", "Companies Act", "IT Act"],
      answer: 0,
      explain: "Licensing of aviation personnel is governed by the Aircraft Rules, 1937.",
    },
    {
      q: "VFR flights generally remain clear of cloud by at least:",
      options: ["100 ft vertically", "1000 ft vertically", "5000 ft vertically", "No separation needed"],
      answer: 1,
      explain: "A typical VFR cloud-clearance requirement is 1000 ft vertically and 1500 m horizontally (check class of airspace).",
    },
    {
      q: "The international distress radio call is:",
      options: ["PAN PAN", "SECURITE", "MAYDAY", "WILCO"],
      answer: 2,
      explain: "MAYDAY is the distress call. PAN PAN is urgency. SECURITE is safety information.",
    },
    {
      q: "Who is ultimately responsible for the safe operation of an aircraft in flight?",
      options: ["ATC", "Operator", "Pilot-in-Command", "DGCA inspector"],
      answer: 2,
      explain: "The Pilot-in-Command has final authority and responsibility for the safety of the flight.",
    },
    {
      q: "A CPL holder must hold a medical certificate of at least:",
      options: ["Class 3", "Class 2", "Class 1", "No medical required"],
      answer: 2,
      explain: "Commercial Pilot Licence privileges require a Class 1 medical certificate.",
    },
    {
      q: "Airspace where IFR and VFR are permitted and ATC separation is provided to IFR only is typically:",
      options: ["Class A", "Class B", "Class D", "Class G"],
      answer: 2,
      explain: "Class D: IFR are separated from IFR. VFR receive traffic information. Class G is uncontrolled.",
    },
  ],
  "air-navigation": [
    {
      q: "1 nautical mile is approximately:",
      options: ["1000 m", "1609 m", "1852 m", "2000 m"],
      answer: 2,
      explain: "One nautical mile equals 1852 metres, based on one minute of latitude.",
    },
    {
      q: "True heading + variation = ",
      options: ["True track", "Magnetic heading", "Compass heading", "Grid heading"],
      answer: 1,
      explain: "Magnetic heading = True heading ± variation (East is least, West is best).",
    },
    {
      q: "UTC is used in aviation because it:",
      options: [
        "Matches IST always",
        "Gives a common world time reference",
        "Is the same as local sunset",
        "Is only for ATCs",
      ],
      answer: 1,
      explain: "Coordinated Universal Time (Zulu) is the worldwide aviation time standard.",
    },
    {
      q: "On a mercator chart, rhumb lines appear as:",
      options: ["Curves", "Straight lines", "Great circles", "Parabolas"],
      answer: 1,
      explain: "A Mercator projection shows rhumb lines (constant track) as straight lines.",
    },
    {
      q: "If TAS is 120 kt and headwind is 20 kt, ground speed is:",
      options: ["140 kt", "120 kt", "100 kt", "20 kt"],
      answer: 2,
      explain: "Ground speed = TAS − headwind component = 120 − 20 = 100 kt.",
    },
    {
      q: "1 degree of latitude is approximately:",
      options: ["10 NM", "60 NM", "100 NM", "360 NM"],
      answer: 1,
      explain: "1° of latitude ≈ 60 nautical miles.",
    },
    {
      q: "Deviation is the error caused by:",
      options: ["Earth’s magnetic field", "Aircraft magnetism", "Wind", "Coriolis"],
      answer: 1,
      explain: "Deviation is compass error due to magnetic fields in the aircraft. Variation is Earth’s magnetic field.",
    },
    {
      q: "Great circle is the shortest distance between two points because it:",
      options: [
        "Follows a constant heading",
        "Is a circle whose plane passes through Earth’s centre",
        "Follows a parallel of latitude",
        "Is always east-west",
      ],
      answer: 1,
      explain: "A great circle is the intersection of the Earth with a plane through its centre — the shortest path on a sphere.",
    },
  ],
  meteorology: [
    {
      q: "ISA sea-level temperature is:",
      options: ["0°C", "15°C", "20°C", "25°C"],
      answer: 1,
      explain: "International Standard Atmosphere sea-level temperature is +15°C.",
    },
    {
      q: "ISA temperature lapse rate in the troposphere is about:",
      options: ["1°C / 1000 ft", "2°C / 1000 ft", "3°C / 1000 ft", "5°C / 1000 ft"],
      answer: 1,
      explain: "ISA lapse rate is approximately 1.98°C per 1000 ft (often taken as 2°C/1000 ft).",
    },
    {
      q: "Cumulonimbus clouds are associated with:",
      options: ["Steady rain only", "Fog", "Thunderstorms and severe turbulence", "Cirrus haze"],
      answer: 2,
      explain: "CB clouds produce thunderstorms, hail, lightning, wind shear and severe turbulence.",
    },
    {
      q: "In a METAR, “NOSIG” means:",
      options: [
        "No significant weather expected",
        "No signal from tower",
        "Night operations",
        "Not signed by MET officer",
      ],
      answer: 0,
      explain: "NOSIG = no significant change expected in the TREND forecast period.",
    },
    {
      q: "Wind reported in aviation METAR is:",
      options: ["True direction", "Magnetic direction", "Grid direction", "Compass direction"],
      answer: 0,
      explain: "METAR/TAF winds are true. Runway heading and ATC surface winds for takeoff/landing are magnetic.",
    },
    {
      q: "A warm front typically brings:",
      options: [
        "Sudden CB and hail first",
        "Layered cloud and steady precipitation",
        "Clear skies immediately",
        "Dust devil only",
      ],
      answer: 1,
      explain: "Warm fronts usually produce extensive stratiform cloud and steady rain or drizzle.",
    },
    {
      q: "QNH is:",
      options: [
        "Pressure at aerodrome elevation",
        "Altimeter setting to read elevation on ground",
        "Flight level pressure 1013 hPa only",
        "Cabin pressure",
      ],
      answer: 1,
      explain: "With QNH set, the altimeter reads aerodrome elevation when the aircraft is on the ground.",
    },
    {
      q: "Wind shear is most dangerous near:",
      options: ["Cruise FL350 in still air", "Take-off and landing", "Hangar", "Dispatch office"],
      answer: 1,
      explain: "Low-level wind shear on approach or take-off can rapidly change airspeed and climb performance.",
    },
  ],
  "tech-general": [
    {
      q: "Lift is produced mainly because of:",
      options: [
        "Engine thrust only",
        "Pressure difference over the wing",
        "Landing gear doors",
        "Cabin pressurisation",
      ],
      answer: 1,
      explain: "Cambered aerofoils create lower pressure on the upper surface, producing a net lift force.",
    },
    {
      q: "Four forces in steady, level, unaccelerated flight are:",
      options: [
        "Lift, weight, thrust, drag",
        "Lift, torque, yaw, roll",
        "Thrust, fuel, oil, hydraulic",
        "Weight, inertia, magnetism, lift",
      ],
      answer: 0,
      explain: "In equilibrium, lift = weight and thrust = drag.",
    },
    {
      q: "A stall occurs when:",
      options: [
        "Engine RPM is idle",
        "Critical angle of attack is exceeded",
        "Flaps are retracted",
        "Fuel is low",
      ],
      answer: 1,
      explain: "Stall is an aerodynamic event at the critical angle of attack, independent of airspeed alone.",
    },
    {
      q: "The purpose of ailerons is to control:",
      options: ["Pitch", "Yaw", "Roll", "Thrust"],
      answer: 2,
      explain: "Ailerons provide roll (lateral) control. Elevator = pitch, rudder = yaw.",
    },
    {
      q: "In a four-stroke piston engine, power is produced in the:",
      options: ["Intake stroke", "Compression stroke", "Power (combustion) stroke", "Exhaust stroke"],
      answer: 2,
      explain: "Ignition of the mixture on the power stroke drives the piston down.",
    },
    {
      q: "Flaps are used mainly to:",
      options: [
        "Increase cruise TAS only",
        "Increase lift at lower speeds for take-off and landing",
        "Reduce fuel density",
        "Steer on ground only",
      ],
      answer: 1,
      explain: "Flaps increase camber (and often area), allowing slower approach and take-off speeds.",
    },
    {
      q: "Centre of gravity must remain within limits because:",
      options: [
        "It only affects paint scheme",
        "It affects stability and control",
        "ATC requires it for radio",
        "It changes magnetic variation",
      ],
      answer: 1,
      explain: "CG outside limits can make the aircraft unstable or uncontrollably heavy in pitch.",
    },
    {
      q: "Detonation in a piston engine is:",
      options: [
        "Normal smooth burning",
        "Explosive uncontrolled combustion",
        "A type of carb icing",
        "Magneto timing check",
      ],
      answer: 1,
      explain: "Detonation is violent explosion of the mixture, which can damage pistons and heads.",
    },
  ],
  "radio-aids": [
    {
      q: "A VOR provides:",
      options: ["Distance only", "Bearing (radial) information", "Glide path only", "Weather radar"],
      answer: 1,
      explain: "VOR is a VHF omni-directional range giving magnetic radials from the station.",
    },
    {
      q: "DME measures distance by:",
      options: [
        "Sound delay",
        "Time between interrogation and reply pulses",
        "ADF needle",
        "Compass rose",
      ],
      answer: 1,
      explain: "DME slant range is derived from the time delay of transponder replies.",
    },
    {
      q: "ILS localizer provides:",
      options: ["Glide path", "Lateral guidance to the runway", "DME only", "TCAS"],
      answer: 1,
      explain: "Localizer gives left/right guidance. Glide slope gives vertical guidance.",
    },
    {
      q: "A typical ILS glide path angle is about:",
      options: ["1°", "3°", "8°", "15°"],
      answer: 1,
      explain: "Standard ILS glide path is approximately 3 degrees.",
    },
    {
      q: "NDB information is displayed on:",
      options: ["HSI only", "ADF indicator", "Altimeter", "Tachometer"],
      answer: 1,
      explain: "Non-Directional Beacon bearings are shown on the ADF (RMI/relative bearing indicator).",
    },
    {
      q: "GPS accuracy depends on:",
      options: [
        "Number and geometry of satellites in view",
        "ADF volume",
        "QNH only",
        "Fuel grade",
      ],
      answer: 0,
      explain: "Satellite geometry (DOP) and number of satellites strongly affect GNSS accuracy.",
    },
    {
      q: "The attitude indicator is gyroscopic and shows:",
      options: ["Heading only", "Pitch and bank", "Turn rate only", "Airspeed"],
      answer: 1,
      explain: "The AI / artificial horizon displays aircraft pitch and roll attitude.",
    },
    {
      q: "Pitot blockage with open static source typically causes the ASI to:",
      options: [
        "Read like an altimeter with altitude change",
        "Always read zero",
        "Show RPM",
        "Unaffected",
      ],
      answer: 0,
      explain: "A blocked pitot with trapped pressure makes ASI vary with altitude like an altimeter.",
    },
  ],
  "human-perf": [
    {
      q: "Hypoxia is a deficiency of:",
      options: ["Carbon dioxide", "Oxygen in the body", "Nitrogen", "Cabin heat"],
      answer: 1,
      explain: "Hypoxia is inadequate oxygen for body tissues, a major high-altitude risk.",
    },
    {
      q: "Time of useful consciousness at 25,000 ft without oxygen is roughly:",
      options: ["Several hours", "A few minutes", "One day", "Unaffected"],
      answer: 1,
      explain: "TUC at FL250 is on the order of 3–5 minutes, and much less at higher levels.",
    },
    {
      q: "The most effective way to reduce spatial disorientation is to:",
      options: [
        "Trust body sensations",
        "Rely on flight instruments",
        "Close both eyes",
        "Turn off the AI",
      ],
      answer: 1,
      explain: "Vestibular illusions are common in IMC; trained instrument scan is the defence.",
    },
    {
      q: "Alcohol can remain a flight-safety factor because it:",
      options: [
        "Never affects the inner ear",
        "Impairs judgement and can worsen hangover hypoxia-like effects",
        "Improves night vision",
        "Is required by DGCA before duty",
      ],
      answer: 1,
      explain: "Alcohol impairs judgement, coordination and vestibular function. Observe bottle-to-throttle rules.",
    },
    {
      q: "The “sterile cockpit” concept means:",
      options: [
        "No passengers ever",
        "No non-essential talk during critical phases",
        "Cockpit must be washed daily",
        "Only captain may speak ever",
      ],
      answer: 1,
      explain: "During taxi, take-off, approach and landing, conversation is limited to flight duties.",
    },
    {
      q: "Hyperventilation is often caused by:",
      options: ["Anxiety and rapid breathing", "Too much oxygen always", "Low RPM", "QNE setting"],
      answer: 0,
      explain: "Stress-induced over-breathing blows off CO2 and can mimic hypoxia symptoms.",
    },
  ],
};

function getSubject(id) {
  return SUBJECTS.find((s) => s.id === id);
}

function getQuestions(subjectId) {
  return QUESTIONS[subjectId] ? QUESTIONS[subjectId].map((q, i) => ({ ...q, id: i })) : [];
}

function getMixedPaper(count = 12) {
  const pool = [];
  SUBJECTS.forEach((s) => {
    getQuestions(s.id).forEach((q) => pool.push({ ...q, subjectId: s.id, subject: s.name }));
  });
  for (let i = pool.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool.slice(0, Math.min(count, pool.length));
}
