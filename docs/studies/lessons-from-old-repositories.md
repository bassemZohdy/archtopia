# Lessons from the old repositories

- **Date:** 2026-12-30
- **Read:** the full Git history, changelogs, audits and open tasks of arch-skills (172 commits, `2a62d93`), arch-clam (12 commits, `26e9e0e`) and ArchTeller (`6e1d5e6`). The discussions in their pull requests were not read: this session has no access to them.
- **Also read on that date:** the Claude directory's [checklist](https://claude.com/docs/plugins/pre-submission-checklist.md), [submission guide](https://claude.com/docs/plugins/submit.md) and [policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy), and the guide to [plugin evals](https://code.claude.com/docs/en/plugin-evals.md).

"Plan" names the section of the [plan](../plans/PLAN.md) that uses the lesson.

## The Claude directory

| # | What happened | Lesson | Plan |
| --- | --- | --- | --- |
| 1 | Later versions of both live plugins were refused, even when only the version number changed. Versions of ArchTeller had passed validation and the security scan before an automated policy review refused them | A green **Validate** is not an acceptance. The first accepted version may stay for a long time | 7 |
| 2 | Improvements were held back because the live text was frozen: the better skill descriptions (plugin 0.5.1 and 0.5.2) and ten wording proposals for `arch-reverse` never reached the directory | Put every known improvement into the first version. Keep a second channel for updates: the repository's own marketplace | 3, 7 |
| 3 | A text check read package-manager examples as install steps. Two rewording commits followed on 2026-12-14 | Reword such examples during the move. Never reword to hide something that the plugin really does | 3, 7 |
| 4 | The edition was cut to 408 KiB, without the specialists' reference files, because of a cap of 500 KiB of text. Today's checklist names no such cap | Full size is a risk that **Validate** may not show. Have the smaller version ready | 2 |
| 5 | `.drawio` templates were rejected; all diagram templates became `.txt`. An icon was refused on 2026-12-12 and shipped again on 2026-12-15 | Ship templates as `.txt`. Take the icon rules from the current checklist, not from memory | 3, 7 |
| 6 | Every push to the followed branch was scanned as a new version. A newer version closed open appeals | Follow a tag. No new version while an appeal is open | 7 |
| 7 | ArchTeller has no `.gitattributes`, because the directory stops validating a repository whose attributes rewrite file contents. arch-skills has one that sets line endings, and was listed with it | Do without one, and check line endings in CI | 2, 7 |

## Which skill the model picks

| # | What happened | Lesson | Plan |
| --- | --- | --- | --- |
| 8 | With the old descriptions, 10 of 36 plain requests reached the right skill; with single tasks named, 24 of 36. For `arch-review`, one added sentence raised it from 8 to 19 of 42 | The description decides. Start from the tested wording | 3 |
| 9 | The small model used `arch-review` for none of 14 plain requests, with either description | Some requests will not reach a skill. Show users how to call one by name | 3, 6 |
| 10 | The old test requests used the words of the descriptions and passed 18 of 18. They could not show the gap | Test with requests in a user's own words, written before the wording is tuned | 3 |
| 11 | Two of three runs first looked for a bundled specialist as a separate skill, because its location stood in another section | Put the list of specialists with their paths near the top of each entry point | 2 |

## Instructions that a model can follow

| # | What happened | Lesson | Plan |
| --- | --- | --- | --- |
| 12 | `arch-evaluate` answered 33 of 42 scoring cases correctly while some rules stood only in references or code, and 42 of 42 once they were in `SKILL.md` | Counting rules belong in `SKILL.md` itself. The calibrated cases (52, less those about script exit codes) are the acceptance test for the version without scripts | 3 |
| 13 | In reviews, models mixed up `fail` and `unknown`, missed expired exceptions, and kept answers whose evidence was gone. Written rules fixed most of it | Take those rules over, although the review scripts stay behind | 3 |
| 14 | 21 of the 42 review rules rest only on the repository's own notes, and nobody has reviewed the wording. Among the 17 method rules it is 8, and RULE-018 confused two trial runs | Review RULE-018 and those 8 first | 3, 10 |
| 15 | Three trial runs of `arch-reverse` each made up their own layout for the result | Apply the ten proposals of that trial during the move | 3 |

## Tests and evidence

| # | What happened | Lesson | Plan |
| --- | --- | --- | --- |
| 16 | 347 scenarios were written, but no quality baseline was ever recorded. The model step of the source audit never ran | Move only tests that will run. Use the host's own eval command instead of a home-made runner | 3 |
| 17 | The suite passed while 256 links were dead, and again while seven defects were open | Each check must be seen to fail on a deliberate fault | 9 |
| 18 | No trial compared a full answer with and without a skill on a real system. On a service of six files, the answer without a skill was as good | The trial needs a system of real size and somebody who knows it | 3 |
| 19 | One series of trials was distorted by the personal instructions of the person who ran it | Run in isolation. Write down requests and expected results first | 3 |

## Upkeep

| # | What happened | Lesson | Plan |
| --- | --- | --- | --- |
| 20 | Generated copies needed five fixes for line endings and sort order on 2026-11-24, blocked a dependency update, and grew the plugin from 2.6 to 3.3 MB | One source, no copies, no file hashes. CI on Windows and Linux | 2, 9 |
| 21 | 255 links to one community site died when it changed its addresses | Dropping those lists was right. Check the other links on a schedule, and treat a blocked address as unknown, not dead | 9 |
| 22 | Facts went out of date within weeks: retired products, new editions of standards, moved legal dates | Recheck dated facts right before the submission, because later fixes may not get through | 3 |
| 23 | A process with schemas, a resolver and an executor was built in arch-skills: about 6,000 lines of Python in all. "No application uses it yet" | No new schema, tool or record type before somebody needs it | 9 |
| 24 | Counts in documents went stale and needed tests of their own | Do not write down counts that nothing checks | 9 |
| 25 | 42 of the 104 controls name no outside source | Say so in a finding, or add a source | 4 |

## Review rounds of the plan and its tasks

| Round | Question | Main changes |
| --- | --- | --- |
| 1 | Which lessons does the plan miss? | Skill descriptions; improvements waiting since the live text froze; review and counting rules; a real trial; a smaller version in reserve; the own marketplace for updates; a corrected size (1.2 MB, not 1 MB) |
| 2 | Does the changed plan contradict itself or the sources? | Script cases dropped from the evaluation tests; new expected results for the review examples; the readiness skill promises no verdict; the old listing stays untouched; one version number; specialists keep their names |
| 3 | What could still break the whole layout? | The path between two skills is tested in every host in stage 1, before anything moves |
| 4 | Does the plan match the files that have to move? | Hashes that only a script can compute are replaced by revisions; three framework files stay behind; the pointers to the "package root", which will not exist, become fixed paths |
| 5 | What stops several sessions from working at once? | A scripted move first, then edits in separate folders; shared files have one owner; one pilot specialist before the other 32 |
| 6 | What waits for people, accounts or the outside world? | The portal checks the name in stage 1, before the move; the cost limit comes before the first model run; the page, the real system and OpenAI's identity check start early |

The tasks in [TODO.md](../../TODO.md) then went through five rounds. A script read the file and tested the lanes:

| Round | Question | Main changes |
| --- | --- | --- |
| 1 | Is each package one pull request with a clear end? | 42 packages in 7 lanes, each with its files and an exit check, and 14 steps for Bassem |
| 2 | Do packages that can run together share a file? | One clash found and removed: the last content update now waits for the descriptions |
| 3 | Are the dependencies right and complete? | Model runs could start without a cost limit, and the content could be frozen before Bassem had read the checklist. Both fixed; four needless dependencies removed |
| 4 | Is the longest chain as short as it can be? | `by-skill.md` no longer waits for the indexes: 15 steps instead of 16 to the submission. The specialists are split into seven even packages after the pilot |
| 5 | Is anything missing or listed twice? | All 33 specialists appear exactly once; every plan decision that needs work has a package; no circular dependency |
