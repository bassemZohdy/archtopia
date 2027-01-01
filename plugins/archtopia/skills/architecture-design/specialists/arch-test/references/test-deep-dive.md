# Test Architecture Deep Dive

**Source:** Testing Trophy, Mutation Testing

This file adds to `../instructions.md`. The levels, the contract tests and the anti-patterns stand there.

## Choose a test portfolio

The [Testing Trophy](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)
emphasizes integration tests with static analysis, unit tests and a smaller E2E
layer. It is not the pyramid of `../instructions.md`. Choose the mix from failure risks,
feedback speed and maintenance cost; neither model mandates percentages.

## Mutation Testing

### Tools

| Tool | Language | Description |
|------|----------|-------------|
| **PIT** | Java | Mutation testing for JVM |
| **Stryker** | JS/TS | JavaScript mutation testing |
| **mutmut** | Python | Python mutation testing |

### Mutation Score

```
Mutation Score = Killed Mutants / Eligible Mutants × 100%
```

Define the tool's denominator, handling of invalid/equivalent mutants and
timeouts, and untested code before comparing results. Set a project-specific
mutation target after a baseline, then inspect surviving mutants in critical
paths; a single percentage is not a universal quality grade.
