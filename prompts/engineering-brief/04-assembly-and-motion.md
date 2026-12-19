# 04 · Assembly and motion

[Brief](01-START-HERE.md) · [Parts](02-components.md) · [Parameters](03-parameters.md) · [Sequence](05-build-sequence.md) · [Acceptance](06-acceptance.md)

Build the installed engine with the native Assembly workbench. The grounded base and five other groups form one mechanism. Keep the individual parts accessible within each group. A rigid group preserves relative placements and part identities. It need not fuse any material.

## Rigid membership

| Group | Contents | Behaviour |
|---|---|---|
| Base | 01, H5 × 2 | Ground 01 to the world at its underside. Screws enter from below |
| Frame | 02, 03, 04, 05 × 2, 06, 21, 22, 23, 24, H1 × 6, H3 × 4 | Fixed to the top of 01. Includes stationary washers and outer preload stack |
| Rotor | 07, 08, 09, 10, H2 × 1 | Turns about C |
| Rocker | 11, 12, 13, 14, 15, 16, 25, 26, H4 × 8, H6 × 1 | Rocks about P as one unit |
| Slide | 17, 18, 19 | Translates along the moving bore, pin rotates inside 19 |
| Reverser | 20 including lever and knob | Turns independently on 06 at P |

The base and frame together are SA-101. Rotor is SA-102. Rocker contains SA-103 and its shaft retention. Slide is SA-104. SA-105 adds the valve and pressure stacks to complete the engine. Assign every bush, seal and liner to its host. **Decision** for a rigid-body model is fixed installed spring shape, washer 21 stationary as the disc turns against it, washer 24 stationary, and 25 carried with 26. Neither preload assembly couples the two rotations. Spring deflection and contact forces are outside this model.

[Sheet 02 groups and relative orientation of wheel, cylinder and column](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Axial station schedule

All X intervals below are measured from the column rubbing face. They specify occupancy **at particular radii**. Where intervals overlap, cut the mating bores so each radial layer has its own space. Nominal values follow the datums in 03.

| Shaft line C | X interval | Interface |
|---|---|---|
| 07 main shaft | −73 to 27 | Runs through 10, 04 and 08 |
| 10 collar | −56 to −48 | Abuts bearing rear |
| 04 tail, flange, nose | −48 to −31, −31 to −25, −25 to 2 | Journal spans all 50 |
| 08 wheel | 2 to 27 | Inboard face seats on 04, main shaft flush outboard |
| 09 pin on its offset axis | 2 to 47 | Last 16 within 19, 4 exposed between 08 and 19 |
| 19 bush on same pin axis | 31 to 47 | Centre at Xr = 39 |

| Pivot line P | X interval | Interface |
|---|---|---|
| H6 dome and 26 cup | −86 to −74, −74 to −58 | Dome thread starts at −74. Cup thread from −74 to −70, then cavity |
| 25 inner spring, 24 washer | −70 to −58, −58 to −57 | 12 installed between 26 floor and rear face of 24 |
| 23 outer cup | −57 to −35.5 | M18 on 06 from −57 to −51, then Ø24 pocket |
| 22 outer spring, 21 washer | −51 to −35, −35 to −34 | 16 installed. The last 0.5 bridges the cup lip to 21 |
| 20 valve | −34 to −25 | Grooved face slides on rear of 02. Lever centre plane −29.5 |
| 06 bearing | −57 to 0 | M18, Ø19 and flange. Internal bush −22 to 0 |
| 02 seat region and 03 plate | −25 to −4, −4 to 0 | Flange of 06 recessed in 03 |
| 16 pivot shaft | −80 to −70, −70 to 9, 9 to 17 | Rear M8, plain journal, front M8. Leaves 3 to bottom of M8 hole in 11 |
| 11 flange, neck and block | 0 to 6, 6 to 14, 14 to 64 | Brass insert occupies recessed first 3. Sliding contact at X = 0 |

The two installed spring spans follow the seat arithmetic. The 17 and 12.3 callouts describe drawn compressed springs. We choose 16 and 12 for this nominal installed stack so all rigid shoulders, threaded lands and washers close without shared material. This is a fit decision. The source gives no spring force for these lengths.

[Sheet 02 section SA-105 plus SA-104 showing separate coaxial stacks and 101 pin-to-crown length](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## Native joint plan

Use one world ground. Save all joint axes on stable local references. When entering axes in local coordinates, transform these world references once. At the starting pose C and P are parallel to +X. A point on an axis can be outside its physical part. Using Xr as a common joint plane avoids accidental movement along X.

| Joint | Pair | Type and nominal reference | Allowed relative motion |
|---|---|---|---|
| J0 | Base to frame | Fixed, column foot at (−12.5,0,Deck) on 01 | None. Datum follows the deck |
| J1 | Frame to rotor | Revolute, (39,0,44), +X | Wheel spin |
| J2 | Frame to rocker | Revolute, (39,0,139), +X | Cylinder rock |
| J3 | Rocker to slide | Prismatic on bore centre, (39,0,139), initially −Z, carried by rocker | Translation only, with crosshead flats kept normal to X |
| J4 | Rotor to slide | Revolute on the actual 09 and 19 axes, initially (39,0,63), +X | Pin turns relative to bush |
| J5 | Frame to reverser | Revolute on 06, (−29.5,0,139), +X | Independent manual valve rotation |

This is a closed planar linkage. The three moving groups in J1–J4 have nine planar freedoms before joints. Four one-freedom pairs each remove two, leaving **one crank freedom**. J5 adds one, making **two independent freedoms** in the complete assembly. Do not ground the moving parts, constrain the piston twice, or add a separate hinge between 16 and 11.

If the 3D solver diagnoses redundant axial constraints at closure, a cylindrical pin pair at J4 may relieve the duplicate X restraint **only** when J1, J2 and J3 already enforce axial registration. Demonstrate no extra axial freedom, correct pin overlap, full native drag and the same total mobility. Document the choice. Never leave the loop open.

## Independent pose calculation

Measure θ from the pin straight up, positive toward +Y. This is clockwise viewed from +X with +Z up. A right-hand rotation about +X therefore uses −θ for the rotor. Define β positive when the lower end of the cylinder moves toward +Y. The rocker uses +β about +X. Define K as the pin axis point in plane Xr. For r = CrankThrow and L = Pz − Cz,

- Ky = r sin θ and Kz = Cz + r cos θ.
- d = distance from P to K in the YZ plane = √(L² + r² − 2 L r cos θ).
- β = atan2(Ky, Pz − Kz). The downward bore unit vector is (0, sin β, −cos β).
- At any local (X,v,s), Y = v cos β + s sin β and Z = Pz + v sin β − s cos β. K is at v = 0, s = d.
- Piston crown s = d − 101, underside s = d − 89. The cover faces are at −27 and +27. Axial gaps are **d − 74** at the top and **116 − d** at the bottom. Measure along the moving bore.

| θ | Ky | Kz | d | β | Upper gap | Lower gap |
|---:|---:|---:|---:|---:|---:|---:|
| 0° | 0 | 63 | 76 | 0° | 2 | 40 |
| 78.463° | 18.616 | 47.800 | 93.081 | 11.537° | 19.081 | 22.919 |
| 90° | 19 | 44 | 96.881 | 11.310° | 22.881 | 19.119 |
| 180° | 0 | 25 | 114 | 0° | 40 | 2 |
| 270° | −19 | 44 | 96.881 | −11.310° | 22.881 | 19.119 |
| 281.537° | −18.616 | 47.800 | 93.081 | −11.537° | 19.081 | 22.919 |
| 360° | 0 | 63 | 76 | 0° | 2 | 40 |

The slide stroke is **38**. Peak rock occurs at cos θ = r/L, so the maximum absolute angle is asin(19/95) = **11.537°**. A quarter turn gives a slightly smaller angle. These values check solved shapes. Do not use the equations to continually reposition all the groups.

## Port timing and reversal

On the rear column face name the upper and lower blind holes T and B. Name the channel entries R for +Y and Lft for −Y. T goes to the high connector on −Y. B goes to the low connector on +Y. Let φ be handle angle from upright toward +Y, using the same viewing direction as θ even when examining the back.

| Handle | Face connections | What to check |
|---|---|---|
| φ = 0° | Each groove centred on a side entry | T and B both closed to the side entries. Save here |
| φ = +45° | T ↔ Lft, B ↔ R | Both pairs meet opposite ends of their respective grooves |
| φ = −45° | T ↔ R, B ↔ Lft | The assignments swap without moving the crank |

The working range to demonstrate is −45° to +45°. No extra stop hardware is specified. At positive peak rock, the **upper** moving Ø5 port centre is (Y,h) ≈ (−4.800,+23.515), the lower (+4.800,−23.515). These register on opposite channels within 0.016 of the Ø4 hole centres. At negative peak rock their Y signs exchange. With the cylinder vertical each nearest centre is 4.826 away, greater than the 4.5 sum of radii. The ports close there. Assess geometric connectivity separately from steam performance.

![Calculated rear and front port registration looking along minus X](figures/registration.png)

**Example path.** With the handle at +45° and the rocker at positive peak tilt, the high connector reaches T, the left groove, the left column channel and the upper cylinder port. The lower port returns through the right channel and B to the low connector. Move only the lever to −45° to exchange those connections.

[Continue to the build sequence](05-build-sequence.md)
