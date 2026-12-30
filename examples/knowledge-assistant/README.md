# An assistant that has barely started

A company wants an assistant that answers from its handbooks. There are three short files and notes from one meeting.

- **Skill:** `architecture-design`
- **Specialists:** `arch-reverse`, `arch-ai`, `arch-compliance`, `arch-diagrams`
- **Catalog:** controls `security/knowledge-memory`, `security/model-safety`, `compliance`; patterns `ai`
- **Code:** `typescript`, barely started
- **In ArchTeller:** [`41-agent-c4-levels`](https://github.com/bassemZohdy/archteller/tree/main/examples/41-agent-c4-levels) opens an assistant of this kind level by level

## Ask

> A colleague began this assistant and then changed teams. What is the architecture so far, and how should we go on? notes.md is from our only meeting about it.

## A good answer

**What is there.** It is short, because there is little:

- A server that answers every question with "Not yet", and a function that cuts text files into pieces. Nothing calls that function.
- A description of a search that nobody has built. There is no model, no store and no sign-in.
- One thing is already fixed by the code and has to change: a piece knows neither the document that it comes from nor who may read it. Without both there are no sources and no protection.

**What it proposes,** apart from the first part and marked as a proposal:

- Who asks decides what is searched. The rights are checked for each piece at the moment of the question, not when the file is read in. The handbook about pay shows why.
- A stored answer may only go to people who may read all its sources. The idea of giving every answer again breaks that.
- Only approved documents in their current version are read in. Today everybody can put a file on the drive.
- Each answer names its sources. When nothing fits, the assistant says that it does not know.
- Text in a document is content and never an order to the assistant.
- All calls to the model go through one place, with a limit on money and a record. The model itself stays an open question, with what Legal needs to know.
- What the assistant remembers about a person is a decision for later. It needs a purpose, a limit in time and a way to delete it.
- The diagram shows built and proposed parts in different ways.
