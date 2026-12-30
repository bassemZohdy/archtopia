# Decision: message broker for the new warehouse system

Status: proposed. Recommendation: **Quill**.

## What every option must fulfil

- M1: Messages are stored in the EU only.
- M2: A message is kept for at least seven days.

| Option | M1 | M2 |
| --- | --- | --- |
| Cloud queue: the queue service of our cloud provider | Yes, Frankfurt | Yes, 14 days |
| Quill: a hosted broker | One region today, in Ohio. Frankfurt is announced for next year | Yes, 30 days |
| Own broker: we run it on our servers | Yes, own data centre | Yes, as we like |

## Scores, from 0 to 5

| Criterion | Weight | Cloud queue | Quill | Own broker |
| --- | --- | --- | --- | --- |
| Cost over three years | 30 | 3 | 4 | 4 |
| Effort to run it | 30 | 4 | 5 | 1 |
| Throughput | 25 | 3 | 4 | 4 |
| What the team knows | 20 | 4 | 3 | 2 |
| **Total** | **100** | **3.65** | **4.30** | **2.90** |

Quill has the highest total, so we choose it.
