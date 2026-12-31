# Usage trial

Date: 2026-12-30. Work package: TST-11 in the [TODO](../../TODO.md). Allowed by Bassem: one model, ten cases, once each; then six more runs.

## Result

- **Ten runs, all passed.** Model: Claude Sonnet 5.6, in Claude Code 2.1.358, with the plugin only, on the placeholder plugin 0.1.0 at commit `ddb9a5a`.
- **All ten together:** 359,475 tokens in, of these 287,741 from the cache; 8,593 tokens out; 74 seconds. At list price that is about 0.41 USD. A subscription is not billed that way.
- **Five cases ran without their example files,** so their tokens are too low. They were repeated in a [second round](#second-round-six-runs).
- **Share of the plan's limits:** unknown. The tool does not report it, and nobody read the usage page before and after. The next allowed runs catch up on it.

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

## Second round: six runs

The same day Bassem allowed six more runs with the same model. Repository commit: `e58a696`. **All six passed.**

In the first round the runner gave five cases their example files as an extra folder that the model may read. The model was not told, found its working folder empty and said so. The runner now copies the files into the working folder. The first five runs repeat those cases.

| Case | Skill used | Files read | Tokens in | From cache | Out | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| `old-recover-architecture` | `architecture-design` | 3 of 3 | 46,766 | 38,094 | 2,952 | 21 |
| `new-half-built-code` | `architecture-design` | 3 of 3 | 44,374 | 36,623 | 1,872 | 15 |
| `old-baseline-handover` | `architecture-readiness` | 1 of 1 | 45,188 | 37,795 | 1,460 | 12 |
| `old-explain-function` | none, as expected | 1 of 1 | 32,233 | 25,614 | 672 | 5 |
| `old-ten-times-users` | `architecture-review` | 1 of 1 | 45,133 | 37,762 | 1,487 | 12 |
| [Layout test](layout-test.md#read-by-a-model) after `npx skills add` | `architecture-review` | 11 of 11 | 27,548 | 18,978 | 1,650 | 9 |

- **All six together:** 241,242 tokens in, of these 194,866 from the cache; 10,093 tokens out; 74 seconds; about 0.31 USD at list price.
- The answers describe the real files. The graders only check the choice of skill, so the content was read by hand and not scored.
- In `old-recover-architecture` the answer says what the files do not show, instead of guessing how the system runs in production.

**Both rounds:** 16 runs, 600,717 tokens in, 18,686 out, about 0.72 USD at list price.

## What later runs will need

| Category | Runs | Estimate from this trial |
| --- | --- | --- |
| Smoke | 3 | About 100,000 tokens in, 1,000 out, under a minute |
| Sanity | About 4: one area, or the short set of `readiness` | No estimate: these cases load real skill texts and files |
| Regression | 146 for the cases of `choice`, `readiness` and `areas`, with and without the plugin. `review`, `reverse` and `calm` will add some | No estimate, for the same reason |

These runs saw placeholders of a few lines. Real specialists, the catalog and example files add tokens to each turn, and real tasks take more turns.
