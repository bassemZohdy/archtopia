---
tags: [sanity, arch-resilience, java, resilience]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Last Friday the payment provider was very slow for an hour. Some customers paid twice, and the whole shop hung, even the product pages. Explain both from the code and the settings. Then describe the architecture that lets the shop survive such an hour.
