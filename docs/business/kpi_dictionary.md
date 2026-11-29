
# Key Performance Indicator Dictionary

## 1. Purpose

This document establishes standardized definitions for
FinGuard business metrics to ensure consistency across
SQL, Python, Databricks, and Power BI.

## 2. Transaction Intelligence KPIs

| ID | KPI | Definition / Formula | Unit |
|---|---|---|---|
| TX-01 | Total Transactions | Count of valid transaction records | Count |
| TX-02 | Total Transaction Value | SUM(transaction amount) | Source currency |
| TX-03 | Average Transaction Value | Total value / Total transactions | Source currency |
| TX-04 | Unique Senders | DISTINCTCOUNT(sender ID) | Count |
| TX-05 | Unique Receivers | DISTINCTCOUNT(receiver ID) | Count |
| TX-06 | Transactions per Sender | Total transactions / Unique senders | Count |
| TX-07 | Transaction Volume Share | Category count / Total count | Percentage |
| TX-08 | Transaction Value Share | Category value / Total value | Percentage |

## 3. Fraud Risk KPIs

| ID | KPI | Definition / Formula | Unit |
|---|---|---|---|
| FR-01 | Fraud Transactions | Count where is_fraud = 1 | Count |
| FR-02 | Legitimate Transactions | Count where is_fraud = 0 | Count |
| FR-03 | Fraud Rate | Fraud transactions / Total transactions | Percentage |
| FR-04 | Fraud Exposure | SUM(amount) where is_fraud = 1 | Source currency |
| FR-05 | Fraud Exposure Rate | Fraud exposure / Total value | Percentage |
| FR-06 | Average Fraud Value | Fraud exposure / Fraud transactions | Source currency |
| FR-07 | Fraud Concentration | Group fraud count / Total fraud count | Percentage |

## 4. Fraud Detection Definitions

TP: Actual fraud correctly flagged.

FP: Legitimate transaction incorrectly flagged.

FN: Actual fraud not flagged.

TN: Legitimate transaction not flagged.

The existing fraud flag is evaluated against the
source dataset fraud label.

Candidate detection rules will be evaluated separately.

## 5. Fraud Detection KPIs

| ID | KPI | Definition / Formula | Unit |
|---|---|---|---|
| FD-01 | Total Flagged Transactions | Count of transactions flagged | Count |
| FD-02 | True Positives | Count of actual fraud flagged | Count |
| FD-03 | False Positives | Count of legitimate transactions flagged | Count |
| FD-04 | False Negatives | Count of actual fraud not flagged | Count |
| FD-05 | True Negatives | Count of legitimate transactions not flagged | Count |
| FD-06 | Precision | TP / (TP + FP) | Percentage |
| FD-07 | Recall | TP / (TP + FN) | Percentage |
| FD-08 | False Positive Rate | FP / (FP + TN) | Percentage |
| FD-09 | F1 Score | 2TP / (2TP + FP + FN) | Score |
| FD-10 | Fraud Value Capture Rate | Correctly flagged fraud value / Total fraud exposure | Percentage |

## 6. Trend and Data Quality KPIs

| ID | KPI | Definition / Formula | Unit |
|---|---|---|---|
| TR-01 | Daily Transaction Growth | (Current count - Previous count) / Previous count | Percentage |
| TR-02 | Daily Value Growth | (Current value - Previous value) / Previous value | Percentage |
| TR-03 | Rolling 7-Day Fraud Rate | Rolling fraud count / Rolling transaction count | Percentage |
| DQ-01 | Data Quality Pass Rate | Validated passing records / Records evaluated | Percentage |
| DQ-02 | Record Reconciliation Difference | Source count - Accounted-for record count | Count |

## 7. Calculation Standards

- Transaction-level metrics use the validated fact table.
- Invalid or quarantined records are reported separately.
- Percentages are calculated using consistent denominators.
- Division by zero returns NULL or BLANK.
- No-data results must not be represented as zero fraud.
- Currency values retain their original source units.
- Calculations retain precision until presentation.
- Fraud rate and fraud exposure rate are distinct metrics.
- Precision and recall must use the same evaluation set.
- Category share denominators respect intended report filters.
- Rolling fraud rates use summed counts, not averaged rates.
- Incomplete simulation days are identified separately.

## 8. Interpretation Standards

Fraud exposure represents the recorded transaction
amount associated with fraud-labelled activity.

It does not represent confirmed financial loss,
recovered funds, or realized fraud prevention savings.

A flagged transaction is an analytical alert and does
not establish that a transaction was actually prevented.

## 9. Validation Requirements

- SQL and Power BI KPI outputs must reconcile.
- Confusion matrix totals must reconcile with the
  eligible evaluation population.
- Fraud and legitimate counts must reconcile with
  valid binary-labelled transaction totals.
- Financial aggregations must avoid duplicate counting.
- Scenario-based metrics must be labelled as estimates.
