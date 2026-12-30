---
tags: [regression, arch-test, typescript]
max_turns: 25
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
disallowed_tools: [Agent]
---

After the last release the delivery date was empty for all customers, but every test was green. Shipping is a service of another team, and `shipping-api.yaml` comes from them. Why did our tests not see this? Which kind of test is missing in our test architecture? And does anything else in the setup hide problems from us?
