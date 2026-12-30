# Economic Indicator Findings

**Status:** Complete
**Checked on:** December 29, 2026
**Needed for:** BQ-4 (interest rates and inflation)

## 1. Decision: use the original agencies instead of FRED

FRED was the planned source. Its [terms of use](https://fred.stlouisfed.org/legal/) prohibit storing its data in a database without permission, and this project has to store the data it collects. FRED republishes this data from other agencies, so the project will get it from them directly.

This replaces FRED in the BRD's assumptions. The business questions don't change.

## 2. Sources

| Data | Source | Series | Coverage checked | Account or key |
| --- | --- | --- | --- | --- |
| Inflation (Consumer Price Index) | [Bureau of Labor Statistics API](https://www.bls.gov/developers/) | `CUSR0000SA0` (seasonally adjusted), `CUUR0000SA0` (not adjusted) | January 2015 to November 2026, monthly | Not needed for version 1 |
| Short-term interest rate (federal funds rate) | [Federal Reserve Board H.15](https://www.federalreserve.gov/releases/h15/) | `RIFSPFF_N` | January 2015 to December 28, 2026, daily. Monthly averages also available | Not needed |
| Long-term interest rate (10-year Treasury) | [Federal Reserve Board H.15](https://www.federalreserve.gov/releases/h15/) | `RIFLGFCY10_N` | January 2015 to December 28, 2026, business days. Monthly averages also available | Not needed |

## 3. Licensing

- **BLS:** [public domain](https://www.bls.gov/opub/copyright-information.htm). Cite BLS and the date the data was retrieved, and include the statement its [API terms](https://www.bls.gov/developers/termsOfService.htm) require. Don't use its logo.
- **Federal Reserve Board:** [public domain unless marked otherwise](https://www.federalreserve.gov/disclaimer.htm). Cite the Board. Its 10-year Treasury rate lists the U.S. Treasury as the source, and Treasury's own terms have not been checked.

## 4. Problems found and how to handle them

- **October 2025 inflation is missing.** BLS didn't collect prices during the government shutdown. Leave it blank with a warning.
- **BLS limits requests without a key** to 10 years at a time and 25 requests a day. Loading from 2015 takes two requests.
- **Daily rates have no value on market holidays.** These are expected gaps, not errors.
- **The Federal Reserve Board is retiring its Data Download Program in stages during 2027.** This project would use the H.15 XML file instead, which the Board says will remain available.
- **The H.15 file has the full history every time** (about 4 MB zipped), so the daily check has to pick out what is new.

## 5. Decision: show both interest rates

The dashboard will show the short-term and long-term rates, because IBM has both short-term and long-term debt.

## 6. Decision: use the average rate for each quarter

IBM's interest expense builds up over all three months, so each quarter uses the average interest rate for that period, not the rate on the last day.

## 7. Decision: how to calculate inflation

Inflation is the quarter's average price index compared with the same quarter a year earlier, using `CUUR0000SA0`, the index without seasonal adjustment.

If a month is missing from one year, it is left out of both years and the result is shown with a warning. For Q4 2025, that means comparing November and December 2025 with November and December 2024. The same applies when Q4 2026 is compared with Q4 2025. The missing month is never estimated.

Inflation for 2015 needs the 2014 price index, so this source has to be loaded from January 2014.
