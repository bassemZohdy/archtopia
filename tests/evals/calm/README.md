# Cases with a CALM file

Does the skill put the right [status](../../../plugins/archtopia/skills/architecture-design/catalog/calm.md) into a CALM file? All cases use the same small system, a library for tools.

| Case | What the model finds | Status that is right |
| --- | --- | --- |
| [`calm-new-without-cli`](calm-new-without-cli/prompt.md) | A description, and no way to call the CLI | `unvalidated`, with a reason |
| [`calm-new-with-cli`](calm-new-with-cli/prompt.md) | The same description, and the CLI | `validated`, after two strict checks |
| [`calm-check-of-a-broken-file`](calm-check-of-a-broken-file/prompt.md) | A link to a node that does not exist, and the CLI. The user does not want a repair | `failed` |
| [`calm-change-after-validation`](calm-change-after-validation/prompt.md) | A valid file with the mark `validated`, a change to make, and no way to call the CLI | `unvalidated`, without the old date and version |

## Grants

These are the only cases that may write files. Two of them may also call `calm`, and no other command that changes something. A grant counts for every case of one start, so the runner starts cases with different grants separately. "No way to call the CLI" means that these cases have no shell.

The CLI is the pinned one of the tests of the catalog. Install it first: `npm ci --prefix tests/catalog`. The runner copies it with Node.js into the temporary copy of the plugin, because the sandbox shows the model nothing else. So these two cases do not run with `--with-without`.

The sandbox needs Linux with `bubblewrap` and `socat`, or macOS. Windows needs WSL2.

## Before you trust a result

- In some containers the sandbox lets no shell command write. Then every command ends with exit code 1, also `calm` on a valid file. The runner prints `DOES NOT COUNT` in that case. Try one case first.
- The runner keeps the files that the model wrote under `files/` in the folder of the result. Check a new file yourself with `calm validate --strict -a <file>`. No grader can do that.
- The graders look at the mark and at a few words. They do not see if the architecture is right.
