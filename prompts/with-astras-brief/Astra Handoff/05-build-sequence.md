# 05 · Recommended FreeCAD build sequence

[Brief](01-START-HERE.md) · [Parts](02-components.md) · [Parameters](03-parameters.md) · [Joints](04-assembly-and-motion.md) · [Acceptance](06-acceptance.md)

Work in the installed version named in Project Details. Start from an empty document. Use native workbench tools or your own automation to create actual editable features. You choose file organisation and scripting. Deliver a self-contained native model that still functions with the generating scripts closed. Use ordinary project-relative links if several documents are needed.

## 1 · Establish the model structure

1. Create the master dimensions in 03, derived stations and a small set of named datum planes. Put the driving data upstream of all features and joints. Keep references acyclic.
2. Give each component a meaningful item label including its number. Use one definition and two occurrences for 05. Reuse repeated hardware. Organise inserts and subcomponents under the owning part and use separate Bodies for separate pieces of material.
3. Pick consistent local origins. For turned parts use the shaft axis and a seating face. For the rocker use P with its sliding direction down. For the slide use the pin centre. For repeated cover patterns use the bore and the two centre planes.
4. Sketch on origin planes or stable datum planes with expression-driven offsets. Use symmetry, concentricity, equal radii, pitch circles and dimensions for design intent. Fully constrain profiles. Use deliberate named primitives for simple stock if helpful. Retain editable pads, pockets, revolutions, grooves, holes and patterns. Avoid frozen shape dumps, blanket fixed sketches and references that depend on generated edge numbering.

**First checkpoint.** Save, close and reopen a small feature chain. Change a driving value, recompute and inspect the solid. Resolve link and unit problems before multiplying the pattern across parts.

## 2 · Build and section the stationary group

| Order | Ordered feature plan | Inspect before proceeding |
|---|---|---|
| 01 | Rounded plate pad → offset rounded through pocket → corner holes → paired foot holes → underside countersinks | Opening is through and location is tied to the screw line |
| 02 | Stock pad → front seat → top corner clips → three through bores → foot and mounting taps → paired channel pockets → rear ports → transverse connector drilling → oil feed | A section through each side feed reaches one rear port. Each channel reaches only its own horizontal port |
| 03 | Clipped profile pad → central through bore → front counterbore → four working ports → six holes and countersinks | Overlay on 02. The ports meet the channel ends and screw heads finish flush |
| 04 | Turn the housing → add flange → seat the separate bush → flange hole pattern → common radial oil cut in host and bush | Nose emerges on the wheel side. Oil path enters the running bore |
| 05, 06 | Revolve each stepped profile → cut sockets and bores → insert tubes and bush → drill matching oil path | Pipe tips are 104 apart. Pivot flange ends at X = 0 |

Fit H1, H3 and H5. Ground the base and fix the frame on its deck. Use the same datum for both halves of every drill-after-assembly feature. Recompute, save and inspect the actual assembled placements.

## 3 · Prove wheel motion early

1. Turn 07. Pad or revolve the full 08 blank. Bore centre, then the throw-driven pin hole. Make the three large holes by a 120° pattern and the two small holes by symmetry. Keep the two construction pitch circles separate.
2. Turn 09. Make 10 with a through bore and a single radial tap. Fit H2. Place 07–10 from bearing faces and hole axes. Assemble the rotor as a rigid group.
3. Add J1. In the GUI activate the assembly, drag an exposed rim area tangentially and verify that the pin moves on a 19 radius while the frame stays fixed. Check that the whole wheel can pass through the base aperture. Save this working state before closing the linkage.

## 4 · Build the cylinder around two crossing datums

1. For 11 pad the square barrel. Add the clipped neck and flange, recess the brass insert, cut the liner seat and fit the two inserts. Drill both end patterns. Cut the pivot shoulder and blind M8. Cut the two working passages through every intervening material. Inspect A–A before hiding the internals.
2. Make the 12 and 13 plates from a shared hole layout. Add the **inward** locating registers. For 13 add the outward boss and stepped cavity. Seat bush and packing, then revolve the 14 barrel, add the hex, bore the rod path and pattern the radial holes.
3. For 15 pad the flange, add the tube, cut the seat and make the liner. Form the two side profiles on a plane parallel to X and the guide axis. Pocket across the full width in both host and liner. Preserve the difference between the through-to-end opening and the closed window.
4. Turn 16, fit into the blind seat, and add the two sets of H4. Connect J2. Check that rocker motion leaves the rubbing plane at X = 0. An end view should show the guide centred over the plane of the pin bush.

## 5 · Close the working loop

1. Revolve 17, groove it, add the separate installed ring and make the centre tap. Revolve 18 with its two unlike ends. Build 19 from turned stock, paired flats and boss, then cut the two perpendicular holes and fit the bush. Assemble the slide and measure 101 along its axis.
2. Establish J3 with translation free and rotation about the rod locked. Align 19 to the pin using the starting geometry, then close J4. If initialization is difficult at dead centre, start a little off centre using one consistent pose from 04, solve, and return through the solver to the specified saved pose.
3. Exercise the loop before adding the remaining detail. Look at actual part centres. One input must carry both followers. A picture of a plausible pose alone cannot demonstrate closure.

## 6 · Finish the reverser and retention

Turn 20, cut one rounded arc pocket and repeat it across the axis. Add the radial handle and ball as one soldered unit. Check the working face before seating. Fit J5. Turn 21, 23, 24 and 26 as annular profiles with the pockets toward +X. Build 22 and 25 as editable wire sweeps about X. Use the mean diameters in 02. Reserve a wire radius at each end of the axial span when laying out the helix centreline. Confirm the actual material bounds and seating. Fit H6.

Use 04 to check each radial layer individually. Turn the handle both ways with the crank stationary. Section the interfaces for each lever position, then check the assembled mechanism again with both spring stacks present.

## 7 · Prepare the saved product

- Use restrained material colours to distinguish aluminium, brass, copper, bronze, steel and packing. Show the finished assembly once. Hide source duplicates, construction geometry, origins, sketches and joint graphics where appropriate. Keep necessary parent containers, links and finished tips visible.
- Open in the GUI, verify the native assembly and joint objects have their view information, fit the whole engine and save an oblique view showing the wheel, front window and upright lever. Check a view along −X for rim access. Reopen from disk in a fresh session.
- If dragging fails, isolate where it first fails. Check the active assembly, selection of a movable occurrence, ground assignment, local joint origins and axes, missing graphics data and duplicate constraints. Pick a rim point away from the centre. Verify each joint, then the closed loop. A temporary drive used for measurement must be removed or disengaged before drag testing and delivery.
- If a normal edit breaks a feature, repair the dependency at its source and repeat all affected checks. Keep the release at nominal dimensions. Record actual paths, progress and the next action as directed by the project.

[Run the acceptance checks](06-acceptance.md)
