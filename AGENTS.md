# Panoptes

- Centralize decisions, checks and the summary in the main thread.
- For explicitly requested parallel work, delegate drafts to Claude Code Opus 5.6 via tools/opus.ps1. Prefer Luna for simple checks. Claude calls use the quota of the signed-in account.
- Each task gets its own folder in temp/opus. Review the proposals before integrating them. Keep logs and account information out of Git.
- Use Google Colab to run the notebooks. Local checks may analyze their structure and compile the syntax without executing their cells.
- Use the Chrome extension connection for web tests. Respect work in progress on the Windows desktop.
- Document the observed measurements, assumptions and limitations of each experiment. Avoid duration estimates.

## Hardware design reference

- Take inspiration from https://github.com/ethangao907/TurretedDifferentialSwerve to organize the deliverables for the fixed observation bench. Design our own parts.
- Keep the parametric FreeCAD or CadQuery sources, the STEP and STL exports in millimeters, the dimensioned PDF drawings, the bill of materials and the validation photos. Use Blender for renders and OrcaSlicer to check prints.
- For any custom board, separate the KiCad sources, the fabrication files and the assembly data. Identify the revision of each part and its validation status.
- Produce the manuals in LaTeX with an illustrated PDF, exploded views and assembly steps. Keep the instructional outputs of the Colab notebooks after review.

## Language

- Write all repository content, documentation, code comments, interfaces and published results in English only. Use French for conversation with the user.
- Keep the main thread focused on decisions, coordination and review. Delegate long or parallelizable work to Claude Code Opus 5.6 through tools/opus.ps1 with medium effort by default or high for complex tasks. Report task names and outcomes in the main thread. Treat the tabletop bench and toy vehicle as optional experiments, not project requirements.
## Workstreams

- Keep learning materials available for independent study. Do not make reading notebooks or completing exercises a prerequisite for engineering work. Progress on authorized, reversible implementation and verification independently, reporting measured results and unresolved decisions.
