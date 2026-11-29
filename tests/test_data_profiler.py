
"""Unit tests for the FinGuard profiling module."""

import pandas as pd
import pytest

from src.data_profiler import (
    safe_divide,
    profile_transactions,
)


def test_safe_divide():
    assert safe_divide(10, 2) == 5


def test_safe_divide_zero_denominator():
    assert safe_divide(10, 0) is None


def test_safe_divide_zero_numerator():
    assert safe_divide(0, 10) == 0


def test_missing_source_file(tmp_path):

    missing_file = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        profile_transactions(missing_file)


def test_profile_transactions(tmp_path):

    sample = pd.DataFrame({
        "step": [1, 2, 3, 4],
        "type": [
            "PAYMENT",
            "TRANSFER",
            "CASH_OUT",
            "PAYMENT"
        ],
        "amount": [100, 200, 300, 400],
        "nameOrig": ["C1", "C2", "C3", "C4"],
        "oldbalanceOrg": [500, 500, 500, 500],
        "newbalanceOrig": [400, 300, 200, 100],
        "nameDest": ["M1", "C5", "C6", "M2"],
        "oldbalanceDest": [0, 0, 0, 0],
        "newbalanceDest": [0, 200, 300, 0],
        "isFraud": [0, 1, 1, 0],
        "isFlaggedFraud": [0, 1, 0, 0],
    })

    file_path = tmp_path / "test_transactions.csv"

    sample.to_csv(file_path, index=False)

    result = profile_transactions(
        file_path,
        chunk_size=2
    )

    assert result["dataset_overview"]["total_rows"] == 4

    assert result["profiling_metadata"]["total_chunks"] == 2

    assert result["fraud_metrics"]["fraud_transactions"] == 2

    assert result["fraud_metrics"]["fraud_rate_pct"] == 50

    assert result["transaction_metrics"][
        "total_transaction_value"
    ] == 1000

    assert result["fraud_metrics"]["fraud_exposure"] == 500

    assert result["detection_metrics"]["true_positive"] == 1

    assert result["detection_metrics"]["false_negative"] == 1

    assert result["detection_metrics"]["precision_pct"] == 100

    assert result["detection_metrics"]["recall_pct"] == 50

    assert result["data_quality"]["critical_invalid_rows"] == 0
