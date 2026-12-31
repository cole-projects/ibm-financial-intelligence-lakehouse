# 12. Every IBM number has a note showing where it came from

**Date:** December 30, 2026
**Status:** Accepted

## Context

The IBM results table has one row per quarter, and each row holds many numbers. IBM reports some of them, like revenue. Others are calculated, like second-quarter operating cash flow, because IBM's second-quarter filing only gives the total for January to June. One "reported or calculated" label can't describe a whole row. REQ-11 also asks for every number to be traceable to its filing.

## Decision

Every number in IBM results has a note in a separate Gold table called Number details. Each note says:

- whether IBM reported the number or we calculated it
- the math, if we calculated it
- which filings it came from

An example with made-up numbers:

| Quarter | Number | How we got it | The math | Filings |
| --- | --- | --- | --- | --- |
| Q2 | Revenue | Reported | None needed | Q2 filing |
| Q2 | Operating cash flow | Calculated | $9B (January to June) - $4B (January to March) = $5B | Q1 and Q2 filings |

An analyst needs to see where a number came from and how we arrived at it. Without the math, a calculated number looks wrong when they compare it with IBM's filing.

## Alternatives

- **One label for the whole row.** This would be wrong for some of the numbers in it.
- **Extra columns beside every number in IBM results.** This would work, but the table would become very wide and hard to read.

## Consequences

- There is one more table to build, and it has to be updated whenever IBM results is.
- Much of this information can come from the Silver quarters table (Decision 5), which already labels each number and lists its filings.
