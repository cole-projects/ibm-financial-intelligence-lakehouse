# 1. Databricks downloads the data, and Data Factory runs the schedule

**Date:** December 30, 2026
**Status:** Accepted

## Context

Four sources have to be checked every day at 6 AM Eastern. The project also has to replay IBM's filings from 2015 as if each one had just come out, and cloud spending has to stay under $300.

## Decision

- **Databricks** downloads the data with Python, then cleans it and does the calculations.
- **Data Factory** starts the 6 AM run, retries failures, and sends alerts.

Python is easier to test, replay and explain. The replay date can be a setting, and mistakes in loading the data are easier to spot.

## Alternatives

- **Data Factory downloads the data.** This needs less code, and Databricks could stay off when nothing is new. It was not chosen because replaying history and spotting what is new would be harder to build and test.
- **Databricks does everything, including the schedule.** This would be one less tool, and Data Factory isn't strictly needed. It was not chosen because practicing Data Factory, which companies use with Azure, is one of the goals of this project.

## Consequences

- There is more code to write and maintain.
- Databricks starts every morning, even when nothing is new. This is estimated to add only a few dollars, because the project runs for a few weeks.
- Data Factory is an extra tool to set up and explain.
