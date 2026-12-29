# Business Requirements Document

> This is an independent educational project. It is not affiliated with or commissioned by IBM.

**Status:** Draft

## 1. Problem Statement

An analyst following IBM has to find financial reports from many different years and combine them by hand to see how the company has performed over time. This is difficult because the information is spread across different places: financial reports in one, stock prices in another, and economic data in a third. As a result, they spend a lot of time gathering data that could be spent on insights and decisions.

## 2. Project Objective

Build a financial intelligence dashboard that brings together IBM's financial reports and stock prices with economic indicators, so that an analyst can analyze IBM's performance since 2015 more quickly and efficiently.

**Nice to have:** Let the analyst ask questions about the same data through an AI chat.

## 3. Users

| User | What they need | Why |
| --- | --- | --- |
| **Investment analyst** (main user) | IBM's financial results, stock price, and economic data in one place, since 2015 | To spend less time gathering data and more time judging how IBM is performing |
| **Investor relations team** | This quarter's results next to previous quarters | To explain what changed when analysts call with questions |

## 4. Business Questions

| ID | Question |
| --- | --- |
| BQ-1 | How have IBM's revenue and profitability changed each quarter since 2015? |
| BQ-2 | How much cash does IBM generate each quarter, and how much of it goes to paying down debt, paying dividends, or staying in the business? |
| BQ-3 | How does IBM's stock price move in the days around each earnings report, and do those moves line up with changes in revenue and profit? |
| BQ-4 | How have IBM's revenue and interest expense changed during periods of rising and falling interest rates and inflation? |

These questions describe what happened. They do not predict future results or prove that one change caused another.

## 5. KPIs

| ID | KPI | Formula | Answers |
| --- | --- | --- | --- |
| KPI-1 | Revenue growth | (This quarter − same quarter last year) ÷ same quarter last year | BQ-1, BQ-3, BQ-4 |
| KPI-2 | Net profit margin | Net profit ÷ revenue | BQ-1, BQ-3 |
| KPI-3 | Earnings per share (EPS) | As reported by IBM | BQ-1 |
| KPI-4 | Free cash flow | Operating cash flow − capital expenditures | BQ-2 |
| KPI-5 | Dividend share of free cash flow | Dividends paid ÷ free cash flow | BQ-2 |
| KPI-6 | Total debt | Short-term debt + long-term debt | BQ-2 |
| KPI-7 | Stock move around earnings | (First close after the announcement − last close before it) ÷ last close before it | BQ-3 |
| KPI-8 | Interest expense | As reported by IBM | BQ-4 |
| KPI-9 | Net debt repaid | Debt paid off − new debt borrowed | BQ-2 |

Revenue growth starts in 2016, because 2015 is the first year of data and has no earlier year to compare with. Interest rates and inflation are shown alongside these KPIs as context.

## 6. Scope

**In scope** (the project isn't finished without these)

- Quarterly financial results from 2015 onward, using annual reports to calculate Q4
- Earnings announcement dates from 2015 onward
- Daily stock prices, plus interest rates and inflation, from 2015 onward
- An automatic daily check for new data while the project is running
- Checks that catch missing, duplicate, or incorrect data
- A Power BI dashboard that answers BQ-1 through BQ-4

**Nice to have** (added if data and time allow)

- Revenue by business segment
- Comparison of IBM's stock with the S&P 500
- AI chat

**Out of scope** (not being built)

- Competitor comparisons
- Stock price predictions
- Buy or sell advice
- Live stock prices
- Ongoing operation after the project is complete

## 7. Requirements

| ID | Requirement | Supports |
| --- | --- | --- |
| REQ-1 | Check for new data every day at 6 AM | All |
| REQ-2 | Load only new or changed data, without creating duplicates | All |
| REQ-3 | Keep every reported version of a number, and show the latest by default | BQ-1, BQ-2, BQ-4 |
| REQ-4 | Use the originally reported numbers when analyzing stock moves around earnings | BQ-3 |
| REQ-5 | If a check fails, retry up to three times, then notify the project owner | All |
| REQ-6 | If an update fails, keep showing the last good data with its "last updated" date | All |
| REQ-7 | Show missing or unusual values with a warning | All |
| REQ-8 | Hold back duplicate or invalid records until they are reviewed | All |
| REQ-9 | Let users filter results by year and quarter | BQ-1, BQ-2, BQ-4 |
| REQ-10 | Show IBM's stock price for the 5 trading days before and after each earnings announcement | BQ-3 |
| REQ-11 | Trace every financial number back to the filing it came from | All |
