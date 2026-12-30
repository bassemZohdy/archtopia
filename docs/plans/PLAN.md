# Archtopia plan

- **Status:** Draft, waiting for Bassem. No content moves and no code is written before it is final.
- **Date:** 2026-12-30
- **Sources read:** arch-skills at `2a62d93`, arch-clam at `26e9e0e`, archteller at `6e1d5e6`
- **Mapping study:** [arch-skills and arch-clam](../studies/arch-skills-arch-clam-mapping-2026-12-30.md), added after the first draft. See [section 6](#6-the-8-decisions-of-the-mapping-study).

Items marked **Agreed** were settled with Bassem on 2026-12-30. Everything else is a proposal.

## 1. Goal and limits

One repository and one plugin that let an agent design and review architectures, backed by a catalog it can cite.

**Agreed:**

- The skills are text only. Python and Node are used only for validation and CI in this repository.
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
├── tools/                                 index generator and checks (Python, Node)
├── tests/                                 scenarios, fixtures, catalog tests
├── docs/                                  plans, ADRs, audits
└── .github/workflows/
```

Why it looks like this:

- **The library sits inside `arch-orchestrator`.** Installers based on skills.sh copy skill folders only, so a folder beside `skills/` would be lost. The live edition of arch-skills already has `arch-review` read `../arch-orchestrator/...`, and the Claude directory accepted it. The cost: `arch-review` installed alone has no library. Its text must say so and tell the user to install all three.
- **Specialists use `instructions.md`, not `SKILL.md`,** so hosts list three skills and not 36 ([decision 2](#10-open-decisions)).
- **A subfolder, not the repository root.** Users get only the plugin folder, so tests and docs stay out of their install and out of the directory's file limits.

**Estimated size:** about 360 files and 1 MB of text. The directory holds a plugin over 512 files or with a non-image file over 256 KiB; neither applies. arch-skills was built around a cap of 500 KiB of text per plugin. Today's checklist does not mention one, so the portal's **Validate** has to confirm it early (phase 2). If the cap still exists, cut in this order: pattern JSON, decorator examples, deep-dive references.

## 3. What moves, and in what order

Each step is one pull request. Content is copied from a pinned commit, which the pull request names. The old repositories keep the history ([decision 8](#10-open-decisions)).

### From arch-clam

| What | Goes to | Change |
| --- | --- | --- |
| 104 controls, `priorities.json` | `catalog/controls/` | Schemas unchanged; IDs and priorities kept |
| 26 patterns | `catalog/patterns/` | Schemas unchanged |
| 22 standards (12 component, 10 decorator) | `catalog/standards/` | Schemas unchanged; relative references checked |
| 10 decorator examples, 2 example architectures, 1 flow | `catalog/decorators/` | Unchanged |
| The four guide READMEs | Group indexes, `calm.md`, and a JSON file with the pattern guidance | Split; the 65 KB controls guide is too large to load at once |
| `build_catalog.py`, `check_examples.py`, `catalog.test.mjs` | `tools/`, `tests/` | Paths changed; the generator writes the indexes |
| `package.json`, `consumer.test.mjs`, tarball release | Not moved | They serve the npm package |

### From arch-skills

| What | Goes to | Change |
| --- | --- | --- |
| `arch-orchestrator`, `arch-review`, `arch-evaluate` | `skills/` | Script passages removed; catalog and CALM steps added |
| 33 specialists | `specialists/` | `SKILL.md` becomes `instructions.md`; a short catalog section added |
| `framework/` contracts and record templates | `framework/` | Validator commands removed |
| Scenario manifests, fixtures, structure and link tests | `tests/`, `tools/` | Adapted to the new paths |
| Behavioral runner, diagram and source audits | `tools/` | Maintainer and CI use only |
| Runtime scripts: `dap*.py`, `scripts/dap/`, `review_*.py`, `validate_math.py` | Not moved | [Decision 4](#10-open-decisions) |
| `review-catalog/`: 42 rules, 14 criteria | Not moved as a catalog; method rules become a checklist | [Decision 5](#10-open-decisions) |
| 32 `awesome-architecture.md` link lists (75 KB) | Not moved | [Decision 9](#10-open-decisions) |
| `plugins/`, `directory/`, `build_packages.py`, `build_plugin.py` | Not moved | Generated copies and their builders are no longer needed |
| Audits and plans | Not moved | They stay readable in the archived repository |

### Phases

| Phase | Work | Done when |
| --- | --- | --- |
| 0. Plan | Bassem answers the decisions in section 10 | This plan says "Final" |
| 1. Skeleton | License, policies, manifests, CI | `claude plugin validate` passes on a plugin with one placeholder skill |
| 2. Catalog | Import arch-clam, generate the indexes, write `calm.md`; Bassem runs the portal's **Validate** on a test branch that also holds the unedited skills, so that the full size is tested | All schemas pass the checks they pass today; indexes match the schemas; the size question is answered |
| 3. Core skills | Move the three entry points and the framework; remove the script passages | They work with no Python or Node installed |
| 4. Specialists | Move the 33 specialists in four groups: security and data; integration and runtime; delivery and quality; design and discovery | Every link resolves; `by-skill.md` covers all 36 |
| 5. CALM output | Write, mark and validate CALM; hand over to ArchTeller | The four cases in section 5 are tested |
| 6. Trial | Real runs on Claude Code and Codex, with and without the plugin | Results recorded; Bassem approves the release |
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
| 2 | What P1, P2 and P3 mean to the skills | A starting profile that the user adjusts | **Applies:** [decision 14](#10-open-decisions) |
| 3 | Which side wins for the 7 same pairs | The control wins, the rule is the fallback | **Settled if you accept [decision 5](#10-open-decisions).** The catalog is always there, so the control is used and no fallback is needed |
| 4 | Which outcome rules become controls | 6 candidates | **Applies, but later.** Version 1 adds no controls; part of [decision 5](#10-open-decisions) |
| 5 | Evidence in CALM files at design time | Keep controls out of the file until evidence exists | **Applies:** [decision 15](#10-open-decisions) |
| 6 | One format for review records | The arch-skills assessment is the source; CALM decorators are an export | **Applies, simpler:** [decision 16](#10-open-decisions). The scripts that read the old format do not move |
| 7 | Designs that combine several patterns | One composite project pattern | **Applies:** [decision 17](#10-open-decisions) |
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
2. **OpenAI's plugin directory** ([guide](https://developers.openai.com/plugins/deploy/submission)): upload a ZIP, pass the checks and the review, then publish. It needs a verified individual or business identity. Each update is a new ZIP and a new review. An MCP server cannot currently be added later to a skills-only plugin ([decision 10](#10-open-decisions)).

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
2. Tell users to remove the old plugin first: both have skills named `arch-review`, `arch-orchestrator` and `arch-evaluate`.
3. Close or move open issues and TODO items.
4. Wait for the agreed time ([decision 7](#10-open-decisions)). Then delist `solution-architecture-skills`. People who installed it stop getting updates, and their copy may be removed.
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
| Text-only skills lose checks that the scripts did | [Decisions 3 and 4](#10-open-decisions); no computed scores or gates are claimed |
| Two sources of rules contradict each other | [Decision 5](#10-open-decisions); the 104 controls are the only outcome rules |
| A CALM file claims evidence that does not exist | [Decision 15](#10-open-decisions) |
| CALM moves past 1.4 | The release is named in each file and in `calm.md`; a new release is its own change |

## 10. Open decisions

"Blocks" names the first phase that needs the answer.

| # | Decision | Recommendation | Blocks |
| --- | --- | --- | --- |
| 1 | **Mapping study.** Add it and use its 8 decisions | **Done** on 2026-12-30 | - |
| 2 | **Entry points.** Three public skills with 33 specialists inside, or all 36 listed? | Three. It is what arch-skills ships today. No separate expert edition in version 1 | 1 |
| 3 | **`arch-evaluate` without scripts.** Its scores and readiness result are computed in Python. Keep it as a manual check, or leave it out? | Keep it. It reports missing evidence, but gives no score and never says "ready" | 3 |
| 4 | **Python helpers** for process records, review profiles and decision math. Drop them, or keep them as a separate optional tool? | Drop them from version 1. They stay in the archived repository; bring them back only if someone uses them | 3 |
| 5 | **The 42 review rules.** The study finds 7 the same as a control, 13 partly covered and 22 with no control. Merge, ship both, or leave out? | Do not ship the rule catalog. For the 7, use the control. Keep the method rules (how to write and review a design) as a short checklist in `arch-review`, after you review their wording. Decide on the partial rules and the new-control candidates after version 1 | 3 |
| 6 | **When to write CALM.** Always, on request, or by offer? | On request, or when the project already has CALM files. Otherwise offer it once at the end of a design | 5 |
| 7 | **Old listing.** How long do both plugins stay listed after Archtopia is accepted? | 30 days, then delist and archive | 8 |
| 8 | **Git history.** Copy the files and name the source commit, or import the full history? | Copy. The old repositories stay readable | 2 |
| 9 | **32 "awesome architecture" link lists.** Keep or drop? | Drop. They are community links, not evidence, and take 75 KB | 4 |
| 10 | **OpenAI's directory.** Submit there too, and under which identity? | Yes, but after the Claude listing; your individual identity | 7 |
| 11 | **npm package for the catalog.** Does any project use `calm-common` today? | If none does, plain files only. If one does, it stays on 0.2.0 until a package is really needed | 2 |
| 12 | **Address of a control in a CALM file.** `requirement-url` needs a stable target. Copy the used files into the user's project, or host them at archtopia.dev? | Copy into the project: it works offline and pins the version. Host them later. Phase 5 must fix the folder to run from: without `-p`, CALM CLI 1.78.0 looks for relative addresses from the current folder, not from the file | 5 |
| 13 | **archtopia.dev.** What is there at launch? | One page with install steps, the privacy policy and support. It must be up before the submission if the manifest links to it | 7 |
| 14 | **Meaning of P1, P2 and P3** (study 2). Binding, or a suggested order? The controls guide says not to go live with an applicable P2 control unverified; the skills say that the organization decides how strict a rule is | A suggested order. The user's own obligations and profile decide what is mandatory; the skills report an open P1 or P2 but do not block | 2 |
| 15 | **Controls in a CALM file before there is evidence** (study 5). `calm validate` rejects a control without an evidence reference (checked with 1.78.0), and a placeholder would pass and look like evidence | Leave such controls out of the CALM file. List the selected controls in the design document until evidence exists | 5 |
| 16 | **Review results** (study 6). The skills say `pass`, `fail`, `unknown`; the CALM decorator says `met`, `not-met`, `pending`. Which is the source? | The skills' words, in the Markdown review. Write a decorator only on request: pass to met, fail to not-met, unknown to pending. `not-applicable` needs a reason and a person who decided it | 3 |
| 17 | **Designs with several patterns** (study 7). Each pattern fixes its exact parts, so a combined design fails against any single one | Validate without a pattern by default. On request, write one composite project pattern, as arch-clam's guide recommends | 5 |
