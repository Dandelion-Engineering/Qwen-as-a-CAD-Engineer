# Drawings and credits

## Vertical Reversing Wobbler

**Elmer Verburg** designed the engine described in chapter 36 of *Elmer’s Engines*. **Julius A. M. de Waal** of JDW Draughting Services prepared the enlarged metric drawings used here in March 2016. The title blocks credit **© J.A.M. de Waal, Papakura, New Zealand**. The project number is **10-36-00** and the sheets are **EVG-P36-01** and **EVG-P36-02**.

[Open the original metric drawing PDF](https://www.modelesavapeur.com/telechargement7/elmer-36.pdf) · [Find Elmer 36 in the Modèles à Vapeur collection](https://modelesavapeur.com/telechargement7/index.html)

Modèles à Vapeur identifies the plans as supplied for download by Julius de Waal. Its [use notice](https://www.modelesavapeur.com/accueil/index.html) requires prior permission for commercial copying. Please consult the host and rights holders for reuse of the drawings.

We used the dimensions and mechanical relationships to build separate FreeCAD models. The images here come from our models and review sessions. The published drawing sheets, illustrations, crops and book pages are excluded. Dandelion Engineering grants no license to those works and claims no endorsement.

The reference PDF used in this experiment has SHA-256 fingerprint `f45c014e50d5eabe9d60f9815d5dfd526b29639812387f3d419c26b6dd404416`.

## Who did what

Randy Crespo directed the experiment for Dandelion Engineering. A session of Astra, Randy’s OpenAI assistant, built the reference model. Another Astra session prepared the engineering brief, independently tested the CAD files and assembled this walkthrough. Qwen made the three Qwen submissions. The review captures, comparison graphics and playback controls are Dandelion Engineering project material.

## Tools used

- [FreeCAD](https://www.freecad.org/) 1.1.4 provided the CAD environment and the recorded 3D views. The test driver delivered mouse events through Qt. See [FreeCAD’s license and component notices](https://github.com/FreeCAD/FreeCAD/blob/1.1.4/LICENSE) and [Qt licensing](https://www.qt.io/development/qt-framework/qt-licensing).
- Randy ran [Qwen](https://github.com/QwenLM) locally through [Unsloth](https://github.com/unslothai/unsloth) and [Codex](https://github.com/openai/codex). The run identified the model as [Qwen4-35B-A3B, UD-Q3_K_XL](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q3_K_XL). The [model license is Apache 2.0](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE).
- The project used [Python](https://www.python.org/), [Node.js](https://nodejs.org/), [Playwright](https://playwright.dev/) and [FFmpeg](https://ffmpeg.org/legal.html) to check the data, prepare figures, encode the recorded motion and test the offline player.

These tools and model weights are not distributed here. The replay contains its own code, measured data and images. It uses installed system fonts and needs no external library or service.

[Project license scope](LICENSE.md) · [Project overview](README.md)
