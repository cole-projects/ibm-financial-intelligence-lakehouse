# 6. Gold uses separate tables connected by a shared calendar

**Date:** December 30, 2026
**Status:** Accepted

## Context

Power BI reads the Gold layer. The data comes at different speeds: IBM's results are quarterly, stock prices are daily, and inflation is monthly. Power BI usually adds up every row of a number.

## Decision

Gold has four fact tables (IBM results, economy, stock prices and earnings announcements) that share one dimension table, the calendar. This follows star schema design, and because several fact tables share a dimension, it's also called a galaxy schema.

| Table | One row is | Used for |
| --- | --- | --- |
| Calendar | One day | Connects the tables, and runs the year and quarter filters |
| IBM results | One quarter | BQ-1, BQ-2, BQ-4 |
| Economy | One quarter | BQ-4 |
| Stock prices | One trading day | BQ-3 |
| Earnings announcements | One announcement | BQ-3 |

Silver gets the numbers right, such as working out a single quarter. Gold chooses which version of a number to use, calculates the KPIs, and stores them for Power BI to show.

## Alternatives

- **One big table.** This is simpler, but quarterly revenue would repeat on every trading day. If IBM made $100 in a quarter with 3 trading days, the dashboard would show $300.

## Consequences

- There are more tables to build and connect.
- The economy table uses quarterly values to match IBM's results. Silver keeps the monthly and daily values, so this can be changed later.
- Revenue and inflation are shown side by side. This shows what happened at the same time, not that one caused the other.
- The exact columns and connections are still to be worked out in the entity relationship diagram (ERD).
