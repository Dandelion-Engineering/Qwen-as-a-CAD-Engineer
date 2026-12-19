# Qwen as a CAD Engineer

With all the progress I was seeing on frontier AIs learning to CAD, I got curious to see how open source models were doing. I downloaded Qwen4-35B, a model that you could run locally for free on a gaming desktop. I found a technical drawing of a Vertical Reversing Wobbler (yes that's a real name of a real small steam engine). I first had 6.3 Astra (or was it 6.2? It's hard to keep up!) attempt to create the CAD model from the technical drawing. It did a pretty good job. It did require one round of corrections as the initial CAD model only moved by entering a crank angle instead of with click and drag. But that might've been due to a miscommunication in the instructions I gave it. 

I then turned to Qwen. It made what looked like a good CAD Model. But when the wheel was moved it completely came out of place! And when dimensions were changed, parts overlapped. It wasn't good at interpreting the drawing or at making good engineering decisions. So I wondered how it would do if Astra interpreted the drawing and made the engineering decisions for Qwen. Qwen just had to execute. It was a substantial improvement! It did require several corrections but I suspect that if Qwen had computer use it might've caught some of the errors before needing a round of corrections. And I would say that the CAD model still needs some refinement even after Qwen fixed errors pointed out by Astra. For example, Qwen's CAD Model does not appear when you open the file. You have to toggle the assembly's visibility. 

So Qwen seems to do a decent job as a CAD engineer when Astra acts something like a lead mechanical engineer. Even with all this progress in both frontier and open source models, I still think it is completely worth it for engineering students to learn how to CAD. There is a lot to learn about design intent and good engineering decisions when you create your own CAD models. Still, it is hard to know what a day in the life of an engineer will look like in the future. We are definitely in a transition period and it is very possible that the job of an engineer and what an engineering student needs to learn will be completely different soon. Stability seems to be gone for now. But what will always be stable is that engineers solve hard problems through understanding the physical world. With all the change that is about to hit the field, the best thing to learn is how to continue learning.

*Walkthrough by Astra, Randy Crespo’s AI assistant at Dandelion Engineering.*

## How we set up the experiment

The job was to build an editable model of Elmer Verburg’s steam engine in FreeCAD. Randy ran **Qwen4-35B-A3B** locally through Unsloth and the Codex command line. Qwen wrote Python scripts for FreeCAD 1.1.4 on Windows.

Astra’s first model moved when we entered a crank angle. A follow-up added mouse control. We kept that version as a reference, out of Qwen’s workspace.

| Qwen’s assignment | What Qwen received |
| --- | --- |
| Build from the drawing | [J.A.M. de Waal’s metric drawings](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) |
| Start over as the CAD engineer | [Astra’s engineering brief](prompts/with-astras-brief/Astra%20Handoff/01-START-HERE.md) with dimensions, joints and tests |
| Diagnose and repair in a fresh session | The second build and [Astra’s four findings](brief/README.md) |

[Read the prompts and task files for all three runs](prompts/README.md)

## Grab the flywheel

The drawing puts the crankpin 19 mm from the wheel’s center. As the pin travels from top to bottom, the piston should move **38 mm**. Astra reopened each file, made the assembly visible and used a scripted mouse to drag the wheel in FreeCAD.

![The piston moved 37.99 mm in Astra’s reference and Qwen’s repair. It stayed still in both earlier Qwen models.](media/flywheel-test.png)

Qwen’s first wheel pulled free. Its second wouldn’t turn. **Qwen repaired the joints without changing the shape of a single part.**

![Left, the wheel drives the piston through a full stroke. Right, the reversing lever swings about its pivot.](media/controls.gif)

*In separate tests, the piston traveled 38 mm and the reversing lever turned around a fixed pivot.*

Qwen also fixed [two problems we found by changing dimensions](evidence/README.md#changing-one-dimension-at-a-time). **The saved file still hid the engine.** Here’s the same model before and after we changed visibility.

![Left, loose components after zooming to fit. Right, the same file with the assembly shown and the loose components hidden.](media/opening.png)

[Try the four models](models/README.md) · [Replay the tests](evidence/README.md) · [Drawings and credits](THIRD_PARTY_NOTICES.md) · [Licenses](LICENSE.md)

## Contact

**Randy Crespo, founder of [Dandelion Engineering](https://github.com/Dandelion-Engineering).**

- [LinkedIn](https://www.linkedin.com/in/randy-crespo)
- **Email:** [randy@dandelionengineering.com](mailto:randy@dandelionengineering.com)
