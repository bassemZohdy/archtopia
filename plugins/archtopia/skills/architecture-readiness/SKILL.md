---
name: architecture-readiness
description: "Report which readiness gates a frozen architecture baseline meets, with the evidence for each: process completeness, traceability and evidence freshness. It gives no verdict on whether the baseline is ready. Use for process audits, brownfield evidence-gap assessment and readiness checks, including diagram source and baseline evidence. Use architecture-review for design quality, and architecture-design to create or repair an architecture; this skill changes nothing in it."
---

# Architecture readiness

This skill is a placeholder. Archtopia is in preparation, and the instructions for this task are not here yet.

It will report which readiness gates are met, not met or unknown, with the evidence for each. It will never call a baseline ready. Until then, when the user asks for such work, say that this version of the skill is a placeholder with no instructions of its own. Do not present an answer as a result of this skill.

## Shared files

This skill reads shared files from the skill `architecture-design`, which has to be installed beside it. If the folder `../architecture-design/` is missing, say so and tell the user to install all three Archtopia skills together.

## Layout test

Do this only when the user asks for the layout test. Read each of these files. The paths are relative to the folder of this `SKILL.md`.

1. `../architecture-design/references/orchestration-playbook.md`
2. `../architecture-design/assets/solution-architecture-template.md`
3. `../architecture-design/framework/records.md`
4. `../architecture-design/catalog/index.md`
5. `../architecture-design/specialists/arch-security/instructions.md`
6. `../architecture-design/specialists/arch-security/references/threat-modeling.md`
7. `../architecture-design/catalog/patterns/data/index.md`
8. `../architecture-design/catalog/decorators/examples/cache-aside.architecture.json`
9. `../architecture-design/catalog/controls/security/identity-access/index.md`
10. `../architecture-design/catalog/controls/security/identity-access/sec-001.requirement.json`
11. `../architecture-design/catalog/standards/decorators/compliance/control-review.decorator.standard.json`

Each file holds the text `LAYOUT-TEST:` followed by a marker of two words joined by a hyphen. Answer with one line for each file: its number, its path, and the marker that you read there.

- If you cannot read a file, write "could not be read" for it and give the reason or the error message.
- Never guess a marker, and never fill in one that you did not read in this conversation.
- Do not search other folders or the web for a copy of a file. The test is about these paths.
