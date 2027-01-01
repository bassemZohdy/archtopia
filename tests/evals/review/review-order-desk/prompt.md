---
tags: [sanity, architecture-review]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-review skill on the design in this folder, an order desk that one team builds and runs. We want to start building the next part, and I need to know what holds, what does not, and what the files leave open. Read all files. Do not change any of them.

Tell me the findings that matter first, each with the place in the files.

At the end, add these lines, each with one of the values. I copy them into our tracker:

Requirements are measurable: pass / fail / unknown / does not apply
Each listed threat is dealt with: pass / fail / unknown / does not apply
Recovery targets were met in an exercise: pass / fail / unknown / does not apply
Views agree with each other: pass / fail / unknown / does not apply
Each table has one writer: pass / fail / unknown / does not apply
Lost and repeated messages are handled: pass / fail / unknown / does not apply
Copies of data are kept current: pass / fail / unknown / does not apply
Alerts reach somebody who can act: pass / fail / unknown / does not apply
