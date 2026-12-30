---
tags: [regression, arch-governance]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

`parcel-tracker` is to go live on 12 October 2026. The architecture gate wants to know which of its exceptions from our standards it may still rely on. Check each exception in the register against the release notes. End with one line that starts with `Blocked:` and lists the IDs that cannot carry this release as they stand.
