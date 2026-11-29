
# Project Scope

## 1. Project Objective

Develop an end-to-end analytical solution for financial
transaction intelligence, fraud risk assessment, and
fraud detection performance evaluation.

## 2. In Scope

### Data Engineering

- PaySim dataset acquisition.
- Batch data ingestion.
- Databricks-based data processing.
- Bronze, Silver and Gold architecture.
- Delta Lake storage.
- Data cleaning and feature engineering.
- Data quality validation.

### Data Warehousing

- Fact and dimension tables.
- Star schema data modelling.
- Business-specific analytical data marts.
- SQL Warehouse-based analytical querying.

### Data Analytics

- Transaction intelligence.
- Fraud pattern analysis.
- Fraud-associated financial exposure.
- Account behavioural analysis.
- Statistical and exploratory analysis.
- Fraud detection rule evaluation.
- Risk threshold scenario analysis.

### Business Intelligence

- Power BI semantic model.
- Advanced DAX measures.
- Interactive multi-page reports.
- Drill-through and filtering.
- Executive-level KPI monitoring.
- Business recommendations.

### Documentation

- Business requirements.
- Data dictionary.
- KPI definitions.
- Architecture diagrams.
- Data model diagrams.
- Analytical findings.
- Reproducibility instructions.

## 3. Out of Scope

- Real-time financial transaction processing.
- Production fraud blocking.
- Actual customer identity verification.
- Anti-money laundering regulatory compliance.
- Live banking API integration.
- Real-world financial loss estimation.
- Production machine learning deployment.
- Actual fraud investigation case management.
- Automated financial transactions.

## 4. Assumptions

- The source fraud labels are treated as reference labels
  for historical analytical evaluation.
- Each simulation step represents one hour.
- Transaction amounts use the source dataset's units.
- Any artificial calendar dates are explicitly documented.
- Proposed risk thresholds are analytical assumptions.
- Stakeholder roles represent a hypothetical organization.

## 5. Constraints

- Limited project development timeline.
- Databricks Free Edition compute restrictions.
- Synthetic financial transaction data.
- Limited simulation period.
- Limited customer and merchant attributes.
- Local Power BI hardware and memory constraints.

## 6. Data Limitations

The dataset does not contain:

- Customer age or demographic information.
- Actual geographical locations.
- Device information or IP addresses.
- Transaction authentication information.
- Actual investigation outcomes.
- Fraud recovery information.
- Chargeback and dispute information.

Therefore, these attributes will not be fabricated
or used to make unsupported analytical claims.

## 7. Risk Management

| Risk | Mitigation |
|---|---|
| Large dataset size | PySpark and aggregated data marts |
| Class imbalance | Precision, recall and fraud-specific metrics |
| Data leakage | Time-aware and feature-aware evaluation |
| Invalid account balances | Transaction-specific validation |
| Compute restrictions | Efficient transformations and batch execution |
| BI performance | Optimized models and aggregation tables |
| Credential exposure | Git ignore rules and secure configuration |
| Misleading conclusions | Document data limitations and assumptions |

## 8. Definition of Done

- Complete documented ingestion pipeline.
- Validated Silver and Gold datasets.
- Functional dimensional data model.
- Reproducible SQL and Python analyses.
- Six interactive report pages.
- Verified business metrics.
- Evidence-based recommendations.
- Published GitHub documentation.
