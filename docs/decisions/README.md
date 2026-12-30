# Decision Records

Holds short records of significant technical decisions, one file per decision, named `NNNN-short-title.md`.

Each record covers:

- **Context:** the problem and its constraints
- **Decision:** what was chosen
- **Alternatives:** what else was considered, and why it was not chosen
- **Consequences:** the trade-offs accepted

## Decisions

| # | Decision | Status |
| --- | --- | --- |
| 1 | [Databricks downloads the data, and Data Factory runs the schedule](0001-databricks-downloads-data-factory-schedules.md) | Accepted |
| 2 | [Bronze saves a file only when it changed, and logs every check](0002-bronze-saves-changed-files-and-logs-every-check.md) | Accepted |
| 3 | [Silver keeps every version of a number, and Gold shows the one the question needs](0003-silver-keeps-every-version-gold-shows-one.md) | Accepted |
| 4 | [Each Silver row says where a number came from and what it covers](0004-each-silver-row-says-what-the-number-covers.md) | Accepted |
| 5 | [Quarters are calculated in Silver, in their own table](0005-quarters-are-calculated-in-a-separate-silver-table.md) | Accepted |
| 6 | [Gold uses separate tables connected by a shared calendar](0006-gold-uses-separate-tables-and-a-shared-calendar.md) | Accepted |
| 7 | [Each part of the dashboard updates when its data arrives](0007-each-part-of-the-dashboard-updates-when-its-data-arrives.md) | Accepted |
| 8 | [Each layer records the last file it finished](0008-each-layer-records-the-last-file-it-finished.md) | Accepted |
| 9 | [Four columns together identify a reported number](0009-four-columns-together-identify-a-reported-number.md) | Accepted |
| 10 | [Each earnings announcement stores its date and the quarter it is about](0010-each-announcement-stores-its-date-and-its-quarter.md) | Accepted |
| 11 | [Dashboard charts show one point per quarter](0011-dashboard-charts-show-one-point-per-quarter.md) | Accepted |
| 12 | [Every IBM number has a note showing where it came from](0012-every-ibm-number-has-a-note-showing-where-it-came-from.md) | Accepted |
| 13 | [An Earnings window table lines up prices around each announcement](0013-an-earnings-window-table-lines-up-prices-around-each-announcement.md) | Accepted |
