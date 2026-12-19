# Qwen as a CAD Engineer

<!-- Randy Crespo’s introduction goes here. Replace this comment with your LinkedIn introduction. -->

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
