# 06 · Engineering acceptance

[Brief](01-START-HERE.md) · [Parts](02-components.md) · [Parameters](03-parameters.md) · [Motion targets](04-assembly-and-motion.md) · [Build sequence](05-build-sequence.md)

The following checks apply to the **delivered native files**. Report each as **Pass**, **Fail** or **Not run**, with evidence and any limitation. A blocked check is Not run with the reason. A partial test covers only the cases actually performed. Preserve failures and state which revision a later retest covers. All values here are targets until measured.

Use mm, degrees and mm³. **Decision for CAD comparisons** is ±0.01 mm for static nominal lengths and centres, ±0.05 mm and ±0.05° for solved motion against the equations at the actual measured input angle. These are numerical review bands, independent of manufacturing fits. Give measured residuals. Use unrounded expressions internally. Keep GUI observations separate from controlled numerical samples.

## A · Open, recompute and inspect

1. Close the generating session. Open the report's entry file in a fresh FreeCAD 1.1.4 GUI session with its delivered dependencies. Recompute and solve. Check for missing links, broken expressions, failed features, invalid shapes, empty bodies, unresolved sketches and joint errors. Confirm that the machine opens visibly and that there is one working assembly.
2. Expand a machined component, locate its editable features, inspect sketch constraints and show where its key dimensions live. Check all final material leaves for valid positive-volume solids. Exclude history features, repeated parent compounds and unused source definitions from physical counts.
3. Reconcile the instance list against the BOM. Expect 26 numbered types, 27 placed numbered items including both connectors and H1–H6 quantities 6, 1, 4, 8, 2, 1. That is 49 logical instances. The specified separate inserts and rings yield 60 material solids when each hardware item, lever assembly and spring is a single solid. Explain any count difference by item. A matching count alone proves no dimension.

## B · Measure the built solids

Measure actual faces, axes, edges and holes after applying assembly placements. Record target, measured value and difference. Reading the input spreadsheet back is insufficient. Compare each item to 02, including these high-value checks.

| Inspection | Required nominal observations |
|---|---|
| General arrangement | With crank up and lever vertical, X = −86 to 64, Y = −52 to 52, Z = 0 to 203.5. Base 94 × 94 × 12. Six holes including two underside seats. Through aperture 32 × 60 at the specified offset |
| Frame | Deck Z = 12. C and P at 44 and 139, spacing 95. Ø38 lightening bore at 82. Plate recessed flush. Bearing nose at X = 2. Two aligned oil paths reaching their journals |
| Wheel and crank | Ø76 × 25, seven through holes with correct PCDs and clocking. Shaft Ø12 × 100. Pin Ø9.5 × 45 on radius 19. Wheel low point Z = 6 inside the opening. Pin end X = 47. Actual pin-to-bush overlap 16 |
| Rocker | X = 0 sliding face, Xr = 39. Liner Ø36/32 × 57. Eight M5 holes, two Ø5 passages into the liner and a blind M8 seat with a remaining wall. Registers 1.5 inward. Cover bolts seated from opposite directions |
| Guide and slide | Ø23 running bore, lined tube 86 below flange, wheel-side open end and outboard bridge. Ø6 rod, Ø32 × 12 piston, one installed ring. Pin centre to crown 101. Bush axes and flats correct |
| Rear stack | Ø50 valve on the horizontal pivot, handle centre radius 60. Both arc pockets, both washers, two distinct springs and cup floors. Installed wire stays within the 16 and 12 spans. No floating retention hardware |

## C · Verify passages

Use sections or equivalent geometric probes of actual voids. Show where the probes enter and exit. Check each pipe through its connector, transverse feed and rear port, plus each side entry through its own channel to the correct pair of face ports. Check that the two networks remain separate within the stationary frame. Check both moving passages through the brass face, block and liner and that neither breaches the opposite wall.

At the three handle positions in 04 show which pairs communicate at the rear interface. At both crank dead centres confirm closure at the front interface. At both peak tilts confirm that one upper and one opposite lower working port register, and that they exchange sides. A section with the face plate hidden can establish channel shape. Recheck the pathway with the face plate installed. Record this as a geometric check only.

## D · Verify the closed mechanism numerically

- Work on a test copy if a temporary input is needed. Advance the rotor through a complete turn from the preceding solution. Use one independent crank input and hold the chosen valve setting. Leave the rocker and slide to the native joints. Record the solved pin, bore direction, slide and frame. Computing all group placements from the formula would test the formula alone.
- Include 0°, 90°, 180°, 270°, 360° and both peak-tilt angles. For interference coverage sample at least every 15° over 0–360° plus the peaks. Use actual achieved angles in comparisons. Report actual spacing and any missed positions.
- Compare with the table and equations in 04. Check continuity, unchanged frame, parallel pin and shaft axes, pin and bush centre coincidence, alignment of the rod with the moving bore, constant X registration and return to the initial pose. Measure stroke 38, rock approximately ±11.537°, minimum upper and lower gaps 2 each, minimum guide end margin 0.5 and minimum gap from crosshead boss to packnut 5.5.
- Move just the lever through both working positions. Confirm the disc follows, the frame stays fixed and the crank train remains independent. Recheck motion with a different valve selection.

## E · Check material interference

1. Flatten the actual assembly to placed material leaves once per occurrence. Check every distinct pair, including hardware, inserts and parts within rigid groups. With 60 leaves there are 1,770 unordered pairs. Use transformed bounding boxes to reject disjoint pairs. Compute solid common volume for survivors. Rigid internal results may be reused after establishing that their relative placement is unchanged.
2. Check the starting pose and all sampled poses in D, plus the rear valve during its sweep. Record sample count, candidate counts, worst pair, angle, volume and all failed or indeterminate operations. A failed Boolean is unresolved. Retry it or report the gap in coverage.
3. Target zero positive-volume overlap. Investigate any value above 0.000001 mm³. Disclose smaller positive residues and justify numerical noise before accepting them. Face contact, a nominal cylindrical fit and a thread represented by matching male and female envelopes have zero common material. Do not exempt whole interfaces by name.
4. Inspect near misses at the wheel/aperture, wheel/guide, pin/guide rails, piston/registers, rod/packing, crosshead/packnut, bolts/blind bottoms, sleeve/washer and both spring cups. Report the sampled sweep as sampled. It cannot certify every intermediate angle.

## F · Demonstrate native operation after reopen

Open the saved release, activate the native Assembly workbench and the assembly itself. Fit the view. Use a clear rim region viewed from the cylinder side. Press and drag tangentially in the 3D view. Regrip as needed to turn through both dead centres and a complete revolution. Reverse direction. The rotor, rocking cylinder and reciprocating slide must remain coupled with no jump, axial slip or motion of the frame. Drag the lever separately to either side and back.

Record the entry file, activation steps and actual result. Capture visible evidence of the drag and followers, preferably a short recording or a trace of mouse events and successive measured poses with corresponding views. Identify whether a person or GUI automation operated the mouse. A solver sweep, a scripted angle animation or a placement edit cannot establish this pass. If the GUI cannot be tested, mark F **Not run**.

## G · Prove editability and deliver

On a copy change at least one meaningful master dimension from 03 that affects multiple parts. Pick a nonzero change within its clearance limits. Predict the affected measurements first. Recompute, solve, save and reopen the changed copy. Measure the changed parts and an independent dimension that should stay fixed. Check joints, affected clearances and native dragging. Restore or reopen the nominal release and recheck it. State which other edits remain untested.

Keep the main report short. Include the entry file and relative dependencies, opening and dragging steps, exact edit locations, a result for A–G, the edit before and after, any simplifications or unresolved issues and links to measurements, images and logs. Distinguish observations from predictions. Keep your evidence in the project and the nominal entry file unambiguous.

[Return to the engineering brief](01-START-HERE.md)
