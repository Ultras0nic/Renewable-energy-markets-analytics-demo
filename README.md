# Renewable Energy Markets Analytics Demo

## Project Overview

This project is a synthetic data analytics demo inspired by renewable energy markets and environmental commodity reporting workflows.

The goal is to model how an analyst might track organic waste intake, anaerobic digestion facility production, renewable natural gas (RNG) and electricity output, environmental credit generation, market pricing, contract status, audit documentation, and revenue reconciliation.

This project is not based on confidential company data. All data is synthetic and created for portfolio demonstration purposes.

## Business Context

Renewable energy companies that operate anaerobic digestion or biogas-to-energy facilities often need to connect operational, commercial, finance, and compliance data.

A simplified workflow looks like:

```text
Organic waste generator
→ Feedstock/load intake
→ Anaerobic digestion or biogas-to-electricity facility
→ RNG or electricity production
→ Environmental credit generation
→ Credit verification / sales
→ Contract and offtake tracking
→ Revenue reconciliation
→ Audit-ready reporting
```

The analyst's value is not only producing reports, but helping teams trust the numbers across this full workflow.

## Business Problem

Renewable energy and environmental commodity reporting requires connecting multiple data sources:

- Feedstock and organic waste intake
- Facility production volumes
- RNG and electricity output
- Environmental credits such as RINs, LCFS, RECs, and carbon credits
- Contract and offtake agreement terms
- Market pricing benchmarks
- Revenue reconciliation
- Compliance and audit documentation

The business challenge is making sure these records are complete, consistent, and audit-ready so operations, finance, policy, and commercial teams can make decisions using reliable data.

## Analyst Questions

This project answers questions such as:

1. Which facilities produced the most RNG or electricity?
2. Which facilities had higher feedstock rejection rates?
3. Which environmental credits were generated, verified, sold, or pending?
4. Where does expected revenue differ from booked revenue?
5. Which contracts are close to expiration or require amendment review?
6. Which facilities have missing, late, or pending audit documents?
7. Which generators may be subject to Massachusetts organics diversion requirements?

## Tools Used

- Python
- pandas
- SQL
- SQLite
- CSV-based reporting outputs
- Excel / Power BI style dashboard planning
- GitHub documentation

## Repository Structure

```text
renewable-energy-markets-analytics-demo/
├── data/
│   ├── audit_documents.csv
│   ├── environmental_credits.csv
│   ├── facilities.csv
│   ├── feedstock_loads.csv
│   ├── generators.csv
│   ├── market_prices.csv
│   ├── offtake_contracts.csv
│   ├── production.csv
│   └── revenue_reconciliation.csv
├── docs/
│   ├── assumptions.md
│   ├── business_context.md
│   ├── data_dictionary.md
│   └── table_relationships.md
├── scripts/
│   ├── generate_synthetic_data.py
│   ├── load_to_sqlite.py
│   └── run_sql_queries.py
├── sql/
│   ├── create_tables.sql
│   └── analysis_queries.sql
├── outputs/
│   ├── one_page_analysis_brief.md
│   └── query_results/
├── dashboard_mockup/
│   └── dashboard_notes.md
├── renewable_energy_demo.db
└── README.md
```

## How to Run This Project

### 1. Generate synthetic data

```bash
python scripts/generate_synthetic_data.py
```

This creates synthetic CSV files in the `data/` folder.

### 2. Load CSV files into SQLite

```bash
python scripts/load_to_sqlite.py
```

This creates the SQLite database:

```text
renewable_energy_demo.db
```

### 3. Run SQL analysis queries

```bash
python scripts/run_sql_queries.py
```

This runs the SQL queries in `sql/analysis_queries.sql` and saves the output files in:

```text
outputs/query_results/
```

## Database Schema

The project uses a simplified relational data model to connect the renewable energy reporting workflow.

Main workflow:

```text
generators
→ feedstock_loads
→ facilities
→ production
→ environmental_credits
→ market_prices
→ offtake_contracts
→ revenue_reconciliation
→ audit_documents
```

The intended schema is documented in:

```text
sql/create_tables.sql
```

Table relationships are explained in:

```text
docs/table_relationships.md
```

## Key Findings From Synthetic Data

A short business summary of the SQL outputs is available in `outputs/one_page_analysis_brief.md`.

The one-page analysis brief summarizes the main project question, key findings, business interpretation, recommended dashboard metrics, and possible next steps.

Main findings include:

1. RNG and electricity facilities require separate reporting logic because they produce different outputs and may generate different credit types.

2. Feedstock rejection rates varied by facility and month, showing why contamination and accepted tons should be monitored as operational data quality metrics.

3. Environmental credits were not always verified or sold in the same month they were generated, creating timing differences between production, credit status, and revenue.

4. Several facility-month records were flagged for revenue reconciliation review, showing the need to compare expected revenue against booked revenue and investigate large variances.

5. Missing, pending, or late audit documents appeared across production reports, credit verification, contract amendments, and revenue reconciliation, creating compliance and reporting risk.

The main business takeaway is that the analyst role connects the full workflow:

Feedstock intake → facility production → environmental credit generation → contract/pricing terms → revenue reconciliation → audit documentation.

This helps operations, finance, commercial, and compliance teams identify data quality issues, revenue exceptions, contract risks, and audit readiness gaps.

## Dashboard Mockup

The dashboard mockup is designed around five business pages:

### 1. Executive Summary

Key metrics:

- Total RNG produced
- Total electricity generated
- Total environmental credits generated
- Total verified credits
- Expected revenue
- Booked revenue
- Revenue variance
- Open audit issues

### 2. Feedstock and Facility Operations

Focus areas:

- Gross tons vs accepted tons
- Rejection rate by facility
- Downtime hours
- Data quality flags

### 3. Environmental Credits

Focus areas:

- Credits generated by type
- Verified vs pending credits
- Credits sold by month
- Credit market price trends

### 4. Revenue Reconciliation

Focus areas:

- Expected revenue vs booked revenue
- Revenue variance by facility
- Energy revenue vs credit revenue
- Records requiring review

### 5. Contracts and Audit Readiness

Focus areas:

- Contracts expiring soon
- Contracts with pending amendments
- Missing audit documents
- Late or pending verification documents

Dashboard planning notes are included in:

```text
dashboard_mockup/dashboard_notes.md
```

## Key Skills Demonstrated

- Business workflow understanding
- Data modeling
- Synthetic data generation
- SQL analysis
- Data quality checks
- Revenue reconciliation logic
- Environmental commodity reporting concepts
- Exception reporting
- Dashboard planning
- Business communication

## Limitations

This project uses synthetic data and simplified assumptions. It does not represent actual company operations, real environmental credit prices, real RNG production values, or confidential business records.

The purpose is to demonstrate how an analyst might structure data, run SQL analysis, identify business exceptions, and communicate findings in a renewable energy markets context.

## Possible Next Steps

Future improvements could include:

- Building a Power BI or Tableau dashboard
- Adding more realistic market price data
- Creating facility-level production forecasts
- Adding data quality validation tests
- Building a policy update tracker
- Adding a more detailed revenue waterfall
- Creating visual charts from the SQL output files
