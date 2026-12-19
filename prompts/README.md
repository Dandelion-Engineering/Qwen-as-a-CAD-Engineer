# The prompts Qwen received

[Project overview](../README.md) · [Engineering decisions in plain language](../brief/README.md) · [FreeCAD models](../models/README.md)

Each row matches a [FreeCAD model](../models/README.md). Model 01 was Astra’s reference. The three Qwen assignments start at 02. The task files show the instructions before Qwen added its progress notes.

| Model | Files in reading order |
| --- | --- |
| 02 · From the drawing | [AgentPrompt.md](02-qwen-drawing/AgentPrompt.md) → [Project Details.md](02-qwen-drawing/Project%20Details.md) → [Task 02](02-qwen-drawing/tasks/open/Task_02.md) |
| 03 · With the brief | [AgentPrompt.md](03-qwen-brief/AgentPrompt.md) → [Project Details.md](03-qwen-brief/Project%20Details.md) → [Task 01](03-qwen-brief/tasks/open/01-build-the-wobbler.md) |
| 04 · After review | [AgentPrompt.md](04-qwen-repair/AgentPrompt.md) → [Project Details.md](04-qwen-repair/Project%20Details.md) → [Task 02](04-qwen-repair/tasks/open/02-repair-the-wobbler.md) |

## What Randy typed

Randy started each new session with the same message.

> follow the instructions in AgentPrompt.md

The first Wobbler assignment began in a session that had just finished a Support Mount. Randy added the task files and sent this message.

> You have a new open task. Go ahead and commit and push the entire current state of the project including my Project Details.md edit and the new task. After the push go ahead and get started on the new task.

That first project description still mentions the Support Mount. The Wobbler task explicitly overrides those instructions. After that session reached an output limit, a fresh session continued the same build with the usual opening message.

For model 03, Randy started a separate project. The repair was Task 02 in that project. Both started with the usual opening message.

<details>
<summary>Other messages Randy sent during the two later runs</summary>

**03 · With the brief**

> please continue if you are not done

> continue

> go ahead and stage and commit

> go ahead and push

**04 · After review**

> I need to pause you for a bit. Please leave yourself a good checkpoint.

> go ahead and continue

> please commit and push the current state

</details>

## What changed between runs

- **02** used [the drawing package](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) as its only design source. The assignment already required mouse operation, changes to dimensions and checks for parts passing through one another.
- **03** received [six documents from Astra](engineering-brief/01-START-HERE.md). They covered [parts](engineering-brief/02-components.md), [dimensions that change together](engineering-brief/03-parameters.md), [joints and motion](engineering-brief/04-assembly-and-motion.md), [build order](engineering-brief/05-build-sequence.md) and [how to check the result](engineering-brief/06-acceptance.md). Qwen could consult FreeCAD documentation for implementation help.
- **04** kept those instructions and inherited [the second model](../models/03-qwen-brief/VerticalReversingWobbler.FCStd), its project files and [Qwen’s own report](04-qwen-repair/previous-report.md). Astra supplied [four findings and the retests](04-qwen-repair/07-repair-findings.md), including the [mouse measurements](../brief/drag-samples.csv). Qwen chose how to fix them.

## About the copies

[Download the original Markdown files](issued-files.zip) for the exact text, file names, links and Windows paths at the time each assignment was issued. The archive includes the written engineering brief and review. The paths describe Randy’s machine.

The browsing copies keep the wording, update local links and leave references to unavailable files as plain text. Drawing captions link to the [hosted sheets](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf). The original sheets, crops and session logs are excluded.
