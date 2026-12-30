# 3. Silver keeps every version of a number, and Gold shows the one the question needs

**Date:** December 30, 2026
**Status:** Accepted

## Context

IBM sometimes changes numbers it already reported. After the Kyndryl spin-off, it restated earlier revenue without Kyndryl. The project has to keep every reported version (REQ-3), use the original numbers for stock moves around earnings (REQ-4), and trace every number to its filing (REQ-11).

## Decision

- **Silver** has one row per number, per filing. A restated number is a new row, and the original row stays.
- **Gold** is built from Silver and is easy to read and chart. It uses the latest version by default and the original version for stock moves around earnings.

For example, Q1 2021 revenue in Silver, in millions:

| Quarter | Metric | Value | Filed on |
| --- | --- | --- | --- |
| Q1 2021 | Revenue | 17,730 | April 27, 2021 |
| Q1 2021 | Revenue | 13,187 | April 26, 2022 |

If the business asks for something new, such as IBM's results with Kyndryl included, the rule that builds Gold changes. The rows in Silver don't.

## Alternatives

- **One row per quarter in Silver.** This is easier to read, but it has room for only one version of each number. The original would be lost, and it couldn't be rebuilt without going back to Bronze.

## Consequences

- Silver has more rows and is harder to read directly.
- Gold needs clear rules for choosing a version, and those rules have to be tested.
- IBM stopped reporting results with Kyndryl after the spin-off in November 2021, so a view that includes it can only cover the quarters before that.
