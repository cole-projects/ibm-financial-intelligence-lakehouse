# SEC EDGAR Findings

**Status:** Draft
**Checked on:** December 29, 2026
**Source:** [IBM Company Facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000051143.json) (free, no account needed)
**Period checked:** Q1 2015 to Q3 2026 (47 quarters)

## 1. Can this source support the project?

**Yes, for IBM's financial results.** The SEC data covers every number the KPIs need from IBM's financial reports since 2015, except Q4 EPS. Some quarters have to be calculated.

**Still missing:** Q4 EPS, earnings announcement dates, and the other items in section 5.

**Not covered by the SEC data:** stock prices, interest rates, and inflation. These come from other sources and are investigated separately.

## 2. Tags to use

| Metric | Tag | Coverage |
| --- | --- | --- |
| Revenue | `Revenues` | Q1 to Q3 reported, Q4 calculated |
| Net profit | `ProfitLoss` for 2015, then `NetIncomeLoss` | Q1 to Q3 reported, Q4 calculated |
| EPS | `EarningsPerShareDiluted` | Q1 to Q3 reported, **Q4 missing** |
| Operating cash flow | `NetCashProvidedByUsedInOperatingActivitiesContinuingOperations` for early 2015, then `NetCashProvidedByUsedInOperatingActivities` | Q1 reported, Q2 to Q4 calculated |
| Capital spending | `PaymentsToAcquirePropertyPlantAndEquipment` | Q1 reported, Q2 to Q4 calculated |
| Dividends paid | `PaymentsOfDividendsCommonStock` | Q1 reported, Q2 to Q4 calculated |
| Interest expense | `InterestExpense` | Q1 to Q3 reported, Q4 calculated |
| Long-term debt issued | `ProceedsFromIssuanceOfLongTermDebtAndCapitalSecuritiesNet` | Q1 reported, Q2 to Q4 calculated |
| Long-term debt repaid | `RepaymentsOfLongTermDebtAndCapitalSecurities` | Q1 reported, Q2 to Q4 calculated |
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

## 5. Still to find

- Q4 EPS and earnings announcement dates
- 2019 and 2020 quarterly revenue without Kyndryl
- How short-term borrowing fits into KPI-9 (net debt repaid)

## How to repeat this investigation

Set `SEC_USER_AGENT` in your terminal, then run these from the repository root:

1. `python3 investigation/list_sec_tags.py`
2. `python3 investigation/check_sec_coverage.py`
3. `python3 investigation/find_sec_restatements.py`
