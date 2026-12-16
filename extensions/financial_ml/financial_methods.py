"""Time-aware validation, long-only backtesting, and uncertainty examples."""

from __future__ import annotations

from dataclasses import dataclass
from math import ceil
from typing import Iterator, Sequence

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class TimeWindow:
    """Row positions for one ordered train/validation/test window."""

    train: np.ndarray
    validation: np.ndarray
    test: np.ndarray


def rolling_time_splits(
    dates: Sequence[object],
    train_periods: int = 400,
    validation_periods: int = 80,
    test_periods: int = 80,
    step_periods: int = 80,
    gap_periods: int = 1,
) -> Iterator[TimeWindow]:
    """Yield fixed-width chronological splits, preserving each panel date as a unit.

    ``dates`` may contain repeated sessions for multiple symbols. One full session
    is purged between train/validation and validation/test by the default gap.
    Returned arrays index the original input order, so callers can select with `.iloc`.
    """
    sizes = (train_periods, validation_periods, test_periods, step_periods)
    if any(size < 1 for size in sizes) or gap_periods < 0:
        raise ValueError("window sizes must be positive and gap_periods non-negative")
    date_series = pd.Series(pd.to_datetime(list(dates), errors="raise"))
    if date_series.empty or date_series.isna().any():
        raise ValueError("dates must be non-empty and non-missing")
    unique_dates = pd.Index(date_series.sort_values().unique())
    total = train_periods + validation_periods + test_periods + 2 * gap_periods
    for start in range(0, len(unique_dates) - total + 1, step_periods):
        train_end = start + train_periods
        validation_start = train_end + gap_periods
        validation_end = validation_start + validation_periods
        test_start = validation_end + gap_periods
        test_end = test_start + test_periods
        train_dates = unique_dates[start:train_end]
        validation_dates = unique_dates[validation_start:validation_end]
        test_dates = unique_dates[test_start:test_end]
        yield TimeWindow(
            train=np.flatnonzero(date_series.isin(train_dates).to_numpy()),
            validation=np.flatnonzero(date_series.isin(validation_dates).to_numpy()),
            test=np.flatnonzero(date_series.isin(test_dates).to_numpy()),
        )


def backtest_long_only(
    weights: pd.DataFrame,
    forward_returns: pd.DataFrame,
    transaction_cost_bps: float = 10.0,
) -> pd.DataFrame:
    """Compute gross/net portfolio returns under fully invested long-only limits.

    Inputs must have identical ordered date indexes and symbol columns. Weights are
    decided at close ``t`` and applied to supplied forward returns for ``t+1``.
    Total exposure must be at most 1; initial turnover is measured from cash.
    """
    if transaction_cost_bps < 0:
        raise ValueError("transaction_cost_bps must be non-negative")
    if not weights.index.equals(forward_returns.index) or not weights.columns.equals(
        forward_returns.columns
    ):
        raise ValueError("weights and forward_returns must have identical axes")
    weight_values = weights.to_numpy(dtype=float)
    return_values = forward_returns.to_numpy(dtype=float)
    if not np.isfinite(weight_values).all() or not np.isfinite(return_values).all():
        raise ValueError("weights and returns must be finite")
    if (weight_values < 0).any() or (weight_values > 1).any():
        raise ValueError("long-only weights must lie between 0 and 1")
    if (weight_values.sum(axis=1) > 1.0 + 1e-12).any():
        raise ValueError("total portfolio exposure must not exceed 1")
    weight_frame = weights.astype(float)
    turnover = weight_frame.diff().abs().sum(axis=1)
    if len(turnover):
        turnover.iloc[0] = weight_frame.iloc[0].abs().sum()
    gross = (weight_frame * forward_returns.astype(float)).sum(axis=1)
    cost = turnover * transaction_cost_bps / 10_000.0
    return pd.DataFrame(
        {
            "exposure": weight_frame.sum(axis=1),
            "gross_return": gross,
            "turnover": turnover,
            "transaction_cost": cost,
            "net_return": gross - cost,
        },
        index=weights.index,
    )


def block_bootstrap_ci(
    values: Sequence[float],
    block_size: int = 20,
    n_resamples: int = 2_000,
    alpha: float = 0.05,
    random_state: int = 42,
) -> tuple[float, float]:
    """Estimate a mean interval by resampling contiguous overlapping blocks."""
    data = np.asarray(values, dtype=float)
    if data.ndim != 1 or data.size == 0 or not np.isfinite(data).all():
        raise ValueError("values must be a non-empty finite one-dimensional sequence")
    if block_size < 1 or block_size > data.size or n_resamples < 1:
        raise ValueError("block_size and n_resamples must be positive and block fit data")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")
    rng = np.random.default_rng(random_state)
    block_count = ceil(data.size / block_size)
    means = np.empty(n_resamples, dtype=float)
    max_start = data.size - block_size
    for sample_index in range(n_resamples):
        starts = rng.integers(0, max_start + 1, size=block_count)
        sample = np.concatenate(
            [data[start : start + block_size] for start in starts]
        )[: data.size]
        means[sample_index] = sample.mean()
    lower, upper = np.quantile(means, [alpha / 2, 1 - alpha / 2])
    return float(lower), float(upper)


def split_conformal_interval(
    calibration_actual: Sequence[float],
    calibration_prediction: Sequence[float],
    test_prediction: Sequence[float],
    alpha: float = 0.1,
) -> tuple[np.ndarray, np.ndarray]:
    """Create absolute-residual split-conformal intervals from a past calibration set.

    The finite-sample order statistic is used. Coverage guarantees require exchangeable
    calibration/test examples; serial dependence and market drift can violate them.
    """
    actual = np.asarray(calibration_actual, dtype=float)
    predicted = np.asarray(calibration_prediction, dtype=float)
    test = np.asarray(test_prediction, dtype=float)
    if actual.ndim != 1 or predicted.shape != actual.shape or actual.size == 0:
        raise ValueError("calibration actual/prediction must be matching non-empty vectors")
    if test.ndim != 1 or test.size == 0:
        raise ValueError("test_prediction must be a non-empty vector")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")
    if not np.isfinite(actual).all() or not np.isfinite(predicted).all() or not np.isfinite(test).all():
        raise ValueError("calibration and test values must be finite")
    residuals = np.sort(np.abs(actual - predicted))
    rank = min(ceil((actual.size + 1) * (1 - alpha)), actual.size)
    quantile = residuals[rank - 1]
    return test - quantile, test + quantile


def distribution_shift_report(
    reference: pd.DataFrame, current: pd.DataFrame
) -> pd.DataFrame:
    """Report numeric mean shifts in reference-standard-deviation units and missingness."""
    columns = [
        name
        for name in reference.select_dtypes(include=[np.number]).columns
        if name in current.select_dtypes(include=[np.number]).columns
    ]
    if not columns:
        raise ValueError("reference and current must share numeric columns")
    rows = []
    for name in columns:
        ref = reference[name].astype(float)
        now = current[name].astype(float)
        scale = float(ref.std(ddof=1))
        if not np.isfinite(scale) or scale == 0:
            scale = 1.0
        rows.append(
            {
                "feature": name,
                "reference_mean": float(ref.mean()),
                "current_mean": float(now.mean()),
                "mean_shift_reference_sd": float((now.mean() - ref.mean()) / scale),
                "reference_missing_rate": float(ref.isna().mean()),
                "current_missing_rate": float(now.isna().mean()),
            }
        )
    return pd.DataFrame(rows).set_index("feature")

