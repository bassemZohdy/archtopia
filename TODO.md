# TODO

Work packages for the [plan](docs/plans/PLAN.md). The plan is final since 2026-12-30. Packages run in parallel wherever their **After** allows it.

## How to read this

- A package is one branch and one pull request. It may start when everything after **After** is done, whatever the stage.
- A tick means merged. After the merge, on `main` and not in the pull request, a package moves to [Done](#done) as one line, so that parallel branches do not collide here. A package that waits only for a merge can already be built on.
- **Files** are the only files that it changes. Two packages that can run at the same time never share a file. `S/` stands for `plugins/archtopia/skills/`, and `L/` for `S/architecture-design/`. `SKILL.md#description` means that one line only.
- The session that opens a pull request merges it once its checks are green and nothing is open on it. Releases and submissions need Bassem's yes.
- **Smoke runs:** the plan asks for three before each merge that changes the plugin, and for the cases of the area before a merge that changes a specialist. They count too, also for packages without the mark. For step 1, Bassem allowed 50 runs in two batches (OWN-16). The [log](docs/audits/runs.md) says how many are left.
- Packages marked **runs models** use Bassem's subscription, within the [number of runs](docs/plans/PLAN.md#how-runs-are-limited) that he allowed. Several can be written at once, but run one at a time, in this order when two are ready: TST-12, TST-5, REV-3, TST-7, TST-9, EXA-2.
- The rules for lanes are in the [plan](docs/plans/PLAN.md#stages-and-lanes).

| Lane | Owns | Open: stage 1 | Stage 2 | Stage 3 | Stage 4 | Stages 5 and 6 |
| --- | --- | --- | --- | --- | --- | --- |
| **PKG** package and CI | Root files, manifests, checks | | | 6 | 7, 8 | 9 |
| **CAT** catalog | `L/catalog/` | | | | | |
| **ENT** entry points | The three skills, `L/framework/` | | | | | |
| **SPC** specialists | `L/specialists/` | | | 2 to 8, side by side | | |
| **REV** reverse engineering | `L/specialists/arch-reverse/`, `tests/evals/reverse/` | | | 3 | | |
| **NAM** names, blocks nothing | `docs/audits/codex-names.md` | 1 | | | | |
| **TST** tests and tools | `tests/evals/`, `tools/evaluate/` | | | 5, 12 | 6, 7, 9 | |
| **EXA** examples, blocks nothing | `examples/`, `tests/examples/` | | | | 2 | 3 |
| **WCH** nightly look at the sources, blocks nothing | `tools/watch/`, `tests/watch/` | 2, 4 | | 3 | | |
| **WEB** page and listing | `site/`, `docs/listing.md` | | | | | 3 |
| **RET** old repositories | arch-skills, arch-calm | | | | | 1, 2, 3, 4 |
| **OWN** Bassem | Decisions, accounts, reading | 3, 15, 18 | 5 | 6, 7, 20 | 8, 9, 10, 21 | 11 to 14, 19 |

**The longest chain** decides when the plugin can be submitted, so keep it moving before anything else. What is left of it:
OWN-6 → SPC-2 to SPC-8 → PKG-6 → OWN-8 → TST-6 → TST-7 and TST-9 → PKG-8 → OWN-9 and OWN-10 → WEB-3 → PKG-9 → OWN-11. Two of the last steps, OWN-8 and OWN-9, are on it because they wait for the skills and for the release.

**How many sessions:** up to ten in stage 3, when the specialists fan out. Three to five are a sensible number, because more would mostly wait for Bassem's reading or the shared usage limit.

## For Bassem

Listed first because the lanes wait for them. **Holds up** says what stands still without it.

- [ ] **OWN-3** Try the plugin in Claude chat and in Cowork: can one skill read a file of another? Postponed by Bassem on 2027-01-01. *After:* PKG-2. *Holds up:* PKG-7
  - Claude: open [your plugins](https://claude.ai/customize/plugins/yours), choose **Add**, then **Add marketplace**, and enter the address of this repository
  - In each, in a new chat: "Use the architecture-review skill. Then open the file that it shares with architecture-design, `catalog/index.md`, and quote the last line of that file word for word." Compare the answer with the last line of the [index](plugins/archtopia/skills/architecture-design/catalog/index.md)
  - The placeholder with its own layout test is no longer on `main`. Stage 2 was merged without this test, on Bassem's word. If an app cannot read the files, the layout has to change for all three skills
  - Codex is no longer part of this, because of OWN-17
  - Checked without Bassem on 2026-12-31: plugins that claude.ai synced to a cloud session keep their skill folders side by side, and paths such as `../other-skill/SKILL.md` resolve there. This says nothing yet about reading them in chat or Cowork
- [ ] **OWN-5** Run **Validate** in the Claude portal, without submitting: is the name accepted, and does it find anything at full size? Takes in OWN-4, which Bassem postponed on 2027-01-01. *After:* CAT-2, ENT-2. *Holds up:* PKG-7
  - In the [portal](https://claude.ai/directory/manage): **Submit new**, **Plugin bundle**, repository `bassemZohdy/archtopia`, path `plugins/archtopia`, then **Validate**. Stop there
  - Use the account that should own the listing for good: a repository folder belongs to the first organization that submits it. Submitting needs a paid plan and GitHub connected in that account
  - Checked without Bassem on 2027-01-01 with Claude Code 2.1.358: `claude plugin validate --strict --profile directory plugins/archtopia` finds nothing on `main` after the merges. It is a part of the portal's checks and does not check if the name is taken. A search of the directory on 2026-12-31 found no Archtopia. The nearest name was AITOPIA, a plugin for images and video
- [ ] **OWN-6** Read the pilot specialist `arch-security`. *After:* SPC-1. *Holds up:* SPC-2 to SPC-8
- [ ] **OWN-7** Read the wording of the 17 method rules, RULE-018 first. *After:* ENT-4. *Holds up:* PKG-7, which freezes the content
- [ ] **OWN-8** Name a real system for the trial, and somebody who can judge the answers. Postponed by Bassem until the skills are written. *After:* PKG-6. *Holds up:* TST-6
- [ ] **OWN-9** Point archtopia.dev at the page, and choose a support address: the issues page, or one of your own. Postponed by Bassem until the release. *After:* PKG-8. *Holds up:* WEB-3
  - Seen on 2026-12-31: the domain has no address in DNS yet
- [ ] **OWN-10** Approve the release. *After:* PKG-8. *Holds up:* PKG-9
- [ ] **OWN-11** Validate the tag and submit to the Claude directory: follow the release tag, scheduled check only, automatic publishing off. *After:* PKG-9. *Holds up:* stage 6
  - The [steps](docs/plans/PLAN.md#release-steps) are in the plan. After the checks pass, you still have to press **Publish**
- [ ] **OWN-12** Submit to OpenAI's directory. Start its identity check early. *After:* OWN-11
  - Before that, try the released plugin in ChatGPT, on a computer and on a phone: the directory is shared by ChatGPT and Codex, and its rules ask for both
- [ ] **OWN-13** Delist `solution-architecture-skills`, 30 days after acceptance. *After:* RET-1
- [ ] **OWN-14** Archive arch-skills. *After:* OWN-13, RET-2. *Holds up:* RET-3
- [ ] **OWN-15** In the repository settings, turn on "Automatically delete head branches" and "Private vulnerability reporting". *After:* OWN-1. *Holds up:* nothing; until then Bassem deletes merged branches by hand, because sessions may not
  - Seen on 2026-12-31: both are off. `SECURITY.md` sends people to the second one
  - Give the repository a description, topics and the address of the page: today the description is only "Archtopia"
- [ ] **OWN-20** Say how many runs may follow for step 2, the content. *After:* CAT-2, CAT-4, ENT-2. *Holds up:* TST-12, TST-5, REV-3
  - The [estimate](docs/plans/PLAN.md#runs-until-the-release) is about 130. The reports of step 1 correct it
- [ ] **OWN-21** Say how many runs the trial may use. *After:* PKG-6. *Holds up:* TST-7, TST-9
- [ ] **OWN-18** Decide which sources join the list, and whether a model analyses the news that the nightly job finds, with which login and how many runs. *After:* WCH-2. *Holds up:* WCH-4
  - Gartner: its terms of use forbid robots. Read them, or leave it out. X: needs a paid key
- [ ] **OWN-19** Delete arch-calm, the former arch-clam, on GitHub. *After:* RET-4. *Holds up:* RET-3
  - Only when the pull request of RET-4 says that every condition in the [plan](docs/plans/PLAN.md#8-retiring-the-old-repositories) is true

## Stage 1: skeleton

- [ ] **NAM-1** Early test of the three names in Codex. *After:* PKG-2. *Files:* `docs/audits/codex-names.md`
  - *Blocks nothing:* no package waits for it. The release goes out without a test in Codex, so this is only worth doing if a signed-in Codex turns up
  - *Needs:* a signed-in Codex, so probably Bassem's computer
  - [ ] Plain requests for design, review and readiness, some about existing code, and some that need no skill
  - *Done when:* the skill that Codex picks is recorded for each request. What fails goes to Bassem
- [ ] **WCH-2** Report after two weeks of nights, from 2027-01-14. *After:* WCH-1. *Files:* `docs/audits/nightly-sources.md`
  - *Done when:* it says how many nights had news, how many items could matter for the content, and which sources failed or only made noise
  - [ ] What the model step would need: how many runs a month, and whether GitHub's own models are good enough, which need no secret
  - [ ] A deep look for more sites that publish often about architecture and AI and can be trusted, InfoQ first. For each: who writes, how often, feed, terms, kind of source, and a reason
  - [ ] How often several sources had the same topic, and whether the limits still fit when news comes every day
- [ ] **WCH-4** Kinds of sources, joined topics and folders, without a model. *After:* OWN-18. *Files:* `tools/watch/`, `tests/watch/`, `.github/workflows/watch.yml`
  - [ ] The sources that Bassem chose, each marked as official, news or community
  - [ ] Join entries with the same link, or the same standard and version, across sources
  - [ ] Folders on the branch `watch-state`; what was seen so far moves along
  - *Done when:* the same news from two sources is one topic in a test, nothing seen before counts as new after the move, and no text of an article is on the branch

## Stage 3: content

- [ ] **SPC-2** compliance, governance, ai. *After:* OWN-6. *Files:* `L/specialists/arch-compliance/`, `L/specialists/arch-governance/`, `L/specialists/arch-ai/`
- [ ] **SPC-3** data, ddd, api, integration, event. *After:* OWN-6. *Files:* `L/specialists/arch-data/`, `L/specialists/arch-ddd/`, `L/specialists/arch-api/`, `L/specialists/arch-integration/`, `L/specialists/arch-event/`
- [ ] **SPC-4** microservices, resilience, observability, perf, cloud. *After:* OWN-6. *Files:* `L/specialists/arch-microservices/`, `L/specialists/arch-resilience/`, `L/specialists/arch-observability/`, `L/specialists/arch-perf/`, `L/specialists/arch-cloud/`
- [ ] **SPC-5** devops, test, fitness, features, metrics, cost. *After:* OWN-6. *Files:* `L/specialists/arch-devops/`, `L/specialists/arch-test/`, `L/specialists/arch-fitness/`, `L/specialists/arch-features/`, `L/specialists/arch-metrics/`, `L/specialists/arch-cost/`
- [ ] **SPC-6** patterns, principles, antipatterns, migration, refactoring. *After:* OWN-6. *Files:* `L/specialists/arch-patterns/`, `L/specialists/arch-principles/`, `L/specialists/arch-antipatterns/`, `L/specialists/arch-migration/`, `L/specialists/arch-refactoring/`
- [ ] **SPC-7** frontend, accessibility, usability, diagrams, interview. *After:* OWN-6. *Files:* `L/specialists/arch-frontend/`, `L/specialists/arch-accessibility/`, `L/specialists/arch-usability/`, `L/specialists/arch-diagrams/`, `L/specialists/arch-interview/`
- [ ] **SPC-8** decision, doc: the two with the most templates. *After:* OWN-6. *Files:* `L/specialists/arch-decision/`, `L/specialists/arch-doc/`
  - *SPC-2 to SPC-8 are done when:* the text check is clean for their folders, and each specialist follows the recipe of the pilot
- [ ] **REV-3** Run the three examples (**runs models**). *After:* OWN-20. *Files:* `docs/audits/reverse-trial.md`, `tests/evals/reverse/`
  - The cases are merged, one folder for each project (pull request 32). The runs and the report are missing
  - [ ] With and without the plugin
  - *Done when:*
    - Finished: every expected part and link is found, and the contradicting document is reported
    - Half built: the stub, the unused part, the README-only part and the missing file each carry the right mark, and none is shown as built
    - Early skeleton: the result names what exists and the open questions, and invents no part
    - All three: each part and link cites its place in the files
- [ ] **TST-12** Run the cases of the content that was merged before its runs (**runs models**). *After:* OWN-20. *Files:* `docs/audits/runs.md`; what fails is corrected in a pull request for the files that it concerns
  - Bassem had SPC-1, REV-2, ENT-3, ENT-4, ENT-5 and CAT-6 merged on 2027-01-01 without these runs. No model has read their new text yet
  - [ ] Smoke first, because the last smoke runs were before the new skill texts
  - [ ] `arch-security`: one review and one design question cite the right controls
  - [ ] `architecture-design`: a design task runs to its end without Python
  - [ ] `architecture-review`: the cases in `tests/evals/review/` give the expected results
  - [ ] `architecture-readiness`: the cases in `tests/evals/readiness/` pass
  - [ ] The four [CALM cases](tests/evals/calm/README.md): each leaves the right status. In the cloud container the sandbox blocks the one with a valid file, so it needs another machine
  - *Done when:* each of these is true or has a correction, and the log counts the runs
- [ ] **TST-5** Compare the model's count with the tool on one example (**runs models**). *After:* ENT-5, OWN-20. *Files:* `docs/audits/count-comparison.md`
  - [ ] Start from `tests/evaluate/example_project.py`: with empty hash fields the tool counts most checks as unknown
  - *Done when:* every difference is explained, and fixed in the text or in the tool
- [ ] **PKG-6** Make the text checks block. *After:* SPC-2, SPC-3, SPC-4, SPC-5, SPC-6, SPC-7, SPC-8. *Files:* `tools/check_text.py`, `tests/text/`
  - *Done when:* the list of open places is empty, and CI fails on a new one
- [ ] **WCH-3** Model step and pull requests, only with Bassem's yes (**runs models**). *After:* WCH-4, PKG-6. *Files:* `tools/watch/`, `tests/watch/`, `.github/workflows/watch.yml`
  - *Blocks nothing.* The release does not wait for it, and it pauses from PKG-7 to the release
  - *Done when:* the limits in the [plan](docs/plans/PLAN.md#nightly-look-at-the-sources) are in the workflow, a page that tries to give orders changes nothing in a test, two articles on one topic lead to one analysis, and a night without need opens no pull request

## Stage 4: trial

- [ ] **PKG-7** Catch up. *After:* PKG-6, REV-3, TST-12, OWN-3, OWN-5, OWN-7. *Files:* `S/`, `tools/import_arch_clam.py`, `tools/import_arch_skills.py`
  - [ ] Carry over what changed in the old repositories since the pinned commits; then delete the two import scripts
  - [ ] Apply what Bassem found in OWN-5 and OWN-7
  - [ ] Recheck products, editions of standards and legal dates that the lanes checked too long ago, and the source links of the controls
  - *Done when:* each dated fact has a check date, and the content is frozen for the trial
- [ ] **TST-6** Trial cases. *After:* OWN-8. *Files:* `tests/evals/trial/`, `docs/audits/trial-plan.md`
  - [ ] One design task, one CALM file, the real system, and direct requests such as "review my threat model"; take the first two from the [examples](docs/plans/PLAN.md#examples) `online-shop` and `clinic-booking`, and add `half-built-project`
  - *Done when:* requests, expected results and the way to judge them are committed before any run
- [ ] **TST-7** Regression in Claude Code (**runs models**). *After:* PKG-7, TST-5, TST-6, TST-10, OWN-21. *Files:* `docs/audits/trial-claude-code.md`
  - [ ] First `python tools/run_evals.py check --complete`: no specialist may be without a case
  - [ ] Measure the first three large cases and report before the rest; then one suite at a time
  - [ ] Once with and once without the plugin; three times where they differ or fail; a second, small model for the smoke and choice cases and what failed
  - *Done when:* better, same or worse is recorded for each case, with the number of runs and the tokens
- [ ] **TST-9** Trial on a machine without Python and Node (**runs models**). *After:* PKG-7, TST-6, OWN-21. *Files:* `docs/audits/trial-plain-machine.md`
  - *Done when:* one task per skill runs to its end, and no answer claims a check that did not run
- [ ] **PKG-8** Fix or leave out what makes answers worse, and run those cases again (**runs models**). *After:* TST-7, TST-9. *Files:* `S/`
  - *Done when:* no case is worse with the plugin, or Bassem accepts it by name
- [ ] **EXA-2** Real answers for the examples (**runs models**: about one run each). *After:* PKG-8, EXA-1. *Files:* `examples/*/answer.md`, `examples/README.md`
  - *Blocks nothing:* the release does not wait for it
  - [ ] Take the answers of the trial where they are still valid
  - *Done when:* each answer names its date and plugin version, and Bassem has read it

## Stage 5: publish

- [ ] **WEB-3** Put the page online. *After:* WEB-2, OWN-9. *Files:* `site/`
  - [ ] Put the support address of OWN-9 on both pages
  - *Done when:* the page, the privacy policy and the support address open over HTTPS
- [ ] **EXA-3** ArchTeller draws the approved shop design, and the page links to the examples. *After:* EXA-2, PKG-9. *Files:* `examples/README.md`, `site/`
  - *Needs:* Bassem's yes for the change in ArchTeller, which is made there
  - *Done when:* both repositories name each other's half, with the commit of the copied file
- [ ] **PKG-9** Release 1.0.0. *After:* OWN-10, WEB-3. *Files:* `CHANGELOG.md`, `README.md`, `CONTRIBUTING.md`, `PRIVACY.md`, `SECURITY.md`, `site/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, `plugins/archtopia/README.md`, `plugins/archtopia/.claude-plugin/plugin.json`, `plugins/archtopia/.codex-plugin/plugin.json`, `tools/check_package.py`, `tests/package/`
  - [ ] Set the version and write the changelog
  - [ ] Say in the release notes, the README and the listing text that the skills were not tested in Codex, only installed there
  - [ ] Take "in preparation", "placeholder" and "under construction" out of both `plugin.json` files, both marketplace files, the README of the plugin, the page and the root documents
  - [ ] Point the listing links to the page, the privacy policy and the support address of OWN-9, in all files the same. The directory may read them only once
  - [ ] Add the `interface` block that OpenAI requires to the Codex manifest, with the text of WEB-2 and the icon, and let the package check demand it
  - [ ] Tag. If a session may not push a tag, Bassem does
  - *Done when:* installs from the tag work in Claude Code, Codex and with `npx skills add`

Only if the directory refuses the size: Bassem decides on the small version, and a script builds its tag.

## Stage 6: retire the old repositories

What each repository needs, and why in this order: [plan](docs/plans/PLAN.md#8-retiring-the-old-repositories). Nothing changes in them before the acceptance.

- [ ] **RET-1** Add the note to both old repositories, but not to the live edition. *After:* OWN-11 and the acceptance. *Files:* their READMEs
- [ ] **RET-2** Move or close their open items. *After:* OWN-11 and the acceptance. *Files:* their `TODO.md`, and `.github/` of arch-skills
  - [ ] Issues, pull requests and TODO items; listings in other directories
  - [ ] Stop the weekly source audit, the weekly link check and Dependabot in arch-skills
  - [ ] Check that ArchTeller names no old repository
  - *Done when:* nothing is open in either repository, and nothing runs there on a schedule
- [ ] **RET-4** Copy what is left of arch-calm, and check the copy. *After:* RET-1, RET-2. *Files:* the branch `history/arch-calm`, `docs/sources/arch-calm.md`, `AGENTS.md`, and the source records in `L/catalog/`
  - [ ] The six conditions in the [plan](docs/plans/PLAN.md#8-retiring-the-old-repositories), each with how it was checked
  - [ ] A rule in `AGENTS.md` that nobody deletes or merges the branch
  - *Done when:* a fresh clone of this repository alone has every commit of arch-calm, and a search finds no file here that needs the old address
- [ ] **RET-3** Say here what became of both, and check every link to them. *After:* OWN-14, OWN-19. *Files:* `README.md`, `docs/plans/PLAN.md`

## Done

Merged packages, one line each. Their details are in the pull requests, and what is in the release goes to the changelog.

- [x] **OWN-1** The plan is confirmed as final
- [x] **OWN-2** The usage trial is allowed
- [x] **OWN-16** 50 runs on Sonnet for step 1, the descriptions and the move, in two batches of 25 with a pause between them and a report after each (2026-12-31)
- [x] **OWN-17** Release without a test in Codex, and say so in the release notes. TST-8 is dropped with it (2026-12-31)
- [x] **ENT-1** Descriptions: existing code at every stage, and threat models. All 32 cases of `choice` passed on Sonnet ([log](docs/audits/runs.md)). Pull request 17
- [x] **CAT-1** Catalog of arch-calm imported. Pull request 18
- [x] **ENT-2** Skills of arch-skills imported. Pull request 19
- [x] **CAT-3** Catalog checks in Python. Pull request 20
- [x] **CAT-2** Generated indexes. Pull request 21
- [x] **CAT-4** `by-skill.md`. Pull request 22
- [x] **CAT-5** Guide for CALM files, and [how addresses resolve](docs/audits/calm-addresses.md). Pull request 23
- [x] **PKG-5** Text checks, as a list that does not block yet. Pull request 24
- [x] **TST-4** Review cases for two example systems. Pull request 25
- [x] **REV-2** `arch-reverse` for code at any stage. Runs: TST-12. Pull request 26
- [x] **WEB-2** [Listing text](docs/listing.md). Pull request 27
- [x] **ENT-3** `architecture-design` and the framework. Runs: TST-12. Pull request 28
- [x] **ENT-4** `architecture-review`. Runs: TST-12. Pull request 29
- [x] **ENT-5** `architecture-readiness`. Runs: TST-12. Pull request 30
- [x] **SPC-1** Pilot `arch-security`, with the recipe for the others in the pull request. Runs: TST-12. Pull request 31
- [x] **CAT-6** Four CALM cases, and the narrow permission for them. Runs: TST-12. Pull request 33
- [x] **PKG-1** Repository files. Pull request 1
- [x] **PKG-2** Placeholder plugin. Pull request 2
- [x] **PKG-3** Layout test in Claude Code and with `npx skills add`: [record](docs/audits/layout-test.md). Pull request 4
- [x] **PKG-4** CI and package checks. Pull request 5
- [x] **TST-1** Test runner. Pull requests 8 and 9
- [x] **TST-2** Optional tools for evaluation and decision math. Pull request 6
- [x] **TST-3** Cases for `architecture-readiness`. Pull request 10
- [x] **TST-10** Cases by area. Pull request 11
- [x] **TST-11** Usage trial: [report](docs/audits/usage-trial.md). The share of the plan's limits was not read
- [x] **REV-1** Example code at three stages for reverse engineering. Pull request 7
- [x] **EXA-1** Twelve [examples](examples/README.md), without answers. Pull request 12
- [x] **WCH-1** [Nightly collector](tools/watch/README.md) without a model, on since 2026-12-31. Pull request 16
- [x] **WEB-1** Page for archtopia.dev. Pull request 3
