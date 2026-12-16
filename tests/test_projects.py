from pathlib import Path
from runpy import run_path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
generate_churn_data = run_path(
    str(ROOT / "projects/06_end_to_end_ml/generate_data.py")
)["generate_churn_data"]
market_functions = run_path(
    str(ROOT / "projects/07_optional_market_prediction/market_demo.py")
)
make_next_direction = market_functions["make_next_direction"]
synthetic_prices = market_functions["synthetic_prices"]


def test_churn_generator_is_seeded_and_has_documented_columns() -> None:
    first = generate_churn_data(n_samples=100, random_state=11)
    second = generate_churn_data(n_samples=100, random_state=11)
    pd.testing.assert_frame_equal(first, second)
    assert set(first.columns) == {
        "tenure_months",
        "monthly_fee",
        "support_calls_90d",
        "plan_type",
        "auto_pay",
        "churned",
    }
    assert set(first["churned"].unique()) <= {0, 1}


def test_market_features_are_ordered_and_drop_unknown_next_return() -> None:
    prices = synthetic_prices(n_days=120, random_state=7).sample(frac=1, random_state=2)
    features, target = make_next_direction(prices)
    ordered = prices.sort_values("date").reset_index(drop=True)
    daily_return = ordered["close"].pct_change()
    assert len(features) == 114
    assert features.iloc[0]["return_lag_0"] == daily_return.iloc[5]
    assert target.iloc[0] == int(daily_return.iloc[6] > 0)
    assert features.notna().all().all()

