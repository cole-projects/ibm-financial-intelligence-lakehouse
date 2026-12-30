# Stock Price Findings

**Status:** Draft, waiting for a reply from Alpha Vantage
**Checked on:** December 29, 2026
**Needed for:** BQ-3, KPI-7 and REQ-10 (how IBM's stock moves around earnings)

## 1. Can a free source support the project?

Not by itself. No free source checked so far provides daily prices back to 2015 with terms that clearly fit this project.

## 2. Sources checked

| Source | Price history | Problem |
| --- | --- | --- |
| Alpha Vantage, free | Latest 100 trading days | Doesn't go back to 2015. Limited to 25 requests a day |
| Alpha Vantage, paid | Full history, from $49.99 a month | Costs money. Its terms don't clearly cover a public portfolio |
| Tiingo, free | Not tested | Its terms don't allow storing the data or sharing it, so it was ruled out |

## 3. Licensing

[Alpha Vantage's terms](https://www.alphavantage.co/terms_of_service/) allow personal, non-commercial use. They describe that as activities that are "private and individual in nature", and don't say whether charts in a public portfolio are allowed.

An email was sent to Alpha Vantage asking about educational access to the full history and whether charts can be shown publicly. No reply yet as of December 29, 2026.

Until they answer:

- No stock prices or stock charts go in this repository or in public screenshots.
- Paying doesn't settle the question, because it gives access to more data, not permission to publish it.

## 4. What happens without the full history

The latest 100 trading days reach back to about August 2026. That covers only one earnings announcement, on October 21, 2026, out of 47. BQ-3 could not be answered with one example.

## 5. Decision

1. Look for another free source first.
2. If there isn't one and Alpha Vantage hasn't given access by January 2, 2027, pay for one month, load the history once, and cancel. The purchase needs final approval at that time.

Work on the other sources continues in the meantime. To make that possible:

- Stock prices are loaded separately, so nothing else depends on them except BQ-3.
- Every source is converted to the same simple layout in the Silver layer (date, closing price, source), so switching providers doesn't change the Gold layer or the dashboard.
- The stock source has to be in place before the five scheduled runs start on January 6, because changing the pipeline during those runs restarts the count.
