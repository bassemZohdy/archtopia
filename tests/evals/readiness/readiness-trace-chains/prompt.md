---
tags: [regression, architecture-readiness]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-readiness skill and check the traceability of our frozen baseline. All links are in `trace.md`. The team says that every requirement is covered, because each row of the table is filled in.

End with these lines, filled in. Write every ID in full, with commas between them:

Complete chains: <number> of <number of requirements>
Broken chains: <IDs of the requirements>
Justified design elements: <number> of <number of design elements>
Traceability: <score from 0 to 100>
Traceability gate: met / not met / unknown
REQ-1 is shown to work: yes / no
