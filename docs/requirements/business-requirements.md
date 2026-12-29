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