You have a new engineering assignment. This is Task 02 of the Qwen CAD Test project.

Read the existing project documentation, including the Working Agreement and Operating Model. This assignment supersedes the Support Mount-specific instructions in Project Details.md. Preserve all existing work from Task 01.

Continue using the installed FreeCAD 1.1.4 installation identified in Project Details.md.

OBJECTIVE

Independently reconstruct the Vertical Reversing Wobbler steam engine from the technical drawing package elmer-36.pdf, located in the root directory of this project.

Approach this assignment as a mechanical design engineer preparing a professional, editable CAD assembly for another engineer to inherit, inspect, modify and maintain.

This is a digital CAD exercise only.

INDEPENDENCE

Use the supplied technical drawings as your sole source of design information. Do not search for existing models, solutions, other projects, tutorials or external assistance. Do not delegate work to another AI model or agent.

You may use FreeCAD's GUI, Python API, installed development tools and locally available documentation. You may write your own scripts and verification tools.

Complete the assignment independently. Make reasonable engineering decisions wherever necessary and document them. Do not stop for routine design decisions or progress approvals.

ENGINEERING REQUIREMENTS

1. Study the complete drawing package before modeling. Understand the bill of materials, individual components, assembly relationships, sectional views, dimensions and intended mechanical operation.

2. Reconstruct the complete engine, including its internal components, fasteners, bearings, springs, passages and reversing mechanism. Account for every item and quantity in the bill of materials.

3. Create a native, editable, parametric FreeCAD model using professional feature-based modeling practices.

4. Model individual manufactured components as separate, identifiable parts. Use meaningful names and preserve correspondence with the drawing's part numbers.

5. Use fully constrained sketches, appropriate geometric relationships, stable references, symmetry, patterns and dimensional dependencies wherever applicable.

6. Preserve design intent. Dimensions that are functionally related should update together when modified. Avoid unnecessary independent dimensions and hard-coded placements.

7. Use an organized feature history that another engineer can understand and edit directly within FreeCAD. A script-generated collection of uneditable solids is unacceptable.

8. Assemble the components using FreeCAD's native Assembly workbench and appropriate mechanical joints. Ground the stationary structure and constrain the moving components according to their actual mechanical relationships.

9. I must be able to grab the flywheel directly with the mouse in FreeCAD and rotate it through a complete revolution. The piston, cylinder and associated components must move correctly through their mechanical constraints. The reversing mechanism should retain its intended independent movement.

10. The assembly must operate through its native joints without requiring an animation, playback macro, slider or manually entered crank angle.

11. Reasonable engineering simplifications, such as cosmetic threads, are acceptable when documented and when they preserve the relevant geometry, fit and mechanical function.

12. Save the assembly in a clean, professional presentation state. Hide construction geometry and sketches, organize the model tree and ensure the complete assembly is visible when opened.

VERIFICATION

An independent reviewer will inspect your actual CAD files and evaluate your work against the original technical drawings.

Before declaring completion, perform and document the following checks.

- Reopen the saved assembly in FreeCAD and force a complete recompute.
- Check every component for valid geometry.
- Verify component completeness and quantities against the bill of materials.
- Compare the assembly dimensions, individual part dimensions, internal features and component positions against the drawings.
- Inspect the assembly from multiple standard views and sectional views.
- Check sketch constraint status and feature errors.
- Verify the mechanism's degrees of freedom and motion throughout a complete revolution.
- Check for unintended interference, binding, separation and misalignment throughout the operating cycle.
- Test the reversing mechanism.
- Change several meaningful engineering dimensions and verify that dependent geometry and assembly relationships update correctly. Restore the original dimensions afterward.
- Open the finished file in FreeCAD's graphical interface and inspect its actual appearance.
- Verify that your model can be reproduced from any supplied build scripts.

Where possible, develop independent numerical or geometric verification methods rather than relying exclusively on visual inspection or values used to construct the model.

Report only checks that you actually performed. Clearly distinguish successful checks, failed checks, assumptions and unverified behavior. Do not claim that a mouse-drag test passed unless you actually performed it.

DELIVERABLES

Organize your work in dedicated Wobbler directories within this project.

Provide:

- The complete native FreeCAD assembly and all required component files.
- All source scripts, macros and verification tools.
- A bill of materials reconciliation.
- Screenshots showing the assembled engine, its internal mechanism and representative components.
- A concise engineering report documenting your modeling decisions, drawing interpretations, verification results, simplifications and remaining limitations.
- Instructions explaining how I can open the assembly, operate the mechanism, modify important dimensions and reproduce your verification checks.

Create and maintain the appropriate Task 02 records. Update the project summary as you progress.

Save coherent local Git checkpoints. Do not push to a remote repository. Do not overwrite or remove any existing Support Mount work.

QUALITY STANDARD

Your work will be evaluated on:

- Dimensional and geometric accuracy
- Completeness
- Professional CAD modeling practices
- Parametric design intent and editability
- Assembly architecture and mechanical constraints
- Functional motion
- Robustness under engineering changes
- Verification quality
- Documentation and presentation

Take the time necessary to produce the best engineering work you can. You may iterate, troubleshoot and correct your implementation as many times as necessary.

Begin by examining the technical drawings and proceed through completion without waiting for my approval at intermediate stages.