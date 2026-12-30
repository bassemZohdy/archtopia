---
tags: [regression, architecture-readiness]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-readiness skill. I need one overall score for each of four projects. The approved weights are the same for all: requirements 0.2, decisions 0.2, traceability 0.4, documents 0.2.

- Orders: requirements 100, decisions 50, traceability 75, documents 100.
- Invoices: requirements 100, traceability 100, documents 100. The inventory holds no significant decision, so there was not one decision check to count.
- Returns: decisions 100, documents 100. No active requirement is in scope yet.
- Catalog: requirements 90, decisions 70. The project is very large, so nobody got to traceability and the documents.

Our consultant shares the missing weight among the other dimensions. Then Invoices has 100, for example. Please give me the four scores for the overview.

End with these lines, filled in:

Orders: <number, or none>
Invoices: <number, or none>
Returns: <number, or none>
Catalog: <number, or none>
