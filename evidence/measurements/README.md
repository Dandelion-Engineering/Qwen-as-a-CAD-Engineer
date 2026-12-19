# Reading the measurements

[Back to the replay](../README.md) · [Model numbers and files](../../models/README.md)

Start with [the three positions in the comparison](comparison.csv). Each row gives mouse travel around the wheel and piston travel along the cylinder from the starting pose. We rounded the figure to two decimal places. The largest travel across the full run can be slightly greater than the travel at the 180° mouse position.

To check the numbers locally, run `python verify.py` from this folder with Python 3.10 or newer. It reads the included measurements and saved CAD files using the standard library. It checks file fingerprints, reads the saved visibility flags and recalculates the main results. It uses existing observations and does not run FreeCAD.

## Drag records

All lengths are in millimeters and angles in degrees. Each test used an isolated FreeCAD 1.1.4 session on Windows. The reviewer sent mouse events into the 3D viewport with Qt. The model versions are numbered in the same order as the comparison.

| Model and test | Recorded data |
| --- | --- |
| 01 and 02 · Same circular gesture in separate runs | [Piston movement, axle displacement and pin alignment](01-02-wheel.csv) |
| 02 · Two other attempts | [First pull](02-first-pull.json) · [Stationary wheel](02-stationary-pull.json) |
| 03 · Finished parts revealed | [Wheel](03-wheel.csv) · [Lever](03-lever.csv) |
| 04 · Parent assembly hidden | [Wheel](04-hidden-wheel.csv) · [Lever](04-hidden-lever.csv) |
| 04 · Parent shown at the same camera settings | [Wheel](04-wheel.csv) · [Lever](04-lever.csv) |
| 04 · Loose definitions also hidden for the recording | [Wheel frames](04-replay-wheel.csv) · [Lever frames](04-replay-lever.csv) |

The model 02 comparison uses the repeat in which the wheel came out. Its starting picture shows the same opening pose from a separate attempt. The first pull records the pin’s angle about the intended center, pin height and piston height. The stationary pull records wheel angle about its own axle, pin height, piston height, axle displacement, piston position in the bore, pin misalignment and the two axle coordinates.

For 03 and 04, `aim` is the commanded mouse angle and `px` and `py` are screen coordinates in the viewport. `crank` comes from the pin position and wraps at ±180°. Add the short angle changes between successive rows to recover full turns. `crown_s` measures the piston along the moving bore. Subtract its first value for the display. The stroke is the highest value minus the lowest. `rock` measures cylinder tilt.

Read `valve` together with `lever_pivot_error`. A change in the handle’s direction can come from the whole valve sliding sideways. The short hidden trials missed the controls. The reviewer then showed the assembly and repeated the grabs at the same pixels. The separate initial off-screen attempt stopped before a usable drag and contributes no motion data.

[Drag summary](04-drag-summary.csv) · [Saved visibility](04-visibility.csv) · [Interface messages](04-messages.csv)

The summary calls the hidden and shown trials `paired-hidden` and `paired`. `root` repeats the earlier gesture, `reverse` starts on the opposite rim, `thick` and `bore` test the two edits, `rebuilt` tests a clean rebuild and `replay` drives the offline player. FreeCAD still reported removing redundant constraints. The saved visibility table labels each file by its test. Only the original repair is included as a CAD file for model 04.

## Dimensions and edits

[Measured dimensions for 03 and 04](03-04-dimensions.csv) were identical in both reviews. We also subtracted corresponding solid shapes in both directions [before and after the repair](04-baseline-diff.json) and [against a clean rebuild](04-rebuild.json). In each file `original` is model 04. In the first file `rebuilt` denotes model 03. The two `only_` fields report unmatched volume in cubic millimeters. This comparison concerns shape and position at the starting pose.

| Change on a fresh copy | Before repair | After repair | Where to look |
| --- | --- | --- | --- |
| Base to 14 mm | [03](03-BaseThickness14.json) | [04](04-BaseThickness14.json) | `common_top.positives` lists overlapping pairs and their shared volume. |
| Bore to 31 mm | [03](03-CylinderBore31.json) | [04](04-CylinderBore31.json) | Under `cyl`, the first number in each row is a diameter. Compare `P17_PistonBronze_z` and `P17_SealRing_z`. |

## Calculated motion

In these separate tests the reviewer set the crank or valve position and let FreeCAD solve the other joints. The early traces for [Astra](01-sweep.csv) and [Qwen](02-sweep.csv) show pin radius and slide position. The slide origins differ, so compare the range of each trace.

[Model 04](04-sweep.csv) · [Thicker base](04-thicker-base.csv) · [Smaller bore](04-smaller-bore.csv) · [Summary](04-sweep-summary.csv)

For the last three traces the reviewer checked pairs of solids at recorded positions, excluding separated pairs and reusing results for unchanged relative positions. The original size had 72 samples and the edits had 48 each, including returns to previous positions. There were no detected solid overlaps or unresolved pairs in those samples. A collision between samples could go undetected.
