# Log of model runs

Bassem allows model runs step by step ([plan](../plans/PLAN.md#how-runs-are-limited)). This page counts them. A run that fails or has to be repeated counts too.

| Allowed | For | Used | Left |
| --- | --- | --- | --- |
| 10 and 6, on 2026-12-30 | [Usage trial](usage-trial.md) | 16 | 0 |
| 50, on 2026-12-31 | Step 1: descriptions and move. Sonnet only, two batches of 25, a pause between them for the limit of the Pro plan, a report after each | 0 | 50 |

## Step 1, how the 50 are used

- **Batch 1:** 25 cases of the suite `choice` with the new descriptions of ENT-1: all 22 that never ran, and the three about existing code and decision records, because the changed sentence is about them.
- **Batch 2:** the other four cases of `choice` and three smoke cases, so that ENT-1 can be merged. Then 12 smoke runs for the merges of CAT-1, ENT-2, CAT-2 and CAT-4. Six stay in reserve for repeats.
