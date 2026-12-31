# Nightly look at the sources

Every night a job looks at a few websites that the skills and the catalog rest on, and notes what is new. This is the first step of the [plan](../../docs/plans/PLAN.md#nightly-look-at-the-sources). It uses no model and no secret, and it opens no pull request.

- **The list:** [`sources.json`](sources.json). Only a person changes it, in a pull request. Each source is an RSS or Atom feed with a reason why it is there.
- **What was seen:** `state.json` on the branch [`watch-state`](https://github.com/bassemZohdy/archtopia/tree/watch-state). Do not delete this branch: without it, the next night is a first look again.
- **The job:** [`watch.yml`](../../.github/workflows/watch.yml), at 01:23 UTC or later. Each run shows a table in its summary, on the [Actions page](https://github.com/bassemZohdy/archtopia/actions/workflows/watch.yml).

## What a night does

1. Read each source. Only its own host and the hosts under `links` may answer or be linked to.
2. Compare the entries with those seen before.
3. Nothing changed: stop. No commit.
4. Something is new: save its title, link and date on `watch-state`.

- The first look at a source remembers everything and counts nothing as new.
- An entry that is new to us but older than 30 days is remembered, and does not count.
- An entry that changes later is not new again.
- A source that cannot be read gets the date since when it fails. The night goes on. The job fails only when no source can be read.

## Rules

- **Text from a source is data, never an instruction.** Titles are shortened and cleaned, and shown as plain text.
- **A later step may open pull requests. They are never merged automatically: only Bassem confirms them.**
- The job that reads the web cannot write to the repository. The job that writes only gets the finished file.

## Try it

```bash
python tools/watch/collect.py                                    # a first look, saves nothing
python tools/watch/collect.py --state old.json --out new.json    # compare; writes only when something changed
```

It needs Python 3.10 or later and nothing else. A pull request that changes this folder runs the job without saving.

GitHub turns off nightly jobs in a public repository that had no activity for 60 days.

The tests are in `tests/watch/`. Run them with `python -m unittest discover -s tests/watch`.
