"""Stage 2 investigation: check how far back Alpaca's IBM stock prices go.

This is a research script, not part of the production pipeline.
It never prints or saves prices, because Alpaca's terms limit sharing them.
Put your Alpaca keys in .env, run find_earnings_dates.py once, then run:
python3 investigation/check_stock_history.py
"""

import json
from datetime import date, timedelta
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from find_earnings_dates import find_earnings, load_all_filings, market_timing

URL = "https://data.alpaca.markets/v2/stocks/IBM/bars"
FIRST_DAY = date(2015, 1, 1)
FIRST_QUARTER = (2015, 1)
LONGEST_NORMAL_GAP = 4  # Days between trading days over a long weekend.


def load_keys():
    """Read the two Alpaca keys from .env without printing them."""
    values = {}
    env_file = Path(".env")
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            if "=" in line and not line.startswith("#"):
                name, value = line.split("=", 1)
                values[name.strip()] = value.strip().strip("\"'")
    key, secret = values.get("ALPACA_API_KEY_ID"), values.get("ALPACA_API_SECRET_KEY")
    if not key or not secret:
        raise SystemExit("Add both Alpaca keys to .env first.")
    return {"APCA-API-KEY-ID": key, "APCA-API-SECRET-KEY": secret}


def load_trading_days(headers):
    """Ask for daily prices, but keep only the dates."""
    query = {
        "timeframe": "1Day",
        "start": FIRST_DAY.isoformat(),
        "end": (date.today() - timedelta(days=1)).isoformat(),
        "feed": "sip",  # Prices from all US exchanges, not just one.
        "limit": 10000,
    }
    days = set()
    while True:
        request = Request(f"{URL}?{urlencode(query)}", headers=headers)
        try:
            with urlopen(request, timeout=60) as response:
                page = json.loads(response.read())
        except HTTPError as error:
            raise SystemExit(f"Alpaca returned error {error.code}: {error.read().decode()[:200]}")
        days.update(date.fromisoformat(bar["t"][:10]) for bar in page.get("bars") or [])
        if not page.get("next_page_token"):
            return sorted(days)
        query["page_token"] = page["next_page_token"]


def has_both_prices(when, days):
    """Check for the last close before the news and the first close after it."""
    news_day = when.date()
    if market_timing(when) == "after close":
        before = [day for day in days if day <= news_day]
        after = [day for day in days if day > news_day]
    else:
        before = [day for day in days if day < news_day]
        after = [day for day in days if day >= news_day]
    if not before or not after:
        return False
    # A weekday between the two means a price is missing, unless it was a holiday.
    days_apart = (after[0] - before[-1]).days
    between = [before[-1] + timedelta(days=n) for n in range(1, days_apart)]
    return not any(day.weekday() < 5 for day in between)


def print_summary(days, earnings):
    """Print dates and counts only, never prices."""
    if not days:
        raise SystemExit("No prices came back.")
    print(f"First day with prices: {days[0]}")
    print(f"Last day with prices:  {days[-1]}")
    print(f"Trading days found:    {len(days):,}")
    gaps = [(a, b) for a, b in zip(days, days[1:]) if (b - a).days > LONGEST_NORMAL_GAP]
    print("Unusual gaps:          " + (", ".join(f"{a} to {b}" for a, b in gaps) or "None"))

    quarters = sorted(quarter for quarter in earnings if quarter >= FIRST_QUARTER)
    missing = []
    for year, quarter in quarters:
        # Use the first earnings filing, when investors first got the news.
        when = min(row[0] for row in earnings[(year, quarter)])
        if not has_both_prices(when, days):
            missing.append(f"Q{quarter} {year}")
    print(f"\nEarnings dates with both prices: {len(quarters) - len(missing)} of {len(quarters)}")
    print("Missing: " + (", ".join(missing) or "None"))


if __name__ == "__main__":
    print_summary(load_trading_days(load_keys()), find_earnings(load_all_filings()))
