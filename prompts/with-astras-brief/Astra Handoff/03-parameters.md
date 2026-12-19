# 03 · Parameter relationships

[Brief](01-START-HERE.md) · [Parts](02-components.md) · [Assembly](04-assembly-and-motion.md) · [Sequence](05-build-sequence.md) · [Acceptance](06-acceptance.md)

Create **one named, editable source** for each shared dimension in the native model. Use a FreeCAD spreadsheet with aliases or native named properties. Use length and angle units. Make changes travel through expressions, sketch constraints, feature parameters, occurrences and joint datums. A list of numbers that only a build script reads cannot satisfy an edit after reopening.

Numbers below are nominal mm. Names are proposed edit handles. If you choose other names, give their exact locations in the report. Derive the values on the right in the model. The kinematic equations in 04 are independent checks. Leave rotational and sliding coordinates free for the assembly solver.

## Six primary edit controls

| Driver | Value | Geometry and locations that must follow one edit | What remains independent |
|---|---:|---|---|
| BaseThickness | 12 | 01 pad, deck, column foot, all frame stations, moving assembly and mounted hardware heights | Underside, underside screw heads, mounting XY, 95 axis spacing |
| CrankThrow | 19 | Radial location of 08 pin hole, 09, pin joint, solved slide and rock extrema, Stroke = 2 × CrankThrow | Shaft centre, wheel OD, lightening pattern, rod length, fixed port drillings |
| CylinderBore | 32 | 11 liner ID, 12 and 13 registers, 17 lands, installed seal OD and free seal size | Ø36 liner seat, Ø28 groove root, piston length, port offsets and bolt pitch |
| ShaftDia | 12 | 07, 04 bush ID, 08 central bore, 10 bore and H2 tip contact | 04 bush OD, collar OD, screw length and pivot assembly |
| CrankpinDia | 9.5 | 09, 08 pin hole and 19 brass bush ID | Bush OD, throw and the separate pivot journal |
| WheelDia | 76 | 08 outside rim, wheel-dependent reference geometry and calculated rim and base clearances | Wheel thickness, pitch circles, lightening diameters, throw, base opening and shaft axis |

Give these six controls a clearly labelled home. The CAD user must be able to change one of them in the delivered file and solve again without regenerating documents or hand-repositioning parts. All other design dimensions in 02 must remain editable through named properties or dimensional features and sketches. One independently editable dimension may serve several repeated features.

## Secondary shared dimensions

| Group | Values to share | Consumers |
|---|---|---|
| Frame | ColumnDepth 25, ColumnWidth 64, ColumnHeight 162, CrankRise 32, PivotRise 127, FaceHeight 70, FaceThickness 4 | 01 foot pattern, 02 stock and recess, 03 plate, C and P datums, associated hole centres and seats |
| Bearing and plate | MainHousing 22, MainBushOD 16, BearingBoltPitch 25, PivotBarrel 19, PivotJournal 9.5, PivotBushOD 12, PivotFlangeT 2 | 02/04, 02/03/06/20/21, 06/11/16/24, counterbore depth and journal inserts |
| Distribution | PlatePortHalfPitch 4.8, PlatePortHeight 23.5, PortDia 4, ValveRadius 16, MovingPortHeight 24, MovingPortDia 5 | Channel termini and 03 holes, vertical channel legs and rear port circle, side entry heights, 20 groove path, 11 passages |
| Rotor | WheelThickness 25, PinLength 45, MainLength 100, CollarThickness 8, PinBushOD 12 | 07–10, 19 and the axial overlaps below |
| Cylinder | BlockWidth 50, CylinderHeight 57, FlangeReach 6, NeckLength 8, LinerOD 36, CoverSide 49, CoverPitch 38, CoverT 5, RegisterDepth 1.5 | 11–13 and 15, bolt origins, installed rod plane and end clearances |
| Rod and guide | RodDia 6, GuideBore 23, GuideBushOD 26, GuideFlangeT 3, TubeLength 86, CrossheadHeight 16, FlatSpan 16, BossHeight 10, RodPlain 71, PistonLength 12 | 13, 14 and 18 rod path, 15 and 19 sliding fit, guide windows, piston position and travel |

Keep distinct meanings separate even where the millimetres coincide. The crankpin and pivot shaft happen to be 9.5. The crankshaft and pivot bush OD happen to be 12. The working bore is 32 and the guide bore is 23. An M5 tapping and a Ø5 passage are separate types of feature.

## Datum chain and stack closure

| Derived quantity | Relationship | Nominal |
|---|---|---:|
| Deck | BaseThickness above fixed underside | 12 |
| Cz, Pz | Deck + CrankRise, Deck + PivotRise | 44, 139 |
| L, fixed axis spacing | PivotRise − CrankRise | 95 |
| Column top, plate bottom | Deck + ColumnHeight, Pz − FaceHeight/2 | 174, 104 |
| Base screw line X | −ColumnDepth/2 | −12.5 |
| Base aperture X limits | Screw line + 12, then add 32 | −0.5, 31.5 |
| Column back, plate seat | −ColumnDepth, −FaceThickness | −25, −4 |
| Main nose end and wheel back | Column back + 27 | 2 |
| Wheel front | Wheel back + WheelThickness | 27 |
| Shaft rear | Wheel front − MainLength | −73 |
| Rod plane Xr | FlangeReach + NeckLength + BlockWidth/2 | 39 |
| Pin end, nearest crosshead flat | Wheel back + PinLength, Xr − FlatSpan/2 | 47, 31 |
| Offset to piston crown A | CrossheadHeight/2 + BossHeight + RodPlain + PistonLength | 101 |
| Half usable cylinder length H | CylinderHeight/2 − RegisterDepth | 27 |
| Guide flange underside U | CylinderHeight/2 + CoverT + GuideFlangeT | 36.5 |
| Guide end, slide travel limits | U + TubeLength, L − CrankThrow, L + CrankThrow | 122.5, 76, 114 |

**Retain axial closure.** Drive both faces of every insert and threaded engagement from its seats. The main housing rear is column back − 6 − 17. Set the collar there. Set the wheel back against the housing nose. Fit 09 from the wheel back, retain its specified length and verify full bush engagement. The planes in 04 are coordinates of one solution of these relationships. Avoid adding the position twice through both a part placement and its joint.

**Retain radial closure.** Use CylinderBore for the two registers and the piston lands. Installed seal OD = CylinderBore, drawing seal OD = CylinderBore + 0.2. Cut the 11 ports into the actual bore. Use ShaftDia/2 to locate the inner end of the fixed-length grub screw. On a changed diameter a small projection or recess at the outer end follows naturally. The two bush wall thicknesses at 04 and 19 are (MainBushOD − ShaftDia)/2 and (PinBushOD − CrankpinDia)/2.

**Retain angle independence.** Clock the pin and its hole to a common radial construction line on the rotor. The start angle locates the initial assembly only. The two ±23.5 rows and ±4.8 columns are literal fixed hole coordinates. If the throw changes, measure the resulting timing. A change of throw alone does not authorize relocating those holes.

## Bounds to check before claiming a successful edit

- At both ends of stroke the piston must stay between the two registers. Minimum upper gap = H − A + L − CrankThrow. Minimum lower gap = H + A − PistonLength − L − CrankThrow. Each is 2 nominal. Keep both positive.
- The smallest guide end margin is U + TubeLength − (L + CrankThrow + CrossheadHeight/2) = 0.5. A larger crank radius can exhaust this margin before the piston hits a cover. Record this separately from collisions. The packnut gap is L − CrankThrow − CrossheadHeight/2 − BossHeight − 52.5 = 5.5.
- Require sound ligaments around the seven holes. At nominal diameter, outer margins are 38 − 22 − 12.5 = 3.5 and 38 − 27 − 9 = 2. At deck level the wheel half-chord is √((WheelDia/2)² − CrankRise²) when the rim reaches the deck. Nominal 20.494 fits inside ±30. Also check aperture ends and rounds in the solid model.
- Keep positive bush, liner and seal sections. The piston lands must stay outside the groove root. Check pressure drillings, guide windows and pin reach after a related change. At the nominal deck, H5 engagement is 25 − BaseThickness = 13 in a depth of 15. Preserve the hardware length and verify the residual depth when the base changes.

These are local edit relationships. If a change consumes a margin, expose the failed condition in the report. Leave the released dimensions intact. Never hide a collision by shrinking unrelated parts.

[Continue to assembly and motion](04-assembly-and-motion.md)
