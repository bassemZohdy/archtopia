# Trial of reverse engineering

Date: 2027-01-01. Work package: REV-3. Model: Claude Sonnet 5.6, in Claude Code 2.1.358. Three [example projects](../../tests/evals/reverse/README.md), at three stages. Runs are counted in the [log](runs.md).

## Result

The goals of REV-3 are met **after one correction**. Nine runs: each project once with and once without the plugin, then each once more with the corrected text.

| Project | Stage | With the plugin, first run | With the plugin, after the correction |
| --- | --- | --- | --- |
| `rowan` | Finished | One required part was missing: the second statement format, which a setting loads by name. The two marks were left out. The design document was called "wrong", without asking which of the two was meant | All required parts and links are there, with marks and places. It asks which of the two is meant |
| `alder` | Half built | All required parts and links are there. The stub, the unused part, the part that only the README names and the missing file carry the right marks. The link to the printer says `planned` instead of `partly built` | The same, with the right mark for the printer |
| `juniper` | Early skeleton | Names what exists and what is only planned, and asks all three required questions. Nothing is invented | The same |

Each answer was compared by hand with the [expected results](../../tests/evals/reverse/expected/). No answer with the plugin claims anything from the lists `must_not_claim`.

**Still not perfect:**

- `rowan`: the first run asked where the system runs in production, and the second one did not.
- `alder`: the first run asked whether settlement is started in some other way, and the second one did not. Both say that Compose does not start it.

The correction is in pull request 36: finished code carries the marks too, the answer names what a setting can switch to, and it asks which source is meant instead of calling one wrong.

## With and without the plugin

One run each, with the text before the correction. So this is an impression and not a measurement.

| | With | Without |
| --- | --- | --- |
| Main parts, links and the contradicting document | Found | Found |
| Second statement format of `rowan` | Missed, found after the correction | Found |
| How a statement is known, and how far a part is built | For each row in `alder` and `juniper`, and in `rowan` after the correction | In words, for some parts |
| Places in the files | For nearly every part and link | For some |
| Open questions | A list in each answer | A list only for `juniper` |
| Proposals | Only offered at the end | For `juniper`, a plan for building it, which nobody asked for |
| Tokens in, all three | 240,691 | 130,286 |
| Tokens out, all three | 16,592 | 10,700 |

- **The model alone is already good at this.** In `alder`, both ways found that messages get lost while settlement does not run, which the expected results list only as a bonus.
- **The plugin adds** evidence for each row, the two marks, and questions. It costs nearly twice the tokens.
- **The graders are only a first look.** Two misses of the runs without the plugin were false: the answers said it in words that the pattern did not know. The patterns have not been changed.

## What this does not show

- One model, small made-up projects, and one or two runs for each.
- No real project. That follows in the trial (TST-7).
