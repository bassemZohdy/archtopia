# Archtopia plan

- **Status:** Draft. Decision 18 is open, and Bassem has to confirm the plan as final. No content moves and no code is written before that.
- **Date:** 2026-12-30
- **Sources read:** arch-skills at `2a62d93`, arch-clam at `26e9e0e`, archteller at `6e1d5e6`
- **Mapping study:** [arch-skills and arch-clam](../studies/arch-skills-arch-clam-mapping-2026-12-30.md), added after the first draft. See [section 6](#6-the-8-decisions-of-the-mapping-study).

Items marked **Agreed** were settled with Bassem on 2026-12-30. [Section 10](#10-decisions) lists his later answers and what is still open. Everything else is a proposal.

## 1. Goal and limits

One repository and one plugin that let an agent design and review architectures, backed by a catalog it can cite.

**Agreed:**

- The skills are text only and work without any script. Python and Node are used only for validation and CI in this repository, and for tools that a user may run but never has to.
- The CALM CLI is optional. With it, a skill runs `calm validate`; without it, the model reads the catalog as plain references.
- ArchTeller stays in its own repository and is used as a renderer when it is installed.
- The `calm-common` npm package is not carried over as it is. Plain files come first.
- arch-skills and arch-clam stay unchanged until the plugin is accepted. Then they get a note and are archived.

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
│       ├── arch-orchestrator/
│       │   ├── SKILL.md  references/  assets/
│       │   ├── specialists/<name>/instructions.md, references/, assets/     33 specialists
│       │   ├── framework/                 record and contribution contracts
│       │   └── catalog/
│       │       ├── index.md               every control, pattern, standard and decorator, one line each
│       │       ├── by-skill.md            what each skill loads
│       │       ├── calm.md                how to write, mark and validate CALM output
│       │       ├── controls/<group>/index.md, *.requirement.json
│       │       ├── patterns/<group>/index.md, *.pattern.json
│       │       ├── standards/index.md, <group>/*.standard.json
│       │       └── decorators/index.md, <group>/*.decorator.json, examples/
│       ├── arch-review/SKILL.md  references/  assets/
│       └── arch-evaluate/SKILL.md  references/  assets/
├── tools/                                 index generator, checks and optional helpers (Python)
├── tests/                                 scenarios, fixtures, catalog tests
├── docs/                                  plans, ADRs, audits
└── .github/workflows/
```

Why it looks like this:

- **The library sits inside `arch-orchestrator`.** Installers based on skills.sh copy skill folders only, so a folder beside `skills/` would be lost. The live edition of arch-skills already has `arch-review` read `../arch-orchestrator/...`, and the Claude directory accepted it. The cost: `arch-review` installed alone has no library. Its text must say so and tell the user to install all three.
- **Specialists use `instructions.md`, not `SKILL.md`,** so hosts list three skills and not 36 ([decision 2](#10-decisions)). A request for one specialist, such as "review my threat model", goes straight to it, without an interview.
- **A subfolder, not the repository root.** Users get only the plugin folder, so tests and docs stay out of their install and out of the directory's file limits.

**Estimated size:** about 360 files and 1 MB of text. The directory holds a plugin over 512 files or with a non-image file over 256 KiB; neither applies. arch-skills was built around a cap of 500 KiB of text per plugin. Today's checklist does not mention one, so the portal's **Validate** has to confirm it early (phase 2). If the cap still exists, cut in this order: pattern JSON, decorator examples, deep-dive references.

## 3. What moves, and in what order

Each step is one pull request. Content is copied from a pinned commit, which the pull request names. The old repositories keep the history ([decision 8](#10-decisions)).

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
| `arch-orchestrator`, `arch-review`, `arch-evaluate` | `skills/` | Script passages removed; catalog and CALM steps added |
| 33 specialists | `specialists/` | `SKILL.md` becomes `instructions.md`; a short catalog section added |
| `framework/` contracts and record templates | `framework/` | Validator commands removed |
| Scenario manifests, fixtures, structure and link tests | `tests/`, `tools/` | Adapted to the new paths |
| Behavioral runner, diagram and source audits | `tools/` | Maintainer and CI use only |
| Evaluation and decision math: `dap_validate.py`, `dap_manifest.py`, `scripts/dap/`, `validate_math.py` | `tools/` | Optional helpers, outside the plugin ([decision 4](#10-decisions)) |
| Other runtime scripts: `review_*.py`, `dap_adapter.py`, `dap_checkpoint.py`, `dap_publish.py`, `dap_rtm.py` | Not moved | The review scripts need the rule catalog; the rest wrote process files that the skills now write as text |
| `review-catalog/`: 42 rules, 14 criteria | Not moved as a catalog; method rules become a checklist | [Decision 5](#10-decisions) |
| 32 `awesome-architecture.md` link lists (75 KB) | Not moved | [Decision 9](#10-decisions) |
| `plugins/`, `directory/`, `build_packages.py`, `build_plugin.py` | Not moved | Generated copies and their builders are no longer needed |
| Audits and plans | Not moved | They stay readable in the archived repository |

### Evaluation without scripts

`arch-evaluate` describes the whole procedure in its text and references, so that a model can follow it and a person can check it ([decision 3](#10-decisions)):

1. Fix what is evaluated: the files and a revision, such as a Git commit.
2. List every check that applies, with an ID. The lists of criteria move from the rubric into a reference file.
3. Give each check `pass`, `fail` or `unknown`, with the place of the evidence. Without evidence it is `unknown`. `not_applicable` needs a reason and a person who decided it.
4. Count per dimension and show both numbers, for example "14 of 20". Work out the weighted score in the open, step by step. A dimension with nothing to count has no score, and then there is no overall score.
5. List the readiness gates as met, not met or unknown.
6. Label the result "counted by the model, not computed". Never call a baseline "ready": that word is kept for the optional tool, which also checks file hashes and trace links.
7. If the evaluation is too large to finish, report the part that was checked and give no overall score.

When the user has the optional tool and runs it, its report replaces the count. If the two differ, say so.

### Phases

| Phase | Work | Done when |
| --- | --- | --- |
| 0. Plan | Bassem answers decision 18 and confirms the plan | This plan says "Final" |
| 1. Skeleton | License, policies, manifests, CI | `claude plugin validate` passes on a plugin with one placeholder skill |
| 2. Catalog | Import arch-clam, generate the indexes, write `calm.md`; Bassem runs the portal's **Validate** on a test branch that also holds the unedited skills, so that the full size is tested | All schemas pass the checks they pass today; indexes match the schemas; the size question is answered |
| 3. Core skills | Move the three entry points and the framework; replace the script passages with written procedures; move the optional tools | They work with no Python or Node installed |
| 4. Specialists | Move the 33 specialists in four groups: security and data; integration and runtime; delivery and quality; design and discovery | Every link resolves; `by-skill.md` covers all 36 |
| 5. CALM output | Write, mark and validate CALM; hand over to ArchTeller | The four cases in section 5 are tested |
| 6. Trial | Real runs on Claude Code and Codex, with and without the plugin; skill choice with names only in Codex | Results recorded; Bassem approves the release |
| 7. Publish | Section 7 | The Claude directory lists Archtopia |
| 8. Retire | Section 8 | Both old repositories are archived |

The catalog comes before the skills because the skills link to it.

**Fixes in the old repositories during the move:** only urgent ones. Before phase 6, compare both with the pinned commits and carry over what changed.

## 4. Loading only what is needed

A skill reads at most three levels, and stops as soon as it has enough ([ADR-0002](../adr/0002-catalog-as-plain-files-with-indexes.md)):

| Level | File | Holds | Size today |
| --- | --- | --- | --- |
| 1 | `catalog/index.md` | ID, priority and name of each control; ID, name and "use when" of each pattern; IDs and names of standards and decorators | Controls: about 4.5 KB. Whole file: target under 12 KB |
| 2 | `controls/<group>/index.md`, `patterns/<group>/index.md` | Requirement, the two evidence checks and the source; or trade-offs, checks and related controls | 1 to 8 KB for controls, 2 to 4 KB for patterns |
| 3 | One `.json` file | The schema | About 2 KB per control, 5 to 11 KB per pattern |

- **Advice and reviews stop at level 2.** Level 3 is read only to write or check CALM. Most of a control's JSON is structure that the model does not need for a review.
- There are 16 control groups: architecture, compliance, performance, operational and 12 security groups.
- **Budget:** one specialist task loads at most the main index and three group files. CI fails when an index passes its size limit.
- The indexes are generated from the schemas, and CI fails when they are stale. Nobody edits them by hand.
- A finding cites the ID, such as `SEC-004`, and the catalog version.
- Priorities order the review. They do not decide what applies, and a P3 control is not optional.

### First version of `by-skill.md`

Checked against the pattern table of the [mapping study](../studies/arch-skills-arch-clam-mapping-2026-12-30.md). "Index" means level 1 only, then what the task needs.

| Skill | Controls | Patterns | Standards and decorators |
| --- | --- | --- | --- |
| orchestrator, review | Index, then groups in scope, P1 first | Index | Index |
| evaluate | None | None | DEC-003 |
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
      "catalog-version": "0.1.0",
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

**Checked on 2026-12-30:** CALM CLI 1.78.0 accepts this metadata with `--strict`, with and without a pattern, and still rejects a broken file (exit 1).

**Cases to test:** no CLI; CLI and valid file; CLI and broken file; file edited after validation.

**ArchTeller:** offer it when the user wants a picture and `archteller` is installed. It refuses a file with no flow or decision, so add a flow first. Without ArchTeller, use Mermaid through `arch-diagrams` ([ADR-0004](../adr/0004-archteller-stays-separate.md)).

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

- The pattern guidance exists only in a Markdown table. The index generator needs it as data, so phase 2 moves it into a JSON file beside the patterns.
- Two patterns have no matching guidance in the skills: PAT-009 queue-based load leveling and PAT-025 model gateway. The catalog fills both gaps.
- Capacity (SEC-039) and backup (SEC-040) are filed under security. `perf` and `resilience` must load them by ID.

Two notes on reading it: the study counts 16 method rules and 6 outcome candidates among the 22 rules without a control, but names only 5 whole rules as candidates (RULE-010, 015, 025, 030, 039). The rest of its list is parts of RULE-022 and RULE-023. It also says that ArchTeller ignores controls, interfaces and decorators; ArchTeller's current guide says that it shows them.

## 7. Publishing

### What the history of the old listings teaches

arch-skills and ArchTeller each have a plugin live in the Claude directory. Both repositories record that later versions were refused, even when only the version number changed. The current documentation describes updates as normal. Until an update has gone through, plan for the first accepted version to stay for a long time:

- Submit once, with the complete content. Do not submit a small version to extend later.
- **Let the directory follow a release tag, not `main`.** Every commit on a followed branch is scanned as a new version, and this repository pushes docs straight to `main`.
- Turn off automatic publishing of new versions.

### Claude plugin directory

Checked against the [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist.md) as read on 2026-12-30:

| Checklist item | Result if missed | Archtopia |
| --- | --- | --- |
| Folder has `.claude-plugin/plugin.json`; one plugin per submission | Blocks | `plugins/archtopia` |
| Everything the plugin uses is inside its folder; no `..` out of it | Blocks | `../arch-orchestrator` stays inside the folder; CI checks it |
| No symlinks, submodules or LFS files | Blocks where loaded | CI check |
| No `.DS_Store` and similar files | Blocks | `.gitignore` and CI check |
| Names valid on Windows and macOS; plain folder names | Validation stops | CI check |
| No `export-ignore`, `export-subst` or content filters in `.gitattributes` | Validation stops | arch-skills has a `.gitattributes`; do not copy it unread |
| Repository under 50 MiB and 10,000 files | Validation stops | Far below |
| Name in lowercase, distinctive, not taken, no look-alike | Blocks or held | `archtopia`; confirm in the portal in phase 2 |
| `description`, `author`, `version` set; version raised per release | Warning | Set in phase 1 |
| README of 40 words or more in the plugin folder | Blocks | Written in phase 1, completed in phase 6 |
| `LICENSE` file or `license` field | Blocks | Both, MIT |
| At most 512 files; each non-image file under 256 KiB; no other binaries | Held | About 360 files; CI limit |
| Text files in UTF-8 | Refused after submission in some cases | CI check |
| Valid front matter; `description` is one text | Blocks | CI check on the three `SKILL.md` files |
| No package launchers or installs | Blocks or held | None. Skills only use tools that are already installed. Command examples in references are checked too |
| Hooks and MCP servers | Several rules | None |
| No credentials, examples included | Blocks | Secret scan in CI |
| README describes all that the plugin runs, sends or fetches | Security scan | It lists the two optional tools, `calm` and `archteller` |
| Output compared with and without the plugin; loaded on each surface | Recommended | Phase 6 |

Also needed: a public privacy policy, a support link, three example prompts and answers to the form's data questions. The [directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy) applies as well. The checklist has no icon rule; arch-skills records that the icon is read once, when the listing is created, so it must be in the first version.

**Verified status** is needed only to run packages from npm or PyPI. Archtopia runs none. It needs a paid plan and a proven domain, so archtopia.dev could serve later.

**The same content twice:** `solution-architecture-skills` is live from arch-skills. Archtopia needs its own submission, because a submission's repository and folder cannot be changed. Mention the old listing in the submission, so that a reviewer does not take it for a copy.

### Codex

1. **Marketplace in this repository,** as arch-skills does it: `codex plugin marketplace add bassemZohdy/archtopia`. It needs no review. Codex caches by version, so raise the version on each change.
2. **OpenAI's plugin directory** ([guide](https://developers.openai.com/plugins/deploy/submission)): upload a ZIP, pass the checks and the review, then publish. It needs a verified individual or business identity. Each update is a new ZIP and a new review. An MCP server cannot currently be added later to a skills-only plugin ([decision 10](#10-decisions)).

### skills.sh

There is no submission: a repository appears once people install from it with `npx skills add`. To do:

- Test `npx skills add bassemZohdy/archtopia` from a clean folder. If it does not find `plugins/archtopia/skills`, document the full folder address, which works for arch-skills.
- Test that all three skills are installed together and find the library.
- Keep a `SKILL.md` out of the repository root; it is reported to hide the others.
- Quote descriptions that contain a colon.

### Release steps

1. CI is green, and phase 6 is approved by Bassem.
2. Set the version in both `plugin.json` files and the changelog. Tag it.
3. Install from the tag in Claude Code and Codex, and with `npx skills`.
4. Run the portal's **Validate** on the tag, fix everything it reports, then submit.
5. Submit to OpenAI if decided.

## 8. Retiring the old repositories

Only after the Claude directory lists Archtopia ([ADR-0005](../adr/0005-retire-old-repositories-after-acceptance.md)):

1. Add a note at the top of both READMEs, and in the plugin README of arch-skills, that points to Archtopia.
2. Tell users to remove the old plugin first: both offer skills for the same tasks, and under the same names if decision 18 keeps them.
3. Close or move open issues and TODO items.
4. Wait 30 days ([decision 7](#10-decisions)). Then delist `solution-architecture-skills`. People who installed it stop getting updates, and their copy may be removed.
5. Archive both repositories. Existing links and Git installs keep working; nothing can be pushed any more.

If the directory refuses Archtopia, the old repositories stay as they are. Fix and resubmit, or bring the question back to Bassem.

## 9. Working rules and risks

- TODO and docs edits go straight to `main`. Everything else goes through a branch and a pull request.
- Every pull request gets Auto-fix turned on, and its branch is removed after the merge to `main`.
- GitHub Actions are pinned to commit SHAs. CI needs no secrets on pull requests.

| Risk | Answer |
| --- | --- |
| The directory refuses the plugin or later updates | Complete first version, tag, no launchers; old listing stays until acceptance |
| A size cap on text still exists | Portal check in phase 2, before the skills move; order of cuts in section 2 |
| The library is missing when one skill is installed alone | The skill says so and does not invent controls |
| The model claims checks that did not run | The mark in section 5, `unvalidated` by default; trial cases in phase 6 |
| Text-only skills lose checks that the scripts did | The written evaluation procedure and the optional tool; a model's count is labelled as such |
| Codex does not find the right skill by name | [Decision 18](#10-decisions) and a test in phase 6 |
| Two sources of rules contradict each other | [Decision 5](#10-decisions); the 104 controls are the only outcome rules |
| A CALM file claims evidence that does not exist | [Decision 15](#10-decisions) |
| CALM moves past 1.4 | The release is named in each file and in `calm.md`; a new release is its own change |

## 10. Decisions

### Still open

| # | Decision | Recommendation | Blocks |
| --- | --- | --- | --- |
| 18 | **Names of the three skills.** Since version 0.176.0, Codex CLI shows the model only skill names, not descriptions ([Codex guide](https://learn.chatgpt.com/docs/build-skills.md)). `arch-orchestrator` does not say what it does. Keep the old names, or name the skills after their tasks? | Rename: `architecture-design`, `architecture-review` and `architecture-readiness`. This also ends the name clash with the old plugin. This plan uses the old names until you decide | 1 |

### Answered by Bassem on 2026-12-30

| # | Decision | Answer | In this plan |
| --- | --- | --- | --- |
| 1 | Mapping study | Add it | Done |
| 2 | Three public skills or 36 | Three, unless a limitation makes 36 better | Three. One limitation was found, see [below](#three-skills-or-36-what-limits-there-are) |
| 3 | `arch-evaluate` without scripts | The procedure is well defined in the skill and its references; scripts are optional | [Section 3](#evaluation-without-scripts) |
| 4 | Language of the helpers | Pick the more suitable one, Python or TypeScript | Python, in `tools/` ([ADR-0006](../adr/0006-python-for-optional-tools-and-ci.md)) |
| 5 | The 42 review rules | Tune it based on the study, use the suggested option | The rule catalog does not ship. 7 rules: the control is used. 17 method rules: a checklist in `arch-review`. 13 partial matches and 5 candidates for new controls: after version 1 |

The 17 method rules are RULE-002 to 005, 008, 009, 014, 018 to 020, 032, 033, 036, 037 and 040 to 042. The 5 candidates are RULE-010, 015, 025, 030 and 039.

### Suggested option applied

Bassem wrote "go with suggested options". These follow the recommendation on that basis. He can still change any of them before the plan is final.

| # | Decision | Applied |
| --- | --- | --- |
| 6 | When to write CALM | On request, or when the project already has CALM files. Otherwise offer it once at the end of a design |
| 7 | Old listing | Stays 30 days after acceptance, then delist and archive |
| 8 | Git history | Copy the files and name the source commit |
| 9 | 32 "awesome architecture" link lists | Dropped: community links, not evidence |
| 10 | OpenAI's directory | Submit after the Claude listing, under Bassem's individual identity |
| 11 | npm package for the catalog | Plain files only. If a project uses `calm-common` today, it stays on 0.2.0 |
| 12 | Address of a control in a CALM file | Copy the used files into the project; host them later. Phase 5 fixes the folder to run from: without `-p`, CALM CLI 1.78.0 looks for relative addresses from the current folder, not from the file |
| 13 | archtopia.dev at launch | One page with install steps, the privacy policy and support, online before the submission |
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

So the plan stays with three, and the Codex limit is answered with better names (decision 18). Phase 6 tests this in Codex, including direct requests such as "review my threat model". If the names do not work there, the choice comes back to Bassem before the release.
