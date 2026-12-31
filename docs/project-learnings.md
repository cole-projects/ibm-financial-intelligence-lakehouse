# Project Learnings

What I learned while building this project, stage by stage. Claude Code was used as a development assistant.

## Stage 1: Business requirements

### 1. Choose users the data can really help

**What happened:** A CFO and a branch manager were considered as users. Both would need internal company data, and this project only uses public data. The users became investment analysts and IBM's investor relations team.

**What I learned:** When building a helpful data pipeline, it's important to have the person you're building it for in mind, because that dictates what gets loaded into the Bronze layer of the lakehouse.

### 2. The way a question is asked shapes the pipeline

**What happened:** The first version of BQ-4 asked whether revenue and borrowing costs "move in a similar pattern" when interest rates change. It was rewritten to ask how they have changed, because the data might not show what I expect.

**What I learned:** The way questions are asked in a BRD matters, whether I'm writing it or a company gives it to me. The insights it asks for change what we need to calculate, how we transform the data in the Silver layer, and as a result, how we build the Gold layer. For example, BQ-4 asks about interest rates and inflation, so the project needs economic data as well as IBM's reports.

### 3. Decide what is not being built

**What happened:** The scope was split into in scope, nice to have, and out of scope. The AI chat, business segments, and S&P 500 comparison can't stop the project from being finished.

**What I learned:** The AI chat needs IBM's numbers to already exist so it can look them up, load them into its context, and give an accurate answer. If they aren't there, it won't work, so the main pipeline has to be built first. Starting with the chat could also have kept the main pipeline from being finished in time.

### 4. Define "done" so it can be checked

**What happened:** The success criteria use things that can be tested, such as 8 quarters checked by hand and 5 scheduled runs in a row without help.

**What I learned:** A clear test, like 5 scheduled runs in a row, validates that the pipeline works as intended and picks up new data by itself. That alone doesn't prove the numbers are right, so I also look up 8 quarters by hand in IBM's SEC filings to make sure they match.

## Stage 2: Data source investigation

### 5. Some quarterly numbers have to be calculated

**What happened:** IBM reports cash flow as a running total for the year, so a single quarter has to be found by subtraction.

**What I learned:** To get Q2 by itself, subtract Q1 from the January to June total. Without that step, a dashboard would make cash flow look like it's growing every quarter, even if it's actually flat.

### 6. Labels can change over time

**What happened:** The `NetIncomeLoss` tag has no 2015 quarters. `ProfitLoss` covers them, and matched `NetIncomeLoss` in all 72 comparisons. I also checked Q1 2015 against IBM's filing.

**What I learned:** If a number I need is under a different label than I first thought, I have to compare the periods where both labels exist to make sure they hold the same values. All 72 comparisons matched, so I can use the other tag to represent net income in 2015. Without it, 2015 would have been blank on the dashboard.

### 7. A label's name can be misleading

**What happened:** `ShortTermBorrowings` already included the long-term debt due within a year. Adding `LongTermDebtCurrent` would have counted about $7 billion twice at the end of 2018. I confirmed the correct total against IBM's annual report.

**What I learned:** If I had added both labels, IBM's debt would have looked a lot bigger than it was. The accurate way to capture it was to use the one label that already included both, and then add the long-term debt due later. I can't assume what a label includes from its name.

### 8. Only compare numbers that match

**What happened:** Q4 2021 revenue came out as $3.3 billion instead of $16.7 billion. The full-year number left out Kyndryl, which IBM had spun off, but the first nine months still included it.

**What I learned:** Before subtracting or comparing two numbers, either both have to include Kyndryl or neither can. If they don't match, the pipeline should leave the result blank and show a warning. I chose to use the 2021 numbers without Kyndryl when comparing to 2022, so the comparison is accurate.

### 9. Check limits and licensing before building

**What happened:** I planned to use stock prices from Alpha Vantage, but its free plan only returns the latest 100 trading days. Alpaca's free plan goes back to 2016, but its license doesn't allow me to share the prices publicly, and this project is in a public repository. Both problems were found before any pipeline was built. I contacted both companies, explained how I want to use the data, and asked what is allowed. Alpaca's reply said I can use the prices myself but can't display them publicly. As of December 30, 2026, I'm still waiting for Alpha Vantage.

**What I learned:** If I had built the stock price part first, I might have had to rebuild it or leave it out. Investigating first gives me the freedom to keep that part or switch to something else without wasting time. Even if the data downloads fine, I still need to check whether its license lets me show it in a public repository. If Alpha Vantage says no too, that part of the project still works: I'd use labeled sample prices in the public demo, and the rest of the metrics would stay real. Next time, I'd check the licensing requirements before picking a data source.

### 10. A lakehouse was a choice, not the only option

**What happened:** The data is small enough for a regular database or warehouse. A lakehouse was planned to keep the original files and to practice an architecture used for much larger data.

**What I learned:** A data warehouse would suit a project this size, but a lakehouse gives me a feel for working with the data engineering standards large companies use for large datasets. It also keeps the raw files in the Bronze layer. If a calculation turns out to be wrong, I can go back to those files and recalculate it. It's like keeping the ingredients so I can bake the cake again.

### 11. The time of the news matters, not just the date

**What happened:** To measure how IBM's stock reacts to earnings, the pipeline has to compare the last closing price before the news with the first one after it. IBM's main earnings reports since 2015 came out after the market closed, but two early announcements, in October 2020 and July 2026, came out before it opened.

**What I learned:** Earnings can be filed before the market opens, during the day, or after it closes. If the pipeline ignored the time and always compared the announcement day with the next trading day, it would assume the next day's move was the market's reaction. When the news comes out before the open, investors have already reacted by that day's close, so the analyst would see the wrong move.

## Stage 3: Technical architecture

### 12. Quarterly numbers need one day to stand on

**What happened:** The dashboard needs IBM's quarterly revenue and its daily stock price. In one big table, revenue would be copied onto every trading day. If IBM made $100 in a quarter with 3 trading days, the dashboard would show $300.

**What I learned:** I keep them in separate tables, because one row in IBM results is a quarter and one row in stock prices is a day. This is called the grain. The calendar connects them, but it lists days, so it has no single row for a quarter. I attach each quarter's results to its last day, so revenue is counted once. That date says what the revenue is about, not when it arrived. Q3 revenue arrives after the quarter ends, but it still belongs to September 30.

### 13. A retry has to finish the job without repeating it

**What happened:** While designing the pipeline, I looked at what happens if it crashes after Bronze saves a new file but before Silver and Gold are updated. On the retry, Bronze would see a file it already has and say nothing is new. The pipeline would stop, and the dashboard would keep showing old numbers without any error.

**What I learned:** Checking Bronze shows whether new data was loaded, but not whether it reached the other layers. Each layer records the last file it finished, so a layer that's behind can catch up. Running it again also can't save the same number twice. It works like a guest list: if the number, its dates and its filing are already there, it's skipped, and only the missing ones are added. This is called idempotency.

### 14. Show the math behind a calculated number

**What happened:** IBM's Q2 filing only gives operating cash flow for January to June. To get Q2 by itself, the pipeline has to subtract Q1. For example, if the filing says $9 billion and Q1 was $4 billion, the dashboard shows $5 billion. An analyst who checks the filing would see $9 billion and think the dashboard is wrong. The first design only labeled the number "calculated." I decided to show the math too.

**What I learned:** Two numbers can both be right if they cover different amounts of time, so a three-month number shouldn't be confused with a six-month one. The Number details table shows the equation and the filings behind each number, so an analyst can check it against IBM's official SEC filings and trust it. It also helps me. If a calculated number looks wrong, I can check each number in the math against its filing and find which one is wrong. Tracing a number back to its source is called data lineage.

### 15. The reaction happens after the quarter ends

**What happened:** The dashboard should show how IBM's stock reacted to each quarter's results. Q3 2026 ended on September 30, but IBM announced its results on October 21. Picking Q3 would only show prices from July to September, so the analyst would miss how the market reacted.

**What I learned:** The date something happens and the quarter it's about can be different, so the design has to keep track of both. The Earnings window table lists the closing prices from 5 trading days before each announcement to 5 trading days after. Day 0 is the last close before the news, and day +1 is the first close after it. Only trading days are counted, because there is no closing price on weekends or holidays. The table connects to the calendar on the last day of Q3 in a one-to-many relationship, so October's prices show up when an analyst picks Q3. Until IBM announces, that part of the dashboard says it's waiting for the announcement, so a blank chart isn't mistaken for an error.

### 16. Count the rows to find the relationship

**What happened:** While designing the Gold tables, I had to work out how each one connects to the calendar. I first thought Number details was one-to-many because it had to check the other tables. It's actually because it has many rows for each quarter.

**What I learned:** Determining a relationship is about understanding what each row represents. IBM results is one-to-one with the calendar, because one row holds a quarter's results and connects to one day, the last day of that quarter. Earnings window is one-to-many, because it has a row for each trading day around the announcement, and all of them connect to that same calendar day. That lets Power BI show them together when an analyst picks the quarter.
