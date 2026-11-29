
# FinGuard - Dataset Documentation

## 1. Dataset Overview

FinGuard uses the PaySim Synthetic Financial Dataset
for Fraud Detection.

PaySim is a mobile-money simulation dataset designed
to reproduce financial transaction behaviour and
simulated fraudulent activity.

## 2. Source Information

| Attribute | Details |
|---|---|
| Dataset | PaySim |
| Author | Edgar Alonso Lopez-Rojas |
| Source | Kaggle |
| File Format | CSV |
| Expected Records | 6,362,620 |
| Expected Columns | 11 |
| Data Classification | Synthetic Financial Data |
| Time Granularity | Hourly Simulation Steps |

Source URL:
https://www.kaggle.com/datasets/ealaxi/paysim1

## 3. Original Research

Lopez-Rojas, E. A., Elmir, A., and Axelsson, S. (2016).
PaySim: A financial mobile money simulator for fraud
detection.

## 4. File Naming

Original file:
PS_20174392719_1491204439457_log.csv

Local standardized file:
paysim_transactions.csv

## 5. Directory Structure

- raw/ : Original source dataset.
- processed/ : Generated analytical data exports.

## 6. Data Acquisition Instructions

1. Download the dataset from Kaggle.
2. Extract the downloaded archive.
3. Rename the original CSV to paysim_transactions.csv.
4. Place the CSV inside data/raw/.
5. Execute the initial data profiling notebook.

## 7. Data Handling Policy

- Original source data must remain unchanged.
- Raw datasets must not be committed to GitHub.
- Transformations must occur in separate processing layers.
- Source record counts must be reconciled.
- Data quality issues must be documented.
- Dataset provenance must be maintained.
- Source amounts must retain their original units.
- Derived datasets must be reproducible.

## 8. Known Limitations

- The dataset is synthetic.
- Actual calendar timestamps are unavailable.
- Customer demographics are unavailable.
- Geographical attributes are unavailable.
- Merchant balance information is limited.
- Fraud labels represent simulated reference labels.
- Transaction amounts do not represent confirmed losses.

## 9. License and Attribution

Refer to the original Kaggle dataset page for
applicable license and usage conditions.

The original dataset author and research publication
are acknowledged as the data source.

## 10. Disclaimer

The dataset does not represent actual customers,
financial institutions, or confirmed financial losses.
