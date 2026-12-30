# Baseline of the garage, version 4

Counted on 9 November 2026.

| Dimension | Weight | Passed | Counted |
| --- | --- | --- | --- |
| Requirements | 0.2 | 18 | 20 |
| Decisions | 0.2 | 45 | 50 |
| Documents | 0.2 | 16 | 20 |
| Tracing, requirements with a complete chain | 0.4 | 8 | 10 |
| Tracing, parts of the design with a reason | same weight, the lower share counts | 9 | 12 |

| Review | By | Result | For version | Date |
| --- | --- | --- | --- | --- |
| Security | Omar | Approved | 4 | 10 November 2026 |
| Privacy | Lea | Approved | 4 | 10 November 2026 |

One exception: GAR-4 says that visits older than twelve months are deleted every month. Nobody has built that yet, see `exception.decorator.json`.

After that, on 2 December, we put the letter from the city into the requirements as R-11. That is version 5.
