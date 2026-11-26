"""Original Radio Aids & Instruments practice.

Topic headings follow the public ATPL Radio Navigation syllabus map
(properties of waves through GNSS). Independently written.

Not copied from CAE Oxford / Oxford Aviation Academy Radio Navigation.
Not that book’s revision papers. Not official DGCA papers.
"""

NOTE = (
    "Original Genz Pilots Radio Aids practice. Syllabus heading only. "
    "Not copied from Oxford Radio Navigation or any printed Q-bank."
)


def rq(chapter, q, options, answer, explain):
    return {
        "chapter": chapter,
        "chapter_title": "",
        "q": q,
        "options": options,
        "answer": answer,
        "explain": explain,
        "source_note": NOTE,
    }


RAI_EXTRA_QUESTIONS = [
    # 1 Properties of radio waves
    rq(
        "radio-waves",
        "The speed of a radio wave in free space is about:",
        ["300 m/s", "3 × 10⁸ m/s", "162 kt", "The same as sound in air"],
        1,
        "Electromagnetic waves travel at the speed of light, about 300 000 km/s or 3 × 10⁸ m/s (about 162 NM per millisecond in nav rules of thumb).",
    ),
    rq(
        "radio-waves",
        "Wavelength (λ), frequency (f) and speed of light (c) are related by:",
        ["λ = f / c", "λ = c / f", "λ = c × f", "f = λ / c"],
        1,
        "λ = c / f. Higher frequency means shorter wavelength. Keep units consistent (Hz and metres).",
    ),
    rq(
        "radio-waves",
        "A frequency of 121.5 MHz (VHF emergency) has a wavelength of about:",
        ["2.5 m", "25 m", "25 cm", "121 m"],
        0,
        "λ = 300 / f(MHz) metres as a cockpit rule. 300 / 121.5 ≈ 2.5 m. That is VHF.",
    ),
    rq(
        "radio-waves",
        "The plane of polarisation of a radio wave is the plane of the:",
        ["Magnetic field only", "Electric field", "Aircraft heading", "Ionosphere"],
        1,
        "Polarisation is defined by the electric-field vector. A vertical whip is vertically polarised.",
    ),
    rq(
        "radio-waves",
        "VHF communications used in civil aviation sit in which band?",
        ["LF", "HF", "VHF (around 118–137 MHz)", "SHF only"],
        2,
        "Airband COM is VHF. HF is for long-range (oceanic). UHF appears in DME, SSR, glide path.",
    ),
    rq(
        "radio-waves",
        "To compare phase of two signals for a navaid, they must:",
        ["Have the same amplitude", "Have the same frequency", "Be exactly 180° apart always", "Be HF only"],
        1,
        "Phase comparison is meaningless unless both waves share a frequency. VOR compares a 30 Hz reference with a 30 Hz variable.",
    ),
    # 2 Propagation
    rq(
        "propagation",
        "HF long-range voice mainly uses which path?",
        ["Line of sight only", "Sky wave, refracted in the ionosphere", "DME pulse pairs", "Laser"],
        1,
        "HF bounces off the ionosphere (sky wave). VHF/UHF are essentially line of sight. LF/MF can follow the ground wave.",
    ),
    rq(
        "propagation",
        "VHF and UHF navaids (VOR, ILS loc, DME) are limited mainly by:",
        ["Skip zone every night", "Radio horizon / line of sight and antenna height", "Solar-only blackouts at all ranges", "Cabin altitude"],
        1,
        "They do not rely on sky wave. Range grows with aircraft and station height (radio horizon).",
    ),
    rq(
        "propagation",
        "Attenuation of a radio wave generally increases when:",
        ["Frequency falls and air is dry", "Frequency rises, and rain/terrain absorb energy", "You fly at night only", "QNH is 1013"],
        1,
        "Higher frequency is more easily absorbed (rain, foliage, oxygen/water vapour at SHF). Inverse-square spreading also cuts power with range.",
    ),
    rq(
        "propagation",
        "A skip zone is the region:",
        ["Inside the DME cone of confusion only", "Beyond ground-wave range but before the first sky-wave return", "Always at FL410", "Under an ILS glide path"],
        1,
        "Typical of HF/MF: too far for ground wave, too near for the ionospheric bounce. You hear nothing useful there.",
    ),
    rq(
        "propagation",
        "Super-refraction (ducting) can make a VHF/UHF signal:",
        ["Stop at 1 NM always", "Travel farther than the usual radio horizon", "Change into HF", "Zero the altimeter"],
        1,
        "Temperature inversions can trap the wave. Radar and VHF may see unusually far — or miss a target in a hole.",
    ),
    # 3 Modulation
    rq(
        "modulation",
        "Amplitude modulation (AM) means:",
        ["Frequency of the carrier is swung by the audio", "Amplitude of the carrier is varied by the information", "Only pulses exist, never a carrier", "Polarisation flips each second"],
        1,
        "VHF COM is AM so two transmitters on the same frequency can still be heard as a squeal. FM would capture one and hide the other.",
    ),
    rq(
        "modulation",
        "A typical NDB identification is sent as:",
        ["A Mode S address", "Morse on the LF/MF carrier (NON A1A / A2A as published)", "A VOR radial number", "SSR squawk 7700"],
        1,
        "Listen to the ident before you use the needle. No ident, or the wrong ident, means do not home on it.",
    ),
    rq(
        "modulation",
        "Pulse modulation is the basis of:",
        ["VHF COM only", "Primary radar and DME ranging", "NDB music", "ADF night effect"],
        1,
        "Short pulses, time of flight. Radar range = c × t / 2. DME uses pulse pairs and a reply delay.",
    ),
    # 4 Antennae
    rq(
        "antennae",
        "A half-wave dipole is about:",
        ["Half the wavelength of the frequency in use", "Half the TAS in metres", "Always 2 m regardless of band", "The same as a GPS L1 wavelength at HF"],
        0,
        "Aerial size tracks wavelength. That is why VHF aerials are short and LF ADF sense aerials are long wires or large loops.",
    ),
    rq(
        "antennae",
        "The ADF loop aerial is used because a loop has:",
        ["No polar diagram", "A figure-of-eight polar diagram (two nulls) used to find the bearing", "Only GPS sensitivity", "ILS glide-path antennas"],
        1,
        "Two nulls 180° apart. A sense aerial (omni) resolves which null is the station. Together they drive the ADF needle.",
    ),
    rq(
        "antennae",
        "Directivity of an aerial means:",
        ["It radiates or receives better in some directions than others", "It only works at night", "It sets QFE", "It is always isotropic"],
        0,
        "Radar dishes, ILS arrays and VOR alidades are directional by design. A simple whip is closer to omni.",
    ),
    # 5 Doppler
    rq(
        "doppler",
        "The Doppler effect on a radio return is a change of:",
        ["Colour of the paint", "Received frequency caused by relative motion along the line of sight", "QNH", "Magnetic dip"],
        1,
        "Closing → higher frequency. Opening → lower. Weather radar and older Doppler nav used that shift.",
    ),
    rq(
        "doppler",
        "Airborne Doppler navigation (the older ground-speed system) measured:",
        ["Only fuel flow", "Frequency shift of returns from the ground to find GS and drift", "ILS glide path", "Cabin altitude"],
        1,
        "Beams looked ahead/aft and left/right. Smooth sea or calm desert could starve the returns. IRS/GNSS replaced it on modern types.",
    ),
    # 6 VDF
    rq(
        "vdf",
        "A VDF QDM is:",
        ["True heading to fly in a hold", "Magnetic heading to steer to the ground station (no wind)", "DME slant range", "A transponder code"],
        1,
        "QDM = magnetic TO the station. QDR = magnetic FROM. QTE = true FROM. QUJ = true TO. Wind still gives drift — it is a heading to the station in still air.",
    ),
    rq(
        "vdf",
        "Class A VDF bearings are the most accurate class in the old ICAO grouping. You should still:",
        ["Treat them as a certified ILS", "Use them as a backup fix, not as sole means through cloud on a precision approach", "Ignore ident", "Replace GNSS always"],
        1,
        "VDF is a ground DF on your VHF. Useful when lost or as a homing aid. It is not a substitute for a published ILS or RNP procedure.",
    ),
    rq(
        "vdf",
        "VDF uses which aircraft radio?",
        ["HF only", "The VHF COM you are already transmitting on", "ADF loop only", "Weather radar"],
        1,
        "You talk, the ground aerial finds your bearing. That is why a short transmission is enough for a ‘steer’.",
    ),
    # 7 ADF
    rq(
        "adf",
        "NDBs used for ADF operate in roughly which band?",
        ["VHF 108–118 MHz", "LF/MF (about 190–1750 kHz as published)", "L1 GPS", "SHF weather radar"],
        1,
        "Low frequency, long wavelength, ground-wave by day, extra sky-wave trouble at night.",
    ),
    rq(
        "adf",
        "Relative bearing 090° with heading 020°M gives a magnetic bearing to the NDB of:",
        ["070°", "110°", "020°", "180°"],
        1,
        "MB = heading + relative bearing (mod 360). 020 + 090 = 110°M to the beacon.",
    ),
    rq(
        "adf",
        "Night effect on ADF is mainly from:",
        ["DME jitter", "Sky-wave (ionospheric) returns that fade and hunt the needle after sunset", "Too many VORs", "QFE setting"],
        1,
        "Worst around dusk/dawn and at longer ranges. Do not chase a wandering needle. Cross-check another aid.",
    ),
    rq(
        "adf",
        "Coastal refraction of an NDB bearing is largest when:",
        ["You cross the coast at 90°", "Your inbound track cuts the coast at a shallow angle", "You are over land 200 NM from any sea", "The beacon is a VOR"],
        1,
        "The wave speeds up over water and bends. A shallow cut gives the biggest error.",
    ),
    rq(
        "adf",
        "Thunderstorm effect on ADF:",
        ["Does not exist", "The needle may point at lightning (a strong discharge) instead of the NDB", "Improves accuracy", "Only affects ILS"],
        1,
        "A CB is a huge spark transmitter. Believe the weather radar, not a twitching ADF in a storm.",
    ),
    rq(
        "adf",
        "Quadrantal error of ADF comes from:",
        ["Earth convergency", "The airframe bending the field; it is worst on the quadrants (about 045/135/225/315 relative)", "Variation", "Mach tuck"],
        1,
        "Loop is calibrated / compensated on a compass swing type of ADF check. Residual error remains in the quadrants.",
    ),
    # 8 VOR
    rq(
        "vor",
        "A conventional VOR finds the aircraft’s radial by:",
        ["Timing a DME pulse only", "Phase difference between a 30 Hz reference and a 30 Hz variable signal", "ADF relative bearing", "Mode C altitude"],
        1,
        "Reference is omni (FM on a subcarrier). Variable is the rotating cardioid (AM). Phase 0–360° = radial FROM the beacon.",
    ),
    rq(
        "vor",
        "Civil VOR frequencies are in:",
        ["LF", "VHF 108.00–117.95 MHz (with ILS loc sharing the 108–112 odd-decimal slots)", "HF", "L2 GPS"],
        1,
        "Even decimals in 108–112 are VOR. Odd are localizers. Above 112 MHz is VOR/DME country.",
    ),
    rq(
        "vor",
        "The CDI is centred with a FROM flag and OBS 090. You are:",
        ["On the 270° radial inbound", "On the 090° radial (east of the VOR)", "Over the cone only", "On the ILS GP"],
        1,
        "OBS sets the course. FROM + 090 = you are on 090 outbound. TO + 090 would be inbound on that same radial (from the west).",
    ),
    rq(
        "vor",
        "Reverse sensing on a VOR CDI happens if you:",
        ["Fly a heading opposite to the selected OBS course", "Set QFE", "Turn off the ident", "Use DME"],
        0,
        "Selecting 090 but flying heading 270 with the needle centred the ‘wrong way’ is the classic trap. Fly the heading that matches the OBS, or use an HSI.",
    ),
    rq(
        "vor",
        "The cone of confusion over a VOR is where:",
        ["DME fails forever", "The TO/FROM and CDI become unreliable close overhead", "The beacon is always UHF", "Variation is zero"],
        1,
        "Fly heading, wait to pass, then recapture the radial on the other side. Do not chase the needle overhead.",
    ),
    rq(
        "vor",
        "A Doppler VOR (DVOR) is preferred at some sites because it:",
        ["Needs no ident", "Is less sensitive to site-error from nearby buildings/terrain than a CVOR", "Works on LF", "Replaces GNSS"],
        1,
        "The Doppler array puts the variable information on a different principle so bearing error from reflections is smaller.",
    ),
    # 9 ILS
    rq(
        "ils",
        "The ILS localizer provides:",
        ["Vertical guidance only", "Lateral guidance along the extended runway centreline", "Slant range only", "Weather returns"],
        1,
        "Loc = left/right. Glide path = up/down. Together they are a precision approach (when GP is used).",
    ),
    rq(
        "ils",
        "A standard ILS glide-path angle is about:",
        ["1°", "3°", "10°", "15°"],
        1,
        "About 3°. Steeper paths exist at some mountain or noise-abatement runways and will be charted.",
    ),
    rq(
        "ils",
        "ILS localizer frequencies are:",
        ["HF", "VHF in the 108.10–111.95 MHz odd-decimal channels, paired with a UHF glide path", "L1 GPS", "75 MHz only"],
        1,
        "You tune the loc. The receiver automatically pairs the GP. Markers, where still used, are 75 MHz.",
    ),
    rq(
        "ils",
        "A false glide path can exist at a steeper angle. You avoid it by:",
        ["Capturing from above at high speed", "Approaching from below the path, checking height vs range (or DME) against the plate", "Ignoring the loc", "Setting QFE to 1013"],
        1,
        "A 6°-ish false lobe is a known trap. Capture from below, and the range/height check must match 300 ft/NM on a 3° path.",
    ),
    rq(
        "ils",
        "CAT I versus CAT II/III is mainly about:",
        ["Paint colour of the runway", "Decision height / RVR minima and the required airborne and ground equipment", "VOR radials", "ADF night effect"],
        1,
        "Lower DH/RVR needs better ILS, lighting, autoland or HUD as approved, and crew qualification.",
    ),
    rq(
        "ils",
        "Marker beacons (where still installed) identify:",
        ["N1 RPM", "Ranges along the approach (OM / MM, sometimes IM)", "SSR codes", "Hold entries"],
        1,
        "Outer marker ≈ glideslope intercept height check. Middle marker near CAT I DH on older plates. Many fields now use DME or GNSS instead.",
    ),
    # 10 MLS
    rq(
        "mls",
        "Microwave Landing System (MLS) differs from ILS mainly because it:",
        ["Uses LF beacons", "Uses a time-referenced scanning microwave beam and can offer wider azimuth/elevation coverage", "Is an NDB", "Has no ident"],
        1,
        "MLS was meant to replace ILS. GNSS/SBAS and ILS CAT III won most of the world. Know the principle for the exam.",
    ),
    rq(
        "mls",
        "MLS operates in which part of the spectrum?",
        ["VHF COM band", "SHF / C-band microwave", "LF", "Visible light"],
        1,
        "Microwave = short wavelength, high frequency, line of sight, smaller aerials, less FM-broadcast interference than ILS.",
    ),
    # 11 Radar principles
    rq(
        "radar-principles",
        "Primary radar range is found from:",
        ["Phase of a VOR", "Time for a pulse to go to the target and back (range = c t / 2)", "QNH", "ADF relative bearing"],
        1,
        "Two-way trip, hence divide by two. 12.36 μs per NM two-way is the classic radar constant.",
    ),
    rq(
        "radar-principles",
        "A longer pulse length, other things equal, gives:",
        ["Better minimum range and range resolution", "Worse minimum range and poorer range discrimination, but more energy on the target", "More VOR radials", "A lower PRF always"],
        1,
        "Short pulse: see close-in, split two nearby targets. Long pulse: stronger echo at long range. Pulse compression tries to get both.",
    ),
    rq(
        "radar-principles",
        "Maximum unambiguous radar range is set mainly by:",
        ["Variation", "PRF (waiting long enough for the echo before the next pulse)", "Cabin heat", "Fuel grade"],
        1,
        "If the next pulse goes out too soon, a late echo is painted as a short-range ghost. Low PRF → long max range.",
    ),
    rq(
        "radar-principles",
        "Angular resolution of a radar is better when the beam is:",
        ["Wider", "Narrower (larger dish or higher frequency for the same dish)", "HF sky wave", "Unmodulated CW with no antenna"],
        1,
        "Beamwidth ≈ k λ / diameter. Weather radar dishes are sized for X-band so cells can be told apart.",
    ),
    # 12 Ground radar
    rq(
        "ground-radar",
        "Primary surveillance radar (PSR) sees an aircraft by:",
        ["The transponder code only", "Skin paint — energy reflected from the airframe", "GNSS only", "The NDB ident"],
        1,
        "No transponder needed. Weaker, cluttered, no identity or Mode C. SSR adds those.",
    ),
    rq(
        "ground-radar",
        "Approach radar compared with en-route radar typically uses:",
        ["A slower scan and longer range only", "Shorter range, faster update, finer resolution near the field", "LF ground wave", "ADF loops"],
        1,
        "You need frequent paints on final. En-route radars look farther with a slower aerial.",
    ),
    # 13 AWR
    rq(
        "weather-radar",
        "Airborne weather radar is mainly:",
        ["An NDB receiver", "A primary radar looking ahead for precipitation (and mapping in MAP mode)", "A DME interrogator", "SSR Mode S"],
        1,
        "Rain and hail scatter X-band well. Cloud droplets often do not. Dry hail and wet hail look different. Tilt so you paint the cell, not the ground.",
    ),
    rq(
        "weather-radar",
        "A black hole behind a bright cell on weather radar often means:",
        ["Clear air forever", "Attenuation — energy was soaked in the cell; there may be more weather in the shadow", "The radar has failed", "You should fly through the core"],
        1,
        "Do not assume the far side is benign. Increase gain carefully, tilt, and deviate early. Never use radar as a licence to penetrate CB.",
    ),
    rq(
        "weather-radar",
        "In WX mode, radar tilt that is too far down will:",
        ["Only show satellites", "Paint ground clutter and hide weather", "Tune ILS", "Set the altimeter"],
        1,
        "Tilt with range and altitude so the beam cuts the storm at the height you care about. Mapping mode is a different job.",
    ),
    # 14 SSR
    rq(
        "ssr",
        "SSR interrogation and reply frequencies are:",
        ["108 and 112 MHz", "1030 MHz up, 1090 MHz down", "75 MHz both ways", "L1 and L2 GPS"],
        1,
        "Ground interrogates at 1030. Transponder replies at 1090. That is also why TCAS uses the same pair.",
    ),
    rq(
        "ssr",
        "Mode A (3/A) provides:",
        ["Pressure altitude", "The squawk / identity code", "DME range", "Glide-path angle"],
        1,
        "Mode C is altitude. Mode S adds a unique 24-bit address and selective calls. IDENT is SPI, a flash for the controller.",
    ),
    rq(
        "ssr",
        "Squawk 7700 / 7600 / 7500 mean, in order:",
        ["Normal / ground / test", "Emergency / radio fail / unlawful interference", "VFR / IFR / SVFR", "Mode S / A / C"],
        1,
        "7700 emergency, 7600 comm fail, 7500 hijack. Know them cold. 2000 is often the conspicuity/reset code where published.",
    ),
    rq(
        "ssr",
        "Fruit in SSR talk is:",
        ["A GPS satellite", "Unwanted replies from interrogations meant for another radar", "DME jitter", "ADF coastal error"],
        1,
        "Synchronous garble is two aircraft in the same beam answering together. Mode S and improved interrogators cut both problems.",
    ),
    # 15 DME
    rq(
        "dme",
        "DME measures:",
        ["Ground range always", "Slant range from the time between interrogation and reply", "True altitude", "Drift only"],
        1,
        "Overhead at 6000 ft you still see about 1 NM. Error is large when high and close; small when far away.",
    ),
    rq(
        "dme",
        "DME operates in:",
        ["VHF COM", "UHF, paired with VOR or ILS channels", "LF", "Visible light"],
        1,
        "You tune the VOR/ILS frequency; the pair selects the DME channel. Ident is Morse, often one DME ident for every three VOR idents.",
    ),
    rq(
        "dme",
        "In search, a DME interrogator:",
        ["Stays silent", "Sends a jittered pulse-pair pattern and looks for replies with the same jitter", "Uses ADF", "Reads QNH"],
        1,
        "Jitter is your signature so you do not lock onto someone else’s replies. Once in track, the rate drops to spare the transponder.",
    ),
    rq(
        "dme",
        "A DME transponder can become overloaded. Then it typically:",
        ["Shuts the airport", "Replies to the strongest interrogations and may reduce sensitivity (weaker/far aircraft lose lock first)", "Switches to HF", "Gives glide path"],
        1,
        "Classic teaching: about 100 aircraft in track. The far ones drop out first. You will see search again.",
    ),
    # 16 RNAV
    rq(
        "rnav",
        "Area navigation (RNAV) means you can:",
        ["Only fly outbound on a VOR radial", "Navigate on a track that is not tied to overflying a ground beacon, using waypoints", "Never use GNSS", "Ignore fuel"],
        1,
        "Waypoints defined by lat/long or by range/bearing from a navaid. The FMS mixes DME/DME, VOR/DME, IRS, GNSS as allowed.",
    ),
    rq(
        "rnav",
        "RNP 1, in simple terms, requires the system to keep you within about:",
        ["10 NM of track 95% of the time", "1 NM of track 95% of the time, with integrity alerting", "1 ft of the ILS GP", "No monitoring"],
        1,
        "RNP = RNAV plus onboard performance monitoring and alerting. The number is the accuracy in NM.",
    ),
    rq(
        "rnav",
        "A fly-by waypoint, compared with fly-over:",
        ["Must be flown exactly overhead", "Lets the FMS turn early so the outbound leg is captured smoothly", "Is only used on NDB holds", "Disables autothrust"],
        1,
        "Fly-over is used when the procedure needs you over the point (some missed-approach and missed-hold starts). Read the chart.",
    ),
    # 17 EFIS
    rq(
        "efis",
        "A PFD typically shows:",
        ["Only N1", "Attitude, speed tape, altitude tape and heading/track cues together", "Only DME", "Only the cabin temp"],
        1,
        "Primary flight display. The ND/EHSI beside it is the map: rose, arc, plan, weather, TCAS.",
    ),
    rq(
        "efis",
        "An EHSI / navigation display in ARC or MAP mode is chosen so that:",
        ["The altimeter fails", "Range and mode match the phase of flight (10 NM on arrival, 320 NM in cruise)", "ADF night effect vanishes", "You can ignore the compass"],
        1,
        "Too much range and you cannot see the next waypoint. Too little and you lose SA on weather and traffic.",
    ),
    rq(
        "efis",
        "A comparator warning such as ‘PITCH DISAGREE’ means:",
        ["Fuel is low", "The two attitude sources disagree — fly the standby and sort it", "ILS is captured", "You should follow the failed side"],
        1,
        "Do not average two bad pictures. Standby instruments, QRH, and tell ATC if it affects the approach.",
    ),
    # 18 GNSS
    rq(
        "gnss",
        "GNSS position is based on:",
        ["VOR phase", "Time of flight from several satellites (need four for 3D + time)", "ADF loops", "QFE"],
        1,
        "Each satellite gives a sphere of position. Four clocks/ranges solve lat, long, alt and your cheap clock error.",
    ),
    rq(
        "gnss",
        "RAIM lets the receiver:",
        ["Increase TAS", "Check integrity using extra satellites so a bad measurement can be flagged", "Replace Mode C", "Tune ILS"],
        1,
        "If RAIM is predicted lost, do not fly a GNSS approach that requires it. SBAS (e.g. GAGAN in India) can provide integrity without RAIM in the same way.",
    ),
    rq(
        "gnss",
        "A typical GPS L1 civil frequency is about:",
        ["1090 MHz", "1575.42 MHz", "75 MHz", "121.5 MHz"],
        1,
        "UHF/L-band. Line of sight to space. The ionosphere still delays the signal; dual-frequency and SBAS help.",
    ),
    rq(
        "gnss",
        "SBAS (WAAS / EGNOS / GAGAN) improves GNSS by:",
        ["Turning off satellites", "Broadcasting corrections and integrity from geostationary satellites", "Replacing DME ident", "Changing variation"],
        1,
        "That is what lets you fly LPV / APV approaches with vertical guidance without an ILS at many fields.",
    ),
    rq(
        "gnss",
        "HDOP / PDOP becoming large means:",
        ["Satellite geometry is poor; accuracy is worse", "You have too many satellites", "The ADF is failed", "QNH is high"],
        0,
        "Dilution of precision. Clustered satellites in one part of the sky = bad geometry. The receiver may warn or drop to DR/IRS.",
    ),
]
