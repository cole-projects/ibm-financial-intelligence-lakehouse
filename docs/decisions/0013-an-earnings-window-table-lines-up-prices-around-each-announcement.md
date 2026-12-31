# 13. An Earnings window table lines up prices around each announcement

**Date:** December 30, 2026
**Status:** Accepted

## Context

REQ-10 asks for IBM's stock price for the 5 trading days before and after each announcement. IBM announces after the quarter ends. Picking Q3 2026 on the dashboard would only show prices from July to September, and miss the reaction to the October 21 announcement.

The first price to react also depends on the time of day. If IBM announces after the close, it is the next trading day. If IBM announces before the market opens or during the day, it is the same day.

## Decision

A small Gold table called Earnings window lists the closing prices around each announcement, labeled with the quarter it is about.

- Day 0 is the last close before the news. Day +1 is the first close after it.
- It runs from -5 to +5 and counts only trading days, so weekends and market holidays are skipped.

An example with made-up prices, for an announcement on Wednesday after the close:

| About which quarter | Day | Date | Closing price |
| --- | --- | --- | --- |
| Q3 2026 | -1 | Tue, Oct 20 | $245 |
| Q3 2026 | 0 | Wed, Oct 21 | $250 |
| Q3 2026 | +1 | Thu, Oct 22 | $260 |

On the dashboard, the daily price chart and the reaction chart are separate. Daily prices keep updating during the quarter. The reaction chart says IBM hasn't announced yet until it does, then fills in one trading day at a time.

## Alternatives

- **Use the Stock prices table alone.** This would show the quarter's own prices, not the days around the announcement.
- **Make day 0 the announcement day.** The first reaction would then be day 0 for some announcements and day +1 for others, so they wouldn't line up on a chart.

## Consequences

- Some prices are in both Stock prices and Earnings window, so both tables have to be updated together.
- Every announcement is numbered the same way, so an analyst can compare them on one chart.
- For a new announcement, the later days say "not available yet" until they happen.
