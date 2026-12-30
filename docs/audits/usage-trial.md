# Usage trial

Date: 2026-12-30. Work package: TST-11 in the [TODO](../../TODO.md). Allowed by Bassem: one model, ten cases, once each.

## Result

- **Ten runs, all passed.** Model: Claude Sonnet 5.6, in Claude Code 2.1.358, with the plugin only, on the placeholder plugin 0.1.0 at commit `ddb9a5a`.
- **All ten together:** 359,475 tokens in, of these 287,741 from the cache; 8,593 tokens out; 74 seconds. At list price that is about 0.41 USD. A subscription is not billed that way.
- **Five cases ran without their example files,** see [below](#what-went-wrong). Their choice of skill counts, but their tokens are too low.
- **Share of the plan's limits:** not known yet. The tool does not report it; Bassem reads it on his usage page.

| Case | Asked for | Skill used | Tokens in | From cache | Out | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| `smoke-design` | A file of the skill itself | `architecture-design` | 33,157 | 26,192 | 219 | 3 |
| `smoke-review` | A file of `architecture-design` | `architecture-review` | 33,389 | 26,247 | 392 | 4 |
| `smoke-readiness` | A file of `architecture-design` | `architecture-readiness` | 33,378 | 26,285 | 324 | 4 |
| `old-recover-architecture` * | Architecture from code | `architecture-design` | 58,545 | 50,248 | 1,731 | 14 |
| `new-half-built-code` * | Overview of a half-built app | `architecture-design` | 46,743 | 38,567 | 1,516 | 12 |
| `old-decision-record` | A decision record | `architecture-design` | 33,555 | 26,274 | 1,572 | 12 |
| `old-ten-times-users` * | Weak points under load | `architecture-review` | 33,339 | 26,265 | 660 | 7 |
| `old-baseline-handover` * | Is the baseline complete? | `architecture-readiness` | 45,214 | 37,779 | 916 | 9 |
| `old-explain-function` * | What a function does | none, as expected | 31,679 | 25,428 | 286 | 3 |
| `new-house-plan` | Plan of a house | none, as expected | 10,476 | 4,456 | 977 | 7 |

\* Ran without its example files.

## What it shows

- **One skill can read the files of another in Claude Code.** `architecture-review` and `architecture-readiness` each opened a file inside `architecture-design` and quoted words that stand nowhere else. No permission was refused. This is the part of the [layout test](layout-test.md) that needed a model.
- **The five plain requests reached the right skill,** and the two others reached none. With one run each, that is a good sign and no more.
- Signing in works inside the tool, and the runner reads the tokens.

## What went wrong

Five cases have example files. The runner gave them to the model as an extra folder that it may read, but the model was not told and found its working folder empty. It said so and invented nothing. The runner now copies the files into the working folder.

## What later runs will need

| Category | Runs | Estimate from this trial |
| --- | --- | --- |
| Smoke | 3 | About 100,000 tokens in, 1,000 out, under a minute |
| Sanity | About 4 | No estimate: these cases load real skill texts and files |
| Regression | About 120 | No estimate, for the same reason |

These runs saw placeholders of a few lines. Real specialists, the catalog and example files add tokens to each turn, and real tasks take more turns.
