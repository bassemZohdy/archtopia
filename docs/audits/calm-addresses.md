# Addresses in CALM files

Date: 2026-12-31. Work package: CAT-5 in the [TODO](../../TODO.md).

The question: which address of a requirement file does `calm validate` find, and from which folder does it have to run? The steps for users stand in [`calm.md`](../../plugins/archtopia/skills/architecture-design/catalog/calm.md).

**Answer:** run the CLI in the folder of the architecture, keep the copied files in a subfolder `calm/`, and write addresses from that folder, such as `calm/sec-004.requirement.json`.

## How it was tested

CALM CLI 1.78.0 and 1.78.2 on Linux, always with `--strict`. Both versions gave the same results. The project had this layout, with SEC-004 attached to one node of a valid architecture:

```text
shop/                                      project folder
  docs/architecture/                       folder of the architecture
    <name>.architecture.json
    calm/cache-aside.pattern.json
    calm/controls/sec-004.requirement.json
other/                                     a folder outside the project
```

Each row ran with a complete configuration, and again without its `evidence`. "Found" means exit code 0 for the first, and "must have required property 'evidence'" for the second. So the CLI really read the requirement.

## Results for a requirement

| Address in `requirement-url` | Run in the architecture folder | Run in the project folder | Run elsewhere |
| --- | --- | --- | --- |
| `calm/controls/…`, from the architecture | Found | Not found | Not found |
| `docs/architecture/calm/controls/…`, from the project folder | Not found | Found | Not found |
| Absolute path | Found | Found | Found |
| `file://` address | Refused | Refused | Refused |
| `https://raw.githubusercontent.com/…` | Refused: the host is not on the list of the CLI | Refused | Refused |

- The table is the same with and without `-p`.
- With `-p`, the CLI also looks in the folder of the pattern: `controls/sec-004.requirement.json` was found from another folder with the pattern, and not without it.
- An absolute path works everywhere, but only on one computer. So it is no use in a project that people share.

## What else was found

| Case | Result |
| --- | --- |
| Architecture made by `calm generate`, checked without `-p` | Stops: `$schema` holds the name of the pattern, and the CLI looks for that file. It passes once `$schema` is the address of the CALM schema |
| `$ref` to a standard in a pattern | Found from the folder of the pattern, not from the folder where the CLI runs |
| A standard that is not met, checked without a pattern | Passes. Only a pattern makes the CLI look at a standard |
| Flow inside the architecture, with an unknown relationship | Rejected |
| Flow or decorator in a file of its own, given with `-a` | Rejected, because it has no nodes and relationships. The CLI has no check for it |
| Node without a relationship, or an empty text | Rejected with `--strict` |
| Relationship of the type `options`, without a pattern | Stops with an internal error |
| One pattern made from PAT-012 and PAT-021, with a shared broker and a standard | Works. An architecture with the same parts in another order is rejected |

## The steps of the guide

The two JSON blocks of the guide were taken out of the file and used as they stand. The example passed, also after it was marked `validated`, and with the control attached. It failed when one evidence reference was missing, and when the CLI ran in the project folder.

## What is not proven

- Windows and macOS.
- Whether a model follows the guide. CAT-6 tests that.
- The handover to ArchTeller was not run. What the guide says about it comes from ArchTeller's own guide.
- A relationship of the type `options` checked with a pattern.
