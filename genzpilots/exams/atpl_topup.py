"""Tops every other ATPL chapter up toward 26 questions, and adds new chapters."""

from exams.atpl_extra_rows import R


def rows_from(text):
    rows = []
    chapter = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@@"):
            chapter = line[2:].strip()
            continue
        parts = [p.strip() for p in line.split("|")]
        if chapter is None or len(parts) != 5:
            raise ValueError(f"Bad top-up line in {chapter}: {line[:80]}")
        correct, w1, w2, w3, explain = parts
        rows.append(R(chapter, correct if correct.endswith("?") else _stem(chapter, correct), correct if correct.endswith("?") else correct, w1, w2, w3, explain))
    return rows


def _stem(chapter, correct):
    return "Which statement is correct?"


# Each line: correct statement | wrong | wrong | wrong | explanation
# The stem is generic so a chapter can hold many distinct facts.

DATA = r"""
@@fuel
Which fuel is protected so that it is still on board at the destination alternate after a normal trip?|Final reserve is available only if the commander elects to burn it en route|Taxi fuel is the protected reserve|Contingency fuel is the same thing as final reserve|Final reserve for a jet is the last protected pad, normally 30 minutes holding, and is not part of the planned burn to the gate.
Which figure is the basic contingency fuel when no statistical method is approved?|About 5 percent of trip fuel|About 5 percent of the basic empty weight|About 30 percent of the landing weight|A fixed 100 kg on any sector|Contingency covers wind and routing error. Five percent of trip fuel is the basic planning figure.
What is extra fuel?|Fuel the commander adds for a reason that is not already a required line|Fuel that replaces the alternate|Unusable fuel|Fuel that must be dumped before every landing|Extra fuel is written on the plan so the landing weight is still inside the limit.
When is taxi fuel burned?|Before brake release, so it is in the ramp weight and not in the take-off weight|Only after lift-off|It is never burned|Only in the cruise|Ramp weight minus taxi fuel is the take-off weight.
What does a fuel policy stop you doing?|Planning to land with only the taxi fuel remaining|Carrying a final reserve|Naming an alternate|Using the FMS|The required lines exist so the aircraft arrives with reserve, not with an empty plan.
Which fuel is for the go-around at the destination and the flight to the alternate?|Destination alternate fuel|Final reserve alone|Taxi fuel|The unusable fuel in the tanks|The missed approach is part of that leg. You still arrive at the alternate with final reserve intact.
What happens if you have to use final reserve fuel in flight?|You are in an emergency and you should say so|The flight is still a normal operation|You must continue to the original destination|ATC will ignore the call|Final reserve is the last half hour. Using it is an emergency, not a contingency.
Why is the fuel figure on the plan checked against the tanks before departure?|A loading error or a leak is caught while you can still stay on the ground|The figure is only for the logbook|The tanks cannot be dipped or totalled|The FMS fuel is always wrong by half|The plan and the aircraft have to agree. A mismatch is resolved before brake release.
What is additional fuel for?|A case where the normal lines still do not let you reach an alternate and hold as required, for example an engine-out drift-down|Replacing the passenger weight|A comfort increase in cabin temperature|The APU on the ground only|Additional fuel is a required line when the scenario needs it. It is not the same as commander extra fuel.
Why do you not plan the destination on the final reserve?|Because that reserve is for the unexpected at the end, not for the planned trip|Because final reserve is burned in the climb by rule|Because jets have no reserve|Because the alternate is optional on every flight|If the plan uses the reserve, there is nothing left when something else happens.
What does a reclearance or a decision-point procedure change?|The fuel you must carry past the decision point, because from there you either continue or divert to a planned en-route alternate|The need for any reserve|The meaning of V1|The altimeter setting|You may leave with less fuel than a full destination-plus-alternate plan, but the choice at that point is a hard one and the reserve still exists.
Why is the landing weight checked when extra fuel is added?|Extra fuel is still on board at landing if it is not burned, so it can break the landing-weight limit|Extra fuel has no weight|Landing weight ignores fuel|The limit applies only to passengers|Fuel you add for comfort or weather still has to fit the landing and structural limits.
@@perf
What is a balanced field?|The weight at which the take-off distance required equals the accelerate-stop distance required|A runway with no wind|A landing only|A cruise altitude|The field is balanced when the go case and the stop case need the same distance. The limiting weight is the lower of the two distances available.
What is V1?|The decision speed. At or after V1 you normally continue|The rotate speed in every case|The landing threshold speed|A cruise Mach|Before V1 you can stop on the remaining ASDA. At V1 the reject is no longer assured.
What is VR?|The speed at which you rotate|The speed at which you must stop|The stall speed in the cruise|The best gliding speed|Rotation is a separate speed from V1. On some weights V1 and VR are close. They are not the same idea.
What is V2?|The take-off safety speed, flown after lift-off with one engine inoperative|The taxi speed|The landing reference speed|The turbulence penetration speed|V2 gives the climb gradient the procedure assumes after an engine failure.
Which climb segment is often limiting with one engine out?|The second segment, gear up, until the flaps are retracted and the acceleration height|The cruise at long-range speed|The taxi|The descent at idle|The gradient with the gear up and the flaps still set is a common limit. The data assume that configuration.
When is a flex or assumed-temperature take-off not used?|On a contaminated runway|On a dry runway when the actual temperature is below the assumed temperature|When the aircraft is below the maximum structural weight and the data allow it|When the wind is within the limit|Reduced thrust assumes the runway state the manual allows. Standing water, slush, snow or ice needs the rated-thrust data.
What is the screen height idea on a take-off?|The aircraft must be at the required height, commonly 35 ft, by the end of the take-off distance|The aircraft may still be on the ground at the end of the TODA|Screen height applies only to landing|There is no height requirement|TODA is not just a ground roll. You have to be airborne and at the screen by the end of it.
What does a stopway add?|Accelerate-stop distance, not airborne distance|Clearway for the airborne path|Landing distance only|A longer cruise|ASDA is TORA plus the stopway. A clearway does not help you if you are still on the ground and stopping.
What does a clearway add?|Take-off distance once you are airborne|Stopping distance|The landing roll|Taxi fuel|TODA is TORA plus the clearway. You cannot use the clearway to reject.
Why does a tailwind hurt the take-off more than the same headwind helps?|The data are not symmetrical, and a tailwind raises the ground speed at the same airspeed|A tailwind always shortens the roll|Wind has no effect|A tailwind increases climb gradient|Use the actual wind component in the chart. Do not assume a tailwind is a small thing.
What is an engine-out procedure on departure for?|A path that keeps you clear of obstacles with one engine failed after V1|A normal all-engines noise path only|A way to return below V1|A cruise drift-down|If you continue, you fly the briefed path. A turn of your own invention may point you at the obstacle the procedure was written to avoid.
Why is the flap setting a performance choice?|More flap can shorten the ground roll and can hurt the climb, so the chart picks the setting that fits the runway and the obstacle|Flap has no effect on distance|Flap is only for landing|More flap always improves the second segment|The take-off flap is part of the calculation, not a last-second preference.
@@cruise
What does a higher cost index tell the FMS?|Fly faster and burn more fuel to save time|Fly as slowly as possible|Ignore the wind|Descend at idle from the top of climb|Cost index balances time against fuel. Zero is a maximum-range idea. A high index is a fast, thirsty cruise.
What happens to the optimum altitude as weight reduces?|It increases, which is why a step climb is used|It falls to FL100|It stays at the airport elevation|It depends only on the passenger count|A lighter aircraft climbs to a higher level for the same Mach. You step when the next level is available and better.
What is drift-down?|The descent after an engine failure to the level where the remaining thrust can hold level flight|A normal idle descent from the destination|A climb on one engine to a higher level|A fuel dump|You cannot hold the original level on one engine. The speed is the one that loses the least terrain clearance.
What is specific range?|Nautical miles per unit of fuel|Fuel per passenger|The cost index|Ground speed divided by Mach|A tailwind improves the ground-specific range even when the air-specific range is unchanged.
What is long-range cruise compared with high-speed cruise?|A little slower, and it uses less fuel per mile|Always faster|A climb speed|The same as V2|You give up a little speed for a useful fuel saving. The exact Mach is in the performance data for the weight and the level.
Why does a headwind on a long sector change the planned cruise level?|The best level depends on wind as well as weight, so a strong headwind can make a lower level better|Wind is ignored above FL300|A headwind always means climb higher|The level is chosen only by ATC with no fuel effect|The FMS or the chart uses the component. A plan that ignores a 80 kt headwind is not a fuel plan.
What is a step climb?|A climb to a higher level later in the flight, when the weight has reduced enough to make that level efficient|A descent to FL100 for fuel|A missed approach|A holding pattern|You do not always take the final level at top of climb. The steps are planned where the fuel saving is real and ATC can allow them.
Why is the temperature at the cruise level needed for the fuel plan?|Fuel flow and Mach depend on temperature, and a large ISA deviation changes both|Temperature is only a comfort figure|Fuel flow is constant at every temperature|ISA deviation affects only the cabin|Cold air is often more efficient and also changes the true altitude of the flight level. The wind and temperature chart is part of the plan.
What limits the maximum cruise altitude before the coffin corner is considered?|Thrust, buffet margins and the ability to maintain a climb gradient or a level-off|The passenger briefing|The taxiway width|The colour of the EFIS|The aircraft can be unable to reach or hold a level that looks available on a simple table. The limiting altitude in the data is the one you use.
What is an engine-out ceiling?|The highest level at which you can keep a small residual climb or hold level with one engine failed|The all-engines service ceiling|The tropopause|The transition altitude|Drift-down ends at that sort of level. Terrain on the route has to sit below the drift-down path.
Why is a cruise at the maximum-range speed not always the company choice?|Because time costs money, so the cost index may choose a faster, less efficient speed|Because maximum range is illegal|Because the FMS cannot fly a Mach|Because wind does not exist|The efficient speed and the cheapest speed are not always the same. The cost index is how the operator says which it wants.
What should you do if the actual fuel burn runs above the plan early?|Recalculate the destination and alternate with the fuel you really have, and divert before the reserve is the only option|Wait until final reserve is in use|Ignore it if the wind looks normal|Climb to the service ceiling at once|An early excess is a new plan, not a hope that the last hour will be better.
@@mass
What is zero-fuel weight?|Operating empty weight plus the traffic load, with no usable fuel|Take-off weight plus taxi fuel|Landing weight plus the alternate fuel|Fuel weight only|The wing is certified for a maximum load with the tanks empty of usable fuel. Payload sits in that limit.
What is the traffic load?|Passengers, baggage and cargo|The fuel only|The crew only, with no passengers|The unusable fuel|Operating empty weight already contains the crew and the catering in the way the manual defines. The traffic load is what you add.
What does moving a load aft do?|Moves the centre of gravity aft|Moves the centre of gravity forward|Does not change the centre of gravity|Increases the maximum take-off weight|Moment is mass times arm. Check the new position against the envelope before you accept a last-minute change.
What is the usual handling effect of an aft centre of gravity that is still inside the limit?|Lower stall speed and less trim drag, with less longitudinal stability|Higher stall speed and more stability|No change|A longer take-off run in every case|The tail does less work, so range improves. Go outside the aft limit and the aircraft may not recover from a stall.
What is ramp weight?|Take-off weight plus taxi fuel|Landing weight|Zero-fuel weight|The payload only|The fuel burned before brake release is taxi fuel. It is on the aircraft at the gate and gone before you start the take-off roll.
Why does a last-minute passenger change need a new balance?|Both the weight and the moment change, and the new CG can sit outside the limit even if the weight is legal|Only the name on the manifest changes|CG is fixed for the type|One passenger cannot move the CG|A person at the back of a long cabin has a large arm. The check is quick and it is not optional.
What is the maximum zero-fuel weight protecting?|The wing structure from too much payload with empty tanks|The tyre speed|The cabin altitude|The cost index|Fuel in the tanks relieves bending. That is why you can be under MTOW and still be over MZFW.
What is a loading index or a moment?|A way to turn each load and its arm into a CG position|A fuel-flow unit|A Mach number|A radio frequency|You do not guess the CG from the total weight. The index accounts for where the weight sits.
Why is the landing CG checked as well as the take-off CG?|Fuel burn moves the CG, so a legal take-off CG can become illegal at landing|CG is constant as fuel burns|Landing CG is always the forward limit|Fuel burn has no moment|The manual shows the travel. On some types the CG moves aft as wing fuel is used. The landing limit has to be inside the envelope.
What is a hold-at-gate or a last-minute change procedure for?|Recalculating weight and CG without redoing the whole load sheet from zero|Ignoring the change if it is under 500 kg|Moving the CG by guess|Cancelling the fuel|The procedure is a defined allowance. Outside it you need a new sheet, not a mental average.
Why is cargo restraint a balance item as well as a safety item?|A load that shifts in flight moves the CG suddenly|Restraint is only for the ground crew|A shift has no effect in the air|Cargo cannot move|A sliding pallet is a sudden moment. The lock is part of the weight-and-balance assumption.
What limit can be hit first on a short sector with a full cabin?|Maximum zero-fuel weight, before the take-off weight|The cruise Mach|The alternate fuel|The screen height|A short trip carries little fuel, so the payload is a larger share of the weight. MZFW often bites before MTOW.
@@reserves
What is an isolated-aerodrome plan?|Extra holding fuel because there is no useful alternate|A plan with no reserve at all|A plan that uses only taxi fuel|A VFR plan|You cannot rely on diverting. The rules add fuel so a delay overhead still leaves the final reserve.
What fixes the point of no return?|The fuel remaining, the wind, and the need to reach an aerodrome with the reserve|The great-circle track alone|The transition altitude|The cost index|Past the PNR you cannot get home and still land with the reserve. It is a fuel point.
How does a tailwind on the way out move the point of no return?|Farther from the departure aerodrome than in still air|To the departure threshold|It cannot be calculated|To the destination in every case|The wind helps you go out and hurts the return, so you can afford to go farther before the fuel left is only enough to get home.
What is the equal-time point based on?|Ground speed out and ground speed back|Fuel endurance alone|The magnetic variation|The passenger load|ETP is about time. PNR is about fuel. They coincide only by chance.
Which way does a wind move the equal-time point?|Into wind, toward the direction the wind is coming from|Always downwind|It does not move|Toward the equator|A headwind makes the trip home slower, so the point where the times are equal sits closer to home.
What is a decision-point fuel plan?|You leave with fuel to the decision point and from there either to the destination or to an en-route alternate|You ignore alternates|You burn the final reserve before the point|You do not consider the wind|It saves fuel only because the choice is real. It is not a permission to arrive with nothing.
Why is holding fuel sometimes a separate line?|Because a known delay, a stack or a weather wait is not covered by the basic contingency if the procedure requires it|Holding is always free|Holding fuel replaces the destination|Holding is illegal|If the arrival is expected to hold, the fuel is planned, not hoped for.
What reserve remains after you reach the alternate?|The final reserve, if the plan was flown as calculated|Nothing, by design|Only the taxi fuel|The trip fuel again|The alternate fuel gets you there. The final reserve is still supposed to be in the tanks at the threshold.
Why is a second alternate sometimes required?|When the destination and the first alternate weather are both near the planning limits|On every flight under 30 minutes|When the crew is experienced|When the aircraft is light|The planning minima are stricter than the landing minima. Two poor forecasts mean two alternates, or a delay.
What is the risk of using contingency fuel early for a shortcut you then lose?|You arrive with less margin than the plan assumed|There is no risk|Contingency refills itself|The final reserve grows|Contingency is for the unexpected that is still ahead as well as the unexpected that already happened. Spending it on a choice leaves the rest of the sector exposed.
Why do you brief the fuel figure at which you divert?|So the decision is made before you are tired and before the reserve is the only fuel left|So the cabin knows the cruise Mach|The figure is secret|ATC chooses it after you have used the reserve|A number you agreed at the top of descent is harder to argue with than a feeling at 2 000 ft.
What does a MAYDAY FUEL call mean?|You will land with less than the final reserve|You are a normal arrival|You have enough for two alternates|You are only short of taxi fuel|The words are for when the reserve will not be there at landing. Do not wait until the tanks are empty to say them.
@@contaminated
Which surfaces count as contaminated for take-off performance?|Standing water, slush, snow or ice more than a thin film|A damp runway with no measurable depth|A dry grooved runway|A wet runway that the manual still treats as wet and not contaminated|The manual separates wet from contaminated. The contaminated data are the ones with the depth and the type of deposit.
Why is reduced thrust avoided on a contaminated runway?|The accelerate-stop and the continued take-off both change, and the data assume rated thrust|Reduced thrust is better on ice|The engines cannot make rated thrust in the cold|Contamination only affects landing|Flex assumes a runway the chart was built for. Ice and slush are not that runway.
What does slush on the runway do to the take-off roll?|It adds drag and can throw spray into the engines and the airframe|It shortens the roll like a headwind|It has no effect below 10 mm|It improves braking in every case|Spray can be ingested. The distance grows. There is a depth at which you do not take off at all.
Why is a rejected take-off on an icy runway a different problem?|Braking action may not match the dry figure the V1 was based on|Brakes work better on ice|Reverse thrust is prohibited on a dry runway only|The ASDA becomes unlimited|If the reported braking is poor, the stop case may not exist at the V1 you planned for a dry surface. Recalculate or do not go.
What is a wet runway in performance terms, as distinct from a contaminated one?|A runway that is shiny but without the standing depth that the contaminated chart uses|A runway with 10 mm of water|A runway covered in snow|A runway that is always treated as dry|The factor or the chart for wet is not the chart for slush. Using the wrong one is how the distances run out.
What is aquaplaning?|The tyre rides on a film of water and the brakes stop working|A normal wet landing|A type of flap|A cruise speed|It happens at a speed related to tyre pressure. Below that speed the contact returns. The landing data assume you understand it.
Why do you use the reported braking action rather than the look of the surface?|The report is the friction the performance was based on, and a surface can look better than it is|The eye is more accurate than a measuring vehicle|Braking action is only for the cabin|A white runway is always good|A runway can look black and still be icy. The code in the SNOWTAM or the ATIS is the number you enter.
What is a SNOWTAM for?|Reporting the contaminant, the depth and the braking on the runway|A thunderstorm warning|A fuel figure|A passenger load|It is the document that tells you which performance case you are in. An old SNOWTAM is not a current runway.
Why is a crosswind on a contaminated runway more limiting?|Directional control is poorer when the surface will not take a side load|Crosswind has no effect on a slippery surface|The limit is always higher on ice|The rudder is more effective on slush|The maximum demonstrated or approved crosswind falls as the braking gets worse. The number in the manual is a limit, not a target.
What should a crew do if the runway state changes after the performance was calculated?|Recalculate or delay. The old V1 and the old distances no longer apply|Continue, because the plan was filed|Add 5 kt to V1 as a standard fix|Ignore a new braking report|A new ATIS can move you from wet to contaminated. That is a new take-off, not an amendment to the speech.
Why is reverse thrust part of the landing data only when the chart says so?|Some distances credit reverse and some do not, and a failed reverser removes the credit|Reverse is always included|Reverse is never used on a jet|Reverse replaces the brakes|If you planned with reverse and one reverser is deferred, the landing distance changes. The MEL and the performance go together.
What is the screen height for a normal landing calculation?|About 50 ft at the threshold|About 35 ft, which is the take-off figure|Zero, because you land on the keys|500 ft|Landing and take-off screen heights are different. Using the take-off figure for a landing is the wrong chart.
@@radio
A VOR radial is named by which direction?|The magnetic bearing away from the station|The true track to the station|The DME distance|A GPS waypoint name|The 090 radial is east of the beacon. TO and FROM tell you which side of the selected course you are on.
The 1-in-60 rule says that 1 degree off track at 60 nm is about how far?|1 nm|6 nm|60 nm|0.1 nm|At 30 nm, 2 degrees is about 1 nm. The same rule sizes a VOR needle and a drift line.
Overhead a DME, the distance reads about what?|Your height above the station, because DME is slant range|Zero|The great-circle distance to the next waypoint|The magnetic variation|Close in, slant range is not ground distance. A few miles away the error is small.
Why do you intercept a glideslope from below?|So you meet the true beam and not a false lobe above it|Because the true beam is always the steepest one|Because the localiser only works from above|Because the procedure is optional|False glideslopes sit above the real one, which is usually about 3 degrees.
A localiser is more sensitive than a VOR because?|Full-scale deflection is only about 2.5 degrees, not 10|It uses DME|It is a GPS approach|It has no identification|A small needle movement is a large path error if you treat it like a VOR. Fly it precisely.
What is a DME lock onto a reflection?|A false distance from a bounced signal, which you suspect if the distance does not match the aircraft position|The normal way DME works|A required check|A VOR radial|If the distance jumps or disagrees with the FMS and the chart, do not follow it. Identify the station.
Why does a VOR need an identification?|So you know the needle is that station and not a test signal or a different beacon|Identification is only for NDBs|The morse is optional decoration|The frequency alone is always unique in the receiver|No ident, no use. A test signal can drive a convincing needle.
What is cone of confusion over a VOR?|The area overhead where the radials are unusable and the flag can appear|The best place to track a radial|A DME error only|A GPS term|You do not chase the needle through the overhead. Lead the turn using the distance.
What is reverse sensing on a localiser?|The needle moves the wrong way if you have set the opposite course|A normal back-course indication with the right equipment|A DME fault|A lighting failure|Set the inbound course on the front course. On a back-course approach, use the procedure the chart and the aircraft allow.
Why is a glideslope check at the outer marker or the published altitude useful?|A large error means you are on a false lobe or the wrong path|The altitude is always ignored|The marker replaces the altimeter|The check is only for VFR|If you are much too high at the check point, you are not on the beam you think you are.
What does a VOR scalloping error look like?|A needle that wanders because of terrain reflections|A steady, accurate track|A DME that reads height|A perfect GPS|Do not chase every wander. If the station is known to scallop, the chart or the AIP says so.
When may you substitute a suitable RNAV fix for a VOR fix?|Only when the procedure and the approval allow that substitution|Whenever it is more convenient|Never, even if the chart says RNAV|Only below 1 000 ft with no approval|Substitution has rules. A convenient waypoint is not automatically a legal replacement.
@@rnav
What extra function does RNP have that basic RNAV does not?|On-board monitoring and an alert when the required accuracy is no longer met|A VOR receiver|No accuracy requirement|A barograph|Both follow a path. RNP tells you when it no longer knows it is inside the limit.
How long is an AIRAC cycle?|28 days|7 days|One year|24 hours|The database identification page shows the cycle. An expired cycle can contain a procedure that has changed.
What do you do if RAIM or the integrity alert is lost on an approach that needs it?|Go around or fly an approach that does not depend on that GNSS|Continue, because the map still looks right|Set QFE and continue|Ignore it below 1 000 ft|A pretty map is not a substitute for integrity.
What is PBN?|A set of navigation specifications the aircraft and the crew are approved to fly|A type of VOR|A pressure setting|A chart symbol for turbulence|RNAV 1 and RNP APCH are specifications. The approval is both technical and operational.
What is a path terminator in a coded procedure?|The way a leg ends, for example at a fix or at an altitude|A hardware failure|A holding pattern only|A fuel prediction|If you do not understand the leg, you do not know what the aircraft will do next. Check the legs page.
What is a fly-by waypoint compared with a fly-over waypoint?|A fly-by turn starts early so the path stays smooth. A fly-over is crossed before the turn|They are the same|A fly-over is always optional|A fly-by is used only on the ground|Cutting a fly-over short can leave the protected area. The coding is the procedure.
Why do you check the runway and the approach name in the FMS against the clearance?|A wrong approach in the box is a wrong path, however neatly it is drawn|The FMS cannot select a wrong runway|The chart is only for emergencies|The ident is optional|The last defence is the crew. The database will fly what you selected.
What is ANP or the equivalent accuracy figure?|The navigation performance the system estimates it is achieving now|The required navigation performance, which does not change|A radio frequency|A fuel flow|You compare what you are achieving with what the leg requires. If the estimate is worse than the requirement, the alert follows.
Why is a DME/DME position not the same as a GNSS position?|It depends on the geometry of the beacons, and it can be poor when the stations are badly placed|It is always more accurate than GNSS|It needs no identification|It works at the poles with no beacons|If the geometry is weak the position jumps. Do not assume every update is a good one.
What is a radius-to-fix leg?|A coded curved path with a defined radius|A holding pattern|A DME arc flown by guess|A VOR radial|The aircraft follows the curve if the leg is coded and the autopilot is in the right mode. Hand-flying it needs the same path.
Why might an RNP approach be unavailable even though the satellites are visible?|Because integrity, not just a position, is required|Because the sky is clear|Because the altimeter is set|Because the aircraft is below FL100|Seeing satellites is not the same as knowing the error is bounded. The approach needs the second part.
What is the danger of editing a coded altitude constraint?|You can remove the obstacle protection the procedure was designed with|Editing is always required|Constraints are decorative|The FMS ignores pilot entries|Change a constraint only when you are cleared to and you have briefed the new path.
@@tracks
What is a great-circle track?|The shortest path, and the true track usually changes along it|A constant true track in every case|Always longer than the rhumb line|A line of constant magnetic heading|Except on the equator or a meridian, the direction changes. A rhumb line keeps a constant track and is longer.
What is convergency?|Change of longitude times the sine of the mean latitude|Change of latitude times the cosine of longitude|Departure in nautical miles|Variation plus deviation|Meridians meet at the poles, so convergency grows with latitude. At the equator it is zero.
What is conversion angle?|About half the convergency, the angle between the great circle and the rhumb line|The magnetic variation|The drift angle|The DME slant error|You apply it when you convert a great-circle track into a constant-track rhumb line, or the other way.
When is a straight line on a Mercator chart a rhumb line?|Always, by the way the chart is built|Never|Only at the pole, where Mercator cannot be drawn|Only for a great circle|That is why a simple course on Mercator is constant track and not the shortest path over a long distance.
When is a straight line on a polar stereographic chart close to a great circle?|In the high latitudes the chart is drawn for|At the equator|Never|Only for a rhumb line|Polar work uses this chart because Mercator breaks down as the meridians crowd together.
What is departure in navigation?|The east-west distance, in nautical miles, of a change of longitude at a given latitude|The time you leave the gate|The fuel for taxi|The alternate|Departure is change of longitude in minutes times the cosine of the latitude. It shrinks as you go toward the pole.
Why can you not use a magnetic heading near the magnetic pole?|Variation changes quickly and the horizontal component of the Earth field is weak|Magnetic headings are more accurate at the pole|The IRS cannot compute there|Grid navigation is illegal|Navigation is in true or in grid. The compass is not the reference.
What is grid navigation?|A direction referenced to a chosen meridian, so the direction does not swing wildly near the pole|A type of holding pattern|A DME grid on a plate|A fuel grid|The IRS can steer a grid track. The chart has to be the same grid you selected.
What is the rhumb-line distance compared with the great-circle distance on a long east-west leg at high latitude?|Longer|Shorter|Always equal|Zero|The saving of the great circle is why long flights follow a curved-looking path on a Mercator chart.
How do you fly a great circle with an autopilot that holds a constant heading?|You change the heading in steps, using the conversion, or you let the FMS fly the geodesic|You hold one true heading for the whole ocean|You follow a parallel only|You cannot fly a great circle at all|A constant heading is a rhumb line, not a great circle, unless you are on a special case. The FMS leg is the practical answer.
What is the initial great-circle track?|The direction at the start, which will have changed by the time you arrive|The direction you will still be flying at the destination|The rhumb line|The reciprocal of the arrival track in every case|The track at the end differs by the convergency. Using the initial track for the whole flight walks you off the path.
Why do north-atlantic tracks get replanned every day?|The best great-circle-like path depends on that day wind, and the organised track system follows it|The Earth changes shape|The rhumb line is illegal|Variation is zero over the ocean|The track message is the route. Yesterday path is not today path.
@@etp
The equal-time point moves which way in a wind?|Into wind|Downwind|It does not move|Toward the nearer pole only|The slower ground speed is the one into wind, so the point where the times match sits toward that side.
A point of no return is calculated with what?|Endurance and reserves, and the two ground speeds|Only the still-air distance|Only the variation|The transition level|Fuel decides whether you can get back. Time alone does not.
With a stronger outbound tailwind, the point of no return?|Moves farther from departure|Moves to the threshold|Disappears|Becomes the equal-time point automatically|You can go farther out before the return, which is now into wind, uses the reserve.
Why are ETP and PNR different points?|One equates time and the other equates fuel|They are defined as the same point|Both ignore wind|Both are the destination|You can have fuel to continue past the equal-time point, or run out of returning fuel before the times are equal.
What do you need at the equal-time point to make it useful?|A decision, because past it the other aerodrome is quicker|Nothing, because the aircraft decides|A VOR overhead|A new cost index|The point is worthless if you do not know what you will do there. Brief which failure turns you around.
How does an engine failure change the equal-time point?|The ground speeds change, usually for the worse, so the point is not the all-engines point|It stays exactly where it was|It moves to the destination|It becomes a fuel dump point|The drift-down speed and the lower level have their own winds. The critical point for the failure is calculated with those speeds.
What is a critical point for a depressurisation?|The point where the time to a suitable aerodrome, at the descent profile you must fly, is the decision|The top of climb|The point of no return for fuel only|The destination threshold|Oxygen endurance can be the limit, not fuel. The aerodrome you can reach before the oxygen runs out is the one that matters.
Why is the wind component on the return leg not the exact opposite of the outbound component?|The track back is the reciprocal, but the wind is a vector, so the headwind back is not always the same size as the tailwind out|Wind is always symmetrical|The return has no wind|The component is zero on a reciprocal|You calculate both ground speeds from the actual wind, not by flipping a sign and hoping.
What do you do if you pass the point of no return and then a passenger falls ill?|You continue to an aerodrome you can still reach with the reserve, which may no longer be the departure|You turn back regardless of fuel|You declare that fuel does not matter|You hold until the fuel is zero|The point was about getting back. Past it, the plan is a forward diversion, and you say so early.
Why is a single mid-ocean ETP not enough for every failure?|Engine failure, decompression and a medical problem can have different limiting speeds and different suitable aerodromes|One point covers every case|The destination is always closer|Fuel is the only limit that exists|The chart or the flight plan should show the point that belongs to the failure you are briefing.
What is the danger of using still-air distances for an ETP?|The wind can move the real point by a long way|Still air is always conservative|Wind only affects the destination weather|Distances are the same as times|A 100 kt wind on a long leg moves the equal-time point by a distance you would not guess.
How do you brief an ETP?|State the point, the failure it is for, and which way you turn|Read the latitude only|Leave it to the relief pilot|Brief it after you have passed it|The brief is the decision. Working it out in the failure is how the wrong way gets chosen.
@@time
Local mean time east of Greenwich is?|Ahead of UTC by the longitude divided by 15|Behind UTC|The same at every longitude|One hour behind for every degree|Thirty degrees east is UTC plus 2 hours. The sun arrives earlier.
Crossing the date line westbound, you?|Repeat a date|Skip a date|Change nothing on the calendar|Add 15 hours and keep the same weekday by a longitude rule alone|Westbound you follow the sun and the same calendar date is kept for another day. Eastbound you skip a date.
A sunrise of 06:00 UTC at 45 degrees east is about what local mean time?|09:00|03:00|06:00|12:00|Forty-five divided by 15 is 3, and the place is east, so local time is UTC plus 3.
Why is UTC used on flight plans and METARs?|So every station shares one clock|Because local time is more accurate for a TAF|Because sunrise tables cannot be converted|Because magnetic bearings use UTC|Convert to local time only when you need the sun or a curfew.
What is the arc-to-time conversion?|15 degrees of longitude is one hour|15 degrees is one minute|1 degree is one hour|360 degrees is one hour|The Earth turns 15 degrees in an hour. That is the whole of the local-time calculation.
What is a standard time, as distinct from local mean time?|The civil time of a zone, which can differ from the exact sun time by half an hour or more|Always equal to UTC|The time at the aircraft|A fuel unit|India uses a civil time that is not the local mean time of every city. A sunrise table may be in UTC or in local mean time. Read the label.
Why does a body clock care about local sun time and not about UTC?|Light and the sun set the circadian rhythm|UTC is a biological constant|The clock follows the destination company time only|Zone time has no effect|The duty limit uses the clock. Your alertness uses the sun time your body is still on.
What is the danger of converting a TAF validity the wrong way?|You can arrive in the wrong hour of the forecast and misunderstand the weather|TAFs are written in local time everywhere|A one-hour error does not matter|Validity is a suggestion|The group is in UTC. A daylight arrival in local time can be a night arrival in the TAF if you add instead of subtract.
A longitude of 90 west is how many hours from UTC?|6 hours behind|6 hours ahead|90 hours behind|1 hour behind|Ninety divided by 15 is 6, and west is behind. Local mean time is UTC minus 6.
Why is the international date line not a straight meridian everywhere?|It bends so that island groups and countries keep one calendar|It is required to follow 180 degrees exactly, with no bends|It follows the equator|It is the Greenwich meridian|The calendar change is a human line. The longitude calculation is still the real longitude, not the bend.
What does a flight that crosses midnight UTC have to be careful about?|The date of the flight plan, the NOTAMs and the TAF groups|Nothing, because time is continuous|The Mach number|The mass unit|A plan filed on the wrong date is a different day of weather and a different slot. The error is easy on a long eastbound night.
How do you check a time conversion?|Work the longitude, decide east or west, and then apply the zone if you need civil time|Add the latitude|Use the magnetic variation|Ask the cabin crew for the sunrise|A second crew member doing it the other way catches the sign error, which is the usual mistake.
@@holding
What is a standard holding pattern based on?|A defined inbound track, a turn direction and a timing or a distance|A free orbit|A visual circuit|A great circle to the alternate|The chart states the inbound, the turns and whether it is one minute or a DME distance. Fly that, not a private shape.
Below what altitude is the outbound leg of a basic hold often one minute?|At and below 14 000 ft, with a longer time above that|At all altitudes the time is 30 seconds|Only above FL300|There is no timing|The teaching figure is one minute at and below 14 000 ft and one and a half above, unless the chart gives a distance.
Why do you apply wind correction in a hold?|So the inbound track stays on the protected radial or bearing|Wind is ignored because the pattern is timed|The outbound is always flown as the reciprocal with no correction|Drift only matters on a DME arc|Without a correction the wind blows you out of the protected area and the inbound never settles.
What is the entry based on?|The sector you arrive from, relative to the inbound track|Always a parallel entry|Always a teardrop|The passenger load|Direct, parallel and teardrop are the three. The sector is decided from the heading as you approach the fix.
What protects you in a hold?|The obstacle clearance of the protected area, provided you fly the charted shape and speeds|The fact that holds have no obstacles|Your choice of a wider pattern|A lower speed than the chart, with a much larger radius you invent|A faster or a wider pattern leaves the area. The maximum speed on the plate is a limit.
Why is there a maximum holding speed?|Because the radius of the turn, and therefore the protected area, is based on that speed|So the cabin service is easier|Speed has no effect on radius|The maximum is only for the cruise|Above the limiting speed the turn is larger than the area that was assessed.
What do you do if you are cleared to a hold and the clearance has an expected approach time?|You plan the fuel to that time and you say so if the fuel will not support it|You ignore the time|The time is a landing clearance|You leave the hold only when the tanks are at final reserve|An expected time is a planning tool. If it moves, your fuel decision moves with it.
What is a shuttle in some procedures?|A climb or descent in a pattern that is not a standard hold, drawn on the chart|A normal en-route cruise|A visual circuit|A fuel dump|Fly the charted tracks and levels. It is not an invitation to orbit where you like.
Why do you not descend below the holding level until you are cleared?|The level keeps you above the obstacles and clear of other traffic|The minimum is only a suggestion|You may leave the level to save fuel|The glideslope replaces the clearance|The clearance is the level. The plate minimum is the lowest you may be cleared to, not a clearance by itself.
What does holding speed configuration include?|The flap and the speed the manual gives for holding, which is not the clean cruise and not the landing flap|Landing flap at the cruise Mach|Gear down for the whole pattern|Whatever feels stable|The fuel flow and the protected speed both depend on the configuration the manual names.
Why is a hold at the alternate part of the fuel plan when the weather is poor?|You may not land on the first approach, and the reserve assumes you had the fuel to try|The alternate is always visual|Holding at the alternate is forbidden|The final reserve includes a second destination|The plan should say what you will do if the first approach at the alternate also goes around.
What is the correct response to a hold clearance you did not fully hear?|Ask for a repeat before you enter|Enter on a guess|Turn the shortest way and sort it out inbound|Descend while you ask|A wrong inbound track is an airspace and an obstacle problem. The delay of one question is cheaper.
@@sigwx
A significant-weather chart is for what?|En-route hazards such as cumulonimbus, turbulence, icing, the jet and volcanic ash|The destination TAF in coded form|Only the surface wind at one aerodrome|The load sheet|It does not replace the TAF or the METAR. Read it with the wind chart for the level.
A jet is usually drawn when the core is at least about?|80 kt|20 kt|A surface gale|FL050 only|Weaker winds belong to the wind chart. CAT is often marked beside the jet.
A cumulonimbus symbol means you should?|Avoid the area|Fly through if the top is 2 000 ft above you|Treat it as stratus|Ignore it at night|Embedded cumulonimbus in a layer cannot be seen. Give the area a wide berth.
Why are tropopause heights on the chart?|The jet and a lot of clear-air turbulence sit near a tropopause that changes along the route|The tropopause is always 36 090 ft|They replace the QNH|They give the landing distance|A level that was above the tropopause at one waypoint can be below it at the next.
What is a CAT symbol telling you?|Clear-air turbulence, with no cloud to mark it|Icing in fog|A surface inversion only|A tailwind|Slow to the turbulence speed before you enter, or change level. Do not wait for the first jolt to believe it.
Why is volcanic ash shown?|Engines can flame out, and weather radar does not see ash well|Ash is ordinary cirrus|You should descend into it to look|It is only a problem on the ground|Stay out of the reported area. The SIGMET is the operational warning.
What else should you read with a SIGWX chart?|The wind and temperature chart for the flight level|Nothing|Only the passenger manifest|The MEL|Fuel, time and Mach need the wind and the temperature. The hazard picture does not give the component.
A change of the jet core along the route means?|The headwind and the turbulence risk move, so the step and the level should be rechecked|The core is decorative|You must fly in the core|The chart is wrong if the core is not straight|The core is not a straight line at one level. The plan should follow the real one.
Why is a SIGWX chart time-stamped?|The systems move, and a chart for the wrong time is a different sky|Weather is fixed for 24 hours|The time is in local time only and can be ignored|A chart is valid all month|Use the validity that covers your cruise, not the one from the previous shift.
What is the limit of a SIGWX chart for the arrival?|It does not give you the runway visibility or the cloud base you need for the approach|It replaces the TAF|It gives the QNH|It is a landing forecast|The arrival decision is the TAF, the METAR and the approach minima. The chart got you there.
A marked icing area in the climb band means?|You plan a speed and a path that spends as little time as possible in it, with the anti-ice on as required|You climb more slowly to stay in it|Icing is only a cruise problem|Anti-ice is prohibited in cloud|The exposure is in the minutes you spend in the layer. The performance with anti-ice on has to be the performance you used.
Why do you not average two SIGWX charts?|Each has its own validity. You use the one that covers the time you will be there|The later one is always worse|The earlier one is always safer|They are the same picture|A front moves. Averaging two positions puts the weather where it will not be.
@@metar
BECMG in a TAF means?|A lasting change through the period given|A temporary fluctuation of less than an hour|A report of weather that has already happened|No change|TEMPO comes and goes. FM is a more rapid change from a stated time. The fuel decision follows the lasting change.
A METAR wind is given in?|Degrees true, the direction the wind is coming from|Degrees magnetic, the direction it is going to|A crosswind on every runway|Kilometres per hour only|Convert to magnetic and to the runway before you call it a crosswind.
What does CAVOK not promise?|A calm wind or a dry runway|Visibility at or above the stated value|No significant weather|No significant low cloud|You still read the wind and the recent reports. CAVOK is not a complete briefing.
TEMPO TSRA in the arrival hour means?|Thunderstorms with rain may occur for less than an hour at a time, and you still need a plan|Thunderstorms are impossible|The whole period will be a thunderstorm without a break|The METAR is cancelled|Intermittent does not mean harmless. Carry the alternate the conditions require.
A SPECI is issued because?|The weather has changed through a significant threshold since the last METAR|The TAF was cancelled|The wind is calm|The airport has closed for the night|A SPECI is a new observation. It can be worse than the TAF you used at planning, and the fuel decision may have to move.
What is a trend on a METAR?|A short forecast of the next two hours, attached to the observation|A climate average|A SIGMET|A runway friction report|It is not a TAF. It tells you whether the observed weather is about to change during the arrival.
RVR on a METAR is?|The runway visual range, which can differ from the meteorological visibility|The cloud base|The QNH|The wind in knots|Minima use RVR when it is reported. A visibility of 2 000 m can hide an RVR that is below the approach minimum.
What is the temperature and dew point group for?|The spread tells you how close the air is to cloud or fog, and the temperature is the performance figure|They are only for the cabin crew|Dew point is the QNH|They replace the TAF|A small spread at dusk is a fog risk. The temperature is the number on the take-off chart.
NOSIG means?|No significant change is expected in the trend period|The weather is calm|The airport is below minima|The TAF is cancelled|It does not mean the weather is good. It means it is not expected to change much from whatever it is now.
A TAF PROB group means?|A probability of a temporary condition, not a certainty|The condition is already observed|The probability is zero|You may ignore any PROB above 30|A 40 percent chance of thunderstorms is still a plan for thunderstorms if that plan is the safe one. Read the operator rule on PROB.
Why do you convert the TAF times to the arrival time you will actually fly?|A BECMG at 18:00 UTC may be before or after you arrive, depending on the slot|All groups apply all day|UTC is local time|The first group is the only one that counts|The wrong hour is a wrong decision. Mark the arrival on the TAF before you brief it.
A corrected METAR, labelled COR, means?|The previous observation had an error and this one replaces it|The weather has improved by definition|You should use the older one|The TAF is now a METAR|Use the correction. The original may have had the wrong wind or the wrong visibility.
@@jets
Clear-air turbulence is most often found where?|In the shear near a jet, frequently on the cold side of the core|Inside radiation fog|Only over a warm sea at night below 3 000 ft|In the eye of a tropical cyclone|There is no cloud to mark it. Keep the belt fastened in the jet band.
A cold front, compared with a warm front, usually has?|A steeper slope, a narrower band of weather and a faster clearance|A day of steady rain far ahead of it|No wind change|Cloud only in the stratosphere|The warm front slides up a gentle slope, so the weather starts far ahead of the surface front.
An occlusion is?|A front where the cold air has lifted the warm air off the ground|A sea breeze|The tropopause|A line of equal pressure|Cloud and rain can still be extensive. The surface wind shift is often less clean than at a simple cold front.
The polar-front jet in the northern hemisphere lies?|Above the polar front, in the upper troposphere, and it moves with the front|On the equator at FL050|Only inside a cumulonimbus|At the surface along a coast|Use the chart for the core, not a memorised latitude.
A jet streak is?|A faster segment of the jet, with stronger shear at its entrance and exit|A hole with no wind|A surface gust|A type of cloud|The entrance and the exit are where the divergence and the turbulence often sit. The core itself can be smoother than the edge.
Why can the ride be smoother in the core than on the edge?|The shear, which is the change of speed, is often stronger on the flank|The core is always the roughest air|Cloud is thickest in the core|The core is below FL100|If you must cross the jet, a level change of a few thousand feet can leave the shear layer. Do not wander through the flank in the cruise.
A warm front arrival at the destination often means?|A long period of lowering cloud and steady rain ahead of the surface change|A narrow line of violent weather that clears in minutes|No change in the wind|Fog only after the front has passed|The TAF may show the weather well before the front is overhead. Plan the alternate early.
A cold front passage often brings?|A sharp wind shift, a pressure rise and a clearance to showers|A day of unchanged stratus|No temperature change|The jet at the surface|The clearance can be followed by a shower line. A single improvement is not a promise that the next cell will miss you.
Why is the jet stronger in winter on many routes?|The temperature contrast between the pole and the tropics is larger|The sun is higher|The tropopause is always at sea level|Fronts do not exist in winter|The chart still beats the season. A strong winter jet is a fuel and a turbulence problem, not only a geography lesson.
What is a cutoff low or an upper trough a clue to?|A region of weather and turbulence that may not sit on a simple surface front|Guaranteed clear air|A surface high with no wind|The ozone layer|Upper features show on the charts even when the surface map looks quiet. They are part of the cruise brief.
Flying toward a fall in pressure without resetting the altimeter?|Makes the true altitude lower than indicated|Makes you higher than indicated|Has no effect|Changes the Mach number only|From high to low, look out below. The jet and the front are also where the pressure gradient is strong.
A strong jet across the arrival route means?|The descent wind and the turbulence in the descent need a plan, not only the cruise fuel|The arrival will be smooth|The jet stops at FL300|The TAF includes the jet automatically|The wind at FL300 and the wind at FL100 can differ by a lot. Brief the descent, not only the top of climb.
@@hazards
Freezing rain is severe because?|Large supercooled drops spread and freeze into clear ice|The drops are already ice and bounce off|It occurs only below minus 40 in cirrus|Ice cannot form in rain|Leave the conditions. Do not hold in freezing rain.
Rime ice forms when?|Small supercooled droplets freeze on impact and trap air|Large warm drops hit a surface above freezing|The aircraft is in clear air at FL350|The total air temperature is plus 20|Rime is rough and milky. Clear ice, from larger drops, is heavier and harder to see.
The worst part of a microburst on approach is?|A headwind increase followed by a downdraft and a tailwind|A constant wind|A problem only above the tropopause|A calm dry runway|The first headwind hides the loss that follows. Fly the escape, not a normal approach.
Severe turbulence is?|Large abrupt changes, with a chance the aircraft is briefly out of control|A light ripple|A change of a few feet|A reason to keep the autopilot in a mode that chases the speed into the limits|Slow to the turbulence speed and leave the area.
Clear ice is harder to see because?|It is smooth and can form back along the wing, not only on the leading edge|It is white and rough|It only forms on the windscreen|It falls off at once|A wing that looks clean from the cockpit can still be carrying a ridge of clear ice further back.
When is engine anti-ice required in the typical jet procedure?|When the temperature and visible moisture are inside the range the manual gives, including in a descent|Only inside a thunderstorm|Only on the ground|Never in cloud|The cue is the manual, not a personal feel for how cold is cold. Late selection is how ice forms on the intake.
Airframe anti-ice, once selected, affects performance because?|Bleed air is used, so thrust falls and fuel flow rises|It adds thrust|It has no performance cost|It replaces the flaps|The climb or the drift-down you planned with anti-ice off is not the climb you get with it on.
A temperature inversion with drizzle at the surface is a clue to?|Freezing precipitation if the layer above is warm and the surface is below freezing|Guaranteed clear ice-free air|A dry line|No cloud|Freezing drizzle is a reason to delay or to de-ice again, not a reason to depart into it.
What is the point of the turbulence penetration speed?|It keeps you away from both stall and structural limits in gusts|It is the maximum cruise Mach|It is V1|It is the best range speed|Above it you are closer to a structural problem. Below it, in severe turbulence, you can be close to the stall. Fly the green or the published figure.
Why do you not chase altitude in severe turbulence?|The autopilot or the pilot can overstress the aircraft trying to hold the level exactly|Holding the level is always mandatory to the foot|Altitude does not change in turbulence|The flight director must stay in altitude acquire|A looser mode, as the manual describes, rides the gusts. Excursions are then told to ATC if you cannot stay inside the tolerance.
Hail is most likely?|In and under vigorous cumulonimbus, including in clear air beside the shaft|Only inside stratus|Only at the surface in winter|Above the tropopause in clear air with no storm|Detour around the cell. Radar returns and the visual anvil are the clues. Hail can be thrown out of the side of the storm.
What is a SIGMET for?|A warning of specified en-route hazards, including thunderstorms, turbulence, icing, ash and tropical cyclones|A routine METAR|A company fuel plan|A runway state|A SIGMET is a reason to change the route or the level. It is not background reading.
@@charts
Why are the wind chart and the SIGWX chart read together?|One shows the hazards and the other shows the wind and temperature you will actually have|One of them is enough for a fuel plan|The wind chart shows thunderstorm tops|SIGWX gives the QNH|Fuel and Mach need the numbers. The symbols need the picture.
A cruise temperature well below ISA means?|True altitude is lower than the flight level suggests, and the fuel flow is often better|True altitude is higher and the engines always burn more|The flight level is a true altitude|Density altitude equals the elevation|Cold air packs the levels downward. Terrain clearance is the item that suffers.
How should a forecast CAT area be handled?|Avoided, or crossed at the turbulence speed if it cannot be avoided|Flown at VMO to save time|Ignored if the sky is clear|Used as the planned level|Slow down before the area, not after the first encounter.
Volcanic ash on a chart means?|Do not enter it. Radar sees water, not ash|Fly through if the ash is grey|Treat it as cirrus|Descend into it to see the horizon|Ash can flame out every engine. The picture is a warning to stay out.
What is a spot wind?|The wind at a position and a level, used to check the flight-plan component|A surface gust on the METAR only|A jet that has no direction|The average wind for the whole ocean|If the spot winds differ from the flight-plan wind, the fuel and the time will differ. Say so early.
Why does a mountain-wave area on a chart matter even in clear air?|The wave and the rotor can be severe with no cloud to mark them|Waves need thunderstorms|Rotors are only at the surface and cannot affect a cruise|The chart shows waves only for light aircraft|Lenticular cloud is a clue when it is there. The absence of cloud is not the absence of the wave.
A large ISA deviation on the descent means?|The true altitude and the performance, including the anti-ice, will not match a standard descent|ISA deviation is zero by definition in flight|Only the cabin is affected|The Mach number is unchanged at a constant IAS|Brief the deviation. A very cold descent also changes the terrain clearance on a procedural approach.
What is the tropopause height on a wind chart used for?|Choosing a level relative to the jet and the smooth air, and expecting the height to change along the track|Assuming one height for the whole route|Replacing the altimeter setting|Predicting the destination fog|Mark the heights at the waypoints you will actually use, not only at the departure.
Why is a chart for the wrong flight level a planning error?|The wind can reverse or halve a few thousand feet away from the jet core|Wind is the same at every level|Temperature is the same at every level|The SIGWX covers every level with one symbol|A level change for ride or for ATC is a new wind. Look it up before you accept it.
What is a cross-section or a vertical slice useful for?|Seeing where the jet and the turbulence sit relative to your climb and descent, not only the cruise|Replacing the METAR|Giving the QNH|Showing the passenger load|The hazard may be in the climb band even when the cruise level looks clean.
A forecast of embedded cumulonimbus means?|You cannot rely on seeing the cells, so the avoidance is by radar and by routing around the area|You may fly through the layer visually|Embedded means light rain|The cells are below FL100 only|The chart is telling you the storms are hidden. The plan needs an off-route option.
Why do you note the chart validity on the brief?|A chart outside its time is a different atmosphere|Validity is a formality|The longest validity is always the most accurate|A morning chart covers the night arrival with no change|Fronts move. Use the product that covers the hours you will be airborne.
@@storms
A thunderstorm needs which three things?|Moisture, instability and a lifting trigger|Only a mountain|A clear night and a full moon|A surface inversion and dry air|Remove any one and the cell does not grow. Heating, a front, convergence or high ground can be the trigger.
The mature stage of a cell is the stage with?|Both an updraught and a downdraught, and the weather at its worst|Only an updraught and no rain yet|A dying anvil and no wind|Flat stratus|Hail, lightning and the microburst belong to this stage. The building stage is not yet the full hazard, and it is already a place to avoid.
Why is the anvil a warning rather than a shelter?|The storm is still active upwind of it, and hail and turbulence extend around the visible cloud|The anvil is the safest path|You should fly under it|It marks the end of all weather|Detour on the upwind side by a wide margin. Do not cut under the overhang.
A cell with a top above your level means?|You go round it, not over it, unless you can outclimb it by the margin the manual requires|You can skim the top|Tops are always below FL300|Radar is unnecessary|Tops can punch through a cruise level quickly. A cell that was below you on the last sweep may not stay there.
Weather radar shows?|Water droplets, so a dry hail shaft or ash can be a weak echo|Every hazard equally|Ash better than rain|Clear-air turbulence directly|Tilt and gain are part of the skill. A black hole downwind of a red core can be the worst part, not a gap.
Why do you not fly between two close cells?|The gap can contain turbulence, hail and a rising top, and it can close|The gap is protected air|ATC prefers the gap|The radar is blank so the gap is safe|If the gap is narrow, treat the whole cluster as one storm. Go to one side.
A lightning strike is a reason to?|Check the systems and the compasses, and land if the manual or the damage says so|Ignore it if the engines still run|Continue with no entry in the log|Reset every computer at once without the checklist|Survey the instruments, the radios and the engines. Follow the QRH. A strike can magnetise the compasses and damage the radome.
Why is a take-off into a storm at the boundary fence a bad plan?|The windshear and the hail are in the rotation and the initial climb, where you have no room|Storms only affect the cruise|The cell will have moved by the time you rotate|Radar cannot see a cell that close|Delay. A departure alternate and a new slot are cheaper than a windshear in the second segment.
The 20-mile rule of thumb taught for a severe cell is?|Give vigorous cells a wide lateral margin, on the order of 20 nm, more if the storm is severe|Pass 1 nm from any red return|Fly under the anvil at 500 ft|The margin is only vertical|The number is a teaching minimum, not a guarantee. A line of storms needs a route around the line, not a thread between the tops.
What does a rapidly growing top on the radar tilt tell you?|The cell is still building and the ride and the hail will get worse|The cell is dying|You may climb over it immediately|The storm is stratiform|Revisit the tilt. A top that is rising through your level removes the overflight option you had ten minutes ago.
Why are storms worse in the late afternoon over land?|Heating has had all day to build the instability|The sun reduces convection|Night is the only time storms form|Fronts cannot produce a storm|The diurnal cycle does not stop a frontal storm at night. It does explain the air-mass storms of a hot afternoon.
A dissipated stage still deserves respect because?|The anvil and the outflow can leave turbulence and a wind shift after the rain has eased|A dying cell is harmless at once|You should enter it to save track miles|Lightning stops at the first downdraught|The outflow boundary can trigger the next cell. Do not cut back in too early.
"""

SUBJECT = {
    "fuel": "atpl-fpp",
    "perf": "atpl-fpp",
    "cruise": "atpl-fpp",
    "mass": "atpl-fpp",
    "reserves": "atpl-fpp",
    "contaminated": "atpl-fpp",
    "radio": "atpl-nav",
    "rnav": "atpl-nav",
    "tracks": "atpl-nav",
    "etp": "atpl-nav",
    "time": "atpl-nav",
    "holding": "atpl-nav",
    "sigwx": "atpl-met",
    "metar": "atpl-met",
    "jets": "atpl-met",
    "hazards": "atpl-met",
    "charts": "atpl-met",
    "storms": "atpl-met",
    "annexes": "atpl-law",
    "cars": "atpl-law",
    "airspace": "atpl-law",
    "atc": "atpl-law",
    "duty": "atpl-law",
    "accidents": "atpl-law",
    "efis": "atpl-inst",
    "fms": "atpl-inst",
    "autopilot": "atpl-inst",
    "irs": "atpl-inst",
    "adc": "atpl-inst",
    "standby": "atpl-inst",
    "hyd": "atpl-jet",
    "elec": "atpl-jet",
    "press": "atpl-jet",
    "fuelsys": "atpl-jet",
    "engines": "atpl-jet",
    "fireprot": "atpl-jet",
    "mach": "atpl-pof",
    "sweep": "atpl-pof",
    "compress": "atpl-pof",
    "stall": "atpl-pof",
    "stable": "atpl-pof",
    "highlift": "atpl-pof",
    "etops": "atpl-ops",
    "rvsm": "atpl-ops",
    "lvo": "atpl-ops",
    "mel": "atpl-ops",
    "safetynet": "atpl-ops",
    "dgoods": "atpl-ops",
}


def parse(text):
    rows = []
    chapter = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@@"):
            chapter = line[2:].strip()
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) == 6:
            stem, correct, w1, w2, w3, explain = parts
        elif len(parts) == 5:
            stem, w1, w2, w3, explain = parts
            correct = explain.split(".")[0]
        else:
            raise ValueError(line[:120])
        rows.append(R(chapter, stem, correct, w1, w2, w3, explain))
    return rows


TOPUP = {}
for _row in parse(DATA):
    TOPUP.setdefault(SUBJECT[_row[0]], []).append(_row)

try:
    from exams.atpl_topup_b import MORE
except ImportError:
    MORE = ""

if MORE.strip():
    for _row in parse(MORE):
        TOPUP.setdefault(SUBJECT[_row[0]], []).append(_row)

from exams.atpl_topup_c import ADD as _ADD_C
from exams.atpl_topup_d import ADD as _ADD_D
from exams.atpl_topup_e import ADD as _ADD_E
from exams.atpl_topup_f import ADD as _ADD_F

for _src in (_ADD_C, _ADD_D, _ADD_E, _ADD_F):
    for _chapter, _items in _src.items():
        for _stem, _correct, _w1, _w2, _w3, _explain in _items:
            TOPUP.setdefault(SUBJECT[_chapter], []).append(
                R(_chapter, _stem, _correct, _w1, _w2, _w3, _explain)
            )
