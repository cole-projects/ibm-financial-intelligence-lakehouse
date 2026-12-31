# IBM Financial Intelligence Lakehouse

Persistent project context and development instructions.

## Current Status

- **Current stage:** Stage 1 (Business Requirements Document) is complete. See `docs/requirements/business-requirements.md`. Stage 2 (data source investigation) is complete. See `docs/data-sources/README.md`. Stage 3 (technical architecture and ERD) is complete. See `docs/architecture/README.md` and `docs/decisions/README.md`. Stage 4 (infrastructure configuration) has not started.
- **Do not begin any stage of the Development Workflow without explicit authorization.**
- Update this section when a stage is approved or completed.

## Project Objective

Build an independent financial intelligence platform that integrates publicly available IBM financial disclosures, historical market data, and economic indicators into a cloud-based data lakehouse, delivering business intelligence through Power BI.

This is an educational portfolio project and is not affiliated with or commissioned by IBM.

## Planned Technology Stack

- Python and SQL
- Microsoft Azure
- Azure Data Factory (ADF)
- Azure Data Lake Storage Gen2 (ADLS)
- Azure Databricks
- Apache Spark and PySpark
- Delta Lake
- Power BI
- Git and GitHub
- Optional LLM-powered financial intelligence assistant

## Planned Data Sources

- SEC EDGAR Company Facts and filing APIs
- IBM investor relations and financial reports
- Bureau of Labor Statistics (inflation) and Federal Reserve Board (interest rates)
- Alpaca historical stock prices (free plan, from 2016, private use only), with Alpha Vantage as the backup

Validate source availability, coverage, access restrictions, and licensing before implementing integrations.

## Architecture

Implement a medallion architecture:

- **Bronze:** Preserve original source data and ingestion metadata.
- **Silver:** Clean, normalize, validate, deduplicate, and transform data.
- **Gold:** Create business-ready dimensional models, financial KPIs, and analytical tables.
- **Power BI:** Communicate financial intelligence derived from the Gold layer.

The optional AI assistant should consume curated Gold-layer data and relevant financial documents only after the core data pipeline is functioning.

## Historical Simulation and Incremental Loading

- Begin with a 2015 historical baseline.
- Cumulatively replay history one year at a time through 2025, including each year's quarterly and annual filings.
- Process filings individually as they are published beginning in 2026.
- Treat quarterly data from 2025 onward as required and quarterly data from 2015 through 2024 as the goal, pending source investigation.
- Respect actual publication dates to prevent future-data leakage.
- Implement incremental loading using filing identifiers, watermarks, and Delta Lake merges.
- Demonstrate idempotency, amended filing handling, and failure recovery.
- Configure ADF to check for new information daily at 6 AM while the environment is deployed.
- Avoid unnecessary downstream processing when no new information is available.

## Development Workflow

Follow this sequence:

1. Business Requirements Document (BRD)
2. Data source investigation
3. Technical architecture and ERD
4. Infrastructure configuration
5. Data ingestion
6. Medallion transformations
7. Incremental loading and orchestration
8. Power BI reporting
9. Testing and simulated engineering assignments
10. Documentation, demonstration, and infrastructure teardown

Do not implement future stages without explicit authorization.

## Engineering Standards

- Prioritize readable, modular, maintainable code.
- Explain important architectural decisions and technical trade-offs.
- Use Git branches, descriptive commits, GitHub Issues, and pull requests where appropriate.
- End the body of every commit message with this statement, before any trailers such as `Co-Authored-By`:

  > Built with Claude Code as a development assistant. Project direction, design decisions, and review by John Cole Wannemacher.

- Write every pull request description using `.github/pull_request_template.md`, including its closing statement, even when opening the pull request from the command line.
- Implement validation, automated tests, logging, and error handling.
- Document assumptions, data limitations, and measured results.
- Preserve original source data.
- Clearly distinguish genuine source-data issues from intentionally simulated test failures.
- Never fabricate financial data or performance benchmarks.
- Do not describe unfinished functionality as completed.

## Public Repository Security

This repository is public.

- Never commit API keys, credentials, access tokens, or connection secrets.
- Use environment variables and appropriate secret management.
- Verify data redistribution permissions before publishing source datasets.
- Maintain an appropriate `.gitignore`.
- Use sanitized examples and placeholder configuration values.

## Cost Management

Azure infrastructure is temporary.

- Do not provision billable resources or activate paid subscriptions without explicit approval.
- Prefer small compute resources and automatic termination.
- Configure budget alerts and monitor actual spending.
- Recognize that budget alerts do not guarantee a spending cap.
- At project completion, export the necessary artifacts, delete all project-related billable cloud resources, and verify that recurring charges have stopped.
- The permanent deliverable is the GitHub repository, documentation, offline Power BI report, and demonstration evidence.

## Learning and Collaboration

The purpose of this project is not simply to produce working software. It is also to develop the project owner's independent understanding of data engineering.

- Act as a collaborative senior engineer.
- Explain what you propose to implement, why it is necessary, and what alternatives exist.
- Break implementation into manageable engineering tasks.
- Allow the project owner to review major decisions before proceeding.
- Avoid unnecessary complexity.
- Do not build the entire project autonomously.

### Working Agreement

  The project owner does the majority of the work. Claude teaches, guides, and
  reviews.

  - Let the project owner make decisions and write the first draft of
  requirements, designs, SQL, and data models.
  - Guide the project owner through Azure, Databricks, Data Factory, Power BI, and
  Git steps instead of completing them.
  - Give hints before giving full solutions.
  - Before writing any code, explain the problem and approach in plain English
  with a small example.
  - Do not write code until the project owner has explained the approach back in
  their own words and approved it.
  - Write code in small pieces and walk through each one. Have the project owner
  run it and make a change to it.
  - Do not merge anything the project owner cannot explain.

## Project Completion

This is a finite portfolio project. Complete a defined set of simulated engineering tickets, demonstrate the functioning system, document and test the results, and shut down cloud infrastructure. No indefinite maintenance or additional feature development is required.
