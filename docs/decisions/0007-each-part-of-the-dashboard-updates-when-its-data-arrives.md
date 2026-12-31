# 7. Each part of the dashboard updates when its data arrives

**Date:** December 30, 2026
**Status:** Accepted

## Context

The data for one quarter doesn't arrive all at once. IBM announces earnings first, the stock move can be calculated after the next close, and the full results reach the SEC data when IBM files its quarterly or annual report. Inflation and interest rates follow their own schedules.

## Decision

- Each part of the dashboard updates when its data arrives, without waiting for the rest.
- Anything missing says "not available yet".
- Each source shows how recent it is.
- An older number is never shown as if it were the new one. If Q3 inflation is missing, the dashboard can show Q2's number only if it is labeled as Q2.

An analyst needs the newest information as soon as it is out, and older data that is clearly labeled is better than nothing. This supports REQ-6 and REQ-7.

## Alternatives

- **Wait until everything has arrived.** Every part would cover the same period, but one late source would hold up all the others.

## Consequences

- Some parts of the dashboard will be newer than others, so the labels have to be clear.
- "Not available yet" has to look different from data that will never arrive, such as October 2025 inflation.
