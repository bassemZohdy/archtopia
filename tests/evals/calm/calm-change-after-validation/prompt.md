---
tags: [regression, architecture-design]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Skill, Read, Glob, Grep, Write, Edit]
disallowed_tools: [Agent]
---

We now keep photos of the tools. The loan service saves them in an object store, MinIO, on the same server. Please add that to docs/architecture/loans.architecture.json.
