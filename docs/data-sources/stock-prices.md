# Stock Price Findings

**Status:** Source chosen, one licensing question open (section 3)
**Checked on:** December 29, 2026
**Needed for:** BQ-3, KPI-7 and REQ-10 (how IBM's stock moves around earnings)

## 1. Can a free source support the project?

Yes, for private use. Alpaca's free plan covers 44 of the 47 earnings announcements since 2015. Its stock prices can't be shown publicly.

## 2. Sources checked

| Source | Price history | Result |
| --- | --- | --- |
| **Alpaca, free** | January 4, 2016 onward, tested | **First choice** |
| **Alpha Vantage, paid** | Full history, from $49.99 a month | **Backup** |
| Alpha Vantage, free | Latest 100 trading days | Covers only one earnings announcement |
| Tiingo, free | Not tested | Terms don't allow storing or sharing the data |
| IBM's website | Not tested | Terms don't allow automated downloads or copying |
| Stock Analysis | Not tested | Terms don't allow automated downloads |
| Pubmarks (GitHub) | Doesn't include IBM | No license shown |
| Nasdaq | Page didn't load | Not checked |

### Alpaca test results

| Check | Result |
| --- | --- |
| First day with prices | January 4, 2016 |
| Last day with prices | December 28, 2026 |
| Trading days | 2,762 |
| Unusual gaps | None |
| Earnings dates with a price before and after | 44 of 47 |
| Missing | Q1, Q2 and Q3 2015 |

The three missing quarters are left blank, and the dashboard states when the stock data starts. This follows RISK-1 in the BRD.

To repeat the test, add Alpaca keys to `.env`, then run `python3 investigation/find_earnings_dates.py` and `python3 investigation/check_stock_history.py`. The second script never prints or saves prices.

## 3. Licensing

**Alpaca:** the [Market Data agreement](https://alpaca.markets/disclosures) (updated October 19, 2026) allows personal, non-commercial use. It affects the project in four ways:

- **No public prices or stock charts.** Showing them to others counts as redistribution. This includes the repository, screenshots, demo videos and a shared Power BI file.
- **Findings may be shareable** if they don't contain prices and can't be used to work them out.
- **Prices must be deleted** within 5 business days after the agreement ends. The offline Power BI report can't keep them after that.
- **No sharing prices with AI tools** that may keep or train on them. The optional AI chat has to leave them out.

**Still to confirm:** the agreement says market data that comes with a brokerage account falls under different terms. Which one covers a free paper trading account hasn't been confirmed. Alpaca support was asked on December 29, 2026, along with whether price charts or percentage changes can be shown publicly. No reply yet.

**Alpha Vantage:** [its terms](https://www.alphavantage.co/terms_of_service/) allow personal, non-commercial use and don't say whether public charts are allowed. An email asking about this was sent, with no reply yet as of December 29, 2026.

## 4. Decision

Use Alpaca, because it is free and covers nearly every earnings announcement. Alpha Vantage is the backup, and paying for it needs approval first. If Alpha Vantage allows public charts, compare the two again.

- Stock prices are loaded separately, so nothing else depends on them except BQ-3.
- Every source is converted to the same simple layout in the Silver layer (date, closing price, source), so switching providers doesn't change the Gold layer or the dashboard.
- The stock source has to be in place before the five scheduled runs start on January 6, because changing the pipeline during those runs restarts the count.

## 5. Showing the stock page publicly

Unless a provider gives written permission to show real prices, there are two versions of the stock page:

| Version | Prices | Who sees it |
| --- | --- | --- |
| Private | Real prices from Alpaca | Project owner only |
| Demo | Made-up sample prices | Anyone, including in the repository and demo video |

- The demo page is clearly labeled: "Sample data. Real prices can't be shown under the provider's license."
- Sample prices use the same layout as real ones (date, closing price, source), with the source set to "sample", so the two can't be confused.
- Results from sample prices are never presented as IBM's real stock moves.
- The rest of the dashboard uses real IBM, inflation and interest rate data.
