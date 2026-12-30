# Project Roadmap

The official deadline is **January 28, 2027**, as set in the [Business Requirements Document](requirements/business-requirements.md). The dates below are internal targets for finishing early, around **January 11, 2027**. The time after that is a buffer for problems, extra testing, or optional features.

## Schedule

| Target date | Stage | Done when |
| --- | --- | --- |
| Tue, Dec 29 | 2: SEC and stock price sources | IBM's SEC data has been reviewed, and it is known whether free stock prices go back to 2015. Azure account eligibility and Power BI options are checked |
| Wed, Dec 30 | 2: FRED, earnings dates, Q4 EPS, licensing | Findings are written up and merged |
| Thu, Dec 31 | 3: Architecture, table design, cost estimate | The design and cost estimate are drafted. If the estimate is approved, the Azure account is opened and its compute limits are checked |
| Fri, Jan 1 | 3 and 4: Design approval, Azure setup | Budget alerts are on, and storage, Databricks, and Data Factory work |
| Sat, Jan 2 | 5: SEC ingestion (Bronze) | One quarter's revenue matches the filing by hand |
| Sun, Jan 3 | 5 and 6: Other sources, start of cleaning (Silver) | All sources are saved, and one quarter is fully cleaned |
| Mon, Jan 4 | 6: History replay, KPIs (Gold) | All available quarters pass the automatic checks |
| Tue, Jan 5 | 7: Incremental loading, retries, alerts, schedule | A full test run works, and the 6 AM Eastern schedule is on by the end of the day. Power BI Desktop works with a test date chart |
| Wed, Jan 6 | 8: Dashboard (scheduled run 1) | BQ-1 is answered |
| Thu, Jan 7 | 8: Dashboard (scheduled run 2) | BQ-2 and BQ-3 are answered |
| Fri, Jan 8 | 8: Dashboard (scheduled run 3) | BQ-4, filters, and warnings are done |
| Sat, Jan 9 | 9: Testing (scheduled run 4) | 8 quarters are checked by hand, and the failure and duplicate tests pass |
| Sun, Jan 10 | 10: Documentation and demo (scheduled run 5) | The demo is recorded, and everything needed is exported |
| Mon, Jan 11 | 10: Teardown | All paid resources are deleted, and the final pull request is merged |
| Jan 12 to 14 | Cost confirmation | The ongoing cost is confirmed to be $0 per month |

## Rules

- The scheduled pipeline is not changed during the five daily runs. If it needs manual help, the count restarts. Failure tests run on a separate copy.
- Each part is understood and explained by the project owner before it is merged. If that takes longer, the date moves.
- Business segments, the S&P 500 comparison, and the AI chat wait until SC-1 through SC-4 are met.

## Checkpoints

| By the end of | Must be true | If not |
| --- | --- | --- |
| Jan 1 | Azure is working | Move later dates back by the days lost |
| Jan 3 | One quarter works from ingestion through cleaning | Finish it before loading more history |
| Jan 5 | The daily schedule is on | Each day late moves the finish back a day |

The daily schedule must start by about January 20 to meet the official deadline.

## Actual completion

**Completed on:** Not yet complete.
