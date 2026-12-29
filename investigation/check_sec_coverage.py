"""Stage 2 investigation: check which quarters each SEC tag covers.

This is a research script, not part of the production pipeline.
It only reads the file saved by list_sec_tags.py. Run it from the repository root:
python3 investigation/check_sec_coverage.py
"""

import json
from datetime import date
from pathlib import Path

SAVED_FILE = Path("data/investigation/ibm_companyfacts.json")
QUARTER_ENDS = {1: "03-31", 2: "06-30", 3: "09-30", 4: "12-31"}
YEARS = range(2014, 2027)  # 2014 is needed for 2015's year-over-year growth.
LAST_QUARTER = (2026, 3)

# Numbers that cover a period of time.
PERIOD_TAGS = [
    "Revenues",
    "NetIncomeLoss",
    "ProfitLoss",
    "NetIncomeLossAvailableToCommonStockholdersBasic",
    "EarningsPerShareDiluted",
    "NetCashProvidedByUsedInOperatingActivities",
    "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
    "PaymentsToAcquirePropertyPlantAndEquipment",
    "PaymentsOfDividendsCommonStock",
    "InterestExpense",
    "ProceedsFromIssuanceOfLongTermDebtAndCapitalSecuritiesNet",
    "RepaymentsOfLongTermDebtAndCapitalSecurities",
    "ProceedsFromRepaymentsOfShortTermDebtMaturingInThreeMonthsOrLess",
]
CANNOT_SUBTRACT = {"EarningsPerShareDiluted"}

# Balances on a single day.
BALANCE_TAGS = [
      "DebtCurrent",
      "LongTermDebtCurrent",
      "ShortTermBorrowings",
      "LongTermDebtAndCapitalLeaseObligationsCurrent",
      "LongTermDebtAndCapitalLeaseObligations",
      "LongTermDebtNoncurrent",
]


# Part 1: measure the periods
def months_covered(row):
    """Turn the number of days between start and end into 3, 6, 9 or 12 months."""
    days = (date.fromisoformat(row["end"]) - date.fromisoformat(row["start"])).days + 1
    for months, low, high in [(3, 85, 95), (6, 175, 190), (9, 265, 280), (12, 360, 370)]:
        if low <= days <= high:
            return months
    return None


# Part 2: fill in the grid
def label_period_quarter(rows, year, quarter, can_subtract):
    """R = reported, C = can be calculated, - = missing."""
    end = f"{year}-{QUARTER_ENDS[quarter]}"
    if any(row["end"] == end and months_covered(row) == 3 for row in rows):
        return "R"
    if can_subtract and quarter > 1:
        # Year-to-date through this quarter, minus year-to-date through the last one.
        if has_year_to_date(rows, year, quarter) and has_year_to_date(rows, year, quarter - 1):
            return "C"
    return "-"


def has_year_to_date(rows, year, quarter):
    """Is there a number running from January 1 to the end of this quarter?"""
    start, end = f"{year}-01-01", f"{year}-{QUARTER_ENDS[quarter]}"
    return any(row["start"] == start and row["end"] == end for row in rows)


def label_balance_quarter(rows, year, quarter):
    end = f"{year}-{QUARTER_ENDS[quarter]}"
    return "R" if any(row["end"] == end for row in rows) else "-"


def print_grid(title, tags, names, label):
    print(f"\n{title}")
    print("  " + " ".join(str(year) for year in YEARS))
    for name in names:
        rows = [row for unit in tags[name]["units"].values() for row in unit]
        cells = []
        for year in YEARS:
            quarters = [q for q in QUARTER_ENDS if (year, q) <= LAST_QUARTER]
            cells.append("".join(label(name, rows, year, q) for q in quarters).ljust(4))
        print("  " + " ".join(cells) + "  " + name)


# Part 3: compare the net profit tags
def compare_tags(tags, main_name, other_name):
    """Compare two tags for the same period in the same filing."""
    def by_period(name):
        return {(r["start"], r["end"], r["accn"]): r["val"] for r in tags[name]["units"]["USD"]}

    main, other = by_period(main_name), by_period(other_name)
    shared = sorted(set(main) & set(other))
    different = [key for key in shared if main[key] != other[key]]
    print(f"\n{main_name} vs {other_name}")
    print(f"  Compared: {len(shared)}, same: {len(shared) - len(different)}, different: {len(different)}")
    for key in different[:5]:
        print(f"  {key[0]} to {key[1]}: {main[key]:,} vs {other[key]:,}")


if __name__ == "__main__":
    tags = json.loads(SAVED_FILE.read_text())["facts"]["us-gaap"]
    print("R = reported, C = can be calculated, - = missing. Each group is Q1 Q2 Q3 Q4.")
    print_grid(
        "Numbers that cover a period", tags, PERIOD_TAGS,
        lambda name, rows, y, q: label_period_quarter(rows, y, q, name not in CANNOT_SUBTRACT),
    )
    print_grid(
        "Balances on the last day of the quarter", tags, BALANCE_TAGS,
        lambda name, rows, y, q: label_balance_quarter(rows, y, q),
    )
    compare_tags(tags, "NetIncomeLoss", "ProfitLoss")
    compare_tags(tags, "NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic")
