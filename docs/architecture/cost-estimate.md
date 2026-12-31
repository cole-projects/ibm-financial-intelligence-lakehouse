# Azure Cost Estimate

**Prices checked on:** December 30, 2026 (East US, pay-as-you-go, before tax)
**Covers:** January 1 to about January 29, 2027

These are estimates, not measured costs. Nothing has been turned on in Azure yet. Approving this estimate doesn't approve opening an account or creating anything.

## Estimate

| Cost | What it covers | Expected | High |
| --- | --- | --- | --- |
| Databricks while building | About $0.71 an hour for one small computer: 90 hours expected, 180 hours high | $64 | $128 |
| Private network (NAT gateway) | About $1.08 a day, even when idle, for 29 days | $31 | $31 |
| Daily 6 AM runs | About $0.52 an hour for 25 runs: 30 minutes each expected, 1 hour high | $7 | $13 |
| Storage, Data Factory and small extras | An allowance, not calculated item by item | $8 | $13 |
| **Total** | | **About $110** | **About $185** |

Both totals are under the $300 budget in the [Business Requirements Document](../requirements/business-requirements.md).

## Prices used

| Item | Price |
| --- | --- |
| Virtual machine, DS3 v2 | $0.293 an hour |
| Databricks Premium, building (all-purpose compute) | $0.55 per DBU |
| Databricks Premium, scheduled runs (jobs compute) | $0.30 per DBU |
| Public IP address | $0.005 an hour |
| NAT gateway | $0.045 an hour, plus $0.045 per GB |

A DBU is the unit Databricks uses to charge for its software. It is added to the cost of the virtual machine.

## Assumptions to check during setup

- DS3 v2 uses 0.75 DBU an hour. This hasn't been confirmed.
- The hours are guesses. Actual spending is checked in Azure as the project goes.
- One small computer is enough, because the data is small.

## Free credit

New Azure customers get [$200 to use within 30 days](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account). The project owner has never had an Azure account, so they should qualify.

- Signing up on January 1 makes the credit last through January 30, which covers IBM's announcement if it comes in the last days of January, as it did in 2025 and 2026.
- If total spending stays under $200 and everything is deleted before the credit ends, the cost could be close to $0.
- A free account turns services off instead of charging the card. Databricks may need the account to be switched to pay-as-you-go. The credit is kept, but that protection ends.

## Keeping the cost down

- **Building computer:** turns off after 15 minutes without activity (auto-termination).
- **6 AM run:** Data Factory starts a separate computer for the job, and it turns off when the job finishes.
- **Budget alerts:** set up before any paid resource, and before switching to pay-as-you-go. Alerts give a warning. They don't stop the spending.
- **Teardown:** everything is deleted after the live check in late January, because the private network charges even when nothing is running.
