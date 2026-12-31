# 5. Quarters are calculated in Silver, in their own table

**Date:** December 30, 2026
**Status:** Accepted

## Context

IBM doesn't report every quarter by itself. Q2 and Q3 cash flow have to be calculated from year-to-date totals, and most Q4 numbers from the full year minus nine months. A calculated number doesn't appear in any filing, so it can't look like something IBM reported.

## Decision

Silver has two tables for IBM's results:

- **Reported numbers:** only what IBM reported, as described in [Decision 4](0004-each-silver-row-says-what-the-number-covers.md).
- **Quarters:** every quarter by itself. Each row says whether it was reported or calculated, and lists the filings it came from.

Keeping them separate means the two kinds of numbers don't get mixed up. If the math is wrong, the quarters can be rebuilt without touching IBM's numbers.

If the numbers needed for a calculation don't match on Kyndryl, the quarter is left blank with a warning.

## Alternatives

- **One table with a "reported" or "calculated" label.** This keeps everything in one place, but it would be easy to miss the label and mix up the two.
- **Calculate quarters in Gold.** Getting a single quarter is part of cleaning the data. Doing it once in Silver means every KPI uses the same number.

## Consequences

- There is one more table to build, test and explain.
- Quarters that IBM reported are stored in both tables, so Gold only has to look in one place.
- Q4 EPS isn't calculated this way. It is entered by hand from IBM's press releases, and the subtraction is only used as a check.
