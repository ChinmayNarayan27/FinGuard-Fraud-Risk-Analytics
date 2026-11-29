# FinGuard - Initial Data Quality Report

## 1. Report Information

| Attribute | Details |
|---|---|
| Dataset | PaySim |
| Method | Chunk-based profiling |
| Profiled At | 2026-11-29T12:11:20.501980+00:00 |
| Total Records | 6,362,620 |
| Total Columns | 11 |
| Chunk Size | 100,000 |

## 2. Dataset Quality Summary

| Quality Metric | Observed Value |
|---|---:|
| Total Missing Cells | 0 |
| Within-Chunk Duplicates | 0 |
| Invalid Transaction Types | 0 |
| Invalid Fraud Labels | 0 |
| Invalid Flag Labels | 0 |
| Invalid Amounts | 0 |
| Invalid Simulation Steps | 0 |
| Missing Account Identifiers | 0 |
| Critical Invalid Records | 0 |
| Critical Validation Pass Rate | 100.0000% |

## 3. Transaction Baseline

| Metric | Observed Value |
|---|---:|
| Total Transaction Value | 1,144,392,944,759.77 |
| Average Transaction Value | 179,861.90 |
| Minimum Transaction Amount | 0.00 |
| Maximum Transaction Amount | 92,445,516.64 |

## 4. Fraud Risk Baseline

| Metric | Observed Value |
|---|---:|
| Fraud Transactions | 8,213 |
| Legitimate Transactions | 6,354,407 |
| Fraud Rate | 0.1291% |
| Fraud Exposure | 12,056,415,427.84 |
| Fraud Exposure Rate | 1.0535% |

## 5. Existing Fraud Flag Performance

| Metric | Observed Value |
|---|---:|
| True Positives | 16 |
| False Positives | 0 |
| False Negatives | 8,197 |
| True Negatives | 6,354,407 |
| Precision | 100.0000% |
| Recall | 0.1948% |
| Accuracy | 99.8712% |
| Missed Fraud Exposure | 11,978,629,864.15 |

## 6. Reconciliation Checks

| Validation Check | Status |
|---|---|
| Source row count matches expected count | PASS |
| Source column count matches expected count | PASS |
| Fraud and legitimate counts reconcile | PASS |
| Valid transaction category counts reconcile | PASS |
| Confusion matrix reconciles | PASS |
| Data quality counts reconcile | PASS |
| Fraud exposure does not exceed total value | PASS |
| Temporal counts reconcile | PASS |

## 7. Limitations and Observations

- Duplicate checks are limited to individual chunks.
- Global duplicate analysis is deferred to Databricks.
- Zero balances are not automatically treated as missing.
- Non-finite financial values include missing values.
- Financial totals retain the original dataset units.
- Floating-point baseline totals require tolerance-based reconciliation.
- Fraud exposure does not represent confirmed financial loss.
- The existing flag represents a simulator rule.
- Baseline metrics precede final Silver-layer validation.
- No source records were modified or removed.

## 8. Next Steps

- Configure the Databricks environment.
- Implement the Bronze ingestion pipeline.
- Reconcile Bronze records with the source baseline.
- Perform global duplicate and schema validation.
- Develop transaction-specific transformation rules.

## Disclaimer

This report is based on synthetic financial data and is intended for analytical and educational purposes.