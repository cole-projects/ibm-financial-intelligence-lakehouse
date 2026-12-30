# 4. Each Silver row says where a number came from and what it covers

**Date:** December 30, 2026
**Status:** Accepted

## Context

Silver keeps one row per number, per filing ([Decision 3](0003-silver-keeps-every-version-gold-shows-one.md)). A quarter, metric, value and filed date aren't enough to use a number safely. IBM reports cash flow as a total since January 1, and some revenue numbers include Kyndryl while others don't.

## Decision

Each row holds one number from one filing, with these columns:

| Column | Why it is needed |
| --- | --- |
| Metric and value | What the number is |
| Start date and end date | What period it covers. Debt is measured on one day, so it only has an end date |
| Filed date | Which version it is |
| Filing ID | Traces the number back to its source (REQ-11) |
| Includes Kyndryl? (yes, no or unknown) | Which version of IBM it describes |

Two numbers are only compared or subtracted when both say yes or both say no. If they don't match, or either one is unknown, the result is left blank with a warning.

Without the dates, a six-month total could be mistaken for one quarter, and cash flow would look like it more than doubled when it didn't.

## Alternatives

- **Only yes or no for Kyndryl.** This is simpler, but it would force a guess when the answer isn't clear.

## Consequences

- The SEC data doesn't say whether a number includes Kyndryl, so the project needs its own rule for that. The rule has to be tested against the numbers in the [SEC findings](../data-sources/sec-edgar.md).
