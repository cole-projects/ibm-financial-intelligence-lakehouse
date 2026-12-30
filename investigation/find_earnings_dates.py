"""Stage 2 investigation: find the date and time of each IBM earnings announcement.

This is a research script, not part of the production pipeline.
Set SEC_USER_AGENT in your terminal, then run from the repository root:
python3 investigation/find_earnings_dates.py
"""

import json
import os
import time
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

BASE_URL = "https://data.sec.gov/submissions/"
MAIN_FILE = "CIK0000051143.json"
SAVE_FOLDER = Path("data/investigation")

EARNINGS_CODE = "2.02"  # The SEC's 8-K code for financial results.
FIRST_QUARTER = (2015, 1)
LAST_QUARTER = (2026, 3)


def load_file(name):
    """Download a file the first time, then reuse the saved copy."""
    saved_file = SAVE_FOLDER / name
    if not saved_file.exists():
        user_agent = os.environ.get("SEC_USER_AGENT")
        if not user_agent:
            raise SystemExit("Set SEC_USER_AGENT in your terminal first.")
        print(f"Downloading {name}...")
        request = Request(BASE_URL + name, headers={"User-Agent": user_agent})
        with urlopen(request, timeout=60) as response:
            content = response.read()
        json.loads(content)  # Stop here if the response is not valid JSON.
        SAVE_FOLDER.mkdir(parents=True, exist_ok=True)
        saved_file.write_bytes(content)
        time.sleep(0.5)  # Stay well under the SEC's request limit.
    return json.loads(saved_file.read_text())


def load_all_filings():
    """Combine IBM's recent filings with the older ones the SEC keeps separately."""
    main = load_file(MAIN_FILE)
    groups = [main["filings"]["recent"]]
    for older in main["filings"]["files"]:
        if older["filingTo"] >= f"{FIRST_QUARTER[0]}-01-01":
            groups.append(load_file(older["name"]))
    filings = []
    for group in groups:
        # Each group is a set of columns, so turn it into one row per filing.
        for values in zip(*group.values(), strict=True):
            filings.append(dict(zip(group, values)))
    return filings


def quarter_announced(when):
    """Results come out after a quarter ends, so use the quarter before this date."""
    quarter = (when.month - 1) // 3
    return (when.year, quarter) if quarter else (when.year - 1, 4)


def market_timing(when):
    """Compare the filing time with normal market hours, 9:30 AM to 4:00 PM Eastern."""
    minutes = when.hour * 60 + when.minute
    if minutes < 9 * 60 + 30:
        return "before open"
    return "during market" if minutes < 16 * 60 else "after close"


def find_earnings(filings):
    """Keep only 8-Ks with the earnings code, grouped by quarter."""
    by_quarter = {}
    for filing in filings:
        codes = filing["items"].split(",")
        if not filing["form"].startswith("8-K") or EARNINGS_CODE not in codes:
            continue
        utc_time = datetime.fromisoformat(filing["acceptanceDateTime"].replace("Z", "+00:00"))
        when = utc_time.astimezone(ZoneInfo("America/New_York"))
        by_quarter.setdefault(quarter_announced(when), []).append((when, filing))
    return by_quarter


def print_results(by_quarter):
    """Show every quarter and flag any without exactly one earnings 8-K."""
    problems = []
    year, quarter = FIRST_QUARTER
    while (year, quarter) <= LAST_QUARTER:
        label = f"Q{quarter} {year}"
        found = sorted(by_quarter.get((year, quarter), []), key=lambda row: row[0])
        if not found:
            print(f"{label} | MISSING")
        for when, filing in found:
            print(f"{label} | {when:%Y-%m-%d %I:%M %p} ET | {market_timing(when)} | {filing['form']} | {filing['items']}")
        if len(found) != 1:
            problems.append(f"{label}: {len(found)} filings")
        year, quarter = (year, quarter + 1) if quarter < 4 else (year + 1, 1)
    print("\nQuarters to check:")
    print("\n".join(f"  {problem}" for problem in problems) or "  None")


if __name__ == "__main__":
    print_results(find_earnings(load_all_filings()))
