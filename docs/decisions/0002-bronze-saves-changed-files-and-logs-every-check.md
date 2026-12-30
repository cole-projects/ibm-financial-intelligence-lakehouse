# 2. Bronze saves a file only when it changed, and logs every check

**Date:** December 30, 2026
**Status:** Accepted

## Context

The SEC provides one file with all of IBM's reported numbers, and the Federal Reserve Board's file has its full history every time. On many days a download may be identical to the last one. The project also has to load only new or changed data (REQ-2), keep showing the last good data when an update fails (REQ-6), and trace every number back to its filing (REQ-11).

## Decision

- Each download is compared with the last saved copy using a fingerprint, a short code calculated from the file's contents.
- If it changed, it is saved as a new file. Older files are never replaced or edited.
- If it didn't change, nothing is saved.
- Every check is logged with its time, source and result: changed, not changed, or failed. A failed check never looks the same as a day with nothing new.
- If a check fails, the pipeline keeps using the last good version, and the dashboard shows how recent the data is.

Every saved file then means that something changed. If a calculation is wrong, it can be redone from the original files.

## Alternatives

- **Save every download.** This is the simplest option, but it creates many identical copies and makes it harder to find when something changed.
- **Save only the new numbers.** This uses the least storage, but the original file would be lost.
- **Replace the old file with the new one.** The SEC file keeps IBM's earlier numbers next to the restated ones, as it did for Kyndryl. Replacing files would still lose proof of what the source provided on a given day, and any number the source later corrected or removed.

## Consequences

- The comparison and the log have to be written and tested.
- A file can change without any of the numbers this project uses changing, so Silver still has to check for duplicates.
