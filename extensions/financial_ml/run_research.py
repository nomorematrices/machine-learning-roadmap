"""Run the optional synthetic financial research bridge end to end."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from extensions.financial_ml.financial_data import (
    build_features,
    generate_synthetic_ohlcv,
)
from extensions.financial_ml.financial_methods import (
    backtest_long_only,
    block_bootstrap_ci,
    distribution_shift_report,
    rolling_time_splits,
    split_conformal_interval,
)


def _recall_threshold(labels: pd.Series, probabilities: np.ndarray) -> float:
    """Choose the highest validation threshold that keeps recall at least 0.6."""
    from sklearn.metrics import recall_score

    candidates = np.linspace(0.0, 1.0, 101)
    acceptable = [
        float(threshold)
        for threshold in candidates
        if recall_score(
            labels,
            probabilities >= threshold,
            zero_division=0,
        )
        >= 0.6
    ]
    return max(acceptable, default=0.0)


def main() -> None:
    ohlcv = generate_synthetic_ohlcv(random_state=42)
    features, forward_returns = build_features(ohlcv, lookback=20)
    dates = features.index.get_level_values("date")
    windows = list(rolling_time_splits(dates))
    if not windows:
        raise RuntimeError("synthetic series is too short for configured rolling windows")
    print(
        f"synthetic OHLCV rows={len(ohlcv)}; feature rows={len(features)}; "
        f"rolling folds={len(windows)}; symbols={ohlcv.symbol.nunique()}"
    )

    net_returns = []
    for fold_number, window in enumerate(windows, start=1):
        train_X, validation_X, test_X = (
            features.iloc[window.train],
            features.iloc[window.validation],
            features.iloc[window.test],
        )
        train_y, validation_y, test_y = (
            forward_returns.iloc[window.train],
            forward_returns.iloc[window.validation],
            forward_returns.iloc[window.test],
        )
        train_labels = (train_y > 0).astype(int)
        validation_labels = (validation_y > 0).astype(int)
        test_labels = (test_y > 0).astype(int)

        classifier = make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=1_000, random_state=42)
        )
        classifier.fit(train_X, train_labels)
        validation_probability = classifier.predict_proba(validation_X)[:, 1]
        threshold = _recall_threshold(validation_labels, validation_probability)
        fit_X = pd.concat([train_X, validation_X])
        fit_y = pd.concat([train_labels, validation_labels])
        classifier.fit(fit_X, fit_y)
        test_probability = classifier.predict_proba(test_X)[:, 1]
        test_prediction = (test_probability >= threshold).astype(int)
        print(
            f"fold={fold_number}; threshold={threshold:.2f}; "
            f"balanced_accuracy={balanced_accuracy_score(test_labels, test_prediction):.3f}; "
            f"ROC-AUC={roc_auc_score(test_labels, test_probability):.3f}"
        )

        selected = pd.Series(
            (test_probability >= threshold).astype(float), index=test_X.index
        )
        selected_count = selected.groupby(level="date").transform("sum")
        weights = selected.div(selected_count.replace(0.0, np.nan)).fillna(0.0)
        weight_panel = weights.unstack("symbol")
        return_panel = test_y.unstack("symbol")
        weight_panel = weight_panel.reindex(
            index=return_panel.index, columns=return_panel.columns, fill_value=0.0
        ).fillna(0.0)
        ledger = backtest_long_only(weight_panel, return_panel.fillna(0.0), 10.0)
        net_returns.extend(ledger["net_return"].to_list())

        regressor = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
        regressor.fit(train_X, train_y)
        validation_prediction = regressor.predict(validation_X)
        test_return_prediction = regressor.predict(test_X)
        lower, upper = split_conformal_interval(
            validation_y,
            validation_prediction,
            test_return_prediction,
            alpha=0.1,
        )
        coverage = np.mean(
            (test_y.to_numpy() >= lower) & (test_y.to_numpy() <= upper)
        )
        shift = distribution_shift_report(train_X, test_X)
        print(
            f"  conformal test coverage={coverage:.3f}; "
            f"max absolute mean shift={shift.mean_shift_reference_sd.abs().max():.2f} ref SD"
        )

    if net_returns:
        bootstrap_interval = block_bootstrap_ci(
            net_returns, block_size=min(20, len(net_returns)), random_state=42
        )
        print("cost-adjusted net mean interval (block bootstrap):", bootstrap_interval)
    print("All figures are synthetic research exercises, not expected market returns.")


if __name__ == "__main__":
    main()

