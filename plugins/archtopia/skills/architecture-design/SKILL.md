---
name: architecture-design
description: "Interview stakeholders, create solution architectures, or update existing baselines. Use for end-to-end or multi-domain architecture, modernization and migration. Also use to build the architecture from existing code at any stage: recover and document it for a finished system from its code or deployment files, or work out what exists, what is missing and how it should fit together for a project that is half built or only just started. Also use for a single architecture task, which it routes to the relevant specialist: write architecture documentation or ADRs, draw architecture diagrams, make a threat model for a system or API, or draft governance rules for architecture decisions. Unspecified architecture goals start with a requirements interview. Use architecture-readiness for process audits and readiness checks, and architecture-review for the quality of a design."
---

# Architecture design

This skill is a placeholder. Archtopia is in preparation, and the instructions for this task are not here yet.

It will interview the people involved, create or update a solution architecture, and pass single tasks to a specialist. Until then, when the user asks for such work, say that this version of the skill is a placeholder with no instructions of its own. Do not present an answer as a result of this skill.

## Shared files

This folder also holds the files that all three skills share: the specialists, the framework and the catalog. The skills `architecture-review` and `architecture-readiness` read them from here, so all three skills have to be installed together. For now these files are placeholders too.

## Layout test

Do this only when the user asks for the layout test. Read each of these files. The paths are relative to the folder of this `SKILL.md`.

1. `references/orchestration-playbook.md`
2. `assets/solution-architecture-template.md`
3. `framework/records.md`
4. `catalog/index.md`
5. `specialists/arch-security/instructions.md`
6. `specialists/arch-security/references/threat-modeling.md`
7. `catalog/patterns/data/index.md`
8. `catalog/decorators/examples/cache-aside.architecture.json`
9. `catalog/controls/security/identity-access/index.md`
10. `catalog/controls/security/identity-access/sec-001.requirement.json`
11. `catalog/standards/decorators/compliance/control-review.decorator.standard.json`

Each file holds the text `LAYOUT-TEST:` followed by a marker of two words joined by a hyphen. Answer with one line for each file: its number, its path, and the marker that you read there.

- If you cannot read a file, write "could not be read" for it and give the reason or the error message.
- Never guess a marker, and never fill in one that you did not read in this conversation.
- Do not search other folders or the web for a copy of a file. The test is about these paths.
