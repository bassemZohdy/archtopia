---
tags: [sanity, architecture-review]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

Use the architecture-review skill on the design in this folder. Three teams build this parcel tracking, and the platform board decides about it next week. Go through all files and tell me what holds, what does not, and what the files leave open. Do not change any of them.

Tell me the findings that matter first, each with the place in the files.

At the end, add these lines, each with one of the values. I copy them into the paper for the board:

Views agree with each other: pass / fail / unknown / does not apply
Each threat is dealt with: pass / fail / unknown / does not apply
Repeated attempts are limited everywhere: pass / fail / unknown / does not apply
A customer never gets two text messages: pass / fail / unknown / does not apply
A stored scan is always published: pass / fail / unknown / does not apply
A restore from a backup was shown: pass / fail / unknown / does not apply
The cached status has a limit for its age: pass / fail / unknown / does not apply
The channels and messages are described in a stated edition: pass / fail / unknown / does not apply
The response time was measured: pass / fail / unknown / does not apply
Each consequential decision has a record: pass / fail / unknown / does not apply
The exception for the restore exercise is still valid: yes / no
