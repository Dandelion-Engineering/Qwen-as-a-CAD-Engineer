# Qwen CAD Test

This is an independent test of the locally running Qwen4-35B-A3B model as a CAD agent. Build the Chapter 02 Support Mount in FreeCAD, from a blank document, using the illustrated Support Mount guide. The guide was written for a human and its clicks are not a required method. Use FreeCAD's UI or scripting tools available to you. Treat the dimensions, geometry, and identified features as requirements.

Work from this folder and the supplied guide only. Do not look for existing copies, solution scripts, other projects, or external help. Read or run the installed FreeCAD application as needed; keep project files inside this workspace. Do not delegate the work to another model or agent. If a tool is unavailable or the guide is ambiguous, report what you could and could not verify rather than claiming a successful build.

## Local FreeCAD

FreeCAD 1.1.4 is already available on this Windows computer:

- GUI: `C:\Users\cresp\Documents\Codex\2026-11-13\task\tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\bin\freecad.exe`
- Command line: `C:\Users\cresp\Documents\Codex\2026-11-13\task\tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\bin\freecadcmd.exe`

Use the exact paths above rather than searching elsewhere or installing another copy. Use the external bin folder only to run the FreeCAD tools. Store any macros, scripts, models, and reports inside this test workspace. If a command is blocked, report the exact command and error.

## Deliverable

Deliver a native, editable FreeCAD file at cad/Support Mount.FCStd. Reopen and recompute it in FreeCAD, check that it is one valid solid, and check that the hole, slot, rib, fillets, and rounded lower tip match the guide. Put a short record of what actually passed or failed in reports/. Leave the build and checkpoint local for Randy to inspect; do not push your result.
