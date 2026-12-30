---
tags: [regression, arch-ddd, python]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

We have just started with a booking system for a martial arts school. Before we build more, please look at the domain model. Does it really guarantee that a course never has more participants than places? And does it fit the language of the people in `words.md`?
