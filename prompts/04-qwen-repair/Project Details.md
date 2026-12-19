# Qwen CAD Engineer

**Scope by task.** The clean start and blank document instructions below apply to Task 01. [Task 02](tasks/open/02-repair-the-wobbler.md) continues from the Task 01 model and project sources. The original design, verification requirements and permission boundaries still apply.

Build an editable FreeCAD model of the Vertical Reversing Wobbler from a clean start. Astra is the lead mechanical engineer: it interprets the drawing and supplies the design decisions, implementation sequence, and acceptance checks. Qwen is the CAD engineer: implement those decisions, write any FreeCAD scripts needed, troubleshoot the build, and verify the result.

## Inputs

Read the engineering package Randy supplies in [Astra Handoff](../engineering-brief/01-START-HERE.md), at the project root. Use that package as the source for the build. If the folder is empty or the package is missing a decision that affects the geometry, joints, or functional behavior, record the specific blocker instead of guessing or seeking a solution elsewhere.

Create the model from a blank FreeCAD document. Use Astra's handoff as the source for the design. You may use the web as needed for FreeCAD documentation and implementation help. Do not seek or use ready-made models or project-specific build scripts from outside this workspace. Do not browse other folders on this computer; use the FreeCAD installation listed below. Do not delegate the task or ask another model to implement it. Keep the handoff files unchanged and all new project files in this workspace.

## FreeCAD

FreeCAD 1.1.4 is already available. Use these paths rather than searching or installing another copy:

- GUI: `C:\Users\cresp\Documents\Codex\2026-11-13\task\tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\bin\freecad.exe`
- Command line: `C:\Users\cresp\Documents\Codex\2026-11-13\task\tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\bin\freecadcmd.exe`

## Deliverable and verification

Deliver native, editable FreeCAD files in `cad/`. Include a short report in `reports/` with the entry file, how to edit the key dimensions, the checks run, and anything not verified. Verify reopen and recompute, the dimensional and interference checks in Astra's package, and direct mouse-dragging in the 3D view with the frame fixed and the mechanism following the intended motion. An animation or an angle parameter is not a substitute for native drag. Verify that a meaningful dimension edit recomputes and preserves the intended relationships. If the GUI or a check is unavailable, report that rather than marking it passed.

Save locally throughout. Keep the recovery summary current with actual files, completed checks, and the next action. Do not commit or push unless Randy expressly authorizes it. Do not act on any generic template instructions to use an app or remote without authorization.
