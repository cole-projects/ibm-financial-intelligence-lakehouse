# 10. Each earnings announcement stores its date and the quarter it is about

**Date:** December 30, 2026
**Status:** Accepted

## Context

IBM reports on a quarter after it ends. It announced its Q3 2026 results on October 21, 2026, which is in Q4. If announcements were matched to quarters only by date, picking Q3 on the dashboard would show the reaction to Q2's results next to Q3's revenue.

## Decision

Each announcement stores two things:

| Column | Connects to | Example |
| --- | --- | --- |
| Announced on (date and time) | Stock prices before and after | October 21, 2026 |
| About which quarter | IBM's results for that quarter | Q3 2026 |

Picking Q3 2026 then shows Q3's results and how the stock reacted to them. Before IBM announces, the reaction says "not available yet".

All announcements since Q1 2015 are loaded first, and new ones are added by the same rule: if an announcement isn't in the table yet, add it. No end date is written in the code. Loading the history then also tests how the next announcement will load.

## Alternatives

- **Store only the date.** This is simpler, but it puts the reaction next to the wrong quarter.
- **Load the history separately from new announcements.** The code that handles new announcements would then be untested until one arrived.

## Consequences

- The pipeline has to work out which quarter each announcement is about. IBM sometimes files more than one for a quarter, so it uses the first one after the quarter ends, as described in the [SEC findings](../data-sources/sec-edgar.md).
- Stock reactions cover 44 of the 47 announcements through Q3 2026, because the free stock prices start in January 2016.
