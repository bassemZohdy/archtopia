# Archtopia plan

- **Status:** Final. Confirmed by Bassem on 2026-12-30. Work runs in parallel lanes, as [TODO.md](../../TODO.md) lists them.
- **Date:** 2026-12-30
- **Sources read:** arch-skills at `2a62d93`, arch-clam at `26e9e0e`, archteller at `6e1d5e6`
- **Mapping study:** [arch-skills and arch-clam](../studies/arch-skills-arch-clam-mapping-2026-12-30.md), added after the first draft. See [section 6](#6-the-8-decisions-of-the-mapping-study).
- **Last check:** 2026-12-31, everything that is left before the release and the submission. The outside rules were read again, and what was missing went into this plan and the tasks. The decisions did not change.
- **Lessons:** [what the old repositories taught](../studies/lessons-from-old-repositories.md), with the evidence. Numbers such as "lesson 8" point there.

Items marked **Agreed** were settled with Bassem on 2026-12-30. [Section 10](#10-decisions) lists his later answers. Everything else was a proposal and became final with the plan.

## 1. Goal and limits

One repository and one plugin that let an agent design and review architectures, backed by a catalog it can cite.

**Agreed:**

- The skills are text only and work without any script. Python and Node are used only for validation and CI in this repository, and for tools that a user may run but never has to.
- The CALM CLI is optional. With it, a skill runs `calm validate`; without it, the model reads the catalog as plain references.
- ArchTeller stays in its own repository and is used as a renderer when it is installed.
- The `calm-common` npm package is not carried over as it is. Plain files come first.
- arch-skills and arch-clam stay unchanged until the plugin is accepted. Then arch-skills gets a note and is archived. arch-clam, now called arch-calm, is copied here with its history and then deleted ([section 8](#8-retiring-the-old-repositories)).

**Not in this plan:** a web application, an MCP server, hooks, new controls or patterns, and new skills.

## 2. Target layout

The plugin folder is the source. What is edited there is what ships, so there is no build step and no second copy ([ADR-0001](../adr/0001-one-repository-one-text-only-plugin.md)).

```text
archtopia/
├── README.md  LICENSE  PRIVACY.md  SECURITY.md  CONTRIBUTING.md  CHANGELOG.md  AGENTS.md  TODO.md
├── .claude-plugin/marketplace.json        Claude Code marketplace
├── .agents/plugins/marketplace.json       Codex marketplace
├── plugins/archtopia/                     THE PRODUCT: text, JSON and one icon
│   ├── .claude-plugin/plugin.json, icon.png
│   ├── .codex-plugin/plugin.json
│   ├── README.md  LICENSE
│   └── skills/
│       ├── architecture-design/
│       │   ├── SKILL.md  references/  assets/
│       │   ├── specialists/arch-<topic>/instructions.md, references/, assets/   33 specialists
│       │   ├── framework/                 record and contribution contracts
│       │   └── catalog/
│       │       ├── index.md               every control, pattern, standard and decorator, one line each
│       │       ├── by-skill.md            what each skill loads
│       │       ├── calm.md                how to write, mark and validate CALM output
│       │       ├── controls/<group>/index.md, *.requirement.json
│       │       ├── patterns/<group>/index.md, *.pattern.json
│       │       ├── standards/index.md, <group>/*.standard.json, decorators/<group>/*.standard.json
│       │       └── decorators/index.md, <group>/*.decorator.json, examples/
│       ├── architecture-review/SKILL.md  references/  assets/
│       └── architecture-readiness/SKILL.md  references/  assets/
├── tools/                                 index generator, checks and optional helpers (Python)
├── tests/                                 eval cases, fixtures, catalog and package tests
├── examples/                              requests with input files, outside the plugin
├── docs/                                  plans, studies, ADRs, audits
├── site/                                  the page at archtopia.dev
└── .github/workflows/
```

Why it looks like this:

- **The library sits inside `architecture-design`.** Installers based on skills.sh copy skill folders only, so a folder beside `skills/` would be lost. The live edition of arch-skills already has `arch-review` read `../arch-orchestrator/...`, and the Claude directory accepted it. The cost: `architecture-review` installed alone has no library. Its text must say so and tell the user to install all three.
- **Specialists use `instructions.md`, not `SKILL.md`,** so hosts list three skills and not 36 ([decision 2](#10-decisions)). A request for one specialist, such as "review my threat model", goes straight to it, without an interview. They keep their `arch-` names, because their texts refer to each other by them in hundreds of places.
- **A subfolder, not the repository root.** Users get only the plugin folder, so tests and docs stay out of their install and out of the directory's file limits.
- **Each entry point lists the specialists with their paths near the top** (lesson 11). A model that has to look for them searches for separate skills that do not exist.
- **One version number** for the plugin and its catalog, starting at 1.0.0 with the first release. arch-skills had separate ones for two plugins, the framework, the records, the rubric and the evaluator. The record format and its rubric keep theirs, because the optional tool checks them. IDs of controls and patterns are never reused.
- **No `.gitattributes`** (lesson 7). The tools write LF, and CI checks that every committed text file has LF.

### Size, and a smaller version in reserve

The full plugin has about 360 files and 1.2 MB of text: 0.6 MB of skills, 0.4 MB of catalog JSON, and the framework and indexes. This is within the current checklist (512 files, 256 KiB per file). But arch-skills had to stay under 500 KiB of text, and nothing says whether that cap is gone (lesson 4).

| Version | Holds | Size |
| --- | --- | --- |
| Full | Everything in the layout above | About 1.2 MB |
| Small | All instructions, the framework, the files of the three entry points and the catalog indexes. No specialist references and no catalog JSON | About 480 KiB |

Submit the full version. If it is refused for its size, submit the small one and tell users that the marketplace of this repository has the full one. The small version can review and advise with the catalog. It cannot write CALM controls or use CALM patterns, so its text must not promise that. It needs no second folder: it is a tag on a branch where a script has deleted those files, because a submission can change its tag but not its folder. Bassem decides if it comes to this.

## 3. What moves, and in what order

Each work package is one pull request. Content is copied from a pinned commit, which the pull request names. The old repositories keep the history ([decision 8](#10-decisions)).

### First a scripted move, then the edits

Two scripts, one per old repository, put every file at its final path in one step each. They make only changes that need no judgment. A reviewer checks such a large pull request by running the script again and comparing. After that, every edit is a small, readable change, and the lanes can work side by side.

The script for the skills does this. Most of the logic exists in `build_plugin.py` of arch-skills:

- Copy the three entry points and 33 specialists; rename the three; turn `SKILL.md` into `instructions.md`.
- Remove the passages marked `needs-scripts`, the Python files and the link lists. 32 `SKILL.md` files name such a list, and one reference has two more links to that site.
- Replace the "outer package root" and `package-catalog.json` with fixed relative paths. 29 specialists find the framework this way, and neither exists in the new layout.
- Save the 11 diagram templates as `.txt`, and correct the places that name them.
- Change "baseline revision/hash" to "baseline revision" in the 28 templates that ask for it (see [No invented hashes](#no-invented-hashes)).

The scripts stay in `tools/` until the last comparison with the old repositories in stage 4, and are then deleted.

### From arch-clam

| What | Goes to | Change |
| --- | --- | --- |
| 104 controls, `priorities.json` | `catalog/controls/` | Schemas unchanged; IDs and priorities kept |
| 26 patterns | `catalog/patterns/` | Schemas unchanged |
| 22 standards (12 component, 10 decorator) | `catalog/standards/` | Schemas unchanged; relative references checked |
| 10 decorator examples, 2 example architectures, 1 flow | `catalog/decorators/` | Unchanged |
| The four guide READMEs | Group indexes, `calm.md`, and a JSON file with the pattern guidance | Split; the 65 KB controls guide is too large to load at once |
| `build_catalog.py`, `check_examples.py`, `catalog.test.mjs` | `tools/`, `tests/` | Paths changed; the generator writes the indexes; the JavaScript test is ported to Python |
| `package.json`, `consumer.test.mjs`, tarball release | Not moved | They serve the npm package |

### From arch-skills

| What | Goes to | Change |
| --- | --- | --- |
| `arch-orchestrator`, `arch-review`, `arch-evaluate` | `skills/architecture-design`, `architecture-review`, `architecture-readiness` | Renamed in every text that names them. Script passages and build markers removed; catalog and CALM steps added; [descriptions](#descriptions) from the tested wording |
| 33 specialists | `specialists/` | `SKILL.md` becomes `instructions.md`; a short catalog section added |
| `records.md`, `contribution-contract.md`, `project-schema.json`, `config.example.json` | `framework/` | Script steps, packaging rules and required hashes removed from the texts. The schema stays the format of the optional tool |
| `criteria-catalog.json` | `architecture-readiness/references/` | Becomes the list of criteria |
| `contract-version.json`, `dap-adapter-contract.json`, `schema-2-migration.md` | Not moved | They serve several version numbers, an adapter test and an old record format |
| 11 diagram templates (`.mmd`, `.puml`, `.drawio`) | With their specialist | Saved as `.txt`, as in the live edition (lesson 5) |
| Structure, link and diagram checks | `tools/`, `tests/` | Adapted to the new paths; CI use only |
| Test cases that were really run: 52 for the evaluation, those for skill choice, and the two example systems of the review fixtures | `tests/` | Rewritten as eval cases. Evaluation cases about a script's exit code are dropped. The expected review results are rewritten for controls and the checklist, because the old ones name rules that do not move |
| The other scenarios, behavioral runner, source audit, DAP adapter tests | Not moved | No live baseline was ever recorded with them (lesson 16). `claude plugin eval` replaces the runner. The scenarios can serve as raw material |
| Evaluation and decision math: `dap_validate.py`, `dap_manifest.py`, `scripts/dap/`, `validate_math.py` | `tools/` | Optional helpers, outside the plugin ([decision 4](#10-decisions)) |
| Other runtime scripts: `review_*.py`, `dap_adapter.py`, `dap_checkpoint.py`, `dap_publish.py`, `dap_rtm.py` | Not moved | The review scripts need the rule catalog; the rest wrote process files that the skills now write as text |
| `review-catalog/`: 42 rules, 14 criteria | Not moved as a catalog; method rules become a checklist | [Decision 5](#10-decisions) |
| 32 `awesome-architecture.md` link lists (75 KB) | Not moved | [Decision 9](#10-decisions) |
| `plugins/`, `directory/`, `build_packages.py`, `build_plugin.py` | Not moved | Generated copies and their builders are no longer needed |
| Audits and plans | Not moved | They stay readable in the archived repository |

### Improvements that go into the first version

The live edition could not be changed, so improvements piled up (lesson 2). All of them go in now:

- The ten wording proposals of the [`arch-reverse` trial](https://github.com/bassemZohdy/arch-skills/blob/main/docs/audits/2026-12-25-arch-reverse-trial.md#where-the-instructions-fall-short), such as a fixed layout for the result. They are part of the lane for [reverse engineering](#reverse-engineering-for-code-at-any-stage).
- The clearer way to find a bundled specialist, from the [trial of skill choice](https://github.com/bassemZohdy/arch-skills/blob/main/docs/audits/2026-12-25-skill-choice-trial.md#proposals).
- Package-manager and build commands in `arch-api`, `arch-devops`, `arch-doc` and `arch-fitness` worded generically. They are examples for the user's project, and the plugin runs none of them (lesson 3).

### Descriptions

In hosts that show it, the description decides whether a skill is used at all (lesson 8). So:

- Start from the descriptions of arch-skills 0.5.3, with the new names. They name single tasks and plain questions.
- Each says what the skill does, when to use it, and which of the other two to use instead. Under 1,024 characters. Nothing that the skill cannot do: `architecture-readiness` reports which gates are met and does not promise a verdict.
- Test them again, because the names changed: the requests of the old trials for comparison, new ones in a user's own words, and some that need no skill. The old requests must do at least as well as before (24 of 36 and 19 of 42 runs), and unrelated work must never reach a skill.
- The README shows how to call each skill by name, for models that do not pick one themselves (lesson 9).

### Evaluation without scripts

`architecture-readiness` describes the whole procedure in its text and references, so that a model can follow it and a person can check it ([decision 3](#10-decisions)):

1. Fix what is evaluated: the files and a revision, such as a Git commit.
2. List every check that applies, with an ID. The lists of criteria move from the rubric into a reference file.
3. Give each check `pass`, `fail` or `unknown`, with the place of the evidence. Without evidence it is `unknown`. `not_applicable` needs a reason and a person who decided it.
4. Count per dimension and show both numbers, for example "14 of 20". Work out the weighted score in the open, step by step. A dimension with nothing to count has no score, and then there is no overall score.
5. List the readiness gates as met, not met or unknown.
6. Label the result "counted by the model, not computed". Never call a baseline "ready": that word is kept for the optional tool, which also checks file hashes and trace links.
7. If the evaluation is too large to finish, report the part that was checked and give no overall score.

The rules for counting, weights, "not applicable" and rounding stand in `SKILL.md` itself, not in a reference: with that change the old skill went from 33 to 42 of 42 test cases (lesson 12). The calibrated cases that move must pass before stage 3 ends.

When the user has the optional tool and runs it, its report replaces the count. If the two differ, say so.

### No invented hashes

The old records demand SHA-256 hashes of the assessed files, for example to bind an approval to a baseline. A script computed them. A model without one can only make them up, and a made-up hash looks like proof. So:

- Records and reviews name a **revision**: a Git commit, or a version and date that the user gives.
- "Stale" means that an assessed file changed after that revision.
- The hash fields stay empty. Only the optional tool computes them, and a person copies them into the records.
- `architecture-design` explains "DAP" once as the name of the record format. The name stands for a deterministic process, which text-only skills are not.

### Review without scripts

The review scripts do not move, but the rules that their trials produced do (lesson 13). `architecture-review` says:

- `fail` when the material itself shows the problem, `unknown` when it says nothing. Never fill a gap with a guess.
- The statement of a control or rule decides. Its evidence list only says what can show it.
- For a rule about "each" of something, list all cases first. One failing case is a `fail`.
- Compare the dates of approvals and exceptions with today, and name what has expired.
- In a repeated review, keep an earlier "does not apply" only while the text that it cites is still there.
- An accepted decision record is not rewritten. A new one replaces it, once somebody with authority accepts it.

### Reverse engineering, for code at any stage

`arch-reverse` builds the architecture from existing code. Bassem asked for this to work on code that is finished, half built or barely started ([decision 19](#10-decisions)). The old text assumes a finished system, and its trial used three finished programs. So it gets its own lane, REV:

- **The stage is found, not assumed.** The skill reads it from the code, part by part, because one project can hold finished and unfinished parts. It asks only when the answer changes the result.
- **Two separate marks.** *How do we know?* `observed`, `inferred` or `unknown`, as today. *How far is it built?*

| Mark | Meaning |
| --- | --- |
| `built` | The code is there and something uses it |
| `partly built` | A stub, a "to do", a fixed return value, or code that nothing calls yet |
| `planned` | Only a document, a comment or an interface names it |
| `missing` | The code needs it, but it is not in the files. It may be unbuilt or just not included, so the skill asks |

- **Border cases:** the first mark is about the statement, so a part that only the README names is `observed` and `planned`. Complete code in a service that cannot start is `partly built`. A schema that no code uses is `planned`. For an outside system, `built` means that the code uses it.
- **Unfinished is not a defect.** The result describes what is there. It does not count an unbuilt part as a finding or fill the gap with a typical architecture.
- **Diagrams show the difference:** planned and missing parts are drawn dashed and labelled.
- **It leads into a design.** For an early skeleton the result is short: what exists, what the code already fixes, and the open questions. `architecture-design` can go on from there when the user wants it. What it then proposes stays separate from what the code shows.
- The ten proposals of the old trial go in too, among them one fixed layout for the result. The marks stand in the Markdown result, and the JSON record format does not change.
- As before, it only reads. It does not run the project's code or install anything.

**A specialist, not a fourth public skill.** Decision 2 allows more than three only for a limitation, and none is shown for this task. For a skeleton, recovering and designing are one conversation, so a separate skill would split it. The description of `architecture-design` names the task. Codex is the risk, because it shows only names. That is not tested before the release ([decision 25](#10-decisions)). If users report that requests about existing code do not reach `architecture-design` there, a fourth skill goes to Bassem.

### Stages and lanes

Work runs in **lanes** that own separate folders, so several sessions can work at once without touching the same file. **Stages** are the points where all lanes have to agree. A package starts as soon as the packages it names are done; it does not wait for the whole stage. The packages, their order and their files are in [TODO.md](../../TODO.md).

| Stage | Work | Done when |
| --- | --- | --- |
| 0. Plan | Bassem answers the decisions and confirms the plan | This plan says "Final" |
| 1. Skeleton | Policies, manifests, CI, a plugin with three placeholder skills; the test runner and the descriptions | In each host one skill can read a file of another: Claude Code, Claude chat and Cowork, and after `npx skills add`. The portal's **Validate** raises nothing about the name |
| 2. Move | The [scripted import](#first-a-scripted-move-then-the-edits) of catalog and skills; indexes and checks | Every file is at its final path; the schemas pass the checks they pass today; **Validate** has no blocking finding at full size |
| 3. Content | Catalog guide, three entry points, 33 specialists, tests | The skills work with no Python or Node installed; no text names a script, an old skill name or a dropped file; the evaluation cases and the four CALM cases pass |
| 4. Trial | Catch up with the old repositories, recheck dated facts and links, then the [trial](#the-trial) in Claude Code | Results recorded; Bassem approves the release |
| 5. Publish | Section 7 | The Claude directory lists Archtopia |
| 6. Retire | Section 8 | arch-skills is archived, and arch-calm is deleted after its copy here is checked |

Stage 1 tests the path between two skills before anything moves, because the whole layout rests on it and the old repositories record no test of it. If a host fails, the layout is settled again first.

Rules for working in lanes:

- One package is one branch and one pull request. It changes only the files that it lists.
- A shared file has one owner lane. Another lane that needs a change there asks for it in its pull request.
- `by-skill.md` alone says what a specialist loads. The specialists point to it and do not repeat it.
- One specialist, `arch-security`, is done first and read by Bassem. The others follow its form; `arch-reverse` has its own lane and text.
- Runs that use models count against the usage limits of Bassem's subscription, which other work shares. So only one package runs them at a time, within the [number of runs](#how-runs-are-limited) that he allowed.
- A package does not change `TODO.md`. After the merge, on `main`, it shrinks to one line under *Done*. The changelog is written once, at the release.

### Test categories and suites

Bassem asked for categories and suites, so that a change does not test all 36 skills at once ([decision 21](#10-decisions)). Each case has **one category** and lives in **one suite**.

| Category | Question | Size and form | When |
| --- | --- | --- | --- |
| Checks | Is the package correct? | Package, text, index and case-file checks. No model, no usage | Every pull request, in CI |
| Smoke | Does each public skill load, and does it find the library? | Three cases, with the plugin only, once. Graded without a model | Before merging a pull request that changes the plugin |
| Sanity | Does the changed area still give the right result? | The suite of the changed skills, about four cases, with the plugin only, once. For a specialist that is its whole area; for a change across areas, the one case per area that is marked `sanity` | Before merging a change to a specialist or an entry point |
| Regression | Is the plugin better than no plugin, and is nothing worse than before? | All suites, with and without the plugin | Before a release |

Each level contains the one before it. Smoke and sanity run in a session and not in CI: CI on a public repository should not hold the login of a subscription, and it needs no secrets today.

**Suites by area.** A suite is a folder under `tests/evals/`. One file lists the skills of each suite, so the runner can pick the suites from the changed files.

| Suite | Covers |
| --- | --- |
| `choice` | Which of the three skills is used, or none |
| `areas/trust` | security, compliance, governance, ai |
| `areas/integration` | data, ddd, api, integration, event |
| `areas/runtime` | microservices, resilience, observability, perf, cloud |
| `areas/delivery` | devops, test, fitness, features, metrics, cost |
| `areas/evolution` | patterns, principles, antipatterns, migration, refactoring |
| `areas/experience` | frontend, accessibility, usability |
| `areas/documents` | decision, doc, diagrams, interview |
| `review`, `readiness`, `reverse`, `calm`, `trial` | The entry points, reverse engineering, CALM files, and the large tasks |

**Suites by stack and by pattern** are tags on the same cases, so they add no runs:

- **Stacks:** `java` (Spring, PostgreSQL, Kafka, Kubernetes), `typescript` (React, Node, serverless functions), `python` (web API, queue, model service). More only when somebody needs them.
- **Patterns:** the six groups of the catalog: `ai`, `data`, `integration`, `messaging`, `resilience`, `structure`.

For example, a case about lost events in a Java shop lives in `areas/integration` and carries `sanity`, `java` and `messaging`. `python tools/run_evals.py check` lists, without a model, each specialist, stack and pattern group that has no case yet. With `--complete` that is an error, and it has to pass before the trial.

### How runs are limited

- **A run** is one case, once, on one model, with or without the plugin. Five cases with and without the plugin are ten runs. A dollar limit does not fit a subscription: the tool's dollar figure is an estimate at list price.
- The runner prints the number of runs before it starts and refuses to go over the allowed number. Without a flag it only prints. Turns and time per case are capped too.
- Cases are graded without a model where possible: which skill was used, which file was read, which words must or must not appear. A judge model makes [three extra short calls](https://code.claude.com/docs/en/plugin-evals.md) per grader and run.
- **First a usage trial:** one model, ten cases, once each. It ran on 2026-12-30, with six more runs after it ([report](../audits/usage-trial.md)). Its report gives tokens and time per case. The share of the plan's limits is read by hand on the usage page before and after, at a quiet moment, because the tool does not report it. That was not done in the trial, so the next runs catch up on it. Then Bassem decides how many runs may follow.
- That trial uses the placeholder skills, so it shows the cost of small cases only. A real design task reads more and costs more. The first three large cases are measured and reported again before the rest.

### Runs until the release

Worked out on 2026-12-31 from the cases that exist and the rules above. These are the lowest numbers: each case once, nothing repeated unless it says so. Bassem allows them step by step.

| Step | What runs | Runs |
| --- | --- | --- |
| 1. Descriptions and move. **Allowed on 2026-12-31:** 50 on Sonnet, two batches of 25 with a pause for the limit of the Pro plan, a report after each ([log](../audits/runs.md)) | ENT-1: the 32 cases of `choice` once. Smoke for the merges of ENT-1, CAT-1, ENT-2, CAT-2 and CAT-4: 15 | 47, so ask for 50 |
| 2. Content. **Allowed on 2027-01-01:** up to 130 on Sonnet ([log](../audits/runs.md)) | SPC-1 to SPC-8 with smoke and the cases of their areas: 63. The three entry points, reverse engineering, CALM and the count comparison: 41 | 104, so ask for 130 to have some for repeats |
| 3. Trial | TST-7: about 88 cases with and without the plugin: 176. The small model on smoke and `choice`: 35. TST-9 and the smoke of PKG-7: 6. Repeats where the two differ or fail, if that is 20 cases: 80 | About 300 |
| After fixes | PKG-8 runs the corrected cases again | Unknown before the trial |

- The number of cases for `review`, `reverse`, `calm` and `trial` is an estimate, because they are not written yet.
- The [usage trial](../audits/usage-trial.md) needed about 37,500 tokens per run, on placeholders. Real skill texts need more. So measure step 1, and correct steps 2 and 3 before asking for them.
- Real answers for the examples (EXA-2) need about 12 more. The release does not wait for them.

### The trial

The old repositories never measured whether a skill makes the result better (lessons 16, 18 and 19). This trial does, before the submission:

- **In Claude Code:** `claude plugin eval` runs the regression, one suite at a time, without personal settings. Each case runs once with and once without the plugin. Only cases that fail, or where the two differ, run again until there are three of each. One run can hide a difference, so the report says how often each case ran. Its case folder has to be inside the plugin, so a script copies plugin and cases to a temporary folder. The cases never ship.
- **Not in Codex** ([decision 25](#10-decisions)). The release notes, the README and the listing text say that the skills were only installed there, not tested.
- **Cases:** the evaluation cases, the two review fixtures, skill choice, one design task, one CALM file, and one real system of more than toy size that Bassem or somebody else knows well enough to judge the answers.
- **First the expectations, then the runs.** Requests and expected results are committed before the first run. The second, small model gets the smoke and choice cases, and every case that the first one failed.
- **Result:** where the plugin makes answers better, the same or worse, and what it costs in tokens. If a specialist makes answers worse, it is fixed or left out before the submission. The runs stay within the [number that Bassem allowed](#how-runs-are-limited).
- **Freshness:** right before the trial, recheck products, editions of standards and legal dates in the skills, and the source links of the controls (lesson 22). The last check in arch-skills was on 2026-11-06, with parts on 2026-12-23.

**Fixes in the old repositories during the move:** only urgent ones. At the start of stage 4, compare both with the pinned commits and carry over what changed.

### Examples

Bassem asked for examples of how Archtopia is used, covering most skills and specialists and in step with those of ArchTeller ([decision 22](#10-decisions)). An example is a request, its input files, what a good answer has to contain, and later the real answer.

| Example | Skill | Specialists | Same system in ArchTeller |
| --- | --- | --- | --- |
| `online-shop` | design | interview, ddd, data, api, decision, diagrams | `45-calm-shop` |
| `monolith-split` | design | microservices, migration, refactoring, patterns, principles, antipatterns | `01-monolith-to-services` |
| `clinic-booking` | review, readiness | security, compliance, governance, frontend, accessibility, usability | `51-calm-clinic`, `49-arabic-clinic` |
| `support-agent` | review | ai, security | `43-agent-token-hops` |
| `nightly-to-live` | design | data, event, integration | `55-nightly-data`, `02-batch-to-streaming` |
| `two-regions` | review | cloud, resilience, observability, perf, cost | `54-lost-region` |
| `safer-releases` | review | devops, test, fitness, features, metrics | `08-release-pipeline` |
| `half-built-project` | design | reverse, doc, diagrams | None yet |
| `garage-change` | design, readiness | compliance, governance, decision, data | `47-calm-sequence` |
| `price-service` | review, design | reverse, patterns, data, resilience, perf, security | None yet |
| `knowledge-assistant` | design | reverse, ai, compliance, diagrams | `41-agent-c4-levels` |
| `cluster-check` | review | security, cloud, devops, observability | `40-chat-agent` |

The last four close gaps that the first eight left: a change to an approved design, finished Java code, a TypeScript project that has barely started, and the security of platform, release and monitoring. A check keeps every specialist, every group of controls and patterns, each stack and each state of code in at least one example.

- **Place:** `examples/` in this repository, outside the plugin, so users do not install it.
- **In step with ArchTeller** means the same system, and each repository owns its half: here the request and the architecture, there the picture. No shared folder, because that would tie the releases together. A CALM file that both use is a copy that names its source commit. ArchTeller's examples that only show a type of drawing have no partner here.
- **Not test cases:** a case hides its flaws and its expected answer, an example is there to be read. So they share no files. `online-shop`, `clinic-booking` and `half-built-project` also serve in the [trial](#the-trial).
- **Real answers only.** They are made with the finished skills, within the [number of runs](#how-runs-are-limited) that Bassem allowed, read by him, and dated. Until then an example says that it has none.

### Nightly look at the sources

Bassem asked for a job that looks at trusted websites every night, finds what is new, works out what that means for the skills, the references, the catalog and the examples, and opens a pull request only when something has to change ([decision 23](#10-decisions)). It comes in steps:

| Step | What it does | State |
| --- | --- | --- |
| 1. Collect | A script in GitHub Actions reads a list of sources and compares it with what it saw before. No model, no login, no pull request | [Runs](../../tools/watch/README.md) since 2026-12-31. After two weeks a report says how often there was real news |
| 2. Analyse | A model reads the news and suggests changes. It gets saved text and the repository, but no web, no commands and no access to GitHub | Later, and only with a separate yes from Bassem |
| 3. Propose | A script without a model checks that only allowed files changed, and opens the pull request. When nothing has to change, there is none | Comes with step 2 |

- **The list of sources is on `main`,** and only a person changes it. What was seen is on the branch `watch-state`, so nightly commits do not touch `main`.
- **Pull requests of this job never merge automatically. Only Bassem confirms and merges them.** This is an exception to the [working rules](#9-working-rules-and-risks), and it holds for every session.
- **Text from a website is data.** Nothing in it is an instruction for a script, a model or a session.
- The part that reads the web has no right to write. The part that saves the state reads no web.
- **It runs in GitHub Actions,** not as a scheduled task of a session, because a session works with Bassem's access and could write to `main` ([ADR-0007](../adr/0007-nightly-look-at-the-sources.md)).
- **When step 2 may start:** after the specialists have their text, because today it would only compare news with placeholders. It pauses from the content freeze (PKG-7) to the release.
- **Limits of step 2:** one model run a night, five articles per run, eight runs a month, and no new run while one of its pull requests is open. These runs are not part of the [runs until the release](#runs-until-the-release), but they use the same limit of the account.
- **Why step 2 needs its own yes:** it would put the login of a subscription, or an API key, as a secret into a public repository. arch-skills has a weekly job that could use GitHub's own models without such a secret, but that part never ran. Whether these models are still offered and good enough is not checked; the report after two weeks does that.

**Which sources.** Bassem, 2026-12-31: news about architecture and AI comes almost every day now, so the list may grow beyond standards. It stays a list of trusted sources in [`sources.json`](../../tools/watch/sources.json), where a person adds or drops them. There are three kinds:

| Kind | Examples | What it can do |
| --- | --- | --- |
| Official | NIST, OWASP, FINOS CALM, a vendor about its own product | Justify a change |
| News and research | InfoQ, Gartner | Point to a topic. A change still needs an official source, or several independent ones |
| Community | X | Only point to a topic. Never justifies a change |

The candidates, looked at on 2026-12-31:

- **InfoQ** has a feed for architecture and design, with about two entries a day. Its terms do not allow copying whole articles.
- **Gartner** offers a feed of its press releases, but its terms of use forbid robots that access or monitor the website. So it stays out until Bassem has read the terms or has permission. The research itself is behind a contract.
- **X** may be searched only for chosen keywords or hashtags, never scanned in general. According to several guides, search needs a key and costs about 0.005 US dollars per post read; X's own price page could not be read. A key would be a secret, so X waits for the same yes as step 2.

The report of 2027-01-14 names more sites that publish often about architecture and AI and can be trusted, each with reasons: who writes, how often, whether there is a feed, and what the terms allow.

**One topic, one analysis.** When several sources or articles cover the same topic, they are analysed once, together. The script joins what has the same link, or the same standard and version. The model joins the rest before it analyses anything. A topic that was already analysed comes back only when an article adds something new.

**More news needs a new look at the limits.** They were set for standards that change a few times a year. With daily news, eight runs a month are about two a week, so topics are collected in between. The report proposes whether that is enough, and whether the five counts articles or topics.

**Working data** may use several folders on the branch `watch-state`: `state/` for what was seen, `news/` for what was new, `topics/` for what was joined and decided, and `reports/`. The branch is public, so it holds titles, links, dates and our own notes, never the text of an article. That text is kept only while a run needs it.

## 4. Loading only what is needed

A skill reads at most three levels, and stops as soon as it has enough ([ADR-0002](../adr/0002-catalog-as-plain-files-with-indexes.md)):

| Level | File | Holds | Size today |
| --- | --- | --- | --- |
| 1 | `catalog/index.md` | ID, priority and name of each control; ID, name and "use when" of each pattern; IDs and names of standards and decorators | Controls: about 4.5 KB. Whole file: target under 12 KB |
| 2 | `controls/<group>/index.md`, `patterns/<group>/index.md` | Requirement, the two evidence checks and the source; or trade-offs, checks and related controls | 1 to 8 KB for controls, 2 to 4 KB for patterns |
| 3 | One `.json` file | The schema | About 2 KB per control, 5 to 11 KB per pattern |

- **Advice and reviews stop at level 2.** Level 3 is read only to write or check CALM. Most of a control's JSON is structure that the model does not need for a review.
- There are 16 control groups: architecture, compliance, performance, operational and 12 security groups.
- **Budget:** one specialist task loads at most the main index and three group files. `by-skill.md` lists the groups that a specialist may need, and `arch-security` alone has five; the task decides which three. CI fails when an index passes its size limit.
- The indexes are generated from the schemas, and CI fails when they are stale. Nobody edits them by hand.
- A finding cites the ID, such as `SEC-004`, and the Archtopia version. The group index gives the source of each control. 42 of the 104 name none and are marked "own rule", so that a finding does not sound like an outside standard (lesson 25).
- Priorities order the review. They do not decide what applies, and a P3 control is not optional.

### First version of `by-skill.md`

Checked against the pattern table of the [mapping study](../studies/arch-skills-arch-clam-mapping-2026-12-30.md). "Index" means level 1 only, then what the task needs. Specialists are listed without `arch-`.

| Skill | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| `architecture-design`, `architecture-review` | Index, then groups in scope, P1 first | Index | Index |
| `architecture-readiness` | None | None | DEC-003 |
| security | SEC: identity-access, communications, data-protection, platform-protection, application-assurance | None | STD-009, STD-010, DEC-009 |
| ai | SEC: capability-governance, model-safety, knowledge-memory, execution-safety | PAT-024 to 026 | STD-012 |
| compliance | CMP; SEC data-protection | None | STD-003, STD-004, STD-011, DEC-003, DEC-004 |
| governance | CMP | None | STD-001, DEC-001, DEC-003, DEC-004 |
| api | ARC; SEC identity-access | PAT-004, 005, 008, 023 | STD-002 |
| integration | ARC; SEC communications | PAT-004 to 008, 011, 022 | STD-002, STD-010 |
| event | ARC | PAT-009 to 013, 015, 016, 021, 022 | STD-002 |
| microservices | ARC, OPS | PAT-004, 005, 012, 013, 018 to 020, 023 | STD-001, STD-002 |
| data | ARC; SEC data-protection | PAT-012, 014 to 017, 021 | STD-003, STD-011 |
| ddd | ARC | PAT-002, 006 | STD-001 |
| patterns | ARC | Index, then one group | None |
| principles, antipatterns, refactoring | ARC | PAT-001, 002 | None |
| migration | ARC, OPS | PAT-006, 007 | None |
| resilience | OPS; SEC availability-recovery, execution-safety | PAT-009, 012, 018 to 020 | STD-007, STD-008 |
| observability | OPS; SEC monitoring-response | PAT-020 | STD-007, DEC-007 |
| perf | PERF, SEC-039 | PAT-009, 010, 014, 017 | STD-005, STD-006, DEC-005, DEC-006 |
| cost | ARC (ARC-008) | None | DEC-002 |
| devops | OPS; SEC release-assurance | PAT-020 | DEC-008, DEC-010 |
| cloud | OPS; SEC platform-protection, availability-recovery | None | STD-007, STD-008 |
| features | OPS | None | DEC-008 |
| metrics | PERF, OPS | None | DEC-005, DEC-006 |
| test, fitness | The evidence checks of controls already selected | "Verify beyond the diagram" of patterns already selected | None |
| frontend | PERF | PAT-001, 023 | STD-005 |
| decision | Controls the decision touches | Index | DEC-001 |
| reverse, doc, diagrams | None by default | Index, to recognize or name a structure | `calm.md` when CALM is wanted |
| interview | Index, for topics to ask about | None | None |
| accessibility, usability | None: the catalog has nothing on them | None | None |

## 5. CALM output, with and without the CLI

A CALM file that nobody checked must never look checked ([ADR-0003](../adr/0003-calm-cli-optional-and-output-marked.md)). Every CALM architecture that a skill writes carries its status in the top-level `metadata`:

```json
{
  "metadata": {
    "archtopia": {
      "version": "1.0.0",
      "validation": {
        "status": "unvalidated",
        "reason": "calm CLI not installed",
        "calm-release": "1.4"
      }
    }
  }
}
```

| Status | When | Extra fields |
| --- | --- | --- |
| `unvalidated` | No CLI ran, or the file changed after the last run | `reason` |
| `failed` | The CLI ran and reported errors | `cli-version`, `command`, `date` |
| `validated` | The CLI exited with 0 on this content | `cli-version`, `command`, `date`, `pattern` if one was used |

Rules for the skills:

1. Write the file as `unvalidated`. This is the default, so a stopped session leaves a true mark.
2. Look for `calm` on the path or in the project's `node_modules/.bin`. Never install or download it.
3. If found, run `calm validate --strict -a <file>`, with `-p <pattern>` for a single pattern. Set the status, then run it again so that the marked file is the one that passed.
4. Any later edit sets the status back to `unvalidated`.
5. The answer to the user states the status too: "This CALM file is unvalidated: the CALM CLI is not installed."
6. Without the CLI, compare the file by hand with `calm.md` and the schemas. The status stays `unvalidated`.
7. `validated` means that the structure is correct. It is not evidence that a control is met, and not an approval.
8. Flow and decorator files are not marked themselves. The answer names their status.

**Checked on 2026-12-30:** CALM CLI 1.78.0 accepts this metadata with `--strict`, with and without a pattern, and still rejects a broken file (exit 1). **Again on 2026-12-31** with 1.78.2, without a pattern: the same.

**Two limits of the CLI,** found on 2026-12-31 in both versions, without a pattern:

- A relationship of the type `options`, which is how CALM writes a choice, makes `calm validate` stop with an internal error. Such a file cannot reach `validated` this way. Its status is `failed`, with the message.
- A requirement on another host fails unless that host is on the allowed list of the CLI. Files in the project avoid this ([decision 12](#10-decisions)).

**Cases to test:** no CLI; CLI and valid file; CLI and broken file; file edited after validation.

**ArchTeller:** offer it when the user wants a picture and `archteller` is installed. It refuses a file with no flow or decision, so add a flow first. Do not add a choice for this: see the limits above. Without ArchTeller, use Mermaid through `arch-diagrams` ([ADR-0004](../adr/0004-archteller-stays-separate.md)).

## 6. The 8 decisions of the mapping study

The [mapping study](../studies/arch-skills-arch-clam-mapping-2026-12-30.md) was written for two separate repositories. It compared the 42 review rules with the 104 controls: 7 say the same, 13 overlap in part, and 22 have no control. In the other direction, 82 controls have no rule. Its 8 decisions, under Archtopia:

| # | Study decision | Study's suggestion | Under Archtopia |
| --- | --- | --- | --- |
| 1 | Where the bridge between the repositories lives | An adapter in arch-skills | **Settled.** One repository needs no adapter, pinned package or second catalog |
| 2 | What P1, P2 and P3 mean to the skills | A starting profile that the user adjusts | **Applies:** [decision 14](#10-decisions) |
| 3 | Which side wins for the 7 same pairs | The control wins, the rule is the fallback | **Settled** by [decision 5](#10-decisions). The catalog is always there, so the control is used and no fallback is needed |
| 4 | Which outcome rules become controls | 6 candidates | **Applies, but later.** Version 1 adds no controls; part of [decision 5](#10-decisions) |
| 5 | Evidence in CALM files at design time | Keep controls out of the file until evidence exists | **Applies:** [decision 15](#10-decisions) |
| 6 | One format for review records | The arch-skills assessment is the source; CALM decorators are an export | **Applies, simpler:** [decision 16](#10-decisions). The scripts that read the old format do not move |
| 7 | Designs that combine several patterns | One composite project pattern | **Applies:** [decision 17](#10-decisions) |
| 8 | Calling the CALM CLI, a Python fallback, and copying the CALM schemas | Use the CLI when present | **Settled.** The CLI is optional (agreed). Text-only skills have no Python fallback, so the schemas need not be copied and their license is no question |

Also taken from the study:

- The pattern guidance exists only in a Markdown table. The index generator needs it as data, so stage 2 moves it into a JSON file beside the patterns.
- Two patterns have no matching guidance in the skills: PAT-009 queue-based load leveling and PAT-025 model gateway. The catalog fills both gaps.
- Capacity (SEC-039) and backup (SEC-040) are filed under security. `perf` and `resilience` must load them by ID.

Two notes on reading it: the study counts 16 method rules and 6 outcome candidates among the 22 rules without a control, but names only 5 whole rules as candidates (RULE-010, 015, 025, 030, 039). The rest of its list is parts of RULE-022 and RULE-023. It also says that ArchTeller ignores controls, interfaces and decorators; ArchTeller's current guide says that it shows them.

## 7. Publishing

### What the history of the old listings teaches

arch-skills and ArchTeller each have a plugin live in the Claude directory. Both repositories record that later versions were refused, even when only the version number changed. ArchTeller's had passed validation and the security scan before. The current documentation describes updates as normal. Until an update has gone through, plan for the first accepted version to stay for a long time (lessons 1 to 7):

- Submit once, with the complete content. Do not submit a small version to extend later.
- **Let the directory follow a release tag, not `main`,** and choose "Scheduled check only". A new version then means changing the tag on the Settings tab. Turn automatic publishing off.
- **Updates reach users through this repository's own marketplace,** which needs no review: `/plugin marketplace add bassemZohdy/archtopia` in Claude Code, and the same for Codex. The README offers it next to the directory. What is planned for after version 1 may reach only those users.
- A green **Validate** is needed, but it is not an acceptance. The policy review comes after the submission.
- If the first version is refused, decide first whether to appeal. After an edit or a new submission, that decision cannot be appealed any more. While an appeal is open, do not change the tag.
- State plainly what the plugin does. Do not reword it to get past a check.

### Claude plugin directory

Checked against the [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist.md), read on 2026-12-30 and again on 2026-12-31. Every row still holds:

| Checklist item | Result if missed | Archtopia |
| --- | --- | --- |
| Folder has `.claude-plugin/plugin.json`; one plugin per submission | Blocks | `plugins/archtopia` |
| Everything the plugin uses is inside its folder; no `..` out of it | Blocks | `../architecture-design` stays inside the folder; CI checks it |
| No symlinks, submodules or LFS files | Blocks where loaded | CI check |
| No `.DS_Store` and similar files | Blocks | `.gitignore` and CI check |
| Names valid on Windows and macOS; plain folder names | Validation stops | CI check |
| No `export-ignore`, `export-subst` or attributes that rewrite contents in `.gitattributes` | Validation stops | No `.gitattributes` at all; line endings are checked in CI |
| Repository under 50 MiB and 10,000 files | Validation stops | Far below |
| Name in lowercase, distinctive, not taken, no look-alike | Blocks or held | `archtopia`; confirm in the portal in stage 1, before anything moves |
| `description`, `author`, `version` set; version raised per release | Warning | Set in stage 1 as 0.x; 1.0.0 at the release |
| README of 40 words or more in the plugin folder | Blocks | Written in stage 1, completed in stage 3 |
| `LICENSE` file or `license` field | Blocks | Both, MIT |
| At most 512 files; each non-image file under 256 KiB; no other binaries | Held | About 360 files; CI limit |
| Text files in UTF-8 | Refused after submission in some cases | CI check |
| Valid front matter; `description` is one text | Blocks | CI check on the three `SKILL.md` files |
| No package launchers or installs | Blocks or held | None. Skills only use tools that are already installed. Command examples in references are checked too: a CI word list finds them |
| Hooks and MCP servers | Several rules | None |
| No credentials, examples included | Blocks | Secret scan in CI |
| README describes all that the plugin runs, sends or fetches | Security scan | It lists the two optional tools, `calm` and `archteller` |
| Output compared with and without the plugin; loaded on each surface | Recommended | [The trial](#the-trial) |

**What the form asks,** from the [submission guide](https://claude.com/docs/plugins/submit.md) and the [page on who may submit](https://claude.com/docs/directory/publish.md), read on 2026-12-31:

- A paid Claude plan, and GitHub connected in the same account with the right to push to this repository. The listing belongs to the first organization that submits the folder.
- Data questions: does the plugin read or store personal data, does it send data elsewhere, how long does it keep data, and is it meant for people under 18. The answers have to match [PRIVACY.md](../../PRIVACY.md).
- A contact email and four confirmations.
- A first version that fails the security scan is rejected.

Also needed: a public privacy policy, a support link and three example prompts. arch-skills records that the icon and the listing links in `plugin.json` (homepage, documentation, support, privacy policy) are read once, when the listing is created. So they must be right in the first version, and archtopia.dev must be online before it.

The [directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy) applies as well. Three of its rules shape the text:

- A description matches what the skill really does, and does not conflict with other plugins in the directory. The old listing overlaps on purpose for a while; say so in the submission.
- A skill does not make Claude use other software unless the user wants it. So `calm` runs only when the user works with CALM, and ArchTeller only when the user wants a picture.
- No hidden instructions. So no comments in skill files outside code examples; the old build markers go.

**Verified status** is needed only to run packages from npm or PyPI. Archtopia runs none. It needs a paid plan and a proven domain, so archtopia.dev could serve later.

**The same content twice:** `solution-architecture-skills` is live from arch-skills. Archtopia needs its own submission, because a submission's repository and folder cannot be changed. Mention the old listing in the submission, so that a reviewer does not take it for a copy.

### Codex

1. **Marketplace in this repository,** as arch-skills does it: `codex plugin marketplace add bassemZohdy/archtopia`. It needs no review. Codex caches by version, so raise the version on each change.
2. **OpenAI's plugin directory** ([guide](https://developers.openai.com/plugins/deploy/submission)): upload a ZIP, pass the checks and the review, then publish. It needs a verified individual or business identity. The directory is shared by ChatGPT and Codex, and its [rules](https://developers.openai.com/plugins/plugin-guidelines) ask that a plugin works in ChatGPT on a computer and on a phone. Trial or demo plugins are refused. Each update is a new ZIP and a new review. An MCP server cannot currently be added later to a skills-only plugin ([decision 10](#10-decisions)).

**The Codex manifest is not complete yet** (found on 2026-12-31). OpenAI requires an `interface` block, which our `.codex-plugin/plugin.json` lacks. Installing works without it, submitting does not:

| Field | Rule |
| --- | --- |
| `displayName`, `shortDescription` | At most 30 characters each |
| `longDescription` | At most 4,000 characters: tasks, users and limits |
| `developerName`, `category`, `capabilities` | The category has to be one from the dashboard; `capabilities` may be empty |
| `logo`, `composerIcon` | Square, at least 48 by 48 pixels. Our icon has 1024 by 1024, and both can point to it |
| `defaultPrompt` | Optional: up to three, at most 128 characters each |

It goes into version 1.0.0, although OpenAI comes later: a change afterwards would be a new version for the Claude directory too. WEB-2 writes the text, PKG-9 puts it in. Test cases and a video are asked only of plugins with an MCP server.

### skills.sh

There is no submission: a repository appears once people install from it with `npx skills add`.

- Tested with the placeholder plugin ([layout test](../audits/layout-test.md)): `npx skills add bassemZohdy/archtopia` finds all three skills without a folder address, installs them together, and they find the library. The full folder address works too. Repeat this at the release.
- Keep a `SKILL.md` out of the repository root; it is reported to hide the others.
- Quote descriptions that contain a colon.

### Release steps

1. CI is green, the page at archtopia.dev is online, and Bassem has approved the trial.
2. Set the version in both `plugin.json` files and the changelog. Take the words about the placeholder and the preparation out of every file, and point the listing links to the page. Tag it.
3. Install from the tag in Claude Code and Codex, and with `npx skills`.
4. Run the portal's **Validate** on the tag, fix everything it reports under a new patch version and tag, then submit: tracked tag, **Scheduled check only**, automatic publishing off.
5. When the version has passed the checks, press **Publish**. Until then it is not live.
6. Submit to OpenAI, after a try in ChatGPT on a computer and on a phone.

## 8. Retiring the old repositories

Bassem asked again on 2026-12-31 that the repositories whose content went into Archtopia are cleaned up when it is finished. Nothing changes in them before that ([ADR-0005](../adr/0005-retire-old-repositories-after-acceptance.md)).

| Repository | What went into Archtopia | Cleanup |
| --- | --- | --- |
| arch-skills | The skills and the framework | Note, open items, scheduled jobs, delisting, archive |
| arch-clam, renamed to [arch-calm](https://github.com/bassemZohdy/arch-calm) | The catalog | Note, open items, copy with license and history, check, then **delete** |
| ArchTeller | Nothing; it stays a product of its own ([ADR-0004](../adr/0004-archteller-stays-separate.md)) | None. Only check that it names no old repository |

calm-learning is a separate project and has no part in this.

The files of this repository still say arch-clam. GitHub leads the old address to the new one, as long as nobody creates a repository with the old name. CAT-1 records the new address with the source commit. After the deletion both addresses are dead, so nothing here may depend on them.

The steps, in this order. The first one waits until the Claude directory lists Archtopia:

1. Add a note at the top of both READMEs, and in the README of the full plugin in arch-skills, that points to Archtopia. The listed edition stays untouched: a change to its text would probably be refused (lesson 1). Its users see the change only when it is delisted.
2. Tell users to remove the old plugin first: both offer skills for the same tasks and would compete for the same requests.
3. Close or move open issues, pull requests and TODO items, and look for listings in other directories. This has to happen before the archive, because an archived repository can only be read.
4. Stop what runs on a schedule in arch-skills: the weekly source audit, which opens issues, the weekly link check, and Dependabot.
5. Wait 30 days ([decision 7](#10-decisions)). Then delist `solution-architecture-skills`. People who installed it stop getting updates, and their copy may be removed.
6. Archive arch-skills. Existing links and Git installs keep working; nothing can be pushed any more. It is not deleted, because people still install from it.
7. In this repository, say in the README and in the plan what became of both, and check every link to them.

**arch-calm is deleted, not archived** (Bassem, 2026-12-31). It has no listing, so it does not wait for the 30 days. But a deletion comes only after all of this is true:

1. The Claude directory lists Archtopia.
2. The catalog is here, and identical to the last commit of arch-calm, except for changes that were made on purpose.
3. The license is here. Both repositories use the same MIT text with the same copyright line; the copy is checked again on that day.
4. The full history is here, on the branch `history/arch-calm`, with the same commit IDs. On 2026-12-31 it had 12 commits and less than half a megabyte. Nobody merges this branch or deletes it, and it does not come with the plugin.
5. The descriptions of its pull requests are saved, because they are not part of the Git history.
6. Every record of where content came from points to that branch, and no file here needs the old address.

Then **Bassem** deletes it on GitHub. GitHub can [restore a deleted repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/restoring-a-deleted-repository) for 90 days, unless it belongs to a network of forks.

If the directory refuses Archtopia, the old repositories stay as they are. Fix and resubmit, or bring the question back to Bassem.

## 9. Working rules and risks

- TODO and docs edits go straight to `main`. Everything else goes through a branch and a pull request.
- Every pull request gets Auto-fix turned on. The session that opened it merges it once its checks are green and nothing is open on it, and its branch is removed after the merge. The one exception: pull requests of the [nightly job](#nightly-look-at-the-sources) are merged only by Bassem.
- Releases and submissions to a directory need Bassem's yes.
- GitHub Actions are pinned to commit SHAs. CI needs no secrets on pull requests.
- CI runs on Linux and Windows, because line endings and sort order broke builds before (lesson 20).
- Each check has a test in which it fails on a deliberate fault (lesson 17).
- Outside links are checked on a schedule. A blocked address counts as unknown, not as dead.
- No new schema, tool or record type before somebody needs it (lesson 23).
- `TODO.md` holds the open work. A finished package shrinks to one line under *Done*. The changelog is written once, at the release. Documents name no counts that nothing checks.

| Risk | Answer |
| --- | --- |
| Another product uses the name. A web search on 2026-12-30 found several building-architecture firms called Archtopia (archtopia.com, .net and .org), but no software. Searching for the plugin may find them first | The portal check in stage 1; the listing says "software architecture". Bassem decides whether the name is worth a trademark check |
| Lanes change the same text | Each lane owns its folders; shared files have one owner |
| Reviews pile up faster than Bassem can read them | He reads only the pilot specialist, the checklist and the trial results in full. CI and the scripted comparison cover the rest |
| The directory refuses the plugin or later updates | Complete first version, tag, no launchers; old listing stays until acceptance |
| A size cap on text still exists, and **Validate** does not show it | The small version in section 2 is defined in advance; a refused first version can be fixed and submitted again |
| The library is missing when one skill is installed alone | The skill says so and does not invent controls |
| The plugin does not improve answers | [The trial](#the-trial) measures it before the submission |
| Facts in the skills go out of date and the directory refuses the fix | Recheck right before the submission; updates through the own marketplace |
| Merges stand still because no runs are allowed | [The estimate](#runs-until-the-release) goes in steps, and the first step is small |
| The model claims checks that did not run | The mark in section 5, `unvalidated` by default; trial cases in stage 4 |
| Text-only skills lose checks that the scripts did | The written evaluation procedure and the optional tool; a model's count is labelled as such |
| Codex does not find the right skill by name | [Decision 18](#10-decisions), and a note that Codex is not tested. The README shows how to call each skill by name |
| Two sources of rules contradict each other | [Decision 5](#10-decisions); the 104 controls are the only outcome rules |
| A CALM file claims evidence that does not exist | [Decision 15](#10-decisions) |
| CALM moves past 1.4 | The release is named in each file and in `calm.md`; a new release is its own change |

## 10. Decisions

### Still open

- **Step 2 of the [nightly look at the sources](#nightly-look-at-the-sources):** whether a model analyses the news, with which login and how many runs. Bassem decides after the two weeks of step 1. The release does not wait for it.

### Answered by Bassem on 2026-12-30

| # | Decision | Answer | In this plan |
| --- | --- | --- | --- |
| 1 | Mapping study | Add it | Done |
| 2 | Three public skills or 36 | Three, unless a limitation makes 36 better | Three. One limitation was found, see [below](#three-skills-or-36-what-limits-there-are) |
| 3 | `arch-evaluate` (now `architecture-readiness`) without scripts | The procedure is well defined in the skill and its references; scripts are optional | [Section 3](#evaluation-without-scripts) |
| 4 | Language of the helpers | Pick the more suitable one, Python or TypeScript | Python, in `tools/` ([ADR-0006](../adr/0006-python-for-optional-tools-and-ci.md)) |
| 5 | The 42 review rules | Tune it based on the study, use the suggested option | The rule catalog does not ship. 7 rules: the control is used. 17 method rules: a checklist in `architecture-review`. 13 partial matches and 5 candidates for new controls: after version 1 |
| 18 | Names of the three skills | Rename them after their tasks | `architecture-design` (was `arch-orchestrator`), `architecture-review` (was `arch-review`) and `architecture-readiness` (was `arch-evaluate`). Reason: Codex CLI shows the model only names ([Codex guide](https://learn.chatgpt.com/docs/build-skills.md)) |
| 19 | Reverse engineering | A lane of its own: analyse existing code at any stage, finished or not, and build the architecture from it | [Section 3](#reverse-engineering-for-code-at-any-stage), lane REV. It stays a specialist of `architecture-design`, as recommended |
| 20 | Limit for runs with models | A number of runs, not dollars: they use his subscription. First one model and about ten cases, then a report, then he decides | [How runs are limited](#how-runs-are-limited) |
| 21 | Test organisation | Categories such as smoke, sanity and regression, and suites, for example by stack and by pattern | [Test categories and suites](#test-categories-and-suites). The split itself was a proposal, and the runner is built on it |
| 22 | Examples | Examples that cover most of the plugin, in step with ArchTeller where both show the same system. First eight, then four more for gaps in the coverage. Written without model runs | [Examples](#examples) |
| 23 | News from trusted websites | A nightly job that finds what is new and proposes a change only when one is needed. First only the part without a model, for two weeks. Its pull requests are never merged automatically; only Bassem confirms them (2026-12-31) | [Nightly look at the sources](#nightly-look-at-the-sources) |
| 24 | arch-calm, the former arch-clam | Deleted instead of archived, after Archtopia is listed and holds a checked copy of the catalog, the license and the history. Bassem deletes it. calm-learning is not part of the cleanup (2026-12-31) | [Section 8](#8-retiring-the-old-repositories) |
| 25 | Test in Codex | None before the release, and the release notes say so. Installing in Codex stays supported (2026-12-31) | [The trial](#the-trial) |

The 17 method rules are RULE-002 to 005, 008, 009, 014, 018 to 020, 032, 033, 036, 037 and 040 to 042. The 5 candidates are RULE-010, 015, 025, 030 and 039. For the review of the wording, start with RULE-018, which confused two trial runs, and then the other seven that rest only on the old repository's own notes: RULE-019, 020, 032, 033 and 040 to 042 (lesson 14).

### Suggested option applied

Bassem wrote "go with suggested options". These follow the recommendation on that basis. They became final with the plan.

| # | Decision | Applied |
| --- | --- | --- |
| 6 | When to write CALM | On request, or when the project already has CALM files. Otherwise offer it once at the end of a design |
| 7 | Old listing | Stays 30 days after acceptance, then delist and archive arch-skills |
| 8 | Git history | Copy the files and name the source commit. Changed for arch-calm on 2026-12-31: its history is kept here, because the repository is deleted |
| 9 | 32 "awesome architecture" link lists | Dropped: community links, not evidence |
| 10 | OpenAI's directory | Submit after the Claude listing, under Bassem's individual identity |
| 11 | npm package for the catalog | Plain files only. If a project uses `calm-common` today, it stays on 0.2.0 |
| 12 | Address of a control in a CALM file | Copy the used files into the project; host them later. Stage 3 fixes the folder to run from: without `-p`, CALM CLI 1.78.0 looks for relative addresses from the current folder, not from the file. Hosting them later has a price: the CLI refuses hosts that the user has not allowed |
| 13 | archtopia.dev at launch | One page with install steps, the privacy policy and support, online before the submission. Its source is `site/`; GitHub Pages serves it unless Bassem already hosts the domain elsewhere |
| 14 | Meaning of P1, P2 and P3 (study 2) | A suggested order. The user's own obligations and profile decide what is mandatory; the skills report an open P1 or P2 but do not block |
| 15 | Controls in a CALM file before there is evidence (study 5) | Left out of the CALM file and listed in the design document. `calm validate` rejects a control without an evidence reference (checked with 1.78.0), and a placeholder would pass and look like evidence |
| 16 | Review results (study 6) | `pass`, `fail`, `unknown` in the Markdown review. A CALM decorator only on request: pass to met, fail to not-met, unknown to pending. `not-applicable` needs a reason and a person who decided it |
| 17 | Designs with several patterns (study 7) | Validate without a pattern by default. On request, write one composite project pattern |

### Three skills or 36: what limits there are

| Host | Limit | Better with |
| --- | --- | --- |
| Claude Code | Skill descriptions share about 1% of the context window; when there are too many, some are dropped. All names stay ([guide](https://code.claude.com/docs/en/skills.md)) | Three: 36 descriptions take over 10,000 characters |
| Codex CLI, 0.176.0 and later | The model sees names and locations only, unless the user changes a setting | 36, or three names that say what they do |
| Claude plugin directory | 512 files, 256 KiB per file | No difference, as long as the library exists once |

The [trial in arch-skills](https://github.com/bassemZohdy/arch-skills/blob/main/docs/audits/2026-12-26-skill-choice-program-trial.md) shows no clear winner on choice: with three skills and the improved description, 24 of 36 plain requests reached the right skill. With 36 skills it was 28 of 48, and the small model used them hardly at all. The requests were not the same, so the numbers are only a hint. That trial took place in one program that shows descriptions, so it says nothing about Codex today.

So the plan stays with three, and the Codex limit is answered with better names (decision 18). Whether that works in Codex stays unknown at the release ([decision 25](#10-decisions)).
