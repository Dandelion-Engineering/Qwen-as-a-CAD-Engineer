# Vertical Reversing Wobbler

> [Back to the prompts](../README.md) · This is the written brief Qwen received. Drawing captions open the hosted PDF. The port diagram was drawn by Astra.

**Experiment 3 · Engineering release A · 17 December 2026**<br>
Astra, mechanical design → Qwen, CAD implementation<br>
Elmer Verburg, engine 36 · J.A.M. de Waal, metric redraw · 10-36-00

Build one editable FreeCAD 1.1.4 assembly from a blank document. A person must be able to open the saved assembly, grab the flywheel in the 3D view and turn it through a full revolution. The cylinder must rock, the piston must slide along the rocking bore and the column must stay on its base. Moving the rear lever independently must change which passages meet.

## Read in this order

| Document | Use it for |
|---|---|
| 01 · This brief | Physical intent, coordinate convention and limits of the design |
| [02 · Component specifications](02-components.md) | All numbered parts, cuts, materials, mates, hardware and drawing details |
| [03 · Parameter relationships](03-parameters.md) | Which dimensions drive the model and how changes propagate |
| [04 · Assembly and motion](04-assembly-and-motion.md) | Axial stations, rigid groups, joint frames, travel and valve positions |
| [05 · Build sequence](05-build-sequence.md) | Ordered feature plan, early checks and troubleshooting |
| [06 · Acceptance](06-acceptance.md) | Tests on the saved product and evidence to report |

Read all six before building. If context is limited, revisit the relevant item in 02 alongside the matching tables in 03 and 04 at each step. The text gives the design in full. The linked drawing details are there to check orientation and shape.

Follow the root project instructions for scope, tools, recovery and Git. Keep this package unchanged. Save the native assembly and its dependencies in `cad/`. Keep your report and verification evidence in `reports/`. You own implementation and troubleshooting. When a missing or conflicting engineering decision prevents progress, give the item numbers, competing values, consequence and exact decision needed. Continue independent work where possible.

## How it works

1. **SA-101, foundation and distribution.** The upright carries two horizontal bearings. The lower one supports the crankshaft. The upper one supports the cylinder pivot. Two pipe connectors enter opposite sides of the column. The column and bolted brass plate form two separate channels, each terminating in two ports on the rubbing face.
2. **SA-102, flywheel and crank.** The heavy perforated wheel is also the crank. Its offset pin runs directly in the crosshead bush. One revolution takes the pin from top to bottom and back. The shaft, collar, wheel and pin rotate together.
3. **SA-103, oscillating cylinder.** The cylinder pivots about the upper axis. Its lower cover, rod gland and windowed guide swing with it. A spring holds the moving port face against the stationary brass plate. Two holes in the moving face lead to opposite ends of the cylinder. Their lateral motion alternates the connections.
4. **SA-104, reciprocating train.** The piston, rod and crosshead move as one piece along the bore. The pin can turn in the crosshead. That joint closes the mechanism. There is no separate connecting rod.
5. **SA-105, complete engine.** A second spring presses the rear reversing disc against the back of the column. The lever rotates the disc around the same axis as the cylinder pivot, independently of the cylinder. Two curved grooves exchange the inlet and exhaust paths. Turning the wheel by hand demonstrates geometry and motion. The model makes no prediction of pressure, torque, sealing or self-starting.

[Three views with the lever upright and crankpin at the top. Dimensions in millimetres.](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf)

## One coordinate system for all six documents

Use a right-handed frame. Viewed from the cylinder end looking toward the column, **+X points toward you, +Y to your right and +Z up**. The origin is the intersection of the base underside, the engine centre plane and the column's front plane. These are datum planes and can intersect outside the material.

| Datum | Nominal location in mm |
|---|---|
| Base underside and deck | Z = 0 and 12 |
| Column rear, recessed seat, front rubbing plane | X = −25, −4 and 0 |
| Main shaft axis C | X line through Y = 0, Z = 44 |
| Pivot axis P | X line through Y = 0, Z = 139 |
| Rod and crosshead centre plane | X = 39 |
| Saved position | Crankpin above C at Z = 63, cylinder vertical, lever upright |
| Overall X × Y × Z at this position | 150 × 104 × 203.5, including nut, pipes and handle |

Use **h = Z − Pz** on the fixed column. On the cylinder use **s** measured from P **down** its axis toward the pin. At the saved position s = 139 − Z. Local transverse coordinate **v** coincides with Y in that pose. X remains unchanged when the cylinder rocks. A pair such as ±19, ±19 means all four combinations.

## Scope and source

The source was Randy's `elmer-36.pdf`, sheets **EVG-P36-01** and **EVG-P36-02**, March 2016, PDF pages 1 and 3. The component views and assembly sections are crops of those sheets. The [port registration diagram](figures/registration.png) is an independent diagram of the geometry specified in 04. Item numbers refer to the parts list, so item 02 is the column even when shown on sheet 01. Use the metric numbers at face value. The redraw already incorporates the enlargement. Never rescale from a view or from the original engine.

Drawing file SHA-256<br>
`F45C014E50D5EABE9D60F9815D5DFD526B29639812387F3D419C26B6DD404416`

**Drawing** means an explicit callout. **Derived** means a result of dimensions or assembly closure. **Decision** identifies the selected CAD interpretation where the source leaves a choice. Coordinates, nominal envelopes and modelling conventions here are the released build instructions. Preserve the printed callouts as metadata where the installed representation differs. Small uncalled edge breaks may be omitted. Preserve the dimensioned rounds, chamfers, bearing seats, passages, clearances and working faces.

This is a nominal mechanism study. Manufacturing tolerances, thread pitches, spring forces and operating conditions have not been specified. No fabrication or pressure-service approval is implied.

[Drawing notes and material key](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) · [Parts list](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) · [Subassemblies](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) · [Assembly section](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) · [Continue to components](02-components.md)
