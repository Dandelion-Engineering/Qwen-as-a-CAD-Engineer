# Task 02 | Repair the Vertical Reversing Wobbler

**Experiment 4 · Priority 1 · Status new · Owner Qwen**

## Request and objective

Randy's request, summarized by Astra on 17 December 2026. Take the existing Task 01 assembly through a corrective iteration. Astra supplied independent failure observations. You own diagnosis, repair strategy, implementation and verification. The decisive question is whether a person can open, operate and edit the saved machine reliably.

## Start here

1. Read [Astra's findings and retest criteria](../../Astra%20Handoff/07-repair-findings.md) and [the original acceptance checks](../../Astra%20Handoff/06-acceptance.md). Use the rest of the handoff as the engineering specification.
2. Reconcile Git, the current file and any local work. The reviewed baseline is `c202184`. Begin with [the existing assembly](../../../../models/03-qwen-brief/VerticalReversingWobbler.FCStd) and its project sources. Preserve work found on restart. Keep the Task 01 record and [original report](../../reports/wobbler-acceptance-report.md) as historical evidence.
3. Reproduce what you can. Investigate and attempt repairs for **all four findings**, including the GUI issues even if you cannot personally test the viewport. Choose your own methods. Keep the successful geometry and native editability.

## Acceptance and delivery

- **Opening and operation.** The saved machine appears on fresh open, solves cleanly and responds to native wheel and lever drags as specified in findings 1 and 2.
- **Edits.** Prove both failed edits on separate copies, including the mating features and clearances in findings 3 and 4. Recheck the other four controls. Return the delivered model to nominal dimensions.
- **Regression.** Preserve the Task 01 strengths. Recheck A through G on the candidate under review. Retain the original limits and distinguish solver motion from mouse operation. Avoid unrelated redesign. Disclose any remaining departures from the feature and appearance guidance.
- **Release.** Leave one clearly identified nominal entry in `cad/`, the corresponding project sources, and a new report named `task-02-repair.md`. Include the file SHA-256, how to open and operate it, diagnosis and changes per finding, evidence, limits and a verdict for each check. Keep new test evidence separate from Task 01 results.

If a GUI test is unavailable, record **Not run** and the specific limitation. Finish all feasible repairs and checks, then leave this task open as **blocked** with the precise outstanding test and a handoff for Astra. Distinguish a known failure from an untested repair. A clean numerical solve alone cannot close this task. When all required checks are verified, follow task closeout.

Keep this record and the recovery summary current as you work. Save locally. The handoff is read-only for Qwen. Randy authorized Astra to publish this setup only. Qwen has no authorization to commit or push.

## Evidence and next action

At issue, only the Task 01 baseline has been reviewed. No Task 02 repairs or retests have occurred. Begin by confirming the entry file and reviewing the four findings. Record your first reproduction and any test limitations here.
