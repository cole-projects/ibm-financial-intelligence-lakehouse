# Gold Layer ERD

This is the planned design for the Gold tables. Nothing has been built yet. The reasons behind it are in the [decision records](../decisions/README.md), mainly Decisions 6, 10, 12 and 13.

`PK` marks what makes each row unique, and `FK` marks the column that connects to the calendar.

```mermaid
erDiagram
    CALENDAR ||--o| IBM_RESULTS : "quarter end"
    CALENDAR ||--o| ECONOMY : "quarter end"
    CALENDAR ||--o| ANNOUNCEMENTS : "quarter it is about"
    CALENDAR ||--o| STOCK_PRICES : "trading day"
    CALENDAR ||--o{ NUMBER_DETAILS : "quarter end"
    CALENDAR ||--o{ EARNINGS_WINDOW : "quarter it is about"

    CALENDAR {
        date date PK
        int year
        string quarter
        string year_quarter
        date quarter_end
    }
    IBM_RESULTS {
        date quarter_end PK, FK
        decimal revenue
        decimal revenue_last_year
        decimal net_profit
        decimal profit_continuing_operations
        decimal eps
        decimal operating_cash_flow
        decimal capital_expenditures
        decimal dividends_paid
        decimal interest_expense
        decimal short_term_debt
        decimal long_term_debt
        decimal long_term_debt_repaid
        decimal long_term_debt_borrowed
        decimal net_short_term_borrowing
        decimal revenue_growth
        decimal profit_margin
        decimal free_cash_flow
        decimal dividend_share
        decimal total_debt
        decimal net_debt_repaid
        string warning
        timestamp last_updated
    }
    ECONOMY {
        date quarter_end PK, FK
        decimal short_term_rate
        decimal long_term_rate
        decimal price_index
        decimal price_index_last_year
        decimal inflation
        string warning
        timestamp last_updated
    }
    STOCK_PRICES {
        date date PK, FK
        decimal closing_price
        string source
        string warning
        timestamp last_updated
    }
    ANNOUNCEMENTS {
        date quarter_end PK, FK
        timestamp announced_on
        decimal last_close_before
        decimal first_close_after
        decimal stock_move
        decimal original_revenue
        decimal original_revenue_last_year
        decimal original_revenue_growth
        decimal original_net_profit
        decimal original_profit_margin
        string filing_id
        string source
        string warning
        timestamp last_updated
    }
    NUMBER_DETAILS {
        date quarter_end PK, FK
        string number_name PK
        string reported_or_calculated
        string math
        string filing_ids
        string includes_kyndryl
    }
    EARNINGS_WINDOW {
        date quarter_end PK, FK
        int day_number PK
        date trading_date
        decimal closing_price
        string source
    }
```

## How the tables connect

| Table | One row is | Connects to the calendar by |
| --- | --- | --- |
| Calendar | One day | - |
| IBM results | One quarter | Last day of the quarter |
| Economy | One quarter | Last day of the quarter |
| Stock prices | One trading day | The trading day |
| Announcements | One announcement | Last day of the quarter it is about |
| Number details | One number in one quarter | Last day of the quarter |
| Earnings window | One trading day around one announcement | Last day of the quarter the announcement is about |

- **Quarterly rows connect to one day,** the last day of the quarter, so revenue is counted once and not once per day.
- **Announcements connect by the quarter they are about.** Picking Q3 2026 shows the announcement made on October 21, 2026. The real date is stored in `announced_on`.
- **Day 0 in Earnings window** is the last close before the news, and day +1 is the first close after it.

## Relationships

A relationship says how many rows in one table can match one row in the calendar.

| Calendar to | Relationship | Why |
| --- | --- | --- |
| IBM results | One-to-one | Each quarter has one row holding all of its numbers |
| Economy | One-to-one | Each quarter has one set of average rates and one inflation number |
| Announcements | One-to-one | One announcement is kept per quarter, the first one after the quarter ends |
| Stock prices | One-to-one | Each trading day has one closing price |
| Number details | One-to-many | Every number in a quarter gets its own row, reported or calculated |
| Earnings window | One-to-many | Each announcement has 11 trading days, and each day gets its own row |

Most calendar days have no match in the quarterly tables, so the one-to-one lines are really "one to zero or one". In the diagram, `o|` means zero or one, and `o{` means zero or many.

**One-to-one, Calendar to IBM results:**

```
CALENDAR                      IBM_RESULTS
one row                       one row

date: 2026-09-30 -----------> 2026-09-30 | all of Q3's numbers
```

**One-to-many, Calendar to Number details:**

```
CALENDAR                      NUMBER_DETAILS
one row                       many rows

                         +--> 2026-09-30 | Revenue             | Reported
                         |
date: 2026-09-30 --------+--> 2026-09-30 | Operating cash flow | Calculated
                         |
                         +--> 2026-09-30 | Interest expense    | Reported
                         |
                         +--> ...one row for every other number
```

**One-to-many, Calendar to Earnings window:**

```
CALENDAR                      EARNINGS_WINDOW
one row                       11 rows

                         +--> 2026-09-30 | Day -5 | Oct 14
                         |
date: 2026-09-30 --------+--> ...
                         |
                         +--> 2026-09-30 | Day  0 | Oct 21
                         |
                         +--> 2026-09-30 | Day +1 | Oct 22
                         |
                         +--> ...up to Day +5
```

In a one-to-many relationship, the same `quarter_end` date repeats in the second table. Each of those rows still belongs to only one calendar day.

## Notes

- IBM results shows the latest numbers. Announcements shows them as IBM first reported them, because that is what investors knew that day. The two can differ on purpose.
- Whether a number includes Kyndryl is stored in Number details, because it can differ between numbers in the same quarter.
- `source` says whether a price is real or sample data. Real prices are only used privately.
