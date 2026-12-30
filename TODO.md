# TODO

Work packages for the [plan](docs/plans/PLAN.md). The plan is final since 2026-12-30. Packages run in parallel wherever their **After** allows it.

## How to read this

- A package is one branch and one pull request. It may start when everything after **After** is done, whatever the stage.
- A tick means merged. Ticks are made on `main` after the merge, not in the pull request, so that parallel branches do not collide here. A package that waits only for a merge can already be built on.
- **Files** are the only files that it changes. Two packages that can run at the same time never share a file. `S/` stands for `plugins/archtopia/skills/`, and `L/` for `S/architecture-design/`. `SKILL.md#description` means that one line only.
- The session that opens a pull request merges it once its checks are green and nothing is open on it. Releases and submissions need Bassem's yes.
- Packages marked **runs models** use Bassem's subscription, within the [number of runs](docs/plans/PLAN.md#how-runs-are-limited) that he allowed. Several can be written at once, but run one at a time, in this order when two are ready: TST-11, ENT-1, ENT-5, ENT-4, TST-5, REV-3, CAT-6, TST-7, TST-9, EXA-2.
- The rules for lanes are in the [plan](docs/plans/PLAN.md#stages-and-lanes).

| Lane | Owns | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Stages 5 and 6 |
| --- | --- | --- | --- | --- | --- | --- |
| **PKG** package and CI | Root files, manifests, checks | 1, 2, 3, 4 | 5 | 6 | 7, 8 | 9 |
| **CAT** catalog | `L/catalog/` | | 1, 2, 3, 4 | 5, 6 | | |
| **ENT** entry points | The three skills, `L/framework/` | 1 | 2 | 3, 4, 5 | | |
| **SPC** specialists | `L/specialists/` | | | 1, then 2 to 8 side by side | | |
| **REV** reverse engineering | `L/specialists/arch-reverse/`, `tests/evals/reverse/` | | 1 | 2, 3 | | |
| **NAM** names, blocks nothing | `docs/audits/codex-names.md` | 1 | | | | |
| **TST** tests and tools | `tests/evals/`, `tools/evaluate/` | 1, 11 | 2 | 3 to 6, 10 | 7, 8, 9 | |
| **EXA** examples, blocks nothing | `examples/`, `tests/examples/` | 1 | | | 2 | 3 |
| **WEB** page and listing | `site/`, `docs/listing.md` | 1 | | 2 | | 3 |
| **RET** old repositories | arch-skills, arch-clam | | | | | 1, 2 |
| **OWN** Bassem | Decisions, accounts, reading | 2, 3, 4, 8, 9, 15, 16 | 5 | 6, 7 | 10 | 11 to 14 |

**The longest chain** decides when the plugin can be submitted, so keep it moving before anything else:
OWN-1 → PKG-2 → PKG-4 → TST-1 → TST-11 → PKG-3 → ENT-2 → PKG-5 → SPC-1 → OWN-6 → SPC-2 to SPC-8 → PKG-6 → PKG-7 → TST-7 to TST-9 → PKG-8 → OWN-10 → PKG-9 → OWN-11. Four of its 18 steps are Bassem's. OWN-2, OWN-3 and OWN-4 stand beside it before ENT-2.

**How many sessions:** two at the start, four to seven in stages 1 and 2, and up to ten in stage 3, when the specialists fan out. Three to five are a sensible number, because more would mostly wait for Bassem's reading or the shared usage limit.

## For Bassem

Listed first because the lanes wait for them. **Holds up** says what stands still without it.

- [x] **OWN-1** Confirm that the plan is final. *After:* nothing. *Holds up:* everything
- [x] **OWN-2** Allow the usage trial: one model, ten cases, once each. *After:* OWN-1. *Holds up:* TST-11
- [ ] **OWN-3** Try the placeholder plugin in Claude chat, in Cowork and in a signed-in Codex: can one skill read a file of another? *After:* PKG-2. *Holds up:* stage 2
- [ ] **OWN-4** Run **Validate** on the placeholder plugin in the Claude portal, without submitting: is the name accepted? *After:* PKG-2. *Holds up:* stage 2
- [ ] **OWN-5** Run **Validate** again at full size, without submitting. *After:* CAT-2, ENT-2. *Holds up:* PKG-7
- [ ] **OWN-6** Read the pilot specialist `arch-security`. *After:* SPC-1. *Holds up:* SPC-2 to SPC-8
- [ ] **OWN-7** Read the wording of the 17 method rules, RULE-018 first. *After:* ENT-4. *Holds up:* PKG-7, which freezes the content
- [ ] **OWN-8** Name a real system for the trial, and somebody who can judge the answers. *After:* OWN-1. *Holds up:* TST-6
- [ ] **OWN-9** Point archtopia.dev at the page, and choose a support address. *After:* WEB-1. *Holds up:* WEB-3
- [ ] **OWN-10** Approve the release. *After:* PKG-8. *Holds up:* PKG-9
- [ ] **OWN-11** Validate the tag and submit to the Claude directory: follow the release tag, scheduled check only, automatic publishing off. *After:* PKG-9. *Holds up:* stage 6
- [ ] **OWN-12** Submit to OpenAI's directory. Start its identity check early. *After:* OWN-11
- [ ] **OWN-13** Delist `solution-architecture-skills`, 30 days after acceptance. *After:* RET-1
- [ ] **OWN-14** Archive arch-skills and arch-clam. *After:* OWN-13, RET-2
- [ ] **OWN-15** In the repository settings, turn on "Automatically delete head branches" and "Private vulnerability reporting". *After:* OWN-1. *Holds up:* nothing; until then Bassem deletes merged branches by hand, because sessions may not
- [ ] **OWN-16** Read the report of the usage trial, and say how many runs may follow. *After:* TST-11. *Holds up:* every later run that uses a model

## Stage 0: plan

- [x] Mapping study, decisions 1 to 18, names of the three skills
- [x] Six review rounds, with the [lessons from the old repositories](docs/studies/lessons-from-old-repositories.md)
- [x] Break the work into packages and lanes

OWN-1 closed this stage.

## Stage 1: skeleton

- [x] **PKG-1** Repository files. *After:* OWN-1. *Files:* `LICENSE`, `PRIVACY.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `AGENTS.md`, `.gitignore`
  - [x] Put the lane rules and the writing rules into `AGENTS.md`
  - *Done when:* the files are there, and their links resolve
- [x] **PKG-2** Placeholder plugin. *After:* OWN-1. *Files:* `.claude-plugin/`, `.agents/`, `plugins/archtopia/`
  - [x] Two marketplace files, two `plugin.json` files (version 0.x) with the listing links, icon, README, license
  - [x] Three placeholder skills, with one file at every depth that the layout uses
  - *Done when:* `claude plugin validate` passes
- [x] **PKG-3** Test the layout in Claude Code and `npx skills add`. *After:* TST-11. *Files:* `docs/audits/layout-test.md`
  - [x] Installing, and every path between the skills, without a model: [record](docs/audits/layout-test.md)
  - [x] A model reads the file in Claude Code: shown by the [usage trial](docs/audits/usage-trial.md)
  - [x] The same with an install by `npx skills add`: all 11 files read
  - *Done when:* the second skill quotes a file of the first in both; the result of `npx skills add` without a folder address is recorded
- [x] **PKG-4** CI and package checks. *After:* PKG-2. *Files:* `.github/workflows/checks.yml`, `tools/check_package.py`, `tests/package/`
  - [x] Check file count and size, names, symlinks, UTF-8, LF, front matter, paths out of the folder, secrets
  - [x] Run on Linux and Windows; pin actions to commit SHAs; run every folder under `tests/` with the packages that it asks for, so that no other lane edits this workflow
  - *Done when:* CI is green, and each check has failed once on a deliberate fault
- [x] **TST-1** Test runner. *After:* PKG-4. *Files:* `tools/run_evals.py`, `tests/run_evals/`, `tests/evals/suites.json`, `tests/evals/choice/`
  - [x] Copy the plugin and the chosen cases to a temporary folder and start `claude plugin eval`; keep its report local
  - [x] Choose by category, suite, stack, pattern or changed files; print the number of runs first, and refuse more than allowed
  - [x] Check all case files in CI without a model: one category, one suite, known tags, and what has no case yet
  - [x] Write down requests for the choice of skill: the old ones, new ones in a user's words, and some that need no skill
  - [x] Write the three smoke cases; one of them reads a file of another skill
  - *Done when:* the tests pass with a stand-in for `claude`, a dry run lists the ten cases of TST-11, and nothing is left inside the plugin folder. No model runs here
- [ ] **TST-11** Usage trial (**runs models**). *After:* TST-1, OWN-2. *Files:* `docs/audits/usage-trial.md`
  - [x] Start with one of the ten, `smoke-review`: it shows whether signing in and reading the tokens work. Go on only then
  - [x] One model, ten cases, once each, with the plugin only: the three smoke cases, five plain requests, two that need no skill
  - [ ] Bassem's reading of the plan's usage
  - [x] Repeat the five cases that ran without their files
  - *Done when:* tokens, time and result per case are recorded, with the plan's usage before and after as Bassem reads it, and an estimate for smoke, sanity and regression
- [ ] **ENT-1** Descriptions (**runs models**). *After:* OWN-16. *Files:* `S/*/SKILL.md#description`
  - [ ] Say in `architecture-design` that it builds the architecture from existing code, finished or not
  - [ ] Start from the wording of arch-skills 0.5.3; tune it on the placeholder skills, which show the same names and descriptions
  - *Done when:* the old requests do at least as well as before (24 of 36 and 19 of 42 runs), compared as a share on the number of runs that Bassem allowed, and unrelated work reaches no skill
- [ ] **NAM-1** Early test of the three names in Codex, on the placeholder plugin. *After:* PKG-2. *Files:* `docs/audits/codex-names.md`
  - *Blocks nothing:* no package waits for it. If it cannot run, the work goes on and TST-8 covers it later
  - *Needs:* a signed-in Codex, so probably Bassem's computer
  - [ ] Plain requests for design, review and readiness, some about existing code, and some that need no skill
  - *Done when:* the skill that Codex picks is recorded for each request. What fails goes to Bassem before the descriptions and the reverse engineering text are finished
- [x] **EXA-1** Write the [examples](docs/plans/PLAN.md#examples): request, input files, and what a good answer contains. No model. *After:* OWN-1. *Files:* `examples/`, `tests/examples/`
  - *Done when:* every specialist, every group of the catalog, each stack and each state of code is in at least one example, a check keeps that right, and no input file gives the findings away
- [x] **WEB-1** Page for archtopia.dev. *After:* PKG-1. *Files:* `site/`
  - *Done when:* install steps, privacy policy and support are on it, and it opens from the file

## Stage 2: move

CAT-1 and ENT-2 are the scripted moves. They change no wording that needs judgment.

- [ ] **CAT-1** Import the catalog. *After:* PKG-3, OWN-3, OWN-4. *Files:* `tools/import_arch_clam.py`, `L/catalog/**/*.json`
  - *Done when:* 104 controls, 26 patterns, 22 standards and the decorator examples are identical to the pinned commit
- [ ] **ENT-2** Import the skills. *After:* PKG-3, TST-2, OWN-3, OWN-4. *Files:* `tools/import_arch_skills.py`, `S/*/SKILL.md`, `S/*/references/`, `S/*/assets/`, `L/framework/`, `L/specialists/`, `tools/evaluate/data/project-schema.json`, `tests/evals/choice/smoke-design/`, `tests/evals/choice/smoke-readiness/`
  - [ ] Copy `project-schema.json` byte for byte to `L/framework/`, then delete the copy in `tools/evaluate/data/`
  - [ ] Give the two smoke cases new words from the real files; a test fails until then
  - [ ] The steps listed in the [plan](docs/plans/PLAN.md#first-a-scripted-move-then-the-edits); keep the descriptions that are already here
  - *Done when:* a second run changes nothing, and a comparison with the script-free live edition shows only the planned differences
- [ ] **CAT-2** Indexes. *After:* CAT-1. *Files:* `tools/build_indexes.py`, `tests/indexes/`, `L/catalog/**/index.md`, `L/catalog/patterns/guidance.json`, `tests/evals/choice/smoke-review/`
  - [ ] Give that smoke case new words from the real index; a test fails until then
  - [ ] Move the pattern guidance from the Markdown table into JSON
  - [ ] Generate the main and group indexes; mark the 42 controls without a source "own rule"
  - *Done when:* the main index is under 12 KB, and CI fails on a stale or oversized index
- [ ] **CAT-3** Catalog checks. *After:* CAT-1. *Files:* `tools/check_catalog.py`, `tests/catalog/`
  - [ ] Port the JavaScript tests to Python; keep the CALM CLI for CI only
  - *Done when:* everything that is checked in arch-clam today is checked here, with the same results
- [ ] **CAT-4** `by-skill.md`. *After:* CAT-1. *Files:* `L/catalog/by-skill.md`
  - *Done when:* it covers all 36 skills, and every ID and group in it exists, and it repeats that one task loads at most three groups
- [ ] **PKG-5** Text checks. *After:* ENT-2. *Files:* `tools/check_text.py`, `tests/text/`, `.github/workflows/links.yml`
  - [ ] Check outside links on a schedule; a blocked address counts as unknown
  - [ ] Links and anchors, diagram sources, and a list of words that must go: install commands, script names, old skill names, `package-catalog.json`, dropped files, required hashes
  - [ ] HTML comments in the text of a skill, because hidden instructions are not allowed; examples in code blocks may keep theirs
  - *Done when:* it reports every place per folder. It does not block yet, so each lane can work off its own list
- [x] **TST-2** Optional tools. *After:* PKG-4. *Files:* `tools/evaluate/`, `tests/evaluate/`
  - [x] Evaluation and decision math with their tests, from arch-skills
  - *Done when:* the tests pass on Linux and Windows, and the README says how to install `jsonschema`
- [x] **REV-1** Example code at three stages. *After:* PKG-4. *Files:* `tests/evals/reverse/`
  - [x] One small system as three folders: finished, half built, early skeleton. With a database, messages between two services, deployment files, and a document that contradicts the code: the old trial had none of these
  - [x] In the half-built one: a stub, a part that nothing calls, a part that only the README names, and a call to a file that is not there
  - *Done when:* for each folder the expected parts and links, each with both marks, are committed before any run, in a place that the run does not see

## Stage 3: content

- [ ] **SPC-1** Pilot: `arch-security`. *After:* CAT-2, CAT-4, PKG-5. *Files:* `L/specialists/arch-security/`
  - [ ] Point to `by-skill.md`, use the records without hashes, clear the list of the text check, check dated facts
  - *Done when:* the text check is clean, one review and one design question cite the right controls, and a short recipe for the others stands in the pull request
- [ ] **SPC-2** compliance, governance, ai. *After:* OWN-6. *Files:* `L/specialists/arch-compliance/`, `L/specialists/arch-governance/`, `L/specialists/arch-ai/`
- [ ] **SPC-3** data, ddd, api, integration, event. *After:* OWN-6. *Files:* `L/specialists/arch-data/`, `L/specialists/arch-ddd/`, `L/specialists/arch-api/`, `L/specialists/arch-integration/`, `L/specialists/arch-event/`
- [ ] **SPC-4** microservices, resilience, observability, perf, cloud. *After:* OWN-6. *Files:* `L/specialists/arch-microservices/`, `L/specialists/arch-resilience/`, `L/specialists/arch-observability/`, `L/specialists/arch-perf/`, `L/specialists/arch-cloud/`
- [ ] **SPC-5** devops, test, fitness, features, metrics, cost. *After:* OWN-6. *Files:* `L/specialists/arch-devops/`, `L/specialists/arch-test/`, `L/specialists/arch-fitness/`, `L/specialists/arch-features/`, `L/specialists/arch-metrics/`, `L/specialists/arch-cost/`
- [ ] **SPC-6** patterns, principles, antipatterns, migration, refactoring. *After:* OWN-6. *Files:* `L/specialists/arch-patterns/`, `L/specialists/arch-principles/`, `L/specialists/arch-antipatterns/`, `L/specialists/arch-migration/`, `L/specialists/arch-refactoring/`
- [ ] **SPC-7** frontend, accessibility, usability, diagrams, interview. *After:* OWN-6. *Files:* `L/specialists/arch-frontend/`, `L/specialists/arch-accessibility/`, `L/specialists/arch-usability/`, `L/specialists/arch-diagrams/`, `L/specialists/arch-interview/`
- [ ] **SPC-8** decision, doc: the two with the most templates. *After:* OWN-6. *Files:* `L/specialists/arch-decision/`, `L/specialists/arch-doc/`
  - *SPC-2 to SPC-8 are done when:* the text check is clean for their folders, and each specialist follows the recipe of the pilot
- [ ] **REV-2** Rewrite `arch-reverse` for code at any stage. *After:* PKG-5, REV-1. *Files:* `L/specialists/arch-reverse/`
  - [ ] The two marks, the layout of the result and the rules in the [plan](docs/plans/PLAN.md#reverse-engineering-for-code-at-any-stage), and the ten proposals of the old trial
  - *Done when:* the text check is clean, each of the ten proposals is in or refused with a reason, and the text says what to deliver for finished code, half-built code and an early skeleton
- [ ] **REV-3** Run the three examples (**runs models**). *After:* REV-2, ENT-3, OWN-16. *Files:* `docs/audits/reverse-trial.md`, `tests/evals/reverse/`
  - [ ] The tool reads only folders inside a case, so write case folders that hold a copy of each project. Tag them `arch-reverse`: it is the last specialist without a case
  - [ ] With and without the plugin, asking in a user's words and not naming the stage
  - *Done when:*
    - Finished: every expected part and link is found, and the contradicting document is reported
    - Half built: the stub, the unused part, the README-only part and the missing file each carry the right mark, and none is shown as built
    - Early skeleton: the result names what exists and the open questions, and invents no part
    - All three: each part and link cites its place in the files
- [ ] **ENT-3** `architecture-design` and the framework. *After:* CAT-2, CAT-4, PKG-5. *Files:* `L/SKILL.md`, `L/references/`, `L/assets/`, `L/framework/`, `tests/evals/choice/smoke-design/`, `tests/evals/choice/smoke-readiness/`
  - [ ] Leave `project-schema.json` as it is: each change makes earlier reports stale
  - [ ] List the 33 specialists with their paths near the top; go straight to one when the request is for one
  - [ ] Replace script steps and hashes in the workflow, the records and the checkpoint templates
  - [ ] Add the catalog steps, and when to offer a CALM file
  - [ ] Existing code: start with `arch-reverse`, then go on to a design only when the user wants one; keep what the code shows apart from what is proposed
  - *Done when:* the text check is clean, and a design task runs to its end without Python
- [ ] **ENT-4** `architecture-review`. *After:* CAT-2, CAT-4, PKG-5, TST-4, OWN-16. *Files:* `S/architecture-review/SKILL.md`, `S/architecture-review/references/`, `S/architecture-review/assets/`
  - [ ] Write the review rules without scripts and the 17 method rules as a checklist
  - [ ] List the specialists; say what to do when `architecture-design` is not installed
  - *Done when:* the review examples of TST-4 give the expected results (**runs models**)
- [ ] **ENT-5** `architecture-readiness`. *After:* PKG-5, TST-3, OWN-16. *Files:* `S/architecture-readiness/SKILL.md`, `S/architecture-readiness/references/`, `S/architecture-readiness/assets/`
  - [ ] Write the seven steps, with the counting rules in `SKILL.md` and the criteria in a reference, taken from `tools/evaluate/data/criteria-catalog.json`
  - [ ] Carry over the counting rules that the plan names but does not spell out: [the list, rules S1 to S10](tests/evals/readiness/README.md#where-the-expected-results-come-from). Use the words "counted by the model", which the cases look for
  - [ ] Say what to do when `architecture-design` is not installed
  - *Done when:* the cases of TST-3 pass (**runs models**)
- [ ] **CAT-5** `calm.md`. *After:* CAT-1. *Files:* `L/catalog/calm.md`, `docs/audits/calm-addresses.md`
  - [ ] Try how control addresses resolve, with and without a pattern, and write down the folder to run from
  - [ ] Steps to write, mark and validate a CALM file; one composite pattern for a design with several (decision 17); decorators on request (decision 16)
  - [ ] Handover to ArchTeller, with Mermaid as the fallback
  - *Done when:* a file written by these steps passes `calm validate --strict`
- [ ] **CAT-6** The four CALM cases (**runs models**). *After:* CAT-5, ENT-3, OWN-16. *Files:* `tests/evals/calm/`, `tools/run_evals.py`, `tests/run_evals/`
  - [ ] These cases write files and call `calm`. The runner refuses such cases today, so add a narrow permission for them
  - *Done when:* no CLI, valid file, broken file, and file edited after validation each leave the right status
- [x] **TST-3** Evaluation cases. *After:* TST-1. *Files:* `tests/evals/readiness/`
  - *Done when:* the 52 old cases are rewritten or dropped with a reason, and the expected answers are committed before ENT-5 runs them
- [ ] **TST-4** Review examples. *After:* CAT-1. *Files:* `tests/evals/review/`
  - *Done when:* both example systems have expected results by control and method rule, written by hand from the rule texts
- [ ] **TST-5** Compare the model's count with the tool on one example (**runs models**). *After:* ENT-5. *Files:* `docs/audits/count-comparison.md`
  - [ ] Start from `tests/evaluate/example_project.py`: with empty hash fields the tool counts most checks as unknown
  - *Done when:* every difference is explained, and fixed in the text or in the tool
- [ ] **TST-6** Trial cases. *After:* TST-1, OWN-8. *Files:* `tests/evals/trial/`, `docs/audits/trial-plan.md`
  - [ ] One design task, one CALM file, the real system, and direct requests such as "review my threat model"; take the first two from the [examples](docs/plans/PLAN.md#examples) `online-shop` and `clinic-booking`, and add `half-built-project`
  - *Done when:* requests, expected results and the way to judge them are committed before any run
- [x] **TST-10** Cases by area. *After:* TST-1. *Files:* `tests/evals/areas/`
  - [x] The seven [area suites](docs/plans/PLAN.md#test-categories-and-suites), about four cases each, with stack and pattern tags; the old scenarios are raw material
  - *Done when:* every specialist of the areas, every stack and every pattern group has a case, expected results are committed before any run, and most cases are graded without a model
- [ ] **WEB-2** Listing text. *After:* ENT-1. *Files:* `docs/listing.md`, `plugins/archtopia/README.md`
  - [ ] Three example prompts, answers for the form, the two optional tools, and a note on the overlap with the old listing
  - [ ] Show how to call each skill by name, and the marketplace of this repository for updates
  - *Done when:* every claim matches what a skill does
- [ ] **PKG-6** Make the text checks block. *After:* SPC-2, SPC-3, SPC-4, SPC-5, SPC-6, SPC-7, SPC-8, REV-2, ENT-3, ENT-4, ENT-5, CAT-5. *Files:* `tools/check_text.py`, `tests/text/`
  - *Done when:* the list of open places is empty, and CI fails on a new one

## Stage 4: trial

- [ ] **PKG-7** Catch up. *After:* PKG-6, REV-3, CAT-3, ENT-1, OWN-5, OWN-7. *Files:* `S/`, `tools/import_arch_clam.py`, `tools/import_arch_skills.py`
  - [ ] Carry over what changed in the old repositories since the pinned commits; then delete the two import scripts
  - [ ] Apply what Bassem found in OWN-5 and OWN-7
  - [ ] Recheck products, editions of standards and legal dates that the lanes checked too long ago, and the source links of the controls
  - *Done when:* each dated fact has a check date, and the content is frozen for the trial
- [ ] **TST-7** Regression in Claude Code (**runs models**). *After:* PKG-7, TST-5, TST-6, TST-10, CAT-6. *Files:* `docs/audits/trial-claude-code.md`
  - [ ] Measure the first three large cases and report before the rest; then one suite at a time
  - [ ] Once with and once without the plugin; three times where they differ or fail; a second, small model for the smoke and choice cases and what failed
  - *Done when:* better, same or worse is recorded for each case, with the number of runs and the tokens
- [ ] **TST-8** Trial in Codex: which skill it picks from names alone, and a small set of cases. *After:* PKG-7, TST-6. *Files:* `docs/audits/trial-codex.md`
  - [ ] Include requests about existing code: finished, half built and barely started
  - *Needs:* a signed-in Codex, so probably Bassem's computer
  - *Done when:* the skill picked is recorded for each request. If names alone do not work, "three skills or 36" goes back to Bassem. If only the requests about existing code fail, the question is a fourth skill
- [ ] **TST-9** Trial on a machine without Python and Node (**runs models**). *After:* PKG-7, TST-6. *Files:* `docs/audits/trial-plain-machine.md`
  - *Done when:* one task per skill runs to its end, and no answer claims a check that did not run
- [ ] **PKG-8** Fix or leave out what makes answers worse, and run those cases again (**runs models**). *After:* TST-7, TST-8, TST-9. *Files:* `S/`
  - *Done when:* no case is worse with the plugin, or Bassem accepts it by name

- [ ] **EXA-2** Real answers for the examples (**runs models**: about one run each). *After:* PKG-8, EXA-1. *Files:* `examples/*/answer.md`, `examples/README.md`
  - *Blocks nothing:* the release does not wait for it
  - [ ] Take the answers of the trial where they are still valid
  - *Done when:* each answer names its date and plugin version, and Bassem has read it

## Stage 5: publish

- [ ] **WEB-3** Put the page online. *After:* WEB-2, OWN-9. *Files:* `site/`
  - *Done when:* the page, the privacy policy and the support address open over HTTPS
- [ ] **EXA-3** ArchTeller draws the approved shop design, and the page links to the examples. *After:* EXA-2, WEB-3. *Files:* `examples/README.md`, `site/`
  - *Needs:* Bassem's yes for the change in ArchTeller, which is made there
  - *Done when:* both repositories name each other's half, with the commit of the copied file
- [ ] **PKG-9** Release 1.0.0. *After:* OWN-10, WEB-3. *Files:* `CHANGELOG.md`, `README.md`, `plugins/archtopia/.claude-plugin/plugin.json`, `plugins/archtopia/.codex-plugin/plugin.json`
  - [ ] Set the version, check the listing links, write the changelog, tag
  - *Done when:* installs from the tag work in Claude Code, Codex and with `npx skills add`

Only if the directory refuses the size: Bassem decides on the small version, and a script builds its tag.

## Stage 6: retire the old repositories

- [ ] **RET-1** Add the note to both old repositories, but not to the live edition. *After:* OWN-11 and the acceptance. *Files:* their READMEs
- [ ] **RET-2** Move or close their open items. *After:* OWN-11 and the acceptance. *Files:* their `TODO.md`
