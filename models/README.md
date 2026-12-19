# Try the four models in FreeCAD

[Project overview](../README.md) · [Watch without FreeCAD](../evidence/README.md) · [What Qwen received](../brief/README.md)

Use **Code → Download ZIP** on the repository home page and extract it. These are the files we tested, including their opening views and faults. We used FreeCAD 1.1.4 on Windows. Work on a copy and close one assembly before opening the next.

| Model | File to open | What to look for |
| --- | --- | --- |
| 01 · Astra | [Wobbler.FCStd](01-astra/Wobbler.FCStd) | The transparent cylinder lets you watch the piston. |
| 02 · Qwen with the drawing | [Wobbler_Assembly.FCStd](02-qwen-drawing/Wobbler_Assembly.FCStd) | Keep the other 32 files beside it. The wheel can move out of its bearing. |
| 03 · Qwen with the brief | [VerticalReversingWobbler.FCStd](03-qwen-brief/VerticalReversingWobbler.FCStd) | The wheel stayed still. The lever moved off its pivot. |
| 04 · Qwen after review | [VerticalReversingWobbler.FCStd](04-qwen-repair/VerticalReversingWobbler.FCStd) | The two controls work once you show the assembly. |

## See the same problem we saw

Choose **Assembly** in the workbench selector. Open **04** and choose **Fit All**. The engine is hidden. The pieces you see are the originals FreeCAD uses to place copies of a connector and fasteners.

![What appeared after Fit All compared with the engine after changing visibility](../media/opening.png)

1. In the Model tree, select the gray **Assembly** row. Press **Space** once to show it.
2. Hide the separate **05 Steam pipe connector - brass and copper** and the six **H1** through **H6** entries ending in **definition**. Select each visible entry outside the assembly and press **Space**. Leave the installed components alone.
3. Select the 3D view, choose the **Right** view, then **Fit All**. Double-click **Assembly** in the tree to activate it.
4. On the big wheel, grab solid metal just inside the left rim at nine o’clock. Hold the left mouse button and move up, around the axle and back to the start. Reverse direction. Look for the pin moving in a circle while the rod slides and the cylinder rocks.
5. Look from the opposite side and drag the top knob from side to side. The circular valve should turn around its center while the crank stays still.

The same wheel test works on **01** starting at step 3. The piston is the teal part inside the cylinder.

## Optional display helper

**02** and **03** open blank and have additional hidden parts. We included [ShowAssembly.FCMacro](ShowAssembly.FCMacro) to make all three Qwen submissions easier to inspect. Open a fresh copy of the assembly. In FreeCAD, open **ShowAssembly.FCMacro** from the extracted **models** folder and run it with **Execute macro**. Then double-click **Assembly**. You can also use the helper in place of the visibility steps for **04**.

The helper checks the saved file against the three reviewed versions. It only changes visibility and the camera. It leaves all dimensions, joints and motion to FreeCAD. It never saves the file. Close without saving to preserve the starting state. The older models can still produce joint errors.

## Try the two edits

Open the **Params** spreadsheet in **03** or **04**. Use a fresh copy for each row. Change one cell, recompute, save the test copy, close and reopen it. Check the installed parts.

| Change | What should happen |
| --- | --- |
| **B4** · Base thickness from 12 to 14 mm | Both pipe fittings should rise 2 mm with the holes in the column. |
| **B6** · Cylinder bore from 32 to 31 mm | The piston should fit the smaller cylinder. The bottom of its seal groove should stay 28 mm in diameter. |

[Compare our findings](../evidence/README.md#changing-one-dimension-at-a-time) · [SHA-256 file fingerprints](SHA256SUMS) · [License scope](../LICENSE.md)
