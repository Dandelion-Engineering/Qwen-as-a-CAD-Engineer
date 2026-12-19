# Replaying the flywheel test

[Project overview](../README.md) · [What Qwen received](../brief/README.md) · [Try the models](../models/README.md)

**To play the [offline replay](replay.html)**, choose **Code → Download ZIP** on the project home page. Extract the ZIP and open `evidence/replay.html` in your browser. The page contains every frame and works without FreeCAD or an internet connection.

Choose **Start**, **90°** or **180°** to compare the four assemblies. Scroll down and press **Play** for Qwen’s repair. Use the slider or arrow keys to inspect a single frame.

## What moved

![Four FreeCAD views after a half-circle mouse gesture](../media/flywheel-test.png)

The angle above is how far the **mouse** moved around the rim. We measured how far the **piston** slid inside the rocking cylinder. We made hidden parts visible on test copies and left the joints alone.

| Assembly | What happened during the drag |
| --- | --- |
| Astra | The axle held still. The wheel turned and the piston traveled 38 mm. |
| Qwen with the drawing | In the run pictured, the axle moved up to 68 mm away from its bearing. In another run the wheel stayed still. The piston stayed still in all three attempts. |
| Qwen with the brief | The wheel stayed put. Pulling the lever displaced the valve instead of turning it about its pivot. |
| Qwen after review | The wheel turned just over one revolution, then reversed. The piston traveled 38 mm. In a separate pull the valve pivot shifted less than 0.001 mm. |

The first Qwen wheel had the correct 76 mm diameter. Its crankpin was only 10 mm from the center. Even if the joints had worked perfectly, the piston would have traveled just 20 mm. The brief specified 19 mm, giving a 38 mm stroke.

## Why we tested by dragging

FreeCAD could calculate a full turn for the second Qwen build. Yet a mouse drag in the reopened file produced zero movement. The joint errors appeared in the graphical interface.

An Astra reviewer sent scripted mouse presses, moves and releases into FreeCAD’s 3D view. FreeCAD’s joints determined how the parts followed. The reviewer measured the part positions after each event. Qwen did not perform this replay.

![Independent wheel and lever recordings with measured piston travel and lever angle](../media/controls.gif)

The animation pairs two separate tests. The rear view holds its last frame when its test ends. In the offline player the tests run one after the other. Playback speed follows the recorded events, independent of elapsed time.

## Changing one dimension at a time

We changed a dimension on a copy, recomputed the assembly, saved it and opened it again. Each test started from the original size.

| Edit | Before the repair | After the repair |
| --- | --- | --- |
| Thicken the base by 2 mm | Both holes rose 2 mm. The fittings stayed put and cut into the column. | Both fittings rose with their holes. The overlap disappeared. |
| Shrink the cylinder bore by 1 mm | The seal groove shrank from 28 to 27 mm in diameter. | The piston resized and the groove stayed at 28 mm. |

We also compared all 60 solid pieces at the original dimensions. The same shapes occupied the same space before and after the repair. **What changed was how the parts moved and responded to edits.**

## What still failed

Qwen counted visible parts, but the assembly containing them was hidden. The first attempt to grab the wheel was off screen. With the camera fixed, we tried the same points twice. Both controls became selectable as soon as we showed the assembly. For the recording we also hid seven loose component definitions.

Even the two files we edited for testing reopened with the engine hidden. The [submitted repair](../models/README.md) still has that defect.

## How far the result goes

This was one series of CAD assignments with different instructions, tools and opportunities for revision. Astra had a separate follow-up for mouse operation. The experiment cannot rank the models or tell us how often a fresh run would succeed. We tested digital assemblies. We have no evidence of how a physical engine would run.

[Inspect the measurements and methods →](measurements/README.md)
