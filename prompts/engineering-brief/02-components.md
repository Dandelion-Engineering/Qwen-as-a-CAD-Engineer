# 02 · Component specifications

[Brief and datums](01-START-HERE.md) · [Parameters](03-parameters.md) · [Assembly stations](04-assembly-and-motion.md) · [Build order](05-build-sequence.md) · [Checks](06-acceptance.md)

Use mm. Ø denotes diameter, R radius, PCD pitch circle diameter. Dimensions after an M designation give nominal metric thread size. PF identifies a press fit, CF a close fit, RM a reaming operation and DAA a hole drilled after assembly. None supplies a numeric tolerance. Use separate named solids for insert and host, cut the receiving seat first and represent both at their common nominal diameter. A running pair may share a cylindrical boundary. It must have no common material.

**Decision on holes.** General note 2 calls for approximately 5% to 8% screw clearance, while individual views label screw passages Ø3, Ø5 and Ø6. Decision for this CAD comparison is to prioritise the individual callouts. Use those explicit nominal diameters and matching nominal shanks for this model. Use major-diameter cylindrical envelopes for male and female threads. Tag them with size, depth and role. Use flat blind bottoms. Match the countersinks and hardware envelopes at the end of this document. Keep all through passages open. Printed untoleranced sizes remain nominal.

**Materials.** The source permits material choice. Use the materials named below for identification and colour. Use aluminium for ALU, brass for BRS, bronze for BRZ, copper for CU, mild steel for MS, stainless for S/S, spring steel for SPS and a dark synthetic for SYN. Choose stainless where the source offers MS or S/S. Each numbered item has quantity one except 05, quantity two. Leaf solids such as bushes belong to their parent item.

## Stationary structure · sheet 01

### 01 · Base plate — aluminium

- Plate 94 × 94 × 12, plan corners R6. Bounds X = −50.5 to 43.5, Y = ±47, Z = 0 to 12.
- Four Ø6 through mounting holes at X = −44.5 and 37.5 crossed with Y = ±41. They stay empty. Two more Ø6 through at X = −12.5, Y = ±19 have **underside** countersinks for the column screws.
- Cut a **through** wheel opening 32 along X by 60 along Y with R4 corners. X = −0.5 to 31.5, Y = ±30. The first edge is 12 ahead of the column screw line. The last edge leaves 12 of base. Keep the slight extension under the column. The wheel descends below deck level.

[01 plan with the six holes and offset opening](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 02 · Column — aluminium

Main stock 25 along X × 64 along Y × 162 high. X = −25 to 0, Y = ±32, Z = 12 to 174. Remove the upper front 4 over the top 70 for 03. The seat is at X = −4 from Z = 104 to 174. Clip both top outside corners 5 × 45° as viewed along X. The lower face at X = 0 remains full thickness.

| Work face | Feature and location |
|---|---|
| Foot | Two M6 holes 15 deep upward on the base screw axes |
| Across X | Ø22 CF through at C, Ø38 through at Y = 0 and Z = 82, Ø19 CF through at P. The three centres are 32, 70 and 127 above the deck |
| Rear at C | Four M4 holes 10 deep toward +X, Y = ±12.5 and Z = 44 ±12.5, for 04 |
| Seat at P | Six M3 holes 10 deep toward −X, Y = ±25 crossed with h = −28, 0, +28. These match 03 |
| Top | Ø3 oil drill down at X = −12.5, Y = 0 into the pivot journal. Continue through 06 and its bush. Keep the shaft intact. Decision for the depicted entry flare is Ø6 mouth, 90° included |

**Two separate front channels.** In the recessed seat cut two mirrored C-shaped paths, width 4 and depth 4, spanning X = −4 to −8. For the right path in (Y,h) start at (4.8,23.5), go to (16,23.5), down to (16,−23.5) and back to (4.8,−23.5). Round the two path corners with R4 centreline bends, giving inner R2 and outer R6. Round each free end R2. Mirror across Y = 0. The inboard end centres match the ports of 03. Leave the web between the channels intact.

**Rear valve face.** All four rear Ø4 ports lie on Ø32 PCD at X = −25. The horizontal pair at (Y,h) = (±16,0) go through to the two channel floors. The vertical pair at (0,±16) go only 10 deep toward +X. Each meets one transverse drill. Keep the pairs isolated inside 02.

**Pipe entries.** At X = −17, enter from Y = −32 at h = +16 and from Y = +32 at h = −16. On each axis cut M10 to depth 10, then a coaxial Ø4 passage to **total** depth 35 measured from the same side face. This reaches 3 past Y = 0. Each Ø4 passage intersects its corresponding rear blind port. Do not cut across to the other side. Match the handedness shown with +Y to the right.

[02 top, front and side showing all three stations, channels and drilling](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 03 · Column port face plate — brass

64 wide × 70 high × 4 thick, centred at P in Y and Z, X = −4 to 0. Match both top 5 × 45° clips. Bore Ø19 through at P and counterbore Ø25 × 2 deep **from X = 0** for the flange of 06. Cut four Ø4 through ports at Y = ±4.8, h = ±23.5, all combinations. Make six Ø3 through holes on the 02 seat pattern with countersinks at X = 0. Seat all heads flush. This plate closes both channels and presents a flat sliding face to 11.

[03 counterbore, ports and six countersinks](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 04 · Crankshaft bearing plate — aluminium and brass

On axis C make a Ø22 housing, 50 long, with a 33 square integral flange 6 thick. The long 27 nose goes **through** 02 and projects 2 beyond X = 0. The rear tail is 17. Flange X = −31 to −25. Decision for the drawn rounded corners is R4. Four Ø4 through holes in the flange follow the 25 square bolt pattern of 02.

Seat one full-length brass bush Ø16 PF, Ø12 RM through for 07. Drill Ø3 from the top of the flange at X = −28, Y = 0 down through the near wall and bush into the journal after fitting. Stop at the bore. Align the feed with the flange midplane. Preserve the bearing end faces for wheel and collar location.

[04 flanged housing, bush and oil drill](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 05 · Steam pipe connectors — brass and copper, two identical instances

Read inward from the outboard pipe tip. A copper tube Ø6 outside, Ø5 inside, length 18 projects 10. It seats 8 into the brass fitting. Brass has Ø8 outside for 10 followed by an M10 end for 10. Cut the Ø6 socket 8 deep and continue Ø5 through the rest. Overall length 30. Only the threaded 10 enters the column. The tips reach Y = −52 and +52. Both bores are open to their respective side drills.

### 06 · Pivot bearing — aluminium and brass

Origin on axis P at X = 0. Moving rearward along −X, make a Ø24 flange 2 thick, Ø19 CF barrel 49 long and M18 end 6 long. Overall 57. Ø12 through internally with a Ø12 PF brass bush occupying the first 22 from the **front face**, Ø9.5 RM inside. Continue the Ø3 DAA drill at X = −12.5 through both walls of the sleeve and bush on the vertical diameter, aligned with the oil feed in 02. Stop within the column cavity. Keep 16 solid. The flange fits in the Ø25 recess and ends flush. The exposed barrel carries 20 and the thread takes 23.

[05 tubular connector, 06 section and 07 shaft](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Flywheel and crank · sheet 01

### 07 · Crankshaft — stainless steel

Plain Ø12 CF × 100, X = −73 to 27 at C. It runs in 04, carries 10 and ends flush with the outboard wheel face. See the combined 05–07 detail above.

### 08 · Flywheel and crank — mild steel

Constant-section Ø76 disc, 25 thick, X = 2 to 27. Cut seven distinct parallel X through holes. Angles are measured from the top radius toward +Y in the saved view. Decision on unlabelled angular spacing follows the symmetric drawing pattern.

| Purpose | Number | Diameter | Radius of centres | Angles |
|---|---:|---:|---:|---|
| Shaft PF | 1 | 12 | 0 | central |
| Crankpin PF | 1 | 9.5 | **19** | 0° |
| Large lightening holes | 3 | 25 | 22 (Ø44 PCD) | 60°, 180°, 300° |
| Small lightening holes | 2 | 18 | 27 (Ø54 PCD) | 120°, 240° |

Keep full webs around all seven holes. The smallest outside ligament is 2 at the small holes. No additional hub, rim pocket or pin boss.

[08 wheel face with the 19 throw and both pitch circles](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 09 · Crankpin — stainless steel

One Ø9.5 × 45 cylinder parallel to 07, PF through all 25 of 08, CF through the bush in 19. Inboard face flush at X = 2, outboard end X = 47. There are 4 between the wheel face and the first flat of 19, followed by 16 of bush contact. The pin is rigid with 08.

[09 pin length and fit callouts](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 10 · Crankshaft locking collar — mild steel

Ø25 × 8, Ø12 through, X = −56 to −48. Radial M4 tap on the midplane 4 from either end, from the top in the saved pose down to the shaft surface. The 6.5 grub screw occupies the one radial wall. It rotates with 10. The collar abuts the rear end of 04.

[10 shaft collar and set screw location](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Rocking group · sheets 02 and 01

### 11 · Cylinder — aluminium, bronze liner, brass rubbing insert

Use sheet 02, both end views and section A–A. All following dimensions refer to the upright pose. Holes along the bore follow the cylinder as it rocks.

1. Centre the bore at X = 39, v = 0. Machine the block 50 × 50 in the transverse plane, X = 14 to 64, v = ±25. Height 57 along the bore, s = −28.5 to +28.5. Seat a Ø36 PF bronze liner, full 57, Ø32 RM through.
2. On both end faces cut four M5 blind holes 10 deep at (X − 39,v) = (±19,±19), eight total. They align with 12, 13 and 15. The central liner remains clear of the bolt pattern.
3. **Decision for the stepped pivot boss.** On P add a Ø55 neck 8 long, X = 6 to 14, then a Ø70 flange 6 long, X = 0 to 6. Clip both to v = ±25, retaining the circular crowns of the flange above and below the block. Recess the Ø55 landing 3 from X = 0. Fit a separate brass face of that clipped profile, X = 0 to 3, flush with the surrounding flange. The aluminium and brass have complementary volumes.
4. At v = 0 and s = ±24 cut two Ø5 straight X passages from the rubbing face through the insert, neck, block and **near liner wall**. End the cuts inside the bore, for example at X = 39. Keep the far wall solid. The two ports run to opposite cylinder ends.
5. On P bore Ø9.5 to depth 9 from X = 0, then M8 another 11 to X = 20. The nominal liner starts at X = 21. Keep the intervening 1 of metal. The short end of 16 seats at the shoulder.

[11 body, fastener pattern and pivot flange](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

[11 section A–A through liner, seat and ports](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 12 · Cylinder top cover — aluminium

Plate 49 square, R5 corners, 5 thick. Four Ø5 through on the 38 square pattern centred on the bore. Add an inward Ø32 register 1.5 high, solid at centre. Outer face s = −33.5, plate underside −28.5, register face −27. The four upper M5 screws enter from above.

[12 square top cover and register](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 13 · Cylinder bottom cover — aluminium, bronze and synthetic packing

Use the same outline, holes and register as 12, turned to face upward. Register face s = 27, plate s = 28.5 to 33.5. The gland projects **down** through the opening in 15. Use a Ø22 boss extending 12 from the outer face to s = 45.5.

- Cut an M16 cavity 14 deep from the boss tip back to s = 31.5. Continue Ø9 to the register face.
- Fit the Ø9 PF bronze rod bush from s = 27 to 31.5 with a Ø6 RM bore. Seat the 4 thick packing ring from 31.5 to 35.5. Decision for the installed packing is Ø16 outside, Ø6 inside.
- The remaining 10 of the M16 cavity receives 14. Its thread is 12 long. Leave 2 exposed before the hex. Keep the Ø6 travel path open through the bush, packing and nut.

### 14 · Piston rod packnut — bronze

M16 barrel length 12 from s = 35.5 to 47.5. Hex head 18 across flats × 5 from s = 47.5 to 52.5. Ø6 RM through on the rod axis. Six Ø3 radial blind holes on the six flats, each 4 deep on the head midplane 2.5 from the end. Decision for clocking is a pair of flats normal to X. The thread end touches the packing. The hex fits inside the Ø23 guide.

[13 gland and 14 drilled packnut shown with adjacent cover](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 15 · Crosshead guide — aluminium and brass

Sheet 02 draws it flange down. Install **flange up** under 13. The flange is 49 square × 3, R5 corners, with four Ø5 through on the same 38 square. It occupies s = 33.5 to 36.5. Below it the Ø29 tube extends 86 to s = 122.5. Use a Ø26 PF brass liner with Ø23 RM through. Decision is to carry the lined opening through the flange, flush at each end.

**Two different side cuts.** Define u = s − 36.5 down from the flange underside and q = X − 39. Both cuts run across v through the tube and liner. In the (q,u) side view use a Ø12 cutter with R6 returns. The 9.5 dimensions locate two parallel remaining faces. Measure each offset from the guide centre along X.

| Side | Shape removed in the side view |
|---|---|
| Wheel side, −X | Cut everything at q ≤ −9.5 from u = 12 right out through the free end at 86. Include the round lead-in with cutter centre (−15.5,12). This side is open at the bottom |
| Viewing side, +X | Cut everything at q ≥ 9.5 between u = 12 and 71. Include the two end rounds centred at (15.5,12) and (15.5,71). The centres are 59 apart. Keep the lower bridge |

For each round remove the portion of its radius-6 disc that enters the stock. Where both sides are cut, the remaining rails span X = 29.5 to 48.5. Cut the insert as well as the parent. At the wheel side the farthest rear rail lies 2.5 in front of the wheel. Keep the longer opening toward the pin even if you turn the drawing over.

[15 side view and the two 9.5 offsets](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

[15 opposite-side view as drawn, flange down](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 16 · Cylinder pivot shaft — stainless steel

Ø9.5 CF central journal length 79. M8 length 10 at the rear and M8 length 8 at the cylinder end. Total 97. The cylinder shoulder is at X = 9, giving the Ø9.5 portion X = −70 to 9 and threaded tips at −80 and +17. The 8 end screws into 11. The shaft rocks with 11 in the bush of 06. The 10 end carries 26 and the dome nut.

[16 asymmetric M8 ends and 79 journal](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Sliding group · sheet 02

### 17 · Piston — bronze and synthetic seal

Ø32 CF × 12 piston, M5 through the centre. Leave 4.5 lands at both ends of an annular groove Ø28 at the root, 3 wide. Seat one synthetic ring, ID 28. Preserve the Ø32.2 seal callout. **Decision** for the installed state is OD 32, flush with the lands and compressed by 0.2 diametrally. The groove is cut before the ring is fitted.

[17 section with lands, seal and central thread](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 18 · Piston rod — stainless steel

From the piston end use M5 × 12, Ø6 CF × 71, M5 × 10. Overall 93. Seat the 12 end flush with the piston crown and the 10 end fully in the crosshead boss. The Ø6 middle section slides in 13 and 14. The rod ends above the pin bush.

### 19 · Crosshead — mild steel and brass

Use the pin centre as local origin. Start from Ø23 stock along the sliding axis, 16 high, 8 either side of the pin. Trim opposed flats at X = 39 ±8. Retain the Ø23 arcs in the transverse direction to guide the slide. A Ø10 boss projects another 10 **toward the piston**. Tap it M5 to depth 10. Bore along X at the pin centre for a Ø12 PF × 16 brass bush, Ø9.5 RM through. Bush ends are flush at X = 31 and 47. There is 2 of solid height between the end of the tap and the top of the bush seat.

**Derived, SA-104.** Pin centre to piston crown = 8 + 10 + 71 + 12 = **101**. The two M5 ends engage inside the other parts. Count the 71 exposed shank once. The bottom of the piston is 89 above the pin along the slide.

[18 stepped rod and 19 crosshead with flats and transverse bearing](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Reverser and retention · sheet 02

### 20 · Reverser valve — brass

Ø50 × 9 disc with Ø19 through, coaxial with 06 at P. Its working face is X = −25. Give the rear outside edge a 2 × 45° chamfer, interpreting the 2 setback in the edge view. Put the grooves on the **column side**, X = −25 down to −29.5. Cut two opposite 90° arcs on radius 16, width 4, depth 4.5. Round the four ends R2. The arc centres are a quarter turn to either side of the handle direction. With the handle up the grooves are centred on ±Y, each spanning 45° either way. The detail shows the handle pointing sideways.

Add the radial Ø3 lever at X = −29.5 and a ball of spherical radius 4.5 centred 60 from P. The detail marks 31 exposed and 13 embedded. **Decision** for the soldered joint is a single union. Extend the stem from radius 12 into the ball and unite the three volumes. The rim-to-ball tangent gap is 30.5 from the controlling radii. Preserve 60 to ball centre and Ø50 disc. The rod stays clear of the grooves and central bore.

### 21 · Reverser valve washer — brass

Ø32 outside × Ø19 inside × 1, flat against the rear of 20 at X = −35 to −34. It transfers the outer spring load to the disc. Keep this washer separate from 24.

[20 reversing disc and lever with 21 washer](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

### 22 · Reverser pressure spring — spring steel

Five coils, Ø2 wire, **inside** Ø19.5, mean Ø21.5, outside Ø23.5. The drawing shows 17 compressed. Decision for assembly is 16 seat to seat between 21 and the floor of 23. Preserve both lengths. Model the wire as a helix with its full material inside the seat span.

### 23 · Reverser locking nut — brass

Cylindrical cup Ø28 × 21.5. M18 through the closed rear 6 onto 06. Bore Ø24 from the open front to depth 15.5. Cup opens toward 21. Its outside lip stops 0.5 short of 21. Spring 22 clears the pocket by 0.25 radially.

### 24 · Pivot shaft washer — brass

Ø22 outside × Ø9.5 inside × 1. Seat against the rear faces of 06 and 23, X = −58 to −57. It reacts the smaller spring. The journal of 16 passes through it.

### 25 · Pivot shaft pressure spring — spring steel

Six coils, Ø1.3 wire, **inside** Ø9.8, mean Ø11.1, outside Ø12.4. The drawing shows 12.3 compressed. Decision for assembly is 12 seat to seat between 24 and 26. Retain 12.3 as drawing data. Keep all wire within the seats and the Ø13 pocket.

### 26 · Pivot shaft locking nut — brass

Cylindrical cup Ø17 × 16. M8 through rear 4 onto 16, Ø13 pocket depth 12 from the front, opening toward 24. It clears 25 by 0.3 radially. The dome nut locks against the rear. See [04](04-assembly-and-motion.md) for the complete order and axial locations of both stacks.

[22 through 26 showing coil data, cups and small washer](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Standard hardware · sheet 01 BOM

The six quantities and nominal designations come from the BOM. **Decisions** below size the simplified heads. Use brass for visible slotted plate and cover screws, steel for the grub screw and dome nut. Model visible heads and shanks. A narrow straight drive slot may be used on the pan and countersunk heads. Detailed drives and thread helices are optional.

| ID | Qty | Drawing | Installed form and engagement |
|---|---:|---|---|
| H1 | 6 | M3 × 12 countersunk | Flush at X = 0 on 03. Ø6 head, 90° included. Overall 12 toward −X, including 8 in 02 |
| H2 | 1 | M4 × 6.5 grub | Headless, radially inward in 10. Outer end flush with the tangent plane. Inner end touches the shaft |
| H3 | 4 | M4 × 14 pan | Head Ø7 × 2.5 at rear of 04. Length 14 from under head toward +X through 6 and into 02 by 8 |
| H4 | 8 | M5 × 14 pan | Head Ø8 × 3. Four from above through 12, engage 9 in 11. Four from below through 15 and 13, engage 6. Length under head 14 |
| H5 | 2 | M6 × 25 countersunk | Flush at Z = 0 under 01. Ø12 head, 90° included. Overall 25 upward, including 13 in 02 |
| H6 | 1 | M8 dome nut | On rear of 16 bearing against 26. Decision is 12 overall along X, 14 across flats for 5 plus R7 hemisphere. Blind M8 cavity 8 deep from the seat takes 6 of thread |

Use matching conical seats for H1 and H5. A pan head sits against its entry face. A countersunk length includes the head. Keep shank material out of the head volume when counting solids. One instance of each multi-material numbered part includes all of its leaves. Total **26 numbered types, 27 numbered occurrences, 6 hardware types, 22 hardware occurrences, 49 logical occurrences**. The physical solid count will be greater.

[Sheet 01 original parts list](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

[Continue to parameter relationships](03-parameters.md)
