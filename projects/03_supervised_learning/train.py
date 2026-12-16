"""Compare leakage-safe classification and regression workflows on bundled data."""

from __future__ import annotations

import numpy as np
from sklearn.datasets import load_breast_cancer, load_diabetes
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import (
    classification_report, confusion_matrix, mean_absolute_error,
    mean_squared_error, r2_score,
)
from sklearn.model_selection import (
    KFold, StratifiedKFold, cross_validate, train_test_split,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def compare_classification() -> None:
    """Compare a baseline and two models, then evaluate the CV winner once."""
    dataset = load_breast_cancer(as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data, dataset.target, test_size=0.25, stratify=dataset.target,
        random_state=42,
    )
    candidates = {
        "majority baseline": DummyClassifier(strategy="most_frequent"),
        "logistic regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=2_000, random_state=42)
        ),
        "random forest": RandomForestClassifier(
            n_estimators=200, min_samples_leaf=2, random_state=42
        ),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    results = {}
    for name, estimator in candidates.items():
        scores = cross_validate(
            estimator, X_train, y_train, cv=cv,
            scoring={"f1": "f1", "recall": "recall"},
        )
        results[name] = scores["test_f1"].mean()
        print(
            f"classification CV {name}: "
            f"F1={scores['test_f1'].mean():.3f} "
            f"(SD={scores['test_f1'].std():.3f}), "
            f"recall={scores['test_recall'].mean():.3f}"
        )
    winner = max(results, key=results.get)
    model = candidates[winner].fit(X_train, y_train)
    prediction = model.predict(X_test)
    print(f"classification test winner={winner}")
    print(confusion_matrix(y_test, prediction))
    print(classification_report(
        y_test, prediction, target_names=dataset.target_names, zero_division=0
    ))


def compare_regression() -> None:
    """Compare a mean baseline, Ridge, and a forest on bundled diabetes data."""
    dataset = load_diabetes(as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data, dataset.target, test_size=0.25, random_state=42
    )
    candidates = {
        "mean baseline": DummyRegressor(strategy="mean"),
        "ridge": make_pipeline(StandardScaler(), Ridge(alpha=10.0)),
        "random forest": RandomForestRegressor(
            n_estimators=200, min_samples_leaf=3, random_state=42
        ),
    }
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    results = {}
    for name, estimator in candidates.items():
        scores = cross_validate(
            estimator, X_train, y_train, cv=cv,
            scoring="neg_mean_absolute_error",
        )
        results[name] = -scores["test_score"].mean()
        print(
            f"regression CV {name}: MAE={results[name]:.2f} "
            f"(SD={scores['test_score'].std():.2f})"
        )
    winner = min(results, key=results.get)
    model = candidates[winner].fit(X_train, y_train)
    prediction = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, prediction))
    print(
        f"regression test winner={winner}: "
        f"MAE={mean_absolute_error(y_test, prediction):.2f}, "
        f"RMSE={rmse:.2f}, R2={r2_score(y_test, prediction):.3f}"
    )


def main() -> None:
    """Run both tasks with fixed splits; no external dataset is downloaded."""
    compare_classification()
    compare_regression()


if __name__ == "__main__":
    main()
