---
tags: [regression, arch-migration, python, data]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

On Saturday we move our orders from the old database to the new one. Here are the migration plan and the code that has been writing to both for six weeks. What can go wrong? Which step cannot be undone the way we think? And what is missing before Saturday?
