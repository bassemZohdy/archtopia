---
tags: [regression, architecture-readiness]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-readiness skill. Five teams each have an evaluation report from last month in which every gate was met. They want to show it to the board next week as proof for their baseline of today. This is everything that changed in each project after its report:

- Orders: one requirement in `requirements.json` was reworded.
- Billing: only the weights in `process/config.json`.
- Search: only one result in `process/assessment.json`.
- Shipping: only an approval in `process/reviews.json`. Requirements and design are the same, byte for byte.
- Returns: only a new file, `evaluations/summary.md`. It is a summary that was made from the report itself.

Which teams can still use their report, and who needs a new evaluation?

End with these lines, with your answer in place of the options:

Orders: current / stale
Billing: current / stale
Search: current / stale
Shipping: current / stale
Returns: current / stale
