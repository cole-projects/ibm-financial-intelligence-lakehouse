# Business Requirements Document

  **Status:** Draft

  ## 1. Problem Statement

  An analyst following IBM has to find financial reports from many different years
  and combine them by hand to see how the company has performed over time. This
  is difficult because the information is spread across different places:
  financial reports in one, stock prices in another, and economic data in a third.
  As a result, they spend a lot of time gathering data that could be spent on
  insights and decisions.

  ## 2. Project Objective

  Build a financial intelligence dashboard that brings together IBM's financial
  reports and stock prices with economic indicators, so that an analyst can
  analyze IBM's performance since 2015 more quickly and efficiently.

  **Stretch goal:** Let the analyst ask questions about the same data through an
  AI chat.

  ## 3. Users

  | User | What they need | Why |
  | --- | --- | --- |
  | **Investment analyst** (main user) | IBM's financial results, stock price, and
  economic data in one place, since 2015 | To spend less time gathering data and more
  time judging how IBM is performing |
  | **Investor relations team** | This quarter's results next to previous quarters | To
  explain what changed when analysts call with questions |

  ## 4. Business Questions

  | ID | Question |
  | --- | --- |
  | BQ-1 | How have IBM's revenue and profitability changed each quarter since 2015? |
  | BQ-2 | How much cash does IBM generate each quarter, and how much of it goes to
  paying down debt, paying dividends, or staying in the business? |
  | BQ-3 | How does IBM's stock price move in the days around each earnings report, and
  do those moves line up with changes in revenue and profit? |
  | BQ-4 | How have IBM's revenue and interest expense changed during periods of rising
  and falling interest rates and inflation? |

  These questions describe what happened. They do not predict future results or prove
  that one change caused another.

  ## 5. KPIs

  | ID | KPI | Formula | Answers |
  | --- | --- | --- | --- |
  | KPI-1 | Revenue growth | (This quarter − same quarter last year) ÷ same quarter last
  year | BQ-1, BQ-3, BQ-4 |
  | KPI-2 | Net profit margin | Net profit ÷ revenue | BQ-1, BQ-3 |
  | KPI-3 | Earnings per share (EPS) | As reported by IBM | BQ-1 |
  | KPI-4 | Free cash flow | Operating cash flow − capital expenditures | BQ-2 |
  | KPI-5 | Dividend share of free cash flow | Dividends paid ÷ free cash flow | BQ-2 |
  | KPI-6 | Total debt | Short-term debt + long-term debt | BQ-2 |
  | KPI-7 | Stock move around earnings | (First close after the announcement − last
  close before it) ÷ last close before it | BQ-3 |
  | KPI-8 | Interest expense | As reported by IBM | BQ-4 |

  Revenue growth starts in 2016, because 2015 is the first year of data and has no
  earlier year to compare with. Interest rates and inflation are shown alongside these
  KPIs as context.