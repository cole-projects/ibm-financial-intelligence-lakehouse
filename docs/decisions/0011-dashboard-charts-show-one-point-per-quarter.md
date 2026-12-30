# 11. Dashboard charts show one point per quarter

**Date:** December 30, 2026
**Status:** Accepted

## Context

An analyst may want to look at one year or five years at a time (REQ-9). Combining several quarters into one number needs a different rule for each metric. Revenue can be added, but adding debt would count the same debt more than once, and averaging profit margins would treat a small quarter the same as a big one.

## Decision

- Charts show one point per quarter.
- Picking one year or five years only changes how many quarters are shown, not the numbers. Five years is 20 points instead of 4.
- Power BI doesn't combine quarters into a single total or average.
- Stock prices are the exception. They show one point per trading day, because BQ-3 is about the days around earnings.

The business questions ask how IBM changed each quarter, so this answers them without risking a wrong total or average.

## Alternatives

- **Combine quarters in Power BI, with a rule for each metric.** This would allow a single number for five years, but the business questions don't need it.
- **Build separate one-year and five-year tables in Gold.** This would store the same numbers more than once, and the copies could end up disagreeing.

## Consequences

- An analyst who wants one number for several years has to work it out. This can be added later, because Gold keeps the profit and revenue behind each margin.
- Power BI adds numbers up by default, so the charts have to be set up and checked to stay at one point per quarter.
