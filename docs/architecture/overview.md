# Architecture Overview

This is the planned design. Nothing has been built yet.

```mermaid
flowchart TD
    ADF["Data Factory<br/>starts the run at 6 AM Eastern"] --> DBX

    SEC["SEC<br/>IBM's results and earnings announcements"] --> DBX
    BLS["Bureau of Labor Statistics<br/>inflation"] --> DBX
    FED["Federal Reserve Board<br/>interest rates"] --> DBX
    ALP["Alpaca<br/>stock prices"] --> DBX

    DBX["Databricks<br/>downloads and processes the data"] --> B

    subgraph ADLS["Azure Data Lake Storage"]
        B["Bronze<br/>original files"] --> S["Silver<br/>clean numbers"] --> G["Gold<br/>KPIs and business tables"]
    end

    G --> PBI["Power BI<br/>dashboard"]
```

Databricks does the work between the layers. All three layers are saved in Azure Data Lake Storage, so the data stays when Databricks turns off.

## What each part does

1. **Data Factory** starts the pipeline every day at 6 AM. It retries if something fails, and sends an alert if it keeps failing.
2. **Databricks** checks for new SEC data about IBM's performance, earnings announcements, economic data and stock prices. If nothing is new and every layer is up to date, it stops and turns off.
3. **Bronze** saves each new or changed file exactly as it arrived, and logs every check.
4. **Silver** cleans and standardizes the numbers so they can be compared accurately. It keeps every version and works out single quarters.
5. **Gold** picks the right version of each number, calculates the KPIs and organizes them into tables that answer the business questions in the [BRD](../requirements/business-requirements.md).
6. **Power BI** shows the results quarter by quarter since 2015, and stock prices day by day since 2016.

## Learn more

- [Why each choice was made](../decisions/README.md)
- [Gold layer tables and how they connect](gold-erd.md)
- [Azure cost estimate](cost-estimate.md)
- [Data sources](../data-sources/README.md)
