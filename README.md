
# FinGuard
### Financial Transaction Intelligence & Fraud Risk Analytics

![Status](https://img.shields.io/badge/Status-In_Development-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![SQL](https://img.shields.io/badge/SQL-Analytics-lightgrey)
![Databricks](https://img.shields.io/badge/Databricks-Data_Engineering-red)
![Power BI](https://img.shields.io/badge/Power_BI-Business_Intelligence-yellow)

## Project Overview

FinGuard is an end-to-end financial transaction intelligence
and fraud risk analytics project designed to transform
large-scale financial transaction data into actionable
business insights.

The project aims to process approximately 6.36 million
synthetic financial transactions using an enterprise-style
medallion architecture, dimensional data modelling,
advanced analytics, and interactive business intelligence
reporting.

## Business Problem

Financial institutions and digital payment platforms
require effective transaction monitoring systems to
identify suspicious activities, evaluate financial risk,
and improve fraud detection strategies while minimizing
unnecessary investigation workload.

FinGuard aims to address these challenges through
data-driven analysis and decision support.

## Business Objectives

- Analyze transaction volume, value, and behaviour.
- Identify high-risk transaction types and accounts.
- Investigate fraud patterns and financial exposure.
- Evaluate existing fraud detection rules.
- Analyze detection accuracy and false positives.
- Develop interactive risk optimization scenarios.
- Deliver actionable business recommendations.

## Planned Technology Stack

| Technology | Application |
|---|---|
| Python | Data analysis and automation |
| Pandas & NumPy | Data manipulation |
| SciPy & Scikit-learn | Statistical and risk analysis |
| SQL | Advanced business analytics |
| Databricks | Cloud data processing |
| PySpark | Distributed data transformation |
| Delta Lake | Data storage and management |
| SQL Warehouse | Analytical query execution |
| Power BI | Business intelligence reporting |
| DAX | Business metrics and calculations |
| Power Query | Data transformation |
| Excel | Data reconciliation |
| Git & GitHub | Version control |

## Planned Data Architecture

```mermaid
flowchart TD
    A[Raw Transaction Data] --> B[Bronze Layer]
    B --> C[Silver Layer]
    C --> D[Gold Layer]
    D --> E[SQL Warehouse]
    E --> F[Power BI Semantic Model]
    F --> G[Interactive BI Reports]
    G --> H[Business Recommendations]
```

## Dataset

| Attribute | Details |
|---|---|
| Dataset | PaySim |
| Domain | Financial Transactions |
| Records | 6,362,620 |
| Data Type | Synthetic |
| Source | Kaggle |

[Download Dataset](https://www.kaggle.com/datasets/ealaxi/paysim1)

## Planned Power BI Report

1. Executive Overview
2. Transaction Intelligence
3. Fraud Risk Intelligence
4. Account Behaviour Analytics
5. Fraud Detection Performance
6. Risk Optimization & Recommendations

## Repository Structure

| Directory | Purpose |
|---|---|
| data/ | Raw and processed datasets |
| notebooks/ | Data engineering and analytical notebooks |
| sql/ | SQL scripts and business queries |
| src/ | Reusable Python utilities |
| powerbi/ | BI reports, DAX measures and themes |
| docs/ | Technical and business documentation |
| reports/ | Analytical findings and recommendations |
| tests/ | Data quality and validation tests |


## Business Documentation

| Document | Description |
|---|---|
| [Business Requirements](docs/business/business_requirements.md) | Business objectives and functional requirements |
| [Stakeholder Analysis](docs/business/stakeholder_analysis.md) | Stakeholder requirements and decision-making needs |
| [Project Scope](docs/business/project_scope.md) | Scope, assumptions, constraints and limitations |
| [KPI Dictionary](docs/business/kpi_dictionary.md) | Standardized definitions for 30 business metrics |
| [Business Questions](docs/business/business_questions.md) | 42 analytical questions across six business domains |


## Development Status

- [x] Project initialization
- [x] Local Python environment configuration
- [x] Business requirements documentation
- [ ] Data acquisition and profiling
- [ ] Bronze layer implementation
- [ ] Silver layer implementation
- [ ] Gold layer implementation
- [ ] SQL business analytics
- [ ] Python exploratory analysis
- [ ] Power BI data modelling
- [ ] DAX measure development
- [ ] Dashboard development
- [ ] Business recommendations
- [ ] Testing and validation

## Disclaimer

This project uses synthetic financial transaction data
for educational and portfolio purposes.

The findings do not represent actual financial
institutions, customers, or real-world fraud losses.
