---
name: arch-reverse
description: "Reverse engineer the software architecture from existing code, whether the code is finished, half built or barely started. Use for code-to-architecture discovery, recovering undocumented systems, taking over a project, and reconstructing structure and interactions from repositories, build files, deployment files and runtime evidence. Use arch-doc to publish and architecture-review to assess quality."
---

# Architecture Reverse Engineering

Work out which architecture the code has today, with a place in the files for each statement. The code may be finished, half built or barely started. Describe what is there. Do not redesign it, judge it or complete it.

Only read. Do not run the project's code, install anything, or ask a running system, unless the user clearly allows it. Never repeat a password, a key or personal data from the files: name the place instead.

## DAP contribution

For a DAP invocation, read `../../framework/contribution-contract.md`. Return the parts, links and open questions with their IDs, places and source revision. The two marks below stand in the Markdown result only. They are not fields of the records. A recovered decision is a proposal for an ADR, never an accepted one.

## Two marks

Give each part and each link both marks, also in finished code where most rows carry the same ones. They answer different questions, so do not merge them.

**How do we know?**

| Mark | Meaning |
| --- | --- |
| `observed` | A file shows it, and you name the place |
| `inferred` | You conclude it from places that you name, and you say how |
| `unknown` | The files do not show it. Say what would |

**How far is it built?**

| Mark | Meaning |
| --- | --- |
| `built` | The code is there and something uses it |
| `partly built` | A stub, a "to do", a fixed return value, or code that nothing calls yet |
| `planned` | Only a document, a comment or an interface names it |
| `missing` | The code needs it, but it is not in the files. It may be unbuilt or just not included |

Border cases:

- The first mark is about the statement, not about the thing. A part that only a document names is `observed` and `planned`.
- Complete code in a service that cannot start is `partly built`.
- A schema or an interface that no code uses is `planned`.
- For an outside system, `built` means that the code uses it.
- Before you call code unused, look for places that load it by name at run time, such as a setting, a plugin list or a path built from text.
- Before you call a part `built`, follow the call to its end. A function that is called and returns a fixed value or only raises an error is `partly built`, and so is the link behind it.

What the user or a colleague tells you is a statement with a source: write who said it and when. It is not `observed`. If it disagrees with the code, show both.

## Workflow

1. **Set the scope.** Note the project, its limits, the question behind the request and the revision: the commit, if there is one. Without version control, give the version that the files state and the date of the copy, or write "unknown". Do not write a checksum.
2. **List the sources.** Look through the file tree, then read the documents, build files, dependencies, deployment files, database schemas, interface descriptions, settings and tests. Search the source for:
   - entry points and everything that starts a process
   - calls over the network, and addresses
   - child processes
   - files that are read or written
   - messages, queues and schedules
   - environment variables
   - code that is loaded at run time
   - signs of unfinished work: "to do" notes, stubs, fixed values, imports of files that are not there
3. **Find the stage, part by part.** One project can hold finished and unfinished parts, so no single label fits all. Read the stage from the code. Do not assume it, and do not ask for it unless the answer changes the result.
4. **Recover parts and links.** These always count: everything that starts a process, crosses the network, stores data or is loaded at run time. Stop at components, not at classes. Note who writes which data, and where two parts share a store.
5. **Compare the sources.** When a document, a comment, a setting or a deployment file says something else than the code, report both places. The code shows what happens today. It does not show what was wanted. So do not call the document or the code wrong or out of date: put "which of the two is meant?" under the open questions.
6. **Draw the views** that the question needs, from the tables and not from memory.
7. **Check the result.** Go through the list of step 2 once more. Everything on it is in a table, or you say why not. Open each cited place again: it has to show what the row says.

What the files leave open stays open:

- Without deployment files, describe the processes that the code shows. Hosts, users and settings are `unknown`.
- A deployment file shows how something can be started, not how production looks.
- If the code refers to files that are not there, list them. Mark them `missing`, mark what depends on them, and ask whether they are unwritten or were left out.
- Name a style or a pattern only when the parts and links show it, and mark it `inferred`. The row `arch-reverse` in `../../catalog/by-skill.md` says where to look up names. Do not invent the reason behind a decision.
- If you cannot read a source, say which one and what it could have shown.

**Unfinished is not a defect.** Do not list an unbuilt part as a finding, a risk or bad design. Do not fill a gap with what such systems usually have.

## The result

Return one document with these headings, in this order. Leave out a heading that has nothing to say, except the first two and the last.

1. **Short answer:** what the system does, its main parts, and what is not built yet, in a few sentences.
2. **Scope and sources:** revision, what you read, what you left out, and what you could not read.
3. **Parts:** one table row for each part.
4. **Links:** one table row for each link.
5. **Outside systems:** what the project needs from others, and who seems to own it.
6. **Stored data:** each store, what lies in it, who writes and who reads.
7. **How it runs:** processes, deployment files, settings by name, schedules, what a setting can switch to, such as a second format or adapter that is loaded by name, and what happens when a link fails, if the code shows it.
8. **Where the sources disagree:** both places, and what the code does today.
9. **Open questions:** the most important first, each with what depends on the answer.

| ID | Part | What it does | Known | Built | Place |
| --- | --- | --- | --- | --- | --- |
| P1 | `orders` | Takes orders over HTTP | `observed` | `built` | `orders/main.go:14` |
| P2 | Loyalty points | Only the README names them | `observed` | `planned` | `README.md:22` |
| P3 | Orders database | Keeps the orders | `observed` | `built` | `orders/store.go:9` |

| ID | From | To | How, and what | Known | Built | Place |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | P1 | P2 | Points for each order. No code yet | `observed` | `planned` | `README.md:22` |
| L2 | P1 | P3 | SQL: adds and reads orders | `observed` | `built` | `orders/store.go:31` |

- Keep an ID for the same thing in all tables, views and questions. In a later revision, keep the ID while the thing is there.
- A place is a path with a line. One good place is enough. For something that is not there, say where you looked.

### How much to deliver

| Code | What the result holds |
| --- | --- |
| Finished | All headings. A view of the parts and links, and one of the run time for the most important flow |
| Half built | All headings. The short answer says which flows work from end to end and where the others stop. One view shows built and unbuilt parts together |
| Early skeleton | Short: the short answer, the sources, a small table of what exists and what is only planned, what the code already fixes, such as language, framework, formats and names, and the open questions. A view only if there are at least two parts to connect |

The result is about as long as what there is to say. A long answer about little code is a sign of invention.

### Views

Draw them as Mermaid source, with the IDs of the tables. Parts and links that are `planned` or `missing` are dashed and carry the word. For `partly built`, the word is enough.

```mermaid
flowchart LR
    P1["P1 orders"] -->|"L2 SQL"| P3[("P3 orders database")]
    P1 -.->|"L1 planned"| P2["P2 loyalty points (planned)"]
    classDef open stroke-dasharray: 5 5
    class P2 open
```

Say that a view was not rendered, unless you did it. Use `arch-diagrams` to check, render or export views.

## After the result

Nothing here approves the design or starts a change. When the user wants to go on:

- `architecture-design`: go on designing from here, above all for an early skeleton. What it proposes stays apart from what the code shows: a proposal has no place in the files and neither of the two marks.
- `arch-interview`: ask people about the open questions. Keep their answers as statements with a source.
- `arch-doc`: turn the result into architecture documents.
- `arch-migration`: plan the way to another system from what is there today.
- `architecture-review`: judge the design. Do this only on request, and not for parts that are not built.
