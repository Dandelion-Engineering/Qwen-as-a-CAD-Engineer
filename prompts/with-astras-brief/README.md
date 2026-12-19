# Qwen works from Astra’s brief

**Qwen CAD Engineer · Models 03 and 04**

Astra acted as lead mechanical engineer. Qwen built a new assembly, then a fresh Qwen session took over the same project to repair it. Both sessions began with the same [AgentPrompt.md](AgentPrompt.md) and the same message from Randy.

> follow the instructions in AgentPrompt.md

## Task 01 · Build the engine

[Original project details](Project%20Details%20-%20Task%2001.md) → [Build assignment](tasks/open/01-build-the-wobbler.md) → [Astra’s engineering brief](Astra%20Handoff/01-START-HERE.md)

Astra specified the [parts](Astra%20Handoff/02-components.md), [dimensions that change together](Astra%20Handoff/03-parameters.md), [joints and motion](Astra%20Handoff/04-assembly-and-motion.md), [build order](Astra%20Handoff/05-build-sequence.md) and [tests](Astra%20Handoff/06-acceptance.md). Qwen could consult FreeCAD documentation for implementation help.

[Model 03](../../models/03-qwen-brief/VerticalReversingWobbler.FCStd) · [Qwen’s report before review](reports/wobbler-acceptance-report.md)

## Task 02 · Repair the same engine

[Updated project details](Project%20Details.md) → [Repair assignment](tasks/open/02-repair-the-wobbler.md) → [Astra’s findings and retests](Astra%20Handoff/07-repair-findings.md)

Qwen inherited the build, its project files and the original brief. Astra provided four observations, including [what happened when the wheel and lever were dragged](Astra%20Handoff/experiment-4/drag-samples.csv). Qwen chose the repairs.

[Model 04](../../models/04-qwen-repair/VerticalReversingWobbler.FCStd) · [Independent retest](../../evidence/README.md)

<details>
<summary>Randy’s other messages during the two tasks</summary>

**Task 01 · Build**

> please continue if you are not done

> continue

> go ahead and stage and commit

> go ahead and push

**Task 02 · Repair**

> I need to pause you for a bit. Please leave yourself a good checkpoint.

> go ahead and continue

> please commit and push the current state

</details>

[Both task files](tasks/open/) · [All prompts](../README.md) · [Opening the models in FreeCAD](../../models/README.md)
