# 9. Four columns together identify a reported number

**Date:** December 30, 2026
**Status:** Accepted

## Context

The SEC's file repeats all of IBM's old numbers every time something new is added. A step can also run twice after a failure ([Decision 8](0008-each-layer-records-the-last-file-it-finished.md)). Silver has to tell which numbers it already has (REQ-2) without losing restated versions (REQ-3).

## Decision

Each reported number is identified by its **metric, start date, end date and filing ID** together, also called a composite key.

| Is the key already in Silver? | Is the value the same? | What happens |
| --- | --- | --- |
| No | | Add it |
| Yes | Yes | Skip it |
| Yes | No | Hold it for review (REQ-8) |

Loading the same file twice then gives the same result as loading it once. This is called idempotency.

This was tested on December 30, 2026, on the SEC file downloaded for the investigation, using the tags listed in the [SEC findings](../data-sources/sec-edgar.md). All 2,381 rows had their own key.

## Alternatives

- **Use only the metric and dates.** Restated numbers would look like duplicates and be skipped. In the same test, 32 combinations of metric and dates had more than one value.
- **Add everything, then remove duplicates.** This is simpler to load, but the duplicates would be visible until they were cleaned up.

## Consequences

- Held numbers need someone to review them.
- The test used IBM's original tags. Some metrics combine two tags, so the key has to be tested again after they are combined.
- The other sources need their own keys, such as the date for stock prices.
