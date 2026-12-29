"""Stage 2 investigation: list the SEC tags that could match each BRD metric.

This is a research script, not part of the production pipeline.
Set SEC_USER_AGENT in your terminal, then run from the repository root:
python3 investigation/list_sec_tags.py
"""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000051143.json"
SAVED_FILE = Path("data/investigation/ibm_companyfacts.json")

# Words to look for in tag names. These are search terms, not final choices.
SEARCH_WORDS = {
    "Revenue": ["Revenues", "RevenueFromContract", "SalesRevenue"],
    "Net profit": ["NetIncomeLoss", "ProfitLoss"],
    "EPS": ["EarningsPerShare"],
    "Operating cash flow": ["NetCashProvidedByUsedInOperatingActivities"],
    "Capital spending": ["PaymentsToAcquirePropertyPlant", "PaymentsToAcquireProductiveAssets"],
    "Dividends paid": ["PaymentsOfDividends"],
    "Interest expense": ["InterestExpense", "InterestPaid"],
    "Total debt": ["DebtCurrent", "LongTermDebt", "ShortTermBorrowings"],
    "Debt issued": ["ProceedsFromIssuanceOfDebt", "ProceedsFromIssuanceOfLongTermDebt", "ProceedsFromShortTerm", "ProceedsFromRepayments"],
    "Debt repaid": ["RepaymentsOf"],
}


def load_sec_file():
    """Download the file the first time, then reuse the saved copy."""
    if not SAVED_FILE.exists():
        user_agent = os.environ.get("SEC_USER_AGENT")
        if not user_agent:
            raise SystemExit("Set SEC_USER_AGENT in your terminal first.")
        print("Downloading from the SEC...")
        request = Request(URL, headers={"User-Agent": user_agent})
        with urlopen(request, timeout=60) as response:
            content = response.read()
        json.loads(content)  # Stop here if the response is not valid JSON.
        SAVED_FILE.parent.mkdir(parents=True, exist_ok=True)
        SAVED_FILE.write_bytes(content)
    else:
        print("Using the saved copy.")
    return json.loads(SAVED_FILE.read_text())


def print_matching_tags(tags):
    """For each metric, show every matching tag, its size, and its date range."""
    for metric, words in SEARCH_WORDS.items():
        print(f"\n{metric}")
        matches = [name for name in tags if any(word in name for word in words)]
        if not matches:
            print("  No matching tags")
        for name in sorted(matches):
            for unit, observations in tags[name]["units"].items():
                ends = [row["end"] for row in observations]
                print(f"  {name} | {unit} | {len(observations)} rows | {min(ends)} to {max(ends)}")


if __name__ == "__main__":
    company = load_sec_file()
    print_matching_tags(company["facts"]["us-gaap"])
