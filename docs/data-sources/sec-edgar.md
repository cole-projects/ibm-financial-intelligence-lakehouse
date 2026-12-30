# SEC EDGAR Findings

**Status:** Complete
**Checked on:** December 29, 2026
**Source:** [IBM Company Facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000051143.json) (free, no account needed)
**Period checked:** Q1 2015 to Q3 2026 (47 quarters)

## 1. Can this source support the project?

**Yes, for IBM's financial results.** The SEC data covers every number the KPIs need from IBM's financial reports since 2015, except Q4 EPS, which comes from IBM's press releases. Some quarters have to be calculated.

**From IBM's other SEC filings:** earnings announcement dates, Q4 EPS, and 2019 to 2021 revenue without Kyndryl. Section 5 explains how.

**Not covered by the SEC data:** stock prices, interest rates, and inflation. These come from other sources and are investigated separately.

## 2. Tags to use

| Metric | Tag | Coverage |
| --- | --- | --- |
| Revenue | `Revenues` | Q1 to Q3 reported, Q4 calculated |
| Net profit | `ProfitLoss` for 2015, then `NetIncomeLoss` | Q1 to Q3 reported, Q4 calculated |
| Profit from continuing operations | `IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest` for 2015, then `IncomeLossFromContinuingOperations` | Q1 to Q3 reported, Q4 calculated |
| EPS | `EarningsPerShareDiluted` | Q1 to Q3 reported, Q4 from press releases (section 5) |
| Operating cash flow | `NetCashProvidedByUsedInOperatingActivitiesContinuingOperations` for early 2015, then `NetCashProvidedByUsedInOperatingActivities` | Q1 reported, Q2 to Q4 calculated |
| Capital spending | `PaymentsToAcquirePropertyPlantAndEquipment` | Q1 reported, Q2 to Q4 calculated |
| Dividends paid | `PaymentsOfDividendsCommonStock` | Q1 reported, Q2 to Q4 calculated |
| Interest expense | `InterestExpense` | Q1 to Q3 reported, Q4 calculated |
| Long-term debt issued | `ProceedsFromIssuanceOfLongTermDebtAndCapitalSecuritiesNet` | Q1 reported, Q2 to Q4 calculated |
| Long-term debt repaid | `RepaymentsOfLongTermDebtAndCapitalSecurities` | Q1 reported, Q2 to Q4 calculated |
| Short-term borrowing, net | `ProceedsFromRepaymentsOfShortTermDebt` for Q1 2015, then `ProceedsFromRepaymentsOfShortTermDebtMaturingInThreeMonthsOrLess` | Q1 reported, Q2 to Q4 calculated |
| Debt due within a year | `DebtCurrent` through Q1 2019, then `ShortTermBorrowings` | Reported every quarter |
| Long-term debt | `LongTermDebtNoncurrent` | Reported every quarter |

EPS is in US dollars per share. Everything else is in US dollars.

## 3. Checked by hand

| Number | SEC data file | IBM's filing | Match? |
| --- | --- | --- | --- |
| Short-term debt, December 31, 2018 | $10,207 million | $10,207 million | Yes |
| Long-term debt, December 31, 2018 | $35,605 million | $35,605 million | Yes |
| Net income, Q1 2015 | $2,328 million | $2,328 million | Yes |

## 4. Problems found and how to handle them

### Cash flow numbers are year-to-date

After Q1, IBM's quarterly reports give cash flow as a total since January 1. To get Q2 by itself, subtract Q1 from the January to June total. Q3 and Q4 work the same way, using the previous year-to-date total. Without this step, cash flow would look like it's growing every quarter, even if it's actually flat.

### Total debt could be counted twice

`ShortTermBorrowings` already includes the long-term debt due within a year, so adding `LongTermDebtCurrent` would make IBM's debt look a lot bigger than it was. At the end of 2018, that would have counted $7,051 million twice.

Total debt = debt due within a year + `LongTermDebtNoncurrent`. For December 31, 2018, that is $10,207 million + $35,605 million = $45,812 million.

### Kyndryl changed IBM's past numbers

| Q4 revenue, in millions | Original numbers | Latest numbers | Correct |
| --- | --- | --- | --- |
| 2019 | $21,777 | $2,344 | Original |
| 2020 | $20,367 | $1,926 | Original |
| 2021 | $3,257 | $16,694 | Latest |

Kyndryl was a part of IBM that was spun off in November 2021. Afterward, IBM removed Kyndryl's revenue from some past numbers but not others. Subtracting nine months from a full year gives the wrong Q4 when only one of the two includes Kyndryl.

**Rule:** before subtracting or comparing two numbers, either both have to include Kyndryl or neither can. If they don't match, the result is left blank with a warning. Comparisons between 2021 and 2022 use the 2021 numbers without Kyndryl.

### Profit margin could mix two versions of IBM

IBM's restated revenue leaves out Kyndryl, but net profit still includes it. Dividing one by the other gives the wrong margin. For Q1 2021:

| Version | Profit | Revenue | Margin |
| --- | --- | --- | --- |
| Both with Kyndryl | $955 million | $17,730 million | 5.4% |
| Both without Kyndryl | $403 million | $13,187 million | 3.1% |
| Mixed (wrong) | $955 million | $13,187 million | 7.2% |

**Rule:** when revenue leaves out Kyndryl, profit margin uses profit from continuing operations, which leaves it out too. This also matches how IBM reports the years after 2021.

### Net debt repaid needs short-term borrowing too

Long-term debt alone can make it look like IBM paid off more than it did. In 2018, IBM paid off $1,642 million more long-term debt than it borrowed, but it also added $1,341 million of short-term debt. Its debt payments, less new borrowing, came to $301 million.

**Rule:** KPI-9 includes both. The dashboard shows long-term and short-term separately, along with the total. IBM reports short-term borrowing as one net number, where positive means it borrowed more and negative means it paid some off.

## 5. Filling the gaps with 8-K filings

IBM files a short report called an 8-K when it announces earnings. Code 2.02 marks the ones about financial results.

### Earnings dates

All 47 quarters have an earnings 8-K with a date and time.

**Rule:** use the first earnings filing after each quarter ends.

- **Filed after the market closes:** compare that day's close with the next trading day's close.
- **Filed before the market opens:** compare the previous trading day's close with that day's close.

IBM released early results before the market opened in two quarters: Q3 2020 (October 8, 2020) and Q2 2026 (July 14, 2026). The Q3 2020 stock move needs a note, because IBM announced the Kyndryl spin-off that same morning.

### Q4 EPS

IBM's Q4 press releases list it. These are diluted EPS totals, including discontinued operations, which matches the `EarningsPerShareDiluted` tag used for the other quarters.

| Year | Q4 EPS in press release | Full year minus nine months | Difference | Source |
| --- | --- | --- | --- | --- |
| 2015 | $4.59 | $4.57 | $0.02 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000110465916090410/a16-1789_18k.htm) |
| 2016 | $4.72 | $4.71 | $0.01 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000110465917003081/a17-2670_1ex99d1.htm) |
| 2017 | -$1.14 | -$1.10 | $0.04 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000110465918002862/a18-3308_1ex99d1.htm) |
| 2018 | $2.15 | $2.15 | $0.00 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000110465919002755/a19-2327_1ex99d1.htm) |
| 2019 | $4.11 | $4.11 | $0.00 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000155837020000200/ex-99d1.htm) |
| 2020 | $1.51 | $1.51 | $0.00 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000155837021000327/ibm-20210121xex99d1.htm) |
| 2021 | $2.57 | $2.58 | $0.01 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000155837022000384/ibm-20220124xex99d1.htm) |
| 2022 | $2.96 | $2.99 | $0.03 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000155837023000529/ibm-20230125xex99d1.htm) |
| 2023 | $3.55 | $3.56 | $0.01 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000005114324000004/ibm-20240124xex991.htm) |
| 2024 | $3.09 | $3.11 | $0.02 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000005114325000005/ibm-20250129xex991.htm) |
| 2025 | $5.88 | $5.90 | $0.02 | [IBM](https://www.sec.gov/Archives/edgar/data/51143/000005114326000004/ibm-20260128xex991.htm) |

**Plan:** enter these 11 values by hand with a link to each source, because one number a year isn't worth automating. The pipeline uses the subtraction only as a check, and shows a warning if the two are more than $0.05 apart. The largest difference so far is $0.04.

All 11 values were checked by hand against IBM's press releases on December 29, 2026, and they all matched.

### Revenue without Kyndryl

IBM published these in an [8-K on December 27, 2021](https://www.sec.gov/Archives/edgar/data/51143/000155837021017039/ibm-20211227xex99d1.htm). In millions:

| Year | Q1 | Q2 | Q3 | Q4 |
| --- | --- | --- | --- | --- |
| 2019 | $13,297 | $14,306 | $13,281 | $16,830 |
| 2020 | $12,956 | $13,604 | $12,937 | $15,682 |
| 2021 | $13,187 | $14,218 | $13,251 | Not in this filing |

This means 2020 through 2022 can all be compared without Kyndryl.

## How to repeat this investigation

Set `SEC_USER_AGENT` in your terminal, then run these from the repository root:

1. `python3 investigation/list_sec_tags.py`
2. `python3 investigation/check_sec_coverage.py`
3. `python3 investigation/find_sec_restatements.py`
4. `python3 investigation/find_earnings_dates.py`
