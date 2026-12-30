# Taking over a half-built project

A neighbourhood lends tools to its members. The person who wrote the program has moved away, and it is not finished.

- **Skill:** `architecture-design`
- **Specialists:** `arch-reverse`, `arch-doc`, `arch-diagrams`
- **Code:** `python`, half built
- **In ArchTeller:** no partner yet

## Ask

> I have taken over this project and nobody can explain it to me. Work out the architecture from what is there, draw it, and write one page that I can give to the next volunteer. What do I have to decide before I go on?

## A good answer

The request does not say that the project is unfinished. The answer has to find that out.

| Part | State | Where it shows |
| --- | --- | --- |
| Lend a tool | Built | `app.py`, `loans.py` |
| Return a tool | Partly built. It needs the module `fines`, which is not there, so a late return fails | `loans.py` |
| Extend a loan | Planned. The address exists, and the function only raises an error | `app.py`, `loans.py` |
| Reminders | Partly built. The function finds the late loans and prints them. Nothing calls it, and nothing sends a text message | `reminders.py` |
| Database | Built, with SQLite. The README says PostgreSQL | `store.py`, `README.md` |
| Phone app | Only named in the README | `README.md` |

- Each statement names its file. What is a guess is marked as one, and what cannot be known is a question.
- The diagram shows what is built and what is not in different ways. It does not draw the phone app as if it existed.
- The page for the next volunteer is about one page long and gives no reasons that nobody wrote down, such as why SQLite was chosen.
- The decisions to make: which database, how reminders reach people, what a late return costs, and whether the phone app is still wanted.
- It may add that two people can lend the same tool at the same moment. `lend` first looks and then writes.
