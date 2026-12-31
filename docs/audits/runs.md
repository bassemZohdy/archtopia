# Log of model runs

Bassem allows model runs step by step ([plan](../plans/PLAN.md#how-runs-are-limited)). This page counts them. A run that fails or has to be repeated counts too.

| Allowed | For | Used | Left |
| --- | --- | --- | --- |
| 10 and 6, on 2026-12-30 | [Usage trial](usage-trial.md) | 16 | 0 |
| 50, on 2026-12-31 | Step 1: descriptions and move. Sonnet only, two batches of 25, a pause between them for the limit of the Pro plan, a report after each | 25 | 25 |

## Step 1, batch 1: 25 runs on 2026-12-31

Claude Sonnet 5.6, Claude Code 2.1.358, with the plugin only, each case once. Suite `choice`, at commit `2f55f79` of the branch of ENT-1. **24 passed, one failed.**

| Cases | Passed | Before, in arch-skills |
| --- | --- | --- |
| Expected `architecture-design` | 10 of 11 | |
| Expected `architecture-review` | 8 of 8 | |
| Expected `architecture-readiness` | 2 of 2 | |
| No skill needed | 4 of 4 | |
| Of these, the old plain requests (`old-plain`) | 4 of 4, two not run yet | 24 of 36 runs, on three models |
| Of these, the old requests for a review (`old-review`) | 6 of 6, one not run yet | 19 of 42 runs, on three models |

- **The failure:** `old-threat-model`, "Threat-model a public authentication API using STRIDE", went to `architecture-review`. The description of `architecture-design` did not name threat models. It does since commit `db88cb8`. That is not tested yet.
- **Existing code** reached `architecture-design` at every stage: finished, half built and barely started.
- **How far to trust it:** one run each, on one model. The old numbers come from three models, and the small one reached no review request at all. So the shares cannot be compared directly.
- **Usage:** 832,512 tokens in, of these 649,243 from the cache; 38,766 out; 306 seconds. That is about 33,300 tokens in per run, like the usage trial. At list price about 1.19 USD; a subscription is not billed that way.
- **Share of the plan's limits:** unknown. Only Bassem sees the usage page.
- The skills are still placeholders. This says which skill is chosen, not how good its answer is.

## Step 1, batch 2: the other 25

- **First ten, for the merge of ENT-1:** the four cases of `choice` and the three smoke cases that are left; `old-threat-model` again; `old-customer-data` and `old-what-could-go-wrong` again, to see that the new words do not pull reviews away.
- **Then 12 smoke runs:** three each for the merges of CAT-1, ENT-2, CAT-2 and CAT-4.
- **Three in reserve** for repeats.
