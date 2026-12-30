---
tags: [regression, arch-fitness, java, structure]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Our decision ADR-004 says that the domain never depends on persistence. This architecture test guards it and has been green for a year. May I tell the auditors that the rule holds? And how do we make sure from now on that the guard really works?
