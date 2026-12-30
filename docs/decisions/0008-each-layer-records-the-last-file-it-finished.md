# 8. Each layer records the last file it finished

**Date:** December 30, 2026
**Status:** Accepted

## Context

Bronze skips a file that hasn't changed ([Decision 2](0002-bronze-saves-changed-files-and-logs-every-check.md)). If the pipeline crashes after Bronze saves a new file but before Silver is updated, the retry would see that the file matches and stop. It would look like "nothing new", and the new numbers would never reach the dashboard.

## Decision

- For each source, every layer records the last file it finished. This is also called a watermark or checkpoint.
- A layer records a file only after its work succeeds, not when it starts.
- Every run checks all the layers, not just Bronze. A layer that is behind catches up from the files already saved.
- A step that fails is retried up to three times. If it still fails, the project owner gets an alert, and the dashboard keeps showing the last good data and its date (REQ-5 and REQ-6).

For example, Bronze has a new file, but Silver and Gold are behind and need to catch up:

| Layer | Last file finished |
| --- | --- |
| Bronze | October 22 |
| Silver | October 21 |
| Gold | October 21 |

## Alternatives

- **Check only Bronze.** This is simpler, but it misses the crash described above.
- **Compare the contents of the layers.** Raw files, clean tables and KPIs look different even when everything has worked, so a difference wouldn't mean something is wrong.

## Consequences

- There is one more thing to keep track of and test.
- Recovery has to be proven by making the pipeline fail on purpose (SC-3).
- A layer can fail partway through its work, so running a step again must not create duplicates.
