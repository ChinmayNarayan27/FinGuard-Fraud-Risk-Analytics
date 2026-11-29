
# Stakeholder Analysis

## 1. Purpose

This document identifies the hypothetical business and
technical stakeholders of FinGuard and defines their
analytical requirements and decision-making needs.

## 2. Stakeholder Register

| ID | Stakeholder | Influence | Interest |
|---|---|---|---|
| ST-01 | Chief Risk Officer | High | High |
| ST-02 | Fraud Risk Manager | High | High |
| ST-03 | Fraud Analyst | Medium | High |
| ST-04 | Payments Operations Manager | High | High |
| ST-05 | Finance Manager | High | High |
| ST-06 | Data Engineering Team | Medium | High |
| ST-07 | BI and Analytics Team | Medium | High |

## 3. Stakeholder Requirements

### ST-01: Chief Risk Officer

- Overall fraud rate.
- Total fraudulent transaction exposure.
- Risk concentration across transaction types.
- Historical risk trends.
- Strategic risk management recommendations.

### ST-02: Fraud Risk Manager

- Detection precision and recall.
- False positive and false negative rates.
- Existing versus proposed detection rules.
- Risk threshold sensitivity.
- Expected investigation workload.

### ST-03: Fraud Analyst

- Suspicious transaction identification.
- High-risk account activity.
- Transaction frequency and amount patterns.
- Balance inconsistencies.
- Transaction-level drill-through.

### ST-04: Payments Operations Manager

- Transaction volume and value.
- Transaction type distribution.
- Peak transaction hours.
- Daily and hourly transaction trends.
- Operational impact of detection alerts.

### ST-05: Finance Manager

- Fraud-associated financial exposure.
- Average fraudulent transaction value.
- Missed fraud exposure.
- Financial exposure by transaction type.
- Potential scenario-based risk reduction.

### ST-06: Data Engineering Team

- Reliable ingestion pipelines.
- Data quality validation.
- Structured Delta tables.
- Reproducible data transformations.
- Documented data lineage.

### ST-07: BI and Analytics Team

- Consistent business metric definitions.
- Optimized dimensional data models.
- Reusable DAX measures.
- Validated SQL analytical outputs.
- Maintainable Power BI reports.

## 4. Stakeholder Deliverable Mapping

| Stakeholder | Primary Deliverable |
|---|---|
| Chief Risk Officer | Executive Overview |
| Fraud Risk Manager | Fraud Detection Performance |
| Fraud Analyst | Account Behaviour Analytics |
| Payments Operations Manager | Transaction Intelligence |
| Finance Manager | Fraud Risk Intelligence |
| Data Engineering Team | ETL Pipelines and Warehouse |
| BI and Analytics Team | Semantic Model and Reports |

## 5. Communication Plan

| Communication | Proposed Frequency |
|---|---|
| Executive risk summary | Weekly |
| Fraud performance review | Daily |
| Investigation monitoring | Daily |
| Data quality review | Every pipeline execution |
| Strategic recommendations | Monthly |

The communication frequencies are hypothetical
business requirements for this portfolio project.
The historical dataset does not support live monitoring.
