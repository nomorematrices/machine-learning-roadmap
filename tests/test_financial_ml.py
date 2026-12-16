import numpy as np
import pandas as pd
import pytest

from extensions.financial_ml.financial_data import (
    build_features,
    generate_synthetic_ohlcv,
    validate_ohlcv,
)
from extensions.financial_ml.financial_methods import (
    backtest_long_only,
    block_bootstrap_ci,
    distribution_shift_report,
    rolling_time_splits,
    split_conformal_interval,
)


def test_synthetic_ohlcv_is_valid_reproducible_and_includes_delisted_asset() -> None:
    first = generate_synthetic_ohlcv(n_periods=120, random_state=17)
    second = generate_synthetic_ohlcv(n_periods=120, random_state=17)
    validate_ohlcv(first)
    pd.testing.assert_frame_equal(first, second)
    last_dates = first.groupby("symbol")["date"].max()
    assert last_dates.nunique() > 1


def test_features_are_lagged_and_targets_are_next_session_returns() -> None:
    data = generate_synthetic_ohlcv(n_periods=100, random_state=9)
    features, target = build_features(data, lookback=5)
    assert features.index.equals(target.index)
    row = features.index[0]
    symbol_history = data.loc[data.symbol == row[1]].sort_values("date")
    position = np.flatnonzero(symbol_history.date.to_numpy() == row[0].to_datetime64())[0]
    expected_target = (
        symbol_history.iloc[position + 1].close / symbol_history.iloc[position].close - 1
    )
    assert target.iloc[0] == pytest.approx(expected_target)

    changed = data.copy()
    changed_date = pd.Timestamp(changed.date.unique()[60])
    changed_row = (changed.symbol == "SYN_A") & (changed.date == changed_date)
    changed.loc[changed_row, "close"] *= 1.1
    changed.loc[changed_row, "high"] *= 1.1
    altered_features, _ = build_features(changed, lookback=5)
    earlier = features.index.get_level_values("date") < changed_date
    pd.testing.assert_frame_equal(features.loc[earlier], altered_features.loc[earlier])


def test_rolling_splits_keep_dates_together_and_in_time_order() -> None:
    dates = pd.date_range("2024-01-01", periods=50, freq="B").repeat(2)
    windows = list(
        rolling_time_splits(
            dates,
            train_periods=20,
            validation_periods=5,
            test_periods=5,
            step_periods=10,
            gap_periods=1,
        )
    )
    assert windows
    for window in windows:
        train_dates = dates[window.train]
        validation_dates = dates[window.validation]
        test_dates = dates[window.test]
        assert train_dates.max() < validation_dates.min() < test_dates.min()
        assert len(window.train) == len(set(train_dates)) * 2
        assert len(window.validation) == len(set(validation_dates)) * 2


def test_long_only_backtest_charges_turnover_and_rejects_leverage() -> None:
    index = pd.date_range("2025-01-01", periods=2, freq="B")
    weights = pd.DataFrame([[0.6, 0.2], [0.3, 0.3]], index=index, columns=["A", "B"])
    returns = pd.DataFrame([[0.01, -0.02], [0.00, 0.01]], index=index, columns=["A", "B"])
    ledger = backtest_long_only(weights, returns, transaction_cost_bps=10)
    assert ledger.iloc[0].gross_return == pytest.approx(0.002)
    assert ledger.iloc[0].turnover == pytest.approx(0.8)
    assert ledger.iloc[0].transaction_cost == pytest.approx(0.0008)
    assert ledger.iloc[0].net_return == pytest.approx(0.0012)

    overexposed = weights.copy()
    overexposed.iloc[0] = [0.8, 0.3]
    with pytest.raises(ValueError, match="exposure"):
        backtest_long_only(overexposed, returns, transaction_cost_bps=10)


def test_uncertainty_and_shift_helpers_are_reproducible_and_interpretable() -> None:
    values = np.arange(20, dtype=float)
    first = block_bootstrap_ci(values, block_size=4, n_resamples=500, random_state=3)
    second = block_bootstrap_ci(values, block_size=4, n_resamples=500, random_state=3)
    assert first == second
    assert first[0] < values.mean() < first[1]

    lower, upper = split_conformal_interval(
        [1.1, 1.2, 1.3, 1.4], [1.0, 1.0, 1.0, 1.0], [0.5], alpha=0.2
    )
    assert lower[0] == pytest.approx(0.1)
    assert upper[0] == pytest.approx(0.9)

    report = distribution_shift_report(
        pd.DataFrame({"x": np.arange(10, dtype=float)}),
        pd.DataFrame({"x": np.arange(10, dtype=float) + 4}),
    )
    assert report.loc["x", "mean_shift_reference_sd"] > 1

