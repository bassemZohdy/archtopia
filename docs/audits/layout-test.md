# Layout test of the placeholder plugin

Date: 2026-12-30. Work package: PKG-3 in the [TODO](../../TODO.md).

The question: can `architecture-review` and `architecture-readiness` read the shared files inside `architecture-design`, through paths such as `../architecture-design/catalog/index.md`?

**Yes in Claude Code,** for the plugin and for an install by `npx skills add`. Both were shown with a model, see [Read by a model](#read-by-a-model). Claude chat, Cowork and Codex are still open, see [What is not proven](#what-is-not-proven).

## Result

| Host or installer | Installs | All files present | Relative paths resolve | Read by a model |
| --- | --- | --- | --- | --- |
| Claude Code, plugin from GitHub | Yes | Yes | Yes | Not run yet |
| Claude Code, plugin from a local folder | Yes | Yes | Yes | **Yes**, 3 of 3 runs |
| `npx skills add`, all three skills, for Claude Code | Yes | Yes | Yes | **Yes**, 1 of 1 run, all 11 files |
| `npx skills add`, all three skills, for Codex | Yes | Yes | Yes | Not run yet |
| `npx skills add`, only `architecture-review` | Yes, without a warning | No, the library is missing | No | Not run yet |
| Codex, plugin from GitHub | Yes, without signing in | Yes | Yes | Not run yet |
| Codex, plugin from a local folder | Yes, without signing in | Yes | Yes | Not run yet |
| Claude chat and Cowork | Not tested | Not tested | Not tested | Not run yet |

- Nothing found here asks for a change of the layout in the plan.
- `npx skills add` finds the three skills without a folder address.
- On the day of the test, `main` did not hold the plugin yet. So the install commands of the plugin README, which use the default branch, **failed**. The same commands worked with the branch of the placeholder plugin. **Repeated after the merge, the same day:** the marketplace commands for Claude Code and Codex, and `npx skills add bassemZohdy/archtopia`, install all three skills from `main`.

## What was tested

| Part | Version |
| --- | --- |
| Plugin | 0.1.0, commit `d47317614202d07f1c01a0aac955498a50423b6b`, branch `claude/pkg-2-placeholder-plugin` |
| Claude Code | 2.1.358 |
| `skills` from npm | 1.13.1 |
| Codex CLI, `@openai/codex` from npm | 0.180.0 |
| Node, npm | 22.24.0, 10.9.9 |
| System | Ubuntu 24.04. Windows and macOS were not tested |

Each case started with a new, empty home folder. Every command below ended with exit code 0 unless the text says otherwise.

"Paths resolve" means: for each of the three skills, the check took the 11 paths from the installed `SKILL.md`, opened them from the folder of that file, and compared the marker with the one in the repository. It did so in three ways, because they can differ when a skill folder is a symlink:

1. open the path as given;
2. remove the `..` from the path as text, then open it;
3. follow the symlink of the skill folder first, then apply the path.

Where the table says "Yes", all 11 paths gave the right marker in all three ways, for all three skills. The installed files were also compared with the repository by `diff -r`, and they are the same.

## Claude Code

| Command | Result |
| --- | --- |
| `claude plugin marketplace add <repository>`, then `claude plugin install archtopia@archtopia` | Works |
| `claude plugin install archtopia --marketplace <repository>` | Works |
| `claude plugin install archtopia --marketplace "bassemZohdy/archtopia#<branch>"` | Works |
| The same with `@<branch>` in place of `#<branch>` | Works |
| The same with `https://github.com/bassemZohdy/archtopia.git#<branch>` | Works |
| `claude plugin marketplace add "bassemZohdy/archtopia#<branch>"`, then `claude plugin install archtopia@archtopia` | Works |
| `claude plugin install archtopia --marketplace bassemZohdy/archtopia` | **Fails** until the plugin is on `main`, exit code 1 |

The output of the last one:

```text
✘ Failed to add marketplace: Marketplace file not found at <temp>/.claude/plugins/marketplaces/bassemZohdy-archtopia/.claude-plugin/marketplace.json
```

The README shows this command in its form inside the app, `/plugin install ...`. Only the form for the command line was tested.

The installed copy keeps the three skill folders side by side. It has no symlinks:

```text
<temp>/.claude/plugins/cache/archtopia/archtopia/0.1.0/
├── .claude-plugin/  .codex-plugin/  README.md  LICENSE
└── skills/
    ├── architecture-design/
    │   ├── SKILL.md
    │   └── assets/  catalog/  framework/  references/  specialists/
    ├── architecture-readiness/SKILL.md
    └── architecture-review/SKILL.md
```

- `claude plugin details archtopia` lists three skills, and no agents, hooks or servers. The file `instructions.md` of the specialist is not listed as a skill, as planned.
- With a local folder as the marketplace, `claude plugin list` says "Read from" and names the folder of the repository, although a copy exists as well. So use the GitHub form to test what users get.

## `npx skills add`

| Case | Source | Result |
| --- | --- | --- |
| a | `<repository>`, a local folder | Finds and installs three skills |
| b | `"bassemZohdy/archtopia#<branch>"`, no folder address | Finds and installs three skills |
| b | `bassemZohdy/archtopia`, default branch | **Fails** until the plugin is on `main`: "No skills found", exit code 1 |
| c | `https://github.com/bassemZohdy/archtopia/tree/claude/pkg-2-placeholder-plugin/plugins/archtopia/skills` | **Fails**, exit code 1, because of the slash in the branch name |
| c | The same address with the branch written as `claude%2Fpkg-2-placeholder-plugin` | Finds and installs three skills |
| d | Case b with `--skill architecture-review` | Installs this skill alone, exit code 0, without a warning |
| d | The full address of the folder `architecture-review` | The same as the line above |

The installs were run with `-a claude-code codex --yes`. The failure in case c is explained by the tool itself:

```text
fatal: Remote branch claude not found in upstream origin
Only the first path segment after /tree/ was treated as the Git ref. If the branch or tag name contains slashes, write each one as %2F, for example /tree/feature%2Flogin.
```

A branch or tag without a slash does not have this problem. **Tested on 2026-12-31** with the same version of `skills`: `https://github.com/bassemZohdy/archtopia/tree/main/plugins/archtopia/skills` installs all three skills, and the files are the same as in the repository.

### What lands on disk

Whole skill folders are copied, with `specialists/`, `catalog/` and the JSON files:

```text
<project>/
├── .agents/skills/
│   ├── architecture-design/        SKILL.md and all its folders
│   ├── architecture-readiness/SKILL.md
│   └── architecture-review/SKILL.md
├── .claude/skills/
│   ├── architecture-design     ->  ../../.agents/skills/architecture-design
│   ├── architecture-readiness  ->  ../../.agents/skills/architecture-readiness
│   └── architecture-review     ->  ../../.agents/skills/architecture-review
└── skills-lock.json
```

| Options | Codex reads from | Claude Code reads from |
| --- | --- | --- |
| `-a claude-code codex` | Files in `.agents/skills` | Symlinks in `.claude/skills` |
| `-a claude-code codex --copy` | Files in `.agents/skills` | Files in `.claude/skills` |
| `-a claude-code` | Not installed | Files in `.claude/skills`, no symlinks |
| `-a codex` | Files in `.agents/skills` | Not installed |
| `-g -a claude-code codex` | Files in `~/.agents/skills` | Symlinks in `~/.claude/skills` |

The paths resolve in each of these cases. With symlinks it works because the skill folders are neighbors on both sides of the link.

### One skill alone

With only `architecture-review` installed, none of the 11 paths resolves: "No such file or directory". The installer gives no hint that something is missing. So the sentence in `SKILL.md` that tells the user to install all three skills is needed, and it is the only warning that the user gets. Whether a model follows it is not tested.

### How the skills are found

- A copy of the repository without the two marketplace files gave the same three skills. So the tool does not need them to find the skills.
- A copy with an extra `SKILL.md` in the repository root gave only that one skill. The rule in the plan to keep a `SKILL.md` out of the root is right.

## Codex

Nothing here needed an account. `codex login status` said "Not logged in", with exit code 1.

| Command | Result |
| --- | --- |
| `codex plugin marketplace add <repository>` | Works |
| `codex plugin marketplace add bassemZohdy/archtopia --ref <branch>` | Works |
| `codex plugin marketplace add bassemZohdy/archtopia@<branch>` | Works |
| `codex plugin add archtopia@archtopia` | Works, after the marketplace was added |
| `codex plugin marketplace add bassemZohdy/archtopia` | **Fails** until the plugin is on `main`, exit code 1: "marketplace root does not contain a supported manifest" |

The command to install is `codex plugin add`. There is no `codex plugin install`. The README of the plugin shows the two commands that work.

The installed copy is in `<temp>/.codex/plugins/cache/archtopia/archtopia/0.1.0/`. It has the same tree as in Claude Code, and no symlinks.

`codex debug prompt-input` prints what Codex would send to a model, without sending it. It showed:

- Codex lists the three skills, from the plugin and also from a project set up with `npx skills add`. From the plugin they are called `archtopia:architecture-design` and so on.
- Codex tells the model: "Resolve relative paths against the directory containing a filesystem-backed `SKILL.md`." This is the behavior that the layout needs.
- **The list holds only names and paths, no descriptions.** This is a default of this version: `codex features list` shows `omit_skill_descriptions` as true. With `--disable omit_skill_descriptions` the descriptions appear. It confirms the reason given for decision 18 in the [plan](../plans/PLAN.md#10-decisions).

It stops at the first request to a model. That needs an account.

## Read by a model

Claude Sonnet 5.6 in Claude Code 2.1.358 on Linux, the same day.

| Installation | Request | Result |
| --- | --- | --- |
| Plugin from a local folder, in `claude plugin eval` | The three [smoke cases](../../tests/evals/choice/README.md) | `architecture-review` and `architecture-readiness` each quoted a file of `architecture-design` |
| `npx skills add bassemZohdy/archtopia`, `skills` 1.13.1, in an empty project | "Use the architecture-review skill and run its layout test." | All 11 files read, all 11 markers right |

- In the second case only the project's skills were loaded, and only the tools `Skill` and `Read` were available.
- Nothing asked for a permission, and none was refused.
- The markers stand only in the files themselves. The model opened each file by its path beside the skill.
- The tokens are in the [usage trial](usage-trial.md).

## What is not proven

- **That a model reads the files in other apps.** Correct paths on disk are not enough. An app can refuse to read outside the folder of the skill, ask for permission, or not tell the model where the skill is.
- **Other models.** Only one was tested.
- **Claude chat and Cowork.** They load plugins in their own way, and nothing here says anything about them.
- **Windows and macOS.** Symlinks can behave differently on Windows.
- **The size of the full plugin.** The placeholder holds only one file or a few at each depth.

### Still to do

**Claude chat, Cowork and a signed-in Codex** (OWN-3, for Bassem). How to install it there stands in the [TODO](../../TODO.md#for-bassem). In each app, start a new session and ask: "Use the architecture-review skill and run its layout test." Compare the answer with the marker words in the repository.

A test passes when the skill returns the right marker for all 11 files. If it reports a file that it could not read, note the number of the file and the reason that it gave.

## Repeat the check on disk

The test used the branch `claude/pkg-2-placeholder-plugin`. It is merged and may be deleted, so the commands below use `main`. `<repository>` is a clone of it, and `<temp>` is a new, empty folder outside of it.

1. Point all settings to the empty folder, so that your own setup stays as it is:

   ```bash
   export HOME=<temp> CLAUDE_CONFIG_DIR=<temp>/.claude CODEX_HOME=<temp>/.codex
   export XDG_CONFIG_HOME=<temp>/.config XDG_CACHE_HOME=<temp>/.cache
   export XDG_DATA_HOME=<temp>/.local/share XDG_STATE_HOME=<temp>/.local/state
   export npm_config_cache=<temp>/npm-cache DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
   mkdir -p <temp>/.claude <temp>/.codex <temp>/project <temp>/codex
   ```

2. Install in one of these ways. Use a new `<temp>` for each:

   ```bash
   # Claude Code
   claude plugin install archtopia --marketplace bassemZohdy/archtopia

   # skills.sh, from inside <temp>/project; add --list to see the skills without installing
   npx --yes skills@1.13.1 add bassemZohdy/archtopia -a claude-code codex --yes

   # Codex
   npm install --prefix <temp>/codex @openai/codex@0.180.0
   <temp>/codex/node_modules/.bin/codex plugin marketplace add bassemZohdy/archtopia
   <temp>/codex/node_modules/.bin/codex plugin add archtopia@archtopia
   ```

3. Save this script as `<temp>/check.py`:

   ```python
   import os, re, sys

   source, installed = sys.argv[1:3]
   marker = re.compile(r"LAYOUT-TEST: ([a-z]+-[a-z]+)")

   def read(path):
       try:
           with open(path, encoding="utf-8") as file:
               return marker.search(file.read()).group(1)
       except OSError as error:
           return error.strerror

   for skill in ("architecture-design", "architecture-review", "architecture-readiness"):
       folder = os.path.join(installed, skill)
       if not os.path.exists(os.path.join(folder, "SKILL.md")):
           print(skill, "is not installed")
           continue
       with open(os.path.join(folder, "SKILL.md"), encoding="utf-8") as file:
           paths = re.findall(r"^\d+\. `([^`]+)`", file.read(), re.M)
       right = [0, 0, 0]
       for path in paths:
           expected = read(os.path.normpath(os.path.join(source, skill, path)))
           ways = (
               folder + "/" + path,
               os.path.normpath(folder + "/" + path),
               os.path.normpath(os.path.realpath(folder) + "/" + path),
           )
           for number, way in enumerate(ways):
               right[number] += read(way) == expected
       print(skill, "symlink:", os.path.islink(folder), "paths:", len(paths), "right:", right)
   ```

4. Run it on the folder that holds the installed skills:

   ```bash
   python3 <temp>/check.py <repository>/plugins/archtopia/skills <installed skills folder>
   ```

   | Installed with | Installed skills folder |
   | --- | --- |
   | Claude Code | `<temp>/.claude/plugins/cache/archtopia/archtopia/0.1.0/skills` |
   | `npx skills add` | `<temp>/project/.claude/skills` and `<temp>/project/.agents/skills` |
   | Codex | `<temp>/.codex/plugins/cache/archtopia/archtopia/0.1.0/skills` |

   A good result is `right: [11, 11, 11]` for each of the three skills.
