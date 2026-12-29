"""Stage 2 investigation: find numbers that IBM changed in later filings.

This is a research script, not part of the production pipeline.
It only reads the file saved by list_sec_tags.py. Run it from the repository root:
python3 investigation/find_sec_restatements.py
"""

import json
from pathlib import Path

SAVED_FILE = Path("data/investigation/ibm_companyfacts.json")
FIRST_YEAR = 2015
LAST_FULL_YEAR = 2025

# Some metrics need two tags because IBM switched tags over time.
METRICS = {
    "Revenue": ["Revenues"],
    "Net profit": ["NetIncomeLoss", "ProfitLoss"],
    "Operating cash flow": [
        "NetCashProvidedByUsedInOperatingActivities",
        "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
    ],
    "Capital spending": ["PaymentsToAcquirePropertyPlantAndEquipment"],
    "Dividends paid": ["PaymentsOfDividendsCommonStock"],
    "Interest expense": ["InterestExpense"],
    "Long-term debt issued": ["ProceedsFromIssuanceOfLongTermDebtAndCapitalSecuritiesNet"],
    "Long-term debt repaid": ["RepaymentsOfLongTermDebtAndCapitalSecurities"],
}


def versions_by_period(tags, names):
    """Group every reported value by its period, ordered from oldest filing to newest."""
    periods = {}
    for name in names:
        for row in tags[name]["units"]["USD"]:
            periods.setdefault((row["start"], row["end"]), []).append((row["filed"], row["val"]))
    return {period: sorted(versions) for period, versions in periods.items()}


# Part 1: find changes
def print_changes(periods):
    """List each period with more than one value, and when each value was filed.

    A small change can be rounding, so check it before calling it a restatement.
    """
    for (start, end), versions in sorted(periods.items()):
        if start < f"{FIRST_YEAR}-01-01" or len({value for _, value in versions}) == 1:
            continue
        history = []
        previous = None
        for filed, value in versions:
            if value != previous:
                history.append(f"{value / 1e6:,.0f} ({filed})")
            previous = value
        print(f"  Changed: {start} to {end} | " + " -> ".join(history))


# Parts 2 and 3: test Q4 and flag it
def print_q4_conflicts(periods):
    """Flag years where the original and latest numbers give a different Q4."""
    for year in range(FIRST_YEAR, LAST_FULL_YEAR + 1):
        full_year = periods.get((f"{year}-01-01", f"{year}-12-31"))
        nine_months = periods.get((f"{year}-01-01", f"{year}-09-30"))
        if not full_year or not nine_months:
            print(f"  Q4 {year}: cannot be calculated")
            continue
        original = full_year[0][1] - nine_months[0][1]
        latest = full_year[-1][1] - nine_months[-1][1]
        if original != latest:
            print(f"  CHECK Q4 {year}: original {original / 1e6:,.0f}, latest {latest / 1e6:,.0f}")


if __name__ == "__main__":
    tags = json.loads(SAVED_FILE.read_text())["facts"]["us-gaap"]
    print("Amounts are in millions of dollars.")
    for metric, names in METRICS.items():
        print(f"\n{metric}")
        periods = versions_by_period(tags, names)
        print_changes(periods)
        print_q4_conflicts(periods)
