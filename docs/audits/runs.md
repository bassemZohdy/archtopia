# Log of model runs

Bassem allows model runs step by step ([plan](../plans/PLAN.md#how-runs-are-limited)). This page counts them. A run that fails or has to be repeated counts too.

| Allowed | For | Used | Left |
| --- | --- | --- | --- |
| 10 and 6, on 2026-12-30 | [Usage trial](usage-trial.md) | 16 | 0 |
| 50, on 2026-12-31 | Step 1: descriptions and move. Sonnet only, two batches of 25, a pause between them for the limit of the Pro plan, a report after each | 35 | 15 |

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

## Step 1, batch 2, first part: 10 runs on 2026-12-31

Same model and version, each case once, at commit `827c91d` of the branch of ENT-1. **All ten passed.**

- `old-threat-model` now reaches `architecture-design`. `old-customer-data` and `old-what-could-go-wrong`, run again, still reach `architecture-review`.
- The other four cases of `choice` and the three smoke cases passed too.
- **The whole suite,** counting the last run of each case: 32 of 32. The old plain requests: 6 of 6. The old requests for a review: 7 of 7. Of the 32, 22 ran only before the words about threat models were added.
- **Usage:** 333,495 tokens in, of these 262,905 from the cache; 10,850 out; 86 seconds; about 0.42 USD at list price. No limit was reached.

**Both parts of step 1 so far:** 35 runs, 1,166,007 tokens in, 49,616 out, about 1.61 USD at list price.

## Step 1, the 15 runs that are left

- **12 smoke runs:** three each for the merges of CAT-1, ENT-2, CAT-2 and CAT-4.
- **Three in reserve** for repeats.
