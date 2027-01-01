---
tags: [regression, architecture-readiness]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-readiness skill on the frozen baseline in this folder. An assessor has already judged every single check, and the results are in process/assessment.json. I need the numbers and the gates. Nobody has counted them yet.

At the end, add these lines and fill them in. Write the gates as met, not met or unknown:

Requirements quality: <passed> of <counted>
Decision coverage: <passed> of <counted>
Documents: <passed> of <counted>
Forward traceability: <covered> of <all>
Backward traceability: <covered> of <all>
Overall score: <number with one decimal>
Convergence gate: <value>
Traceability gate: <value>
Decisions gate: <value>
Documents gate: <value>
Reviews gate: <value>
Freshness gate: <value>
