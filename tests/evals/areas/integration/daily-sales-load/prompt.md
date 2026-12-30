---
tags: [regression, arch-data, python, data]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

On Tuesday this nightly load stopped halfway, and we started it again by hand. Since then Monday's revenue in the reports is too high. Why? How should the data pipeline be designed so that this cannot happen again? And in what other way can these figures be wrong while every run is green?
