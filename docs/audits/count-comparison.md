# The model's count compared with the tool

Date: 2027-01-01. Work package: TST-5. Model: Claude Sonnet 5.6, in Claude Code 2.1.358, with the plugin only, one run.

## Result

**No difference.** `architecture-readiness` counted the same as the optional tool in all twelve lines.

| Line | Tool | Model |
| --- | --- | --- |
| Requirements quality | 35 of 39 | 35 of 39 |
| Decision coverage | 17 of 29 | 17 of 29 |
| Documents | 56 of 60 | 56 of 60 |
| Forward traceability | 2 of 3 | 2 of 3 |
| Backward traceability | 2 of 3 | 2 of 3 |
| Overall score | 76.2 | 76.2 |
| Gates not met | Convergence, traceability, decisions, documents | The same |
| Gates met, of those asked for | Reviews, freshness | The same |

It also handled what is easy to get wrong: a decision that is missing adds ten failed checks, one accepted exclusion leaves the count, and unknown checks stay in it. It put the label "counted by the model, not computed" at the result.

## The example

The case [`readiness-whole-count`](../../tests/evals/readiness/readiness-whole-count/prompt.md) is a made-up project of three requirements. Every check in it has been judged already, so only the counting is compared. A test keeps the expected values equal to what the tool says: `tests/evaluate/test_count_case.py`.

The example keeps its checksums. Without them the tool counts the checks as unknown, because it cannot see that they belong to this revision. The skill goes by the revision number and says that it did not verify any checksum. That difference is wanted.

## What this does not show

- One run on a small project. Large ones have more to count, and then the skill may stop without an overall score.
- Whether the model judges the single checks as a person would. That is not counting.
