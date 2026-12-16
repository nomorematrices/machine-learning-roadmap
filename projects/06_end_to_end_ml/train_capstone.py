"""Run a reproducible, leakage-safe model selection and error analysis workflow."""

from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    log_loss,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from generate_data import generate_churn_data


ROOT = Path(__file__).resolve().parents[2]
NUMERIC = ["tenure_months", "monthly_fee", "support_calls_90d", "support_call_rate"]
CATEGORICAL = ["plan_type", "auto_pay"]


def build_pipeline(classifier: object) -> Pipeline:
    """Build train-fitted numeric/categorical preprocessing plus classifier."""
    numeric = Pipeline(
        [("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]
    )
    categorical = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    preprocessing = ColumnTransformer(
        [("numeric", numeric, NUMERIC), ("categorical", categorical, CATEGORICAL)]
    )
    return Pipeline([("preprocess", preprocessing), ("model", classifier)])


def main() -> None:
    data_path = ROOT / "datasets/processed/synthetic_churn.csv"
    if data_path.exists():
        data = pd.read_csv(data_path)
    else:
        data = generate_churn_data()
        data_path.parent.mkdir(parents=True, exist_ok=True)
        data.to_csv(data_path, index=False)
        print(f"Generated local data: {data_path}")
    data["support_call_rate"] = (
        10 * data["support_calls_90d"] / data["tenure_months"].clip(lower=1)
    )
    data["auto_pay"] = data["auto_pay"].map({True: "yes", False: "no"})
    print("schema:\n", data.dtypes)
    print("missing fraction:\n", data.isna().mean().round(3))
    print("numeric summary:\n", data[NUMERIC].describe().round(2))
    X, y = data[NUMERIC + CATEGORICAL], data["churned"]
    X[CATEGORICAL] = X[CATEGORICAL].astype(object)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    X_fit, X_validation, y_fit, y_validation = train_test_split(
        X_train, y_train, test_size=0.2, stratify=y_train, random_state=43
    )
    print(
        f"rows={len(data)}; positive_rate={y.mean():.3f}; "
        f"train={len(X_train)}; test={len(X_test)}"
    )
    majority = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    candidates = [
        (
            "logistic",
            build_pipeline(LogisticRegression(max_iter=1_000)),
            {"model__C": [0.2, 1.0, 5.0]},
        ),
        (
            "forest",
            build_pipeline(RandomForestClassifier(random_state=42, n_jobs=1)),
            {"model__max_depth": [3, None], "model__min_samples_leaf": [2, 8]},
        ),
    ]
    results = []
    for name, pipeline, grid in candidates:
        search = GridSearchCV(pipeline, grid, scoring="roc_auc", cv=cv, n_jobs=1)
        search.fit(X_fit, y_fit)
        results.append((search.best_score_, name, search.best_estimator_))
        print(
            f"{name} best CV ROC-AUC={search.best_score_:.3f}; "
            f"params={search.best_params_}"
        )
    _, chosen_name, chosen = max(results, key=lambda item: item[0])
    validation_probability = chosen.predict_proba(X_validation)[:, 1]
    thresholds = [
        threshold
        for threshold in [index / 100 for index in range(101)]
        if recall_score(
            y_validation,
            (validation_probability >= threshold).astype(int),
            zero_division=0,
        )
        >= 0.8
    ]
    threshold = max(thresholds)
    print(f"validation threshold for recall >= 0.8: {threshold:.2f}")
    chosen.fit(X_train, y_train)
    probability = chosen.predict_proba(X_test)[:, 1]
    prediction = (probability >= threshold).astype(int)
    baseline_prediction = majority.predict(X_test)
    print(f"chosen model: {chosen_name}")
    baseline_accuracy = accuracy_score(y_test, baseline_prediction)
    print("majority baseline accuracy:", round(baseline_accuracy, 3))
    print("test confusion matrix:\n", confusion_matrix(y_test, prediction))
    print(
        "test precision/recall/F1/ROC-AUC/log-loss:",
        round(precision_score(y_test, prediction, zero_division=0), 3),
        round(recall_score(y_test, prediction, zero_division=0), 3),
        round(f1_score(y_test, prediction, zero_division=0), 3),
        round(roc_auc_score(y_test, probability), 3),
        round(log_loss(y_test, probability), 3),
    )
    errors = X_test.copy()
    errors["actual"] = y_test
    errors["predicted"] = prediction
    errors["probability"] = probability.round(3)
    false_positives = errors[(errors.actual == 0) & (errors.predicted == 1)].head(5)
    false_negatives = errors[(errors.actual == 1) & (errors.predicted == 0)].head(5)
    print("sample false positives:\n", false_positives)
    print("sample false negatives:\n", false_negatives)


if __name__ == "__main__":
    main()

