# IBM Financial Intelligence Lakehouse

End-to-end financial data engineering platform using Azure, Databricks, PySpark, Delta Lake, and Power BI to transform publicly available IBM financial data into actionable business intelligence.

> This is an independent educational portfolio project. It is not affiliated with or commissioned by IBM.

## What I Learned

**[Read my project learnings](docs/project-learnings.md)**: the problems I ran into while building this project, the decisions I made, and what each one taught me.

## Status

**Requirements and data source investigation complete.** The [Business Requirements Document](docs/requirements/business-requirements.md) defines the users, business questions, KPIs, scope, and success criteria. The [data source findings](docs/data-sources/README.md) record where each number comes from, what is missing, and what the licenses allow. Technical architecture is next. No pipeline, infrastructure, or reports have been built yet. The description above is the project's goal.

## Repository Structure

Folders are added when the stage that needs them begins.

| Path | Purpose | Status |
| --- | --- | --- |
| `docs/requirements/` | Business Requirements Document | Complete |
| `docs/data-sources/` | Source availability, coverage, and licensing findings | Complete |
| `investigation/` | Research scripts used to check the data sources | Complete |
| `docs/architecture/` | Architecture diagrams and ERD | Folder created |
| `docs/decisions/` | Records of significant technical decisions | Folder created |
| `src/ibm_lakehouse/` | Reusable Python and PySpark logic, organized by medallion layer | Planned |
| `notebooks/` | Thin Databricks entry points that call `src/` | Planned |
| `sql/` | Table definitions and analytical queries | Planned |
| `adf/` | Exported Azure Data Factory pipelines | Planned |
| `infra/` | Azure setup and teardown | Planned |
| `powerbi/` | Power BI report and screenshots | Planned |
| `tests/` | Unit tests, integration tests, and labeled simulated fixtures | Planned |

Source datasets are not committed. Any local working data belongs in `data/`, which Git ignores.

## Configuration

`.env.example` lists the expected settings with placeholder values. Copy it to `.env` for local use, and never commit real credentials.
