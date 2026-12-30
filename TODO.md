# TODO

Tasks for the [plan](docs/plans/PLAN.md). **Only phase 0 may start now.** The rest waits until Bassem says that the plan is final.

## Phase 0: finish the plan

- [x] Add the [mapping study](docs/studies/arch-skills-arch-clam-mapping-2026-12-30.md) and use its 8 decisions in section 6 (decision 1)
- [x] Record Bassem's answers to decisions 2 to 5, and apply the suggested options for 6 to 17
- [x] Rename the three skills after their tasks (decision 18)
- [x] Review the plan in rounds against the [lessons from the old repositories](docs/studies/lessons-from-old-repositories.md)
- [ ] **Bassem:** confirm the plan; then set it to "Final"

## Phase 1: skeleton

- [ ] Add LICENSE, PRIVACY, SECURITY, CONTRIBUTING, CHANGELOG, AGENTS and `.gitignore`
- [ ] Add both marketplace files, both `plugin.json` files with the listing links, the plugin README and the icon
- [ ] Test with three placeholder skills that one skill can read a file of another: Claude Code, Codex, `npx skills add`
- [ ] **Bassem:** the same test in Claude chat and Cowork
- [ ] Add CI for the checklist rules: file count and size, names, symlinks, UTF-8, LF, front matter, paths, install commands, secrets
- [ ] Run CI on Linux and Windows, and prove each check with a deliberate fault
- [ ] Pin GitHub Actions to commit SHAs
- [ ] Pass `claude plugin validate`

## Phase 2: catalog

- [ ] Import controls, patterns, standards and decorators from a pinned arch-clam commit
- [ ] Move the catalog checks, port the JavaScript test to Python, and confirm that they pass as they do in arch-clam
- [ ] Move the pattern guidance from the Markdown table into a JSON file
- [ ] Generate the main index and the group indexes; check for stale and oversized files
- [ ] Write `calm.md` and `by-skill.md`
- [ ] Mark controls without an outside source as "own rule"
- [ ] Prepare a test branch with the catalog and the old skills in the new layout, without scripts, at full size
- [ ] **Bassem:** run **Validate** on it in the Claude portal, without submitting: name free, size accepted

## Phase 3: core skills

- [ ] Move `arch-orchestrator` to `architecture-design`, `arch-review` to `architecture-review`, and the framework, from a pinned arch-skills commit; update every text that uses the old names
- [ ] Rewrite `arch-evaluate` as `architecture-readiness`, a complete written procedure (section 3 of the plan)
- [ ] Replace every other step that needs a script with written instructions
- [ ] Move the optional evaluation and decision math tools to `tools/`; compare a model's count with the tool on the same example
- [ ] Put the counting rules into `SKILL.md`; pass the calibrated evaluation cases
- [ ] Write the review rules without scripts (section 3 of the plan)
- [ ] Write the three descriptions from the tested wording, and test them
- [ ] List the specialists with their paths near the top of each entry point
- [ ] Add catalog steps, and what to say when the library is missing
- [ ] Add the 17 method rules to `architecture-review` as a checklist (decision 5)
- [ ] **Bassem:** review the wording of that checklist, RULE-018 first
- [ ] Move the structure, link and diagram checks, and the test cases that were really run

## Phase 4: specialists

- [ ] Security and data: security, compliance, governance, ai, data, ddd
- [ ] Integration and runtime: api, integration, event, microservices, resilience, observability, perf, cloud
- [ ] Delivery and quality: devops, test, fitness, features, metrics, cost, migration, refactoring, frontend, accessibility, usability
- [ ] Design and discovery: patterns, principles, antipatterns, decision, doc, diagrams, interview, reverse
- [ ] Apply the ten proposals of the `arch-reverse` trial
- [ ] Word install and build commands generically; save diagram templates as `.txt`

## Phase 5: CALM output

- [ ] Write the steps for writing, marking and validating a CALM file
- [ ] Test the four cases: no CLI, valid file, broken file, file edited after validation
- [ ] Test how control addresses resolve, with and without a pattern (decision 12)
- [ ] Add the handover to ArchTeller and the Mermaid fallback

## Phase 6: trial

- [ ] Carry over changes made in the old repositories since the pinned commits
- [ ] Recheck dated facts and source links
- [ ] **Bassem:** name a real system for the trial, somebody who can judge the answers, and a cost limit
- [ ] Commit the cases and expected results, then run `claude plugin eval` with and without the plugin, on two models
- [ ] Run a smaller set by hand in Codex
- [ ] Fix or leave out what makes answers worse
- [ ] Test which skill Codex picks when it sees only names (decision 18)
- [ ] Test on a machine without Python and Node
- [ ] **Bassem:** approve the release

## Phase 7: publish

- [ ] Put up the page at archtopia.dev: install steps, privacy policy, support
- [ ] Test installs from the tag: Claude Code, Codex and `npx skills add`
- [ ] **Bassem:** submit to the Claude directory, following the release tag, scheduled check only, with automatic publishing off
- [ ] **Bassem:** submit to OpenAI's directory after the Claude listing

## Phase 8: retire the old repositories

- [ ] Add the note to arch-skills and arch-clam
- [ ] Move or close their open items
- [ ] **Bassem:** delist `solution-architecture-skills` 30 days after acceptance
- [ ] **Bassem:** archive both repositories
