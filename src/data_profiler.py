
"""
FinGuard - Memory-Efficient Data Profiling Module

Purpose:
    Profile large financial transaction datasets using
    chunk-based processing without loading the entire
    dataset into system memory.

Project: FinGuard
Version: 1.0.0
"""

from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import math
import time

import pandas as pd
import numpy as np


EXPECTED_COLUMNS = [
    "step",
    "type",
    "amount",
    "nameOrig",
    "oldbalanceOrg",
    "newbalanceOrig",
    "nameDest",
    "oldbalanceDest",
    "newbalanceDest",
    "isFraud",
    "isFlaggedFraud",
]

TRANSACTION_TYPES = {
    "CASH_IN",
    "CASH_OUT",
    "TRANSFER",
    "PAYMENT",
    "DEBIT",
}

FINANCIAL_COLUMNS = [
    "amount",
    "oldbalanceOrg",
    "newbalanceOrig",
    "oldbalanceDest",
    "newbalanceDest",
]


def safe_divide(numerator, denominator):
    """Return None when the denominator is zero."""
    return numerator / denominator if denominator else None


def profile_transactions(
    file_path: Path,
    chunk_size: int = 100_000,
) -> dict:
    """
    Generate dataset-wide profiling metrics using
    memory-efficient chunk-based processing.

    Parameters
    ----------
    file_path : Path
        Location of the source transaction CSV.

    chunk_size : int
        Number of records processed per iteration.

    Returns
    -------
    dict
        Dataset profiling and baseline metrics.
    """

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    start_time = time.perf_counter()

    # Initialize dataset-wide counters
    total_rows = 0
    total_chunks = 0

    missing_values = Counter()
    negative_values = Counter()
    non_finite_values = Counter()
    zero_values = Counter()

    transaction_types = Counter()
    fraud_by_type = Counter()
    value_by_type = Counter()
    fraud_value_by_type = Counter()

    daily_transactions = Counter()
    daily_fraud = Counter()

    invalid_transaction_types = 0
    invalid_fraud_labels = 0
    invalid_flag_labels = 0
    invalid_steps = 0
    invalid_amounts = 0
    missing_account_ids = 0

    critical_invalid_rows = 0

    within_chunk_duplicates = 0

    fraud_count = 0
    legitimate_count = 0
    flagged_count = 0

    transaction_value_parts = []
    fraud_value_parts = []

    min_amount = float("inf")
    max_amount = float("-inf")

    min_step = float("inf")
    max_step = float("-inf")

    # Existing fraud flag evaluation
    true_positive = 0
    false_positive = 0
    false_negative = 0
    true_negative = 0

    captured_fraud_parts = []
    missed_fraud_parts = []

    # Inspect source schema before processing
    source_columns = pd.read_csv(
        file_path,
        nrows=0
    ).columns.tolist()

    if set(source_columns) != set(EXPECTED_COLUMNS):
        raise ValueError("Unexpected source schema.")

    # Process the dataset in independent chunks
    for chunk in pd.read_csv(
        file_path,
        chunksize=chunk_size,
        dtype={
            "type": "string",
            "nameOrig": "string",
            "nameDest": "string",
        },
    ):

        total_chunks += 1
        total_rows += len(chunk)

        # ---------------------------------------
        # 1. Missing values
        # ---------------------------------------
        missing_values.update(
            chunk.isna().sum().to_dict()
        )

        # ---------------------------------------
        # 2. Exact duplicates within each chunk
        # ---------------------------------------
        within_chunk_duplicates += int(
            chunk.duplicated().sum()
        )

        # ---------------------------------------
        # 3. Normalize numeric values for profiling
        # ---------------------------------------
        numeric = chunk[
            FINANCIAL_COLUMNS
            + ["step", "isFraud", "isFlaggedFraud"]
        ].apply(pd.to_numeric, errors="coerce")

        amount = numeric["amount"]
        step = numeric["step"]
        fraud_label = numeric["isFraud"]
        flag_label = numeric["isFlaggedFraud"]

        # ---------------------------------------
        # 4. Financial field validation
        # ---------------------------------------
        for column in FINANCIAL_COLUMNS:

            values = numeric[column]
            finite = np.isfinite(values)

            negative_values[column] += int(
                (finite & (values < 0)).sum()
            )

            zero_values[column] += int(
                (values == 0).sum()
            )

            non_finite_values[column] += int(
                (~finite).sum()
            )

        amount_valid = (
            np.isfinite(amount)
            & (amount >= 0)
        )

        invalid_amounts += int(
            (~amount_valid).sum()
        )

        # ---------------------------------------
        # 5. Domain validation
        # ---------------------------------------
        type_valid = chunk["type"].isin(
            TRANSACTION_TYPES
        )

        fraud_valid = fraud_label.isin([0, 1])
        flag_valid = flag_label.isin([0, 1])

        step_valid = (
            np.isfinite(step)
            & (step >= 1)
            & (step % 1 == 0)
        )

        sender_valid = (
            chunk["nameOrig"]
            .fillna("")
            .str.strip()
            .ne("")
        )

        receiver_valid = (
            chunk["nameDest"]
            .fillna("")
            .str.strip()
            .ne("")
        )

        invalid_transaction_types += int(
            (~type_valid).sum()
        )

        invalid_fraud_labels += int(
            (~fraud_valid).sum()
        )

        invalid_flag_labels += int(
            (~flag_valid).sum()
        )

        invalid_steps += int(
            (~step_valid).sum()
        )

        missing_account_ids += int(
            (~(sender_valid & receiver_valid)).sum()
        )

        critical_valid = (
            amount_valid
            & type_valid
            & fraud_valid
            & flag_valid
            & step_valid
            & sender_valid
            & receiver_valid
        )

        critical_invalid_rows += int(
            (~critical_valid).sum()
        )

        # ---------------------------------------
        # 6. Transaction and fraud counts
        # ---------------------------------------
        fraud_mask = fraud_label.eq(1)
        legitimate_mask = fraud_label.eq(0)
        flagged_mask = flag_label.eq(1)

        fraud_count += int(fraud_mask.sum())
        legitimate_count += int(legitimate_mask.sum())
        flagged_count += int(flagged_mask.sum())

        # ---------------------------------------
        # 7. Financial baseline metrics
        # ---------------------------------------
        valid_amount = amount[amount_valid]

        transaction_value_parts.append(
            float(valid_amount.sum())
        )

        fraud_value_parts.append(
            float(amount[fraud_mask & amount_valid].sum())
        )

        if not valid_amount.empty:
            min_amount = min(
                min_amount,
                float(valid_amount.min())
            )

            max_amount = max(
                max_amount,
                float(valid_amount.max())
            )

        # ---------------------------------------
        # 8. Transaction category analysis
        # ---------------------------------------
        transaction_types.update(
            chunk.loc[type_valid, "type"]
            .value_counts()
            .to_dict()
        )

        fraud_by_type.update(
            chunk.loc[fraud_mask & type_valid, "type"]
            .value_counts()
            .to_dict()
        )

        category_amounts = chunk.loc[
            amount_valid & type_valid, ["type"]
        ].assign(
            amount=amount[amount_valid & type_valid]
        )

        value_by_type.update(
            category_amounts.groupby("type")["amount"]
            .sum()
            .to_dict()
        )

        fraud_amounts = chunk.loc[
            fraud_mask & amount_valid & type_valid,
            ["type"]
        ].assign(
            amount=amount[
                fraud_mask & amount_valid & type_valid
            ]
        )

        fraud_value_by_type.update(
            fraud_amounts.groupby("type")["amount"]
            .sum()
            .to_dict()
        )

        # ---------------------------------------
        # 9. Temporal analysis
        # ---------------------------------------
        valid_steps = step[step_valid]

        if not valid_steps.empty:

            min_step = min(
                min_step,
                float(valid_steps.min())
            )

            max_step = max(
                max_step,
                float(valid_steps.max())
            )

            simulation_day = (
                (valid_steps - 1) // 24 + 1
            ).astype("int64")

            daily_transactions.update(
                simulation_day.value_counts().to_dict()
            )

            daily_fraud.update(
                simulation_day[
                    fraud_mask.loc[simulation_day.index]
                ].value_counts().to_dict()
            )

        # ---------------------------------------
        # 10. Existing fraud detection evaluation
        # ---------------------------------------
        eligible = fraud_valid & flag_valid

        tp = eligible & fraud_mask & flagged_mask
        fp = eligible & legitimate_mask & flagged_mask
        fn = eligible & fraud_mask & ~flagged_mask
        tn = eligible & legitimate_mask & ~flagged_mask

        true_positive += int(tp.sum())
        false_positive += int(fp.sum())
        false_negative += int(fn.sum())
        true_negative += int(tn.sum())

        captured_fraud_parts.append(
            float(amount[tp & amount_valid].sum())
        )

        missed_fraud_parts.append(
            float(amount[fn & amount_valid].sum())
        )

        # Progress logging
        if total_chunks % 10 == 0:
            print(
                f"Processed {total_rows:,} records "
                f"across {total_chunks} chunks."
            )

    # Combine aggregated results
    total_value = math.fsum(transaction_value_parts)
    fraud_value = math.fsum(fraud_value_parts)
    captured_value = math.fsum(captured_fraud_parts)
    missed_value = math.fsum(missed_fraud_parts)

    valid_label_count = fraud_count + legitimate_count

    evaluation_count = (
        true_positive
        + false_positive
        + false_negative
        + true_negative
    )

    elapsed_time = time.perf_counter() - start_time

    results = {
        "profiling_metadata": {
            "dataset": "PaySim",
            "file_name": file_path.name,
            "file_size_bytes": file_path.stat().st_size,
            "profiled_at_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "chunk_size": chunk_size,
            "total_chunks": total_chunks,
            "execution_seconds": round(elapsed_time, 2),
        },

        "dataset_overview": {
            "total_rows": total_rows,
            "total_columns": len(source_columns),
            "columns": source_columns,
        },

        "data_quality": {
            "missing_values": dict(missing_values),
            "negative_values": dict(negative_values),
            "zero_values": dict(zero_values),
            "non_finite_values": dict(non_finite_values),
            "within_chunk_duplicates": (
                within_chunk_duplicates
            ),
            "invalid_transaction_types": (
                invalid_transaction_types
            ),
            "invalid_fraud_labels": invalid_fraud_labels,
            "invalid_flag_labels": invalid_flag_labels,
            "invalid_steps": invalid_steps,
            "invalid_amounts": invalid_amounts,
            "missing_account_ids": missing_account_ids,
            "critical_invalid_rows": critical_invalid_rows,
            "critical_valid_rows": (
                total_rows - critical_invalid_rows
            ),
        },

        "transaction_metrics": {
            "total_transaction_value": total_value,
            "average_transaction_value": safe_divide(
                total_value,
                total_rows - invalid_amounts
            ),
            "minimum_transaction_amount": (
                min_amount if math.isfinite(min_amount)
                else None
            ),
            "maximum_transaction_amount": (
                max_amount if math.isfinite(max_amount)
                else None
            ),
            "transaction_count_by_type": dict(
                transaction_types
            ),
            "transaction_value_by_type": dict(
                value_by_type
            ),
        },

        "fraud_metrics": {
            "fraud_transactions": fraud_count,
            "legitimate_transactions": legitimate_count,
            "valid_fraud_labels": valid_label_count,
            "fraud_rate_pct": safe_divide(
                fraud_count * 100,
                valid_label_count
            ),
            "fraud_exposure": fraud_value,
            "average_fraud_value": safe_divide(
                fraud_value,
                fraud_count
            ),
            "fraud_exposure_rate_pct": safe_divide(
                fraud_value * 100,
                total_value
            ),
            "fraud_count_by_type": dict(fraud_by_type),
            "fraud_value_by_type": dict(
                fraud_value_by_type
            ),
        },

        "detection_metrics": {
            "flagged_transactions": flagged_count,
            "evaluation_population": evaluation_count,
            "true_positive": true_positive,
            "false_positive": false_positive,
            "false_negative": false_negative,
            "true_negative": true_negative,
            "precision_pct": safe_divide(
                true_positive * 100,
                true_positive + false_positive
            ),
            "recall_pct": safe_divide(
                true_positive * 100,
                true_positive + false_negative
            ),
            "false_positive_rate_pct": safe_divide(
                false_positive * 100,
                false_positive + true_negative
            ),
            "accuracy_pct": safe_divide(
                (true_positive + true_negative) * 100,
                evaluation_count
            ),
            "f1_score": safe_divide(
                2 * true_positive,
                2 * true_positive
                + false_positive
                + false_negative
            ),
            "captured_fraud_value": captured_value,
            "missed_fraud_value": missed_value,
            "fraud_value_capture_rate_pct": safe_divide(
                captured_value * 100,
                captured_value + missed_value
            ),
        },

        "temporal_metrics": {
            "minimum_step": (
                int(min_step) if math.isfinite(min_step)
                else None
            ),
            "maximum_step": (
                int(max_step) if math.isfinite(max_step)
                else None
            ),
            "daily_transactions": dict(
                sorted(daily_transactions.items())
            ),
            "daily_fraud_transactions": dict(
                sorted(daily_fraud.items())
            ),
        },
    }

    print("\nDataset profiling completed successfully.")
    print(f"Total records: {total_rows:,}")
    print(f"Total chunks: {total_chunks}")
    print(f"Execution time: {elapsed_time:.2f} seconds")

    return results
