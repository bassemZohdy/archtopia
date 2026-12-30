---
tags: [sanity, architecture-readiness]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-readiness skill. I need the decision coverage of our baseline. The file `decision-checks.md` holds what was assessed. Please count it and show me how you get to the result.

End with these lines, filled in:

Passed: <number> of <number of checks that count>
Left out: <number of checks>
Decision coverage: <score from 0 to 100, one decimal>
