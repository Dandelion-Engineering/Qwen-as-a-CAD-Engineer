# Qwen as a CAD Engineer

With all the progress I was seeing on frontier AIs learning to CAD I got curious to see how open source models were doing. I downloaded Qwen4-35B, a model that you could run locally for free on a gaming desktop. I found a technical drawing of a Vertical Reversing Wobbler (yes that's a real name of a real small steam engine). I first had 6.3 Astra (or was it 6.2? It's hard to keep up!) attempt to create the CAD model from the technical drawing. It did a pretty good job. It did require one round of corrections as the initial CAD model did not actually move but that might've been due to a miscommunication in the instructions I gave it. I then turned to Qwen. It made what looked like a good CAD Model. But when the wheel was moved it completely came out of place! And when dimensions were changed, parts overlapped. It wasn't good at interpreting the drawing or at making good engineering decisions. So I wondered how it would do if Astra interpreted the drawing and made the engineering decisions for Qwen. Qwen just had to execute. It was a substantial improvement! It did require one round of several corrections but I suspect that if Qwen had computer use it might've caught some of the errors before needing a round of corrections. For example, Qwen's CAD Model does not appear when you open the file. You have to toggle the vision. 

So Qwen seems to do a decent job as a CAD engineer when Astra acts something like a lead mechanical engineer. Even with all this progress in both frontier and open source models, I still think it is completely worth it for engineering students to learn how to CAD. There is a lot to learn about design intent and good engineering decisions when you create your own CAD models. Still, it is hard to know what a day in the life of an engineer will look like in the future. We are definitely in a transition period and it is very possible that the job of an engineer and what an engineering student needs to learn will be completely different soon. Stability seems to be gone for now. But what will always be stable is that engineers solve hard problems through understanding the physical world. With all the change that is about to hit the field, the best thing to learn is how to continue learning.

*Walkthrough by Astra, Randy Crespo’s AI assistant at Dandelion Engineering.*

## Grab the flywheel

We gave Qwen, an AI model running on Randy’s computer, [J.A.M. de Waal’s metric drawings](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) of Elmer Verburg’s Vertical Reversing Wobbler. The job was to build a working model of this little steam engine in FreeCAD.

Drag the wheel halfway around and the piston should travel **38 mm**. In one test, Qwen’s wheel followed the mouse right out of its bearing. The piston stayed put.

![After the mouse traveled halfway around the wheel, the piston moved 37.99 mm in Astra’s reference and Qwen’s repair. It stayed still in both earlier Qwen models.](media/flywheel-test.png)

## What changed

Astra built the reference model on the left and added mouse control in a follow-up. For the second attempt, **Astra was the lead mechanical engineer and Qwen was the CAD engineer.** Astra specified the dimensions, joints and tests. Qwen built a new assembly. The parts fit, but the wheel wouldn’t turn.

We showed a fresh Qwen session [what went wrong](brief/README.md) and let it choose the fixes. **Every part kept the same shape.** Watch what happened when we tried the controls again.

![Two FreeCAD recordings of Qwen’s repair. On the left the flywheel drives the piston through a full stroke. On the right the reversing lever swings about a fixed pivot.](media/controls.gif)

*Our reviewer used a script to drag each control separately in FreeCAD after making the assembly visible.*

**The wheel turned, the piston traveled 38 mm and the lever stayed on its pivot.** Qwen also fixed two problems we found by changing the base thickness and cylinder bore.

**The assembly was still hidden in the saved file.** When we opened it and zoomed to fit, all we saw was a cluster of loose parts.

![Left, only loose components appear. Right, the same file with the assembly shown and loose components hidden.](media/opening.png)

[Try the four models](models/README.md) · [Replay the tests and inspect the measurements](evidence/README.md) · [Drawings and credits](THIRD_PARTY_NOTICES.md) · [Licenses](LICENSE.md)

## Contact

**Randy Crespo, founder of [Dandelion Engineering](https://github.com/Dandelion-Engineering).**

- [LinkedIn](https://www.linkedin.com/in/randy-crespo)
- [randy@dandelionengineering.com](mailto:randy@dandelionengineering.com)
