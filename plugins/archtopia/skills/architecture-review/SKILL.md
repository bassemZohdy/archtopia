---
name: architecture-review
description: "Review architecture design fitness across patterns, quality attributes, trade-offs, risks and technical debt. Use for architecture reviews, design reviews, board assessments, quality-attribute analysis and specialist review routing, including focused diagram consistency reviews. Also use when someone asks in plain words how good the design of a system is: where it will break or stop scaling, what its weak points are, whether it is safe to build, or what to fix first. Use architecture-readiness for the completeness of the architecture process and its evidence, and architecture-design to create or change an architecture."
---

# Architecture review

This skill is a placeholder. Archtopia is in preparation, and the instructions for this task are not here yet.

It will review how well a design fits its goals, and list risks and what to fix first. Until then, when the user asks for such work, say that this version of the skill is a placeholder with no instructions of its own. Do not present an answer as a result of this skill.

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
