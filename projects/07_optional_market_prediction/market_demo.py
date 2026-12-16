"""Toy time-ordered market-direction experiment; makes no return prediction claim."""

from __future__ import annotations

import sys

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, roc_auc_score
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def synthetic_prices(n_days: int = 600, random_state: int = 42) -> pd.DataFrame:
    """Create a deterministic random-walk-like close series for code practice."""
    if n_days < 100:
        raise ValueError("n_days must be at least 100 for chronological evaluation")
    rng = np.random.default_rng(random_state)
    daily_return = rng.normal(0.0002, 0.01, size=n_days)
    close = 100.0 * np.exp(np.cumsum(daily_return))
    dates = pd.date_range("2020-01-01", periods=n_days, freq="B")
    return pd.DataFrame({"date": dates, "close": close})


def make_next_direction(frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Use returns known at close t to predict the sign of return at t+1."""
    required = {"date", "close"}
    if not required <= set(frame.columns):
        raise ValueError("market data must contain date and close columns")
    data = frame[["date", "close"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="raise", utc=True)
    data = data.sort_values("date").drop_duplicates("date").reset_index(drop=True)
    if (data["close"] <= 0).any() or data["close"].isna().any():
        raise ValueError("close values must be positive and non-missing")
    returns = data["close"].pct_change()
    features = pd.DataFrame(
        {f"return_lag_{lag}": returns.shift(lag) for lag in range(5)}, index=data.index
    )
    forward_return = returns.shift(-1)
    target = (forward_return > 0).astype(int)
    valid = features.notna().all(axis=1) & forward_return.notna()
    return (
        features.loc[valid].reset_index(drop=True),
        target.loc[valid].reset_index(drop=True),
    )


def main() -> None:
    frame = pd.read_csv(sys.argv[1]) if len(sys.argv) > 1 else synthetic_prices()
    features, target = make_next_direction(frame)
    split = int(len(features) * 0.8)
    # Purge the row whose next-period label reaches across the train/test boundary.
    X_train, X_test = features.iloc[: split - 1], features.iloc[split:]
    y_train, y_test = target.iloc[: split - 1], target.iloc[split:]
    model = make_pipeline(StandardScaler(), LogisticRegression(random_state=42))
    folds = TimeSeriesSplit(n_splits=5, gap=1)
    cv_score = cross_val_score(
        model, X_train, y_train, cv=folds, scoring="balanced_accuracy"
    )
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    print("This is an educational experiment, not an investment strategy.")
    print(f"ordered rows: {len(features)}; train={len(X_train)}; test={len(X_test)}")
    baseline_score = balanced_accuracy_score(y_test, baseline.predict(X_test))
    print("baseline balanced accuracy:", round(baseline_score, 3))
    print("walk-forward CV balanced accuracy:", cv_score.round(3))
    test_score = balanced_accuracy_score(y_test, model.predict(X_test))
    print("test balanced accuracy:", round(test_score, 3))
    print("test ROC-AUC:", round(roc_auc_score(y_test, probabilities), 3))


if __name__ == "__main__":
    main()

