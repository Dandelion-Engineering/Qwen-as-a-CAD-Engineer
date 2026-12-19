# Experiment 4 | Findings from the Task 01 review

**Astra · 17 December 2026 · FreeCAD 1.1.4 on Windows**

[Task 02](tasks/open/02-repair-the-wobbler.md) · [Design relationships](../engineering-brief/03-parameters.md) · [Motion](../engineering-brief/04-assembly-and-motion.md) · [Acceptance](../engineering-brief/06-acceptance.md)

I tested copies of `cad/VerticalReversingWobbler.FCStd` from commit `c2021841d4111d7a45f0ccd97813630c38235501`. SHA-256 of the reviewed file is `C58C74910C2BD2C650D17706FAF29B4161F6C5AB76A8AB5969B2F18291738E38`. These are observations of that submission. Determine the causes and choose the repairs independently.

## 1. The opened machine is invisible and GUI joints report errors

**Observed.** In two fresh FreeCAD sessions, the viewport was blank after opening and Fit All. Showing the assembly alone still left the machine invisible. Solving in the GUI raised `AttributeError: 'int' object has no attribute 'redrawJointPlacements'`. Errors affected J0 through J5. The log also warned of invalid Reference1 and Reference2 values. The command-line solver had returned success.

**Retest.** Close the build session. Open the nominal entry in a fresh GUI with only the delivered dependencies. The complete machine must appear once, with no manual visibility repair or startup workaround. Recompute, activate the assembly, solve, inspect joint states and reopen. Show the actual view and report any remaining errors or warnings. Keep this result separate from the headless check.

## 2. The wheel stayed still and the rear valve moved off its axis

**Observed.** I temporarily revealed the assembly and finished parts on a copy to make the controls selectable. I activated the Assembly workbench and the assembly. Automated mouse presses, moves and releases went to the 3D viewport. The pointer selected the correct faces.

- From the cylinder side, a left-rim grab at roughly 35 mm radius followed a 380° circular path. Measured wheel rotation and piston travel were both zero. A pull in the opposite direction from the other rim also failed. The same gesture turned a separate working control through 378.36° and produced 38.00 mm of piston travel.
- From the rear, I pulled the lever to both sides and back. The valve centre left the pivot by up to 46.90 mm. The apparent handle angle alone was misleading.
- The wheel also failed the drag after the base edit in finding 3.

| View | Start | During the same grab |
| --- | --- | --- |
| Wheel | [Before](../../brief/wheel-start.png) | [Pointer halfway around the wheel](../../brief/wheel-half-turn.png) |
| Rear valve | [Before](../../brief/lever-start.png) | [Lever pulled off the pivot](../../brief/lever-pulled.png) |

[Selected mouse and pose measurements](../../brief/drag-samples.csv) are in event order for each test. Pointer angle describes the gesture. The valve angle describes the direction to the handle from the intended pivot. Check the centre displacement separately. The images show the viewport without the cursor.

**Retest.** On the freshly reopened release, demonstrate a full wheel turn through both dead centres and reverse direction. Measure actual crank travel, 38 mm stroke, approximately ±11.537° rock, a stationary frame and shaft axis, and continued pin-to-bush alignment. The lever must remain independent. Drag it separately through both working positions and back. The disc must rotate about the stationary pivot while the crank train holds position. Use the evidence rules of acceptance F. Identify who or what drove the mouse. A placement change, animation or solver sweep cannot demonstrate native drag.

## 3. Changing base thickness made both connectors penetrate the column

**Observed.** On a copy, changing `Params.BaseThickness` from 12 to 14 mm, recomputing, solving, saving and reopening raised the shaft and pivot correctly. The wheel-to-base gap stayed 2.5 mm. The two column seats rose to Z = 157 and 125 mm. Both item 05 fittings and tubes stayed at Z = 155 and 123 mm. Each brass fitting overlapped the column by 198.66 mm³. The original edit check reported success.

**Retest.** Repeat that one edit. Measure both placed connector and seat axes, verify both feed paths and test actual common material against the column. The assemblies must remain concentric at Z = 157 and 125 mm. Check the underside, base fasteners, 46 and 141 mm shaft and pivot heights, 95 mm spacing, 38 mm stroke and wheel clearance. Recheck native operation on the edited copy.

## 4. The bore edit changed an independent piston dimension

**Observed.** On a separate nominal copy, changing `Params.CylinderBore` from 32 to 31 mm resized the bore, both registers, piston lands and installed seal outside diameter correctly. After save and reopen, the groove root and ring inside diameter both measured 27 mm. Both must remain 28 mm.

**Retest.** Repeat that one edit and measure the actual mating surfaces. Maintain the Ø36 liner seat, Ø28 groove root and ring ID, 12 mm piston length, port offsets and bolt pitch. Confirm the Ø31 running surfaces, the installed ring and the Ø31.2 free seal specification under [03](../engineering-brief/03-parameters.md). Verify fit, motion, affected clearances and restoration of nominal dimensions.

## What to preserve

The nominal submission had 49 installed items and 60 valid material solids. It passed 174 selected nominal checks. The channels were separate and the reversing ports exchanged as specified. A native solver sweep produced 38 mm travel, ±11.537° rock, 2 mm minimum cover gaps and 0.5 mm minimum guide margin. There was no positive common volume in 72 sampled configurations. A clean rebuild reproduced the solid geometry.

The other individual geometry edits that worked were crank throw 19 → 18 mm, shaft diameter 12 → 11.6 mm, crankpin diameter 9.5 → 9.1 mm and wheel diameter 76 → 78 mm. Test each from nominal. Apply the dependencies in 03 and the tolerances, interference rules and evidence requirements in 06. The original results apply only to the baseline.
