# What Qwen received

[Project overview](../README.md) · [Original prompts and task files](../prompts/README.md) · [FreeCAD files](../models/README.md) · [How we checked the result](../evidence/README.md)

Randy ran **Qwen4-35B-A3B** locally through Unsloth and the Codex command line, using the UD-Q3_K_XL version. An earlier GPT-6.3 Astra session built the reference assembly and later added mouse operation. We did not supply that model to Qwen.

## First build · Interpret the drawing

Qwen had [the metric drawings](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) and a written assignment. It was responsible for interpreting the design, building editable parts and connecting them. The original assignment already required mouse operation.

> I must be able to grab the flywheel directly with the mouse in FreeCAD and rotate it through a complete revolution. The piston, cylinder and associated components must move correctly through their mechanical constraints. The reversing mechanism should retain its intended independent movement.

## Second build · Work from an engineering brief

Astra took on mechanical design. Qwen started over. The brief covered the parts, which dimensions should change together, the motion, an order for building the model and the tests. Read [Astra’s full written brief](../prompts/with-astras-brief/Astra%20Handoff/01-START-HERE.md) or see the examples below.

> Build one editable FreeCAD 1.1.4 assembly from a blank document. A person must be able to open the saved assembly, grab the flywheel in the 3D view and turn it through a full revolution. The cylinder must rock, the piston must slide along the rocking bore and the column must stay on its base. Moving the rear lever independently must change which passages meet.

| Design decision | Why it mattered |
| --- | --- |
| Put the crankpin 19 mm from the axle. | As the pin moves from top to bottom, the piston travels twice that distance. |
| Place the cylinder pivot 95 mm above the axle. | The cylinder has to rock so the rod can follow the pin. |
| Tie both pipe fittings to the holes in the column. | They need to stay lined up when the base gets thicker. |
| Keep the bottom of the piston groove at 28 mm diameter. | The seal’s inside diameter stays fixed when the bore changes. |

## Repair · Find the causes

A fresh Qwen session inherited the second build, its engineering brief and the reviewer’s findings. The [repair assignment](../prompts/with-astras-brief/tasks/open/02-repair-the-wobbler.md) left the strategy to Qwen.

> These are observations of that submission. Determine the causes and choose the repairs independently.

1. FreeCAD opened to a blank view and reported joint errors.
2. The flywheel stayed still during a drag. Pulling the lever moved the valve off its pivot by as much as 46.90 mm.
3. With a thicker base, the fittings stayed behind and overlapped the column.
4. With a smaller bore, the groove shrank to 27 mm.

| Before the pull | During the pull |
| --- | --- |
| ![The rear valve centered on the pivot](../prompts/with-astras-brief/Astra%20Handoff/experiment-4/lever-start.png) | ![The rear valve pulled clear of its pivot](../prompts/with-astras-brief/Astra%20Handoff/experiment-4/lever-pulled.png) |

*These are the captures Qwen received. The hole in the large disc should stay centered on the pivot.*

[Wheel before the drag](../prompts/with-astras-brief/Astra%20Handoff/experiment-4/wheel-start.png) · [Wheel halfway through the gesture](../prompts/with-astras-brief/Astra%20Handoff/experiment-4/wheel-half-turn.png) · [Measurements sent with the feedback](../prompts/with-astras-brief/Astra%20Handoff/experiment-4/drag-samples.csv)

Qwen changed how FreeCAD restores the joints, tied the fittings to the column and gave the groove its own dimension. Qwen reported that the machine opened visibly and marked the mouse test as untested. We reopened the file to check both.

[See what worked and what remained hidden →](../evidence/README.md)
