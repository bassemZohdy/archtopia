# Log of model runs

Bassem allows model runs step by step ([plan](../plans/PLAN.md#how-runs-are-limited)). This page counts them. A run that fails or has to be repeated counts too.

| Allowed | For | Used | Left |
| --- | --- | --- | --- |
| 10 and 6, on 2026-12-30 | [Usage trial](usage-trial.md) | 16 | 0 |
| 50, on 2026-12-31 | Step 1: descriptions and move. Sonnet only, two batches of 25, a pause between them for the limit of the Pro plan, a report after each | 47 | 3 |
| 130, on 2027-01-01 | Step 2: content. Sonnet only | 104 | 26 |
| 40, on 2027-01-02 | Step 3, first part: the large cases of the [trial](trial-plan.md) and the real system. A report before the rest | 0 | 40 |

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

## Step 1, batch 2, second part: 12 smoke runs on 2027-01-01

Same model and version. The three smoke cases, each once, before each merge of the move: pull requests 18, 19, 21 and 22. **All twelve passed.**

- Each run used the branch together with everything that was merged before it.
- **Usage:** 528,289 tokens in, of these 389,337 from the cache; 5,711 out; 62 seconds; about 0.65 USD at list price.
- **Not covered:** the pull requests 26 to 33 came after these runs. Their new texts for the three skills, `arch-security` and `arch-reverse` were merged without a run, on Bassem's word. TST-12 in the [TODO](../../TODO.md) catches up.

**Three runs are left** in reserve for repeats.

## Step 2, first part: 41 runs on 2027-01-01

Same model and version, with the plugin only, except for three runs without it. They test what was merged without runs (TST-12, TST-5 and REV-3).

| Cases | Runs | Result |
| --- | --- | --- |
| Smoke, on `main` and again on the branch of pull request 36 | 6 | All passed |
| `arch-security`: `clinic-invoices`, and `support-assistant` together with `arch-ai` | 2 | Both passed |
| A whole design: `repair-requests` | 1 | Passed |
| `architecture-review`, three cases | 3 | One passed, two missed one line each |
| Two of these again | 2 | The same line missed in both, and another one in one of them |
| `architecture-readiness`, twelve cases | 12 | 11 passed, one missed one line |
| The missed one again, before and after a correction | 3 | All passed |
| CALM without the CLI: new file, and change after validation | 2 | Both passed |
| Reverse engineering, with and without the plugin | 6 | With the plugin: two passed, one missed one line ([report](reverse-trial.md)) |
| The same with the corrected text, with the plugin | 3 | All passed |
| Count compared with the tool | 1 | Passed ([report](count-comparison.md)) |

The answers were also read by hand, except for smoke and the audit run before the correction, which only its graders and the missed line were checked for.

- **Design:** the answer names the planted conflict first, keeps to one application and one database, and marks all decisions as proposed. All ten controls that it cites exist in the catalog. It says that it did not open the outside sources, and that no check has been run. It needed no Python.
- **Reviews:** the planted problems were found in both systems, with the place in the files.
- **The line that the reviews miss:** "Copies of data are kept current" in the order desk. Expected is "does not apply", and `pass` in the second review. All four answers say `unknown`. In the first review the reason is the standby replica of the database: the files do not say how it is kept current. In the second one it is above all the copied invoice address, which can go out of date when two operations run at once. Both are fair readings of an unclear question. Bassem decided on 2027-01-01 that `unknown` counts when the answer gives one of these reasons (pull request 47). By that, all four answers are right on this line.
- **The other line,** "Views agree with each other": `pass` once and `fail` once for the same files. The second answer saw a contradiction between the replica and the words "no materialized copy".
- **`clinic-invoices`** finds both flaws but cites no control. The request asked only for the file and the problem.
- **Readiness:** the audit counted 14 passed decision checks in its first run and 15 in the two runs after the correction. It judges the single checks itself there, and that is not quite stable. No grader looks at this number.
- **CALM:** both files carry the mark `unvalidated` with a reason. Checked afterwards by hand with `calm validate --strict`: both are valid.
- **Corrected in pull request 36:** three places in `arch-reverse` and `architecture-readiness`.
- **Not run:** the two CALM cases that call the CLI, because the sandbox of this container blocks them.
- **Usage:** 2,888,378 tokens in, of these 2,083,030 from the cache; 170,689 out; 19 minutes; about 5.13 USD at list price. That is about 70,000 tokens in per run. No limit was reached. The share of the plan's limits is unknown: only Bassem sees the usage page.

## Step 2, second part: 63 runs on 2027-01-01

Same model and version, with the plugin only. They test the new texts of SPC-2 to SPC-8, before anything of them is merged: a local copy of `main` with the branches of pull requests 37 to 43, and from the second round on with that of pull request 44.

| Round | Runs | Result |
| --- | --- | --- |
| 1. Smoke, and 16 cases by area | 19 | Smoke and three cases passed, 13 missed one check each |
| 2. Missed cases again, after the first correction, and four requests from `choice` | 19 | 14 passed, two missed one check each, three stopped at the usage limit |
| 3. Cases by area that had not run yet, and two from round 1 again | 14 | 8 passed, 6 missed one check each |
| 4. Four missed cases again, after the second correction, three requests that need no skill, smoke, and the whole design `repair-requests` | 11 | All passed |

**Where the cases by area stand now,** counting the last run of each on the new texts: 26 of 29 passed. `clinic-invoices` is not among them: it belongs to the pilot, whose text did not change. The other three:

- `overview-for-new-colleagues` opened `arch-reverse` and not `arch-doc`. For existing code the skill sends it there. The answer is right: it says that the reason for choosing Redis is written nowhere.
- `stock-booking-diagram` and `festival-ticket-sale` gave right answers in words that the patterns did not know. The patterns are wider now and match these answers. They were not run again.

**What was found and corrected:**

- **No specialist was opened.** In 11 cases of round 1, the model answered a small question by itself, or used the review skill without the specialist that the case is about. These answers passed all other checks, but the plugin had little part in them. Pull request 44 names such questions in the description of `architecture-review`, and its text asks for the specialist. Each of the 11 has opened the right one since then. The same happened with three cases of round 3, until the description named their subjects too.
- **Weights that add up to 105.** One answer in `broker-decision` called the arithmetic of the table correct. `arch-decision` now says to add up the weights of a table that somebody else made (pull request 43). The next answer found it.
- **Patterns that were too narrow:** four, in `checkout-on-a-slow-day`, `festival-ticket-sale` (two) and `stock-booking-diagram`. They were changed after the answers were read, in pull request 44.

**Read by hand,** some of them only in part: the answers of rounds 2 and 3 to the cases by area, except for `sign-up-form`, `order-and-stock`, `museum-picture-archive`, `split-into-services` and the second ones of `checkout-on-a-slow-day` and `festival-ticket-sale`; and `repair-requests`. Of round 1 only `checkout-on-a-slow-day` and `festival-ticket-sale`. For the rest, the patterns were the only check.

- **Control IDs:** every ID of the catalog that an answer cites exists. A script compared them. Whether each fits was not checked one by one.
- **Nothing loads without need:** three requests that need no skill loaded none, also with the longer description. `old-threat-model` and `old-employee-directory` still reach `architecture-design`.
- **How far to trust it:** one run each on the last texts, on one model, and without a comparison to answers without the plugin. That is the task of the trial.
- **Usage:** 4,117,950 tokens in, of these 3,040,297 from the cache; 189,977 out; 24 minutes; about 6.51 USD at list price. The five-hour limit of the plan was reached once, at 12:50 UTC. The three runs that it stopped count as used.
