"""Extra original Meteorology MCQs for DGCA CAR Section 7 Series B headings.

Written from standard aviation meteorology. Not official DGCA papers.
Not copied from I.C. Joshi or any other textbook.
Correct answers are placed on A, B, C and D in turn.
"""


def syllabus_more_questions(mq):
    rows = []

    # Index of the correct option in each list below. The rotating key was
    # pointing at a wrong choice on many items, so a right pick was marked wrong.
    keys = [
        0, 1, 2, 3, 0, 1, 2, 3, 2, 2,
        3, 0, 1, 0, 2, 1, 2, 1, 2, 1,
        1, 2, 2, 1, 1, 2, 3, 0, 1, 2,
        0, 2, 2, 1, 1, 1, 1, 1, 1, 2,
        2, 0, 1, 2, 1, 2, 1, 0, 1, 2,
        0, 1, 1, 1, 1, 1, 1, 1, 1, 1,
        0, 1, 1, 1, 1, 0, 3, 1, 1, 1,
        1, 1, 1, 0, 1, 1, 1, 1, 1, 1,
        1, 1, 1, 1, 1, 1, 1, 1, 1, 0,
        1, 3, 1, 1, 1, 0, 1, 1, 1, 1,
    ]
    if len(keys) != 100:
        raise RuntimeError("Meteorology answer keys are incomplete")

    def add(chapter, q, options, explain, difficulty, objective):
        rows.append(
            mq(chapter, q, options, keys[len(rows)], explain, difficulty, objective)
        )

    # --- Atmosphere / ISA / altimetry ---
    add(
        "temp-pressure",
        "ICAO ISA mean sea-level pressure is:",
        ["1013.25 hPa", "1000 hPa", "990 hPa", "1030 hPa"],
        "The International Standard Atmosphere uses 1013.25 hPa (29.92 inHg) at mean sea level, with +15°C.",
        "easy",
        "1.1 ISA — sea-level pressure",
    )
    add(
        "atmosphere",
        "In the ISA troposphere, temperature falls with height at about:",
        ["1°C / 1000 ft", "2°C / 1000 ft", "3°C / 1000 ft", "5°C / 1000 ft"],
        "ISA lapse is about 1.98°C per 1000 ft, taught as 2°C/1000 ft, up to the tropopause. DALR is the steeper 3°C figure.",
        "easy",
        "1.1 ISA — temperature lapse",
    )
    add(
        "atmosphere",
        "The layer where most weather occurs is the:",
        ["Stratosphere", "Mesosphere", "Troposphere", "Thermosphere"],
        "Nearly all clouds, fronts and turbulence that affect flight sit in the troposphere, below the tropopause.",
        "easy",
        "1.1 Atmosphere — vertical structure",
    )
    add(
        "atmosphere",
        "ISA tropopause in the standard model is about:",
        ["5000 ft and 0°C", "18000 ft and −20°C", "25000 ft and −40°C", "36090 ft and −56.5°C"],
        "ICAO ISA places the tropopause at 11 km (36 090 ft) with temperature about −56.5°C. Real tropopause height varies with latitude.",
        "intermediate",
        "1.1 ISA — tropopause",
    )
    add(
        "density-humidity",
        "Density of air decreases when:",
        ["Temperature rises or pressure falls", "Temperature falls and pressure rises", "Only humidity falls", "You descend in cold air"],
        "Warm air and low pressure both reduce density. High density altitude means poorer climb and a longer take-off.",
        "easy",
        "1.1 Density",
    )
    add(
        "altimetry",
        "QNH set on the altimeter subscale makes the instrument read:",
        ["Height above the aerodrome", "Altitude above mean sea level", "Flight level on 1013 hPa only", "Radio height"],
        "QNH is the sea-level pressure setting. On the ground the altimeter should then show aerodrome elevation.",
        "easy",
        "1.1 Altimetry — QNH",
    )
    add(
        "altimetry",
        "QFE set on the subscale makes the altimeter read approximately:",
        ["Flight level", "True altitude over the sea", "Height above the aerodrome", "Pressure altitude always"],
        "QFE is the aerodrome pressure. On the runway the altimeter reads about zero. Circuit height is then height above the field.",
        "easy",
        "1.1 Altimetry — QFE",
    )
    add(
        "altimetry",
        "Flying from high pressure toward low pressure without resetting QNH, true altitude is:",
        ["Higher than indicated", "Exactly the indicated altitude", "Unchanged because temperature compensates", "Lower than indicated"],
        "The altimeter over-reads as you fly into lower pressure. Memory: from high to low, look out below.",
        "intermediate",
        "1.1 Altimetry — pressure error",
    )
    add(
        "altimetry",
        "In air colder than ISA, for a given indicated altitude, true altitude is:",
        ["Higher than indicated", "The same", "Lower than indicated", "Always FL100"],
        "Cold air is denser, so the pressure surfaces are closer together. True altitude is lower than the altimeter shows. Hot to cold, look out below.",
        "intermediate",
        "1.1 Altimetry — temperature error",
    )
    add(
        "altimetry",
        "Pressure altitude is indicated when the subscale is set to:",
        ["QFE", "QNH of the field", "1013.25 hPa", "The regional QNH plus 10 hPa"],
        "Pressure altitude uses the standard setting 1013.25 hPa. Flight levels are pressure altitudes.",
        "easy",
        "1.1 Pressure altitude",
    )
    add(
        "altimetry",
        "Near sea level, 1 hPa of pressure is roughly:",
        ["3 ft", "10 ft", "100 ft", "about 27–30 ft"],
        "A common cockpit rule is about 30 ft per hPa near sea level (about 27 ft in the ISA formula). The figure shrinks aloft.",
        "intermediate",
        "1.1 Pressure–height",
    )
    add(
        "atmosphere",
        "Ozone that absorbs much ultraviolet radiation is mainly in the:",
        ["Stratosphere", "Troposphere", "Mesosphere", "Thermosphere"],
        "The ozone layer sits in the stratosphere, with the greatest amount around 20–30 km. It is not the gas that drives day-to-day weather.",
        "easy",
        "1.1 Composition — ozone",
    )
    add(
        "density-humidity",
        "Water vapour in the atmosphere is important because it:",
        ["Is always 21% by volume", "Can condense, release latent heat and form cloud", "Fixes the ISA lapse at 3°C", "Replaces nitrogen above FL100"],
        "Water vapour is the variable gas. Condensation releases latent heat, which is why saturated air cools more slowly than dry air.",
        "easy",
        "1.1 Water vapour",
    )
    add(
        "atmosphere",
        "A temperature inversion means temperature:",
        ["Increases with height", "Falls at about 2°C per 1000 ft", "Falls at the dry adiabatic lapse rate", "Stays constant with height"],
        "An inversion means temperature rises with height. It is a very stable layer. It caps haze, smoke and low cloud and resists vertical mixing.",
        "easy",
        "1.1 Inversion",
    )
    add(
        "altimetry",
        "Transition altitude is the altitude at or below which:",
        ["You must use 1013 only", "You set QFE for the cruise", "Vertical position is an altitude on QNH", "Radio altitude replaces the pressure altimeter"],
        "Below the transition altitude you fly altitudes on QNH. Above the transition level you fly flight levels on 1013.25 hPa.",
        "intermediate",
        "1.1 Transition altitude",
    )

    # --- Wind ---
    add(
        "wind",
        "Coriolis force in the northern hemisphere deflects moving air to the:",
        ["Left", "Right", "Vertical only", "Towards the equator always"],
        "Coriolis is to the right in the northern hemisphere and to the left in the southern hemisphere. It is zero at the equator and strongest at the poles.",
        "easy",
        "1.2 Wind — Coriolis",
    )
    add(
        "wind",
        "Buys Ballot’s law in the northern hemisphere: stand with your back to the wind and the low pressure is:",
        ["On your right", "Straight ahead", "On your left", "Directly behind"],
        "Surface wind is backed from the geostrophic direction, but the low is still on your left when you face downwind in the northern hemisphere.",
        "intermediate",
        "1.2 Buys Ballot",
    )
    add(
        "wind",
        "Geostrophic wind blows:",
        ["Straight across isobars from high to low", "Along straight isobars, with low on the left in the NH", "Only at night", "From the equator to the pole at the surface"],
        "Aloft, Coriolis balances the pressure gradient, so wind flows along straight isobars. Friction near the ground slows the wind and turns it toward low pressure.",
        "intermediate",
        "1.2 Geostrophic wind",
    )
    add(
        "wind",
        "Tightly spaced isobars mean:",
        ["Light wind", "No wind", "A strong pressure gradient and stronger wind", "Only a sea breeze"],
        "Wind speed rises with the pressure gradient. Close isobars or contours mean a strong wind.",
        "easy",
        "1.2 Pressure gradient",
    )
    add(
        "wind",
        "A sea breeze typically blows:",
        ["From land to sea by day", "From sea to land by day", "Only above the tropopause", "From sea to land at night"],
        "By day the land heats faster, air rises, and cooler air flows onshore. At night the land breeze is the reverse.",
        "easy",
        "1.2 Local winds — sea breeze",
    )
    add(
        "wind",
        "A katabatic wind is:",
        ["An upslope wind by day", "A downslope drainage of cooler air", "The core of a jet stream", "A monsoon burst"],
        "Cold dense air drains down a slope at night (katabatic). Anabatic flow is the daytime upslope wind.",
        "easy",
        "1.2 Katabatic wind",
    )
    add(
        "jet-streams",
        "A jet stream is a strong narrow current, commonly defined as at least about:",
        ["10 kt", "30 kt", "60 kt", "400 kt"],
        "A jet is often defined as a wind of 60 kt or more in a relatively narrow band, usually near the tropopause.",
        "easy",
        "1.2 Jet stream — definition",
    )
    add(
        "wind",
        "Clear-air turbulence is most often found:",
        ["Inside thick stratus", "In the core of fog", "Near jet streams and sharp wind shear", "Only on the runway"],
        "CAT is turbulence without cloud, especially on the edges of jets and in strong vertical wind shear.",
        "intermediate",
        "1.2 CAT",
    )
    add(
        "wind",
        "Surface friction makes the wind, compared with the wind aloft:",
        ["Faster and more parallel to the isobars", "Slower and turned toward lower pressure", "Always easterly", "Independent of the isobars"],
        "Friction reduces speed, so Coriolis weakens and the wind crosses the isobars toward the low.",
        "intermediate",
        "1.2 Friction",
    )
    add(
        "wind",
        "A gust is:",
        ["A lasting change of the mean wind for hours", "A short-lived increase above the mean wind", "Only a change of QNH", "A type of cloud"],
        "A gust is a brief peak. A squall is a sudden strong increase that lasts longer, often with a shower or front.",
        "easy",
        "1.2 Gust and squall",
    )
    add(
        "wind",
        "Wind direction in a METAR is:",
        ["Magnetic, from which it blows", "True, toward which it blows", "True, from which it blows", "Always runway heading"],
        "METAR and TAF winds are degrees true, the direction from which the wind is blowing. ATC surface wind for take-off is magnetic.",
        "intermediate",
        "1.2 Wind reporting",
    )
    add(
        "jet-streams",
        "The subtropical jet is typically found:",
        ["At the surface on the equator", "Near the polar tropopause only", "On the winter pole", "In the upper troposphere on the poleward side of the Hadley cell"],
        "The subtropical jet sits near 30° latitude in the upper troposphere. The polar-front jet is farther poleward and more variable.",
        "intermediate",
        "1.2 Subtropical jet",
    )

    # --- Thermo ---
    add(
        "thermo",
        "Relative humidity is 100% when:",
        ["Temperature equals dew point", "Temperature is 15°C", "The air is dry adiabatic", "QNH is 1013"],
        "At saturation, temperature and dew point are equal and relative humidity is 100%. Further cooling produces condensation.",
        "easy",
        "1.3 Humidity — saturation",
    )
    add(
        "thermo",
        "Dew point is the temperature at which:",
        ["ISA lapse stops", "Air becomes saturated if cooled at constant pressure", "DALR equals 2°C", "The tropopause forms"],
        "Cool the air to its dew point and water vapour condenses if nuclei are present. A small dew-point depression means the air is moist.",
        "easy",
        "1.3 Dew point",
    )
    add(
        "thermo",
        "The dry adiabatic lapse rate is about:",
        ["1°C / 1000 ft", "1.5°C / 1000 ft", "3°C / 1000 ft", "6.5°C / 1000 ft"],
        "Unsaturated rising air cools at about 3°C per 1000 ft (about 9.8°C/km). That is steeper than the ISA environmental rate.",
        "easy",
        "1.3 DALR",
    )
    add(
        "thermo",
        "The saturated adiabatic lapse rate is less than the DALR because:",
        ["Latent heat is released by condensation", "Coriolis warms the parcel", "Pressure always rises in cloud", "Nitrogen condenses"],
        "Condensation frees latent heat, so saturated air cools more slowly, often taught as about 1.5°C per 1000 ft. The exact SALR varies with temperature.",
        "intermediate",
        "1.3 SALR",
    )
    add(
        "thermo",
        "Air is absolutely unstable when the environmental lapse rate is:",
        ["Less than the SALR", "Between SALR and DALR", "Greater than the DALR", "Zero (an inversion)"],
        "If the surroundings cool faster than even dry air, a lifted parcel stays warmer and keeps rising. That is absolute instability.",
        "intermediate",
        "1.3 Stability",
    )
    add(
        "thermo",
        "Conditional instability means the environmental lapse rate is:",
        ["Greater than the DALR", "Less than the SALR", "Between the SALR and the DALR", "Negative only"],
        "Unsaturated air may be stable, but once it saturates and follows the SALR it can become unstable. That is conditional instability.",
        "intermediate",
        "1.3 Conditional instability",
    )
    add(
        "thermo",
        "A Foehn (Föhn) wind on the lee side of a range is typically:",
        ["Colder and wetter", "Warmer and drier", "Saturated at the surface", "A katabatic glacier wind only"],
        "Moist air drops moisture on the windward slope. Descent on the lee side warms at the DALR, so the air arrives warmer and drier.",
        "intermediate",
        "1.3 Foehn",
    )
    add(
        "thermo",
        "Latent heat is absorbed from the air when:",
        ["Water vapour condenses", "Water evaporates or ice melts", "Air descends dry", "An inversion forms"],
        "Evaporation and melting take heat from the surroundings. Condensation and freezing give heat back.",
        "easy",
        "1.3 Latent heat",
    )
    add(
        "thermo",
        "A rising unsaturated parcel cools at the DALR until it reaches:",
        ["The tropopause always", "The condensation level, then the SALR", "Standard 1013 hPa", "The ozone layer"],
        "The lifting condensation level is where the parcel’s temperature meets its dew point. Above that, cloud and the SALR apply.",
        "intermediate",
        "1.3 Condensation level",
    )
    add(
        "thermo",
        "Absolute humidity and mixing ratio both describe:",
        ["Only wind speed", "How much water vapour is in the air", "ISA temperature only", "Altimeter subscale"],
        "Mixing ratio is the mass of water vapour per mass of dry air. Relative humidity also depends on temperature.",
        "easy",
        "1.3 Moisture measures",
    )

    # --- Clouds / fog ---
    add(
        "clouds-fog",
        "Cloud forms when moist air is cooled to saturation, usually by:",
        ["Descent", "Ascent and expansion", "Only mixing with dry air", "An increase of pressure"],
        "Rising air expands and cools. If it reaches saturation, cloud droplets form on nuclei.",
        "easy",
        "1.4 Cloud formation",
    )
    add(
        "clouds-fog",
        "Cumulus and cumulonimbus are:",
        ["High ice clouds only", "Heap / convective clouds", "Layered sheet clouds only", "Fog types"],
        "Cumulus family clouds grow vertically. Stratus family clouds are sheets. Cirrus is high and icy.",
        "easy",
        "1.4 Cloud genera",
    )
    add(
        "clouds-fog",
        "Cirrus cloud is typically:",
        ["Low water stratus", "A thunderstorm", "High, made of ice crystals", "Fog on the runway"],
        "Cirrus, cirrostratus and cirrocumulus sit in the high étage and are ice. A halo often means cirrostratus.",
        "easy",
        "1.4 High cloud",
    )
    add(
        "clouds-fog",
        "Radiation fog is most likely:",
        ["On a windy sunny afternoon", "Over a warm sea by day", "On a clear, calm night with moist air", "Inside a cold front updraught"],
        "The ground cools by radiation, chills the air to its dew point, and light wind (a few knots) mixes a shallow layer. Strong wind lifts it into stratus.",
        "easy",
        "1.4 Radiation fog",
    )
    add(
        "clouds-fog",
        "Advection fog forms when:",
        ["Warm moist air moves over a colder surface", "Cold air sinks and warms", "Only a mountain wave breaks", "The dew point falls fast in dry air"],
        "Classic sea fog and coastal fog: warm moist air is cooled from below as it drifts over cold water or cold ground.",
        "easy",
        "1.4 Advection fog",
    )
    add(
        "clouds-fog",
        "Steam fog (arctic sea smoke) forms when:",
        ["Warm rain falls through cold air", "Very cold air lies over warmer water", "A warm front approaches", "The sky is overcast and wind is calm"],
        "Water evaporates into the cold air and immediately re-condenses. It looks like smoke over lakes or the sea.",
        "intermediate",
        "1.4 Steam fog",
    )
    add(
        "clouds-fog",
        "Hill fog is essentially:",
        ["Radiation fog in a valley only", "Cirrus on a ridge", "Cloud sitting on high ground", "A dust storm"],
        "If the condensation level is below the hill tops, cloud on the hill is fog for anyone on the surface.",
        "easy",
        "1.4 Hill fog",
    )
    add(
        "clouds-fog",
        "Visibility in mist, in the usual METAR sense, is:",
        ["Less than 1000 m", "1000 m or more, but less than 5000 m", "More than 10 km", "Zero by definition"],
        "Fog is visibility below 1000 m. Mist is 1000 m up to, but not including, 5000 m. Haze is particles with visibility often under 5000 m.",
        "intermediate",
        "1.4 Mist and fog",
    )
    add(
        "clouds-fog",
        "A halo around the sun or moon usually indicates:",
        ["Low stratus", "Cumulonimbus overhead", "Cirrostratus ice crystals", "Dust only"],
        "Refraction through a sheet of ice crystals produces a halo, often ahead of a warm front.",
        "easy",
        "1.4 Optical signs",
    )
    add(
        "clouds-fog",
        "Lenticular cloud downwind of a ridge suggests:",
        ["A sea breeze front only", "Mountain waves and possible turbulence", "Radiation fog", "A decaying high"],
        "Standing lenticular clouds mark a wave. Rotor cloud below can mean severe turbulence even if the sky looks partly clear.",
        "intermediate",
        "1.4 Mountain wave",
    )

    # --- Precipitation ---
    add(
        "precip",
        "Rain that evaporates before reaching the ground is called:",
        ["Virga", "Hail", "Drizzle from stratus only", "Rime"],
        "Virga is precipitation streaks that dry up in unsaturated air below the cloud. It can still produce wind shear.",
        "easy",
        "1.5 Virga",
    )
    add(
        "precip",
        "Drizzle usually falls from:",
        ["Cumulonimbus", "Thick stratus or stratocumulus", "Cirrus", "A clear sky"],
        "Drizzle is small drops from shallow layered cloud. Showers come from convective cloud.",
        "easy",
        "1.5 Drizzle",
    )
    add(
        "precip",
        "Hail is formed in:",
        ["Thin cirrus", "Radiation fog", "Strong cumulonimbus updraughts", "Only warm-front nimbostratus"],
        "Stones are carried up and down through supercooled water, growing layers of ice, then fall when the updraught can no longer hold them.",
        "easy",
        "1.5 Hail",
    )
    add(
        "precip",
        "Snow reaches the ground when:",
        ["The freezing level is at the surface or the layer below is below 0°C", "The air is always +15°C", "Only if QNH is 1013", "The cloud is cirrus"],
        "If the melting layer is deep and warm, snow becomes rain. Wet snow or sleet means partial melting.",
        "intermediate",
        "1.5 Snow",
    )
    add(
        "precip",
        "Freezing rain is dangerous because it:",
        ["Is only a visibility problem", "Freezes on contact with a sub-zero airframe", "Falls only as small hail", "Cannot exist below 0°C"],
        "Rain falls from warmer air above into a sub-zero layer and freezes on the aircraft as clear ice. It is a severe icing case.",
        "intermediate",
        "1.5 Freezing rain",
    )
    add(
        "precip",
        "A shower, as opposed to continuous rain, comes mainly from:",
        ["Thin stratus", "Convective cloud", "Cirrus", "Advection fog"],
        "Showers start and stop as cells pass. Continuous rain is typical of layered cloud in a warm front.",
        "easy",
        "1.5 Showers",
    )
    add(
        "precip",
        "The Bergeron process of rain growth needs:",
        ["Only warm cloud above +10°C", "Ice crystals and supercooled droplets together", "Dust without water", "A jet stream"],
        "Ice crystals grow at the expense of nearby supercooled drops because saturation vapour pressure is lower over ice. That is a major mid-latitude rain process.",
        "intermediate",
        "1.5 Ice-crystal process",
    )
    add(
        "precip",
        "Large raindrops in a cumulonimbus grow mainly by:",
        ["Sublimation of cirrus", "Collision and coalescence in the updraught", "Katabatic drainage", "Ozone reactions"],
        "In warm cloud, drops collide and merge. In cold cloud, the ice process dominates. A CB often uses both.",
        "intermediate",
        "1.5 Coalescence",
    )

    # --- Fronts ---
    add(
        "fronts",
        "A cold front usually has a slope that is:",
        ["Very gentle, about 1:150", "Steeper than a warm front", "Horizontal", "The same as a warm front"],
        "Cold air undercuts warm air on a steep slope, so cloud and weather are narrower and more violent than on a warm front.",
        "easy",
        "1.6 Cold front",
    )
    add(
        "fronts",
        "Ahead of an active warm front you often see, in order:",
        ["CB then clear sky", "Cirrus, then lowering layered cloud and rain", "Only fog then CU", "A squall line first"],
        "High cloud thickens and lowers to altostratus and nimbostratus, with steady rain. The front itself is the trailing edge of that rain belt.",
        "easy",
        "1.6 Warm front sequence",
    )
    add(
        "fronts",
        "After a cold front passes, the wind in the northern hemisphere typically:",
        ["Backs and the air becomes warmer", "Veers and the air becomes cooler", "Stops", "Becomes easterly at the equator only"],
        "A veer (clockwise shift) and a fall of temperature, with rising pressure, mark a cold-front passage in the NH.",
        "intermediate",
        "1.6 Front passage",
    )
    add(
        "fronts",
        "An occlusion forms when:",
        ["A warm front retreats", "The cold front catches the warm front and lifts the warm air off the surface", "Two highs merge", "The ITCZ disappears"],
        "The warm sector is lifted. A cold occlusion or warm occlusion depends on which cold air is colder.",
        "intermediate",
        "1.6 Occlusion",
    )
    add(
        "fronts",
        "A warm sector is the region:",
        ["Ahead of the warm front", "Between the warm front and the cold front", "Behind the cold front", "Inside the eye of a cyclone"],
        "Polar-front depressions have a warm sector of tropical air between the two fronts. Weather there is often low cloud and drizzle.",
        "easy",
        "1.6 Warm sector",
    )
    add(
        "fronts",
        "Frontal fog is most likely:",
        ["In the cold air ahead of a warm front, under falling rain", "In the eye of a storm", "Only on a dry cold front", "Above the tropopause"],
        "Rain from the warm air evaporates into cooler air below and can saturate it, giving poor visibility ahead of the surface front.",
        "intermediate",
        "1.6 Frontal fog",
    )
    add(
        "fronts",
        "A stationary front is one that:",
        ["Moves faster than 50 kt", "Has little movement of the boundary", "Is always dry", "Exists only in the stratosphere"],
        "The two air masses are in balance. Weather can persist over the same area for a long time.",
        "easy",
        "1.6 Stationary front",
    )
    add(
        "fronts",
        "Air-mass thunderstorms differ from frontal ones because they are:",
        ["Tied to a front line", "Scattered in a warm, unstable air mass, often by afternoon", "Only over the poles", "Made of stratus"],
        "Heating and convergence inside a moist unstable mass build isolated or clustered CB. A front organises a line.",
        "easy",
        "1.6 Air-mass storms",
    )

    # --- Pressure systems ---
    add(
        "pressure",
        "Around a low in the northern hemisphere, the surface wind circulates:",
        ["Clockwise and outward", "Anticlockwise and inward", "Only east to west", "Clockwise and inward"],
        "Lows are cyclonic: anticlockwise in the NH, with friction giving an inflow. Highs are clockwise and outflowing.",
        "easy",
        "1.7 Low — circulation",
    )
    add(
        "pressure",
        "A ridge is:",
        ["An elongated area of low pressure", "An elongated area of high pressure", "The eye wall", "A jet streak"],
        "A ridge brings generally settled weather. A trough is the elongated extension of a low.",
        "easy",
        "1.7 Ridge",
    )
    add(
        "pressure",
        "A col is the region:",
        ["Between two highs and two lows, with light variable wind", "Inside a CB", "On the equator only at the surface always", "Where isobars are tightest"],
        "Pressure gradient is weak in a col, so winds are light and fog or thunderstorms can develop depending on the air mass.",
        "intermediate",
        "1.7 Col",
    )
    add(
        "pressure",
        "Tropical revolving storms need, among other things, sea temperature roughly above:",
        ["5°C", "10°C", "15°C", "26°C"],
        "Warm ocean, typically about 26–27°C through a deep layer, plus Coriolis away from the equator, feeds a tropical cyclone.",
        "intermediate",
        "1.7 Tropical cyclone — sea temperature",
    )
    add(
        "pressure",
        "The eye of a mature tropical cyclone is characterised by:",
        ["The strongest rain and wind", "Calm or light wind and often clearer sky", "Continuous stratus only", "A permanent high"],
        "The eye is the calm centre. The eye wall around it has the extreme wind and torrential rain.",
        "easy",
        "1.7 Eye",
    )
    add(
        "pressure",
        "Tropical cyclones do not form on the equator because:",
        ["The sea is too cold", "Coriolis is too weak to start rotation", "There is no moisture", "The tropopause is absent"],
        "A few degrees off the equator, Coriolis is enough to organise the inflow into a rotating storm.",
        "intermediate",
        "1.7 Cyclone — Coriolis",
    )
    add(
        "pressure",
        "In the Bay of Bengal and Arabian Sea, the post-monsoon cyclone season is mainly:",
        ["January only", "October to December", "June only", "Never"],
        "India sees tropical cyclones mainly pre-monsoon (April–June) and post-monsoon (October–December), especially in the Bay of Bengal.",
        "intermediate",
        "1.7 Indian cyclone season",
    )
    add(
        "pressure",
        "A trough on a surface chart is shown by:",
        ["Isobars bulging away from a low", "Isobars bulging out from a low toward lower latitude or along the front", "Only a single closed high", "Contours of 500 hPa only"],
        "A trough is an extension of low pressure. Fronts often lie in troughs. Weather is unsettled.",
        "intermediate",
        "1.7 Trough",
    )

    # --- Climate / India ---
    add(
        "climate",
        "The Indian south-west monsoon is driven largely by:",
        ["A winter high over Tibet only", "Summer heating and a low over north-west India", "Permanent westerlies at the surface", "The polar high"],
        "Summer heating builds a heat low. Moist south-west flow from the Arabian Sea and Bay brings the monsoon rains.",
        "easy",
        "1.8 SW monsoon",
    )
    add(
        "climate",
        "The north-east monsoon (winter) affects mainly:",
        ["The whole of Rajasthan with heavy snow", "The south-east coast, especially Tamil Nadu", "Only the Himalayas as a jet", "The Thar desert with daily CB"],
        "Winter north-east flow picks up moisture over the Bay and gives rain to coastal Tamil Nadu and adjoining areas.",
        "intermediate",
        "1.8 NE monsoon",
    )
    add(
        "climate",
        "Western disturbances in winter mainly affect:",
        ["North and north-west India with cloud and rain or snow", "Only Kerala", "The equator", "The stratosphere"],
        "Extratropical systems from the Mediterranean bring winter rain and snow to the north-west and the hills.",
        "intermediate",
        "1.8 Western disturbances",
    )
    add(
        "climate",
        "The ITCZ is:",
        ["A jet at 60°N", "The meeting zone of the trade winds, with rising moist air", "A permanent high on the equator", "A fog belt only"],
        "The intertropical convergence zone moves with the sun. Over India it shifts north in summer with the monsoon trough.",
        "easy",
        "1.8 ITCZ",
    )
    add(
        "climate",
        "Pre-monsoon thunderstorms over India (Nor’westers and similar) are most active in:",
        ["December", "March to May", "Only August", "Mid-winter nights only"],
        "Strong heating and moisture before the monsoon give violent afternoon and evening storms, including Kalbaisakhi in the east.",
        "intermediate",
        "1.8 Pre-monsoon storms",
    )
    add(
        "climate",
        "A heat low over north-west India in summer is:",
        ["A deep cold-core cyclone", "A shallow thermal low from intense heating", "The polar vortex", "A permanent feature in January"],
        "The low is thermal and shallow. Monsoon flow is organised around the larger monsoon trough, not only this heat low.",
        "intermediate",
        "1.8 Heat low",
    )
    add(
        "climate",
        "Loo is:",
        ["A cold katabatic wind", "A hot, dry summer wind over the north Indian plains", "Sea fog", "A tropical cyclone name"],
        "The Loo is the scorching late-spring and early-summer wind of the northern plains. It is a heat hazard, not a rain-bearing monsoon current.",
        "easy",
        "1.8 Loo",
    )
    add(
        "climate",
        "The retreating monsoon is associated with:",
        ["The onset of continuous SW rain everywhere", "Withdrawal of SW flow and, later, NE monsoon rain in the south-east", "Permanent snow over the Deccan", "A polar front over Kerala"],
        "The monsoon withdraws from the north-west first, usually from September. The south-east then gets the north-east monsoon.",
        "intermediate",
        "1.8 Withdrawal",
    )

    # --- Hazards ---
    add(
        "hazards",
        "A microburst is hazardous mainly because of:",
        ["Only light rain", "Strong wind shear and a downdraught near the ground", "High cirrus", "A slow rise of QNH"],
        "A microburst can add a headwind then a tailwind and a sink on short final. Escape is full power and a climb attitude, not a descent into the core.",
        "intermediate",
        "1.9 Microburst",
    )
    add(
        "hazards",
        "Rime ice on an airframe is typically:",
        ["Clear, smooth and heavy", "White, brittle and trapping air", "Only on the windscreen as rain", "A type of hail damage"],
        "Rime forms from small supercooled drops that freeze on impact. Clear (glaze) ice from larger drops is smoother and harder to see.",
        "easy",
        "1.9 Rime ice",
    )
    add(
        "hazards",
        "The worst airframe icing is often in:",
        ["Cirrus at −50°C", "Cloud with many large supercooled drops, around 0°C to −15°C", "Clear air at +10°C", "Fog at +5°C"],
        "Supercooled liquid freezes on contact. Very cold high cloud is mostly ice already and ices less. Freezing rain is severe.",
        "intermediate",
        "1.9 Icing temperatures",
    )
    add(
        "hazards",
        "The mature stage of a thunderstorm cell has:",
        ["Only an updraught", "Both updraught and downdraught, with heavy rain", "Only anvil cirrus and no wind", "Fog at the surface only"],
        "The cell is mature when precipitation and downdraughts exist beside the updraught. Dissipation is when the downdraught wins.",
        "easy",
        "1.9 CB stages",
    )
    add(
        "hazards",
        "Lightning is most likely in:",
        ["Stratus", "Cumulonimbus", "Cirrus", "Radiation fog"],
        "Charge separation in a vigorous CB produces lightning. Avoid the cloud by a wide margin, including below the anvil.",
        "easy",
        "1.9 Lightning",
    )
    add(
        "hazards",
        "Carburettor icing can occur:",
        ["Only below −40°C", "In moist air even with outside air above 0°C, because of venturi cooling", "Only in CB", "Only on jets"],
        "Fuel vaporisation and the pressure drop in the carburettor can cool the intake below 0°C while the reported OAT is still above freezing.",
        "intermediate",
        "1.9 Carburettor ice",
    )
    add(
        "hazards",
        "Wind shear on approach is especially likely with:",
        ["A steady light wind and clear sky", "A thunderstorm outflow, a front, or a low-level jet", "Only high cirrus", "ISA conditions"],
        "A sudden change of headwind or tailwind changes indicated airspeed. A decreasing headwind feels like a loss of performance.",
        "intermediate",
        "1.9 Wind shear",
    )
    add(
        "hazards",
        "Volcanic ash is dangerous because it:",
        ["Is only a light haze", "Can melt in the engine and flame out, and sandblasts the airframe", "Improves visibility", "Is shown as rain on every radar"],
        "Ash may not paint well on weather radar. Avoid the plume and reported ash SIGMETs.",
        "intermediate",
        "1.9 Volcanic ash",
    )
    add(
        "hazards",
        "The recommended way to use airborne weather radar near a CB is to:",
        ["Fly through the brightest core", "Deviate well clear of strong echoes and do not fly under the anvil", "Tilt fully down and ignore returns", "Switch it off in cloud"],
        "Red or magenta returns are heavy precipitation, often with turbulence. Attenuation can hide more weather behind a cell.",
        "intermediate",
        "1.9 Weather radar",
    )

    # --- Met information ---
    add(
        "metinfo",
        "A METAR is:",
        ["A forecast for 24 hours", "A routine actual weather report", "A SIGMET for ash", "A flight plan"],
        "METAR is observed weather, usually hourly. SPECI is a special report when conditions change significantly. TAF is the forecast.",
        "easy",
        "1.10 METAR",
    )
    add(
        "metinfo",
        "TAF means:",
        ["Terminal Aerodrome Forecast", "True Airspeed Figure", "Tropical Area Front", "Temporary Altimeter Fix"],
        "A TAF forecasts wind, visibility, weather and cloud at an aerodrome for a stated period, often 9, 24 or 30 hours.",
        "easy",
        "1.10 TAF",
    )
    add(
        "metinfo",
        "In a TAF, BECMG means:",
        ["A brief fluctuation", "A lasting change during the stated period", "Probability 30% only", "No significant weather"],
        "BECMG is a permanent change. TEMPO is a temporary fluctuation. PROB30 or PROB40 gives a probability.",
        "intermediate",
        "1.10 BECMG and TEMPO",
    )
    add(
        "metinfo",
        "CAVOK is used when visibility, cloud and weather meet published minima, including visibility at least:",
        ["1000 m", "3000 m", "5000 m", "10 km"],
        "CAVOK means visibility 10 km or more, no significant cloud below 5000 ft or MSA (as defined), and no significant weather.",
        "intermediate",
        "1.10 CAVOK",
    )
    add(
        "metinfo",
        "A SIGMET is issued for:",
        ["Routine hourly observations", "Significant en-route hazards such as storms, turbulence, icing or ash", "Only destination TAF", "Runway lights"],
        "SIGMET warns of hazards to aircraft in flight. It is not a replacement for the aerodrome forecast.",
        "easy",
        "1.10 SIGMET",
    )
    add(
        "metinfo",
        "In a METAR cloud group, BKN025 means:",
        ["Broken cloud at 250 ft", "Broken cloud at 2500 ft", "Sky clear", "Cumulonimbus at 25 000 ft"],
        "Cloud height in METAR is in hundreds of feet. 025 is 2500 ft AAL. CB and TCU are named when present.",
        "easy",
        "1.10 Cloud height code",
    )
    add(
        "metinfo",
        "RVR is:",
        ["A forecast wind", "The runway visual range along the runway", "Regional QNH", "A type of cloud"],
        "RVR is an instrument or observer assessment of the distance a pilot can see runway lights or markings, used for approach minima.",
        "easy",
        "1.10 RVR",
    )
    add(
        "metinfo",
        "NOSIG at the end of a trend forecast means:",
        ["No significant change expected in the trend period", "The aerodrome is closed", "A typhoon warning", "QNH is missing"],
        "A trend (often two hours) attached to a METAR may say NOSIG, BECMG or TEMPO.",
        "easy",
        "1.10 NOSIG",
    )
    add(
        "metinfo",
        "A VOLMET broadcast provides:",
        ["Only ATC clearances", "Meteorological information for aircraft in flight", "Runway friction only", "GPS RAIM"],
        "VOLMET is a voice or data broadcast of METARs and sometimes TAFs for selected aerodromes.",
        "easy",
        "1.10 VOLMET",
    )
    add(
        "metinfo",
        "On a significant-weather chart, a CB symbol warns of:",
        ["Only light haze", "Thunderstorm cloud, with associated turbulence, icing and hail risk", "A high-pressure centre", "CAVOK"],
        "SIGWX charts depict en-route hazards. CB implies a package of hazards, not just a cloud outline.",
        "easy",
        "1.10 SIGWX",
    )
    add(
        "metinfo",
        "Wind in a METAR of 24015G28KT means:",
        ["240° magnetic, 15 kt, gusting 28", "240° true, 15 kt, gusting 28", "Wind toward 240 at 28 kt", "Variable at 2 kt"],
        "Direction is degrees true, speed in knots, G is the gust. VRB is used when direction is variable.",
        "intermediate",
        "1.10 METAR wind decode",
    )
    add(
        "metinfo",
        "SPECI is issued when:",
        ["The clock strikes the hour only", "Weather changes through set thresholds between routine reports", "A TAF is cancelled for a month", "Only for volcanic ash forecasts"],
        "SPECI is a special observation. Criteria include visibility, ceiling, wind, onset of thunderstorms and similar changes.",
        "intermediate",
        "1.10 SPECI",
    )

    return rows
