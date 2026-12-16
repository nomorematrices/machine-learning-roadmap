"""Generate a fully local, seeded synthetic churn dataset."""

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]


def generate_churn_data(n_samples: int = 1_200, random_state: int = 42) -> pd.DataFrame:
    """Create features measured before a synthetic binary churn outcome."""
    if n_samples < 20:
        raise ValueError("n_samples must be at least 20")
    rng = np.random.default_rng(random_state)
    tenure = rng.integers(1, 73, size=n_samples)
    monthly_fee = rng.normal(65.0, 18.0, size=n_samples).clip(15.0, 130.0)
    support_calls = rng.poisson(1.4, size=n_samples).clip(0, 10)
    plan = rng.choice(
        ["basic", "plus", "premium"], size=n_samples, p=[0.45, 0.35, 0.20]
    )
    auto_pay = rng.choice([True, False], size=n_samples, p=[0.62, 0.38])
    plan_effect = (
        pd.Series(plan).map({"basic": 0.15, "plus": 0.0, "premium": -0.12}).to_numpy()
    )
    logits = -1.2 - 0.035 * tenure + 0.025 * (monthly_fee - 65) + 0.38 * support_calls
    logits += plan_effect + np.where(auto_pay, -0.25, 0.15)
    probability = 1.0 / (1.0 + np.exp(-logits))
    churned = rng.binomial(1, probability)
    missing_fee = rng.random(n_samples) < 0.025
    monthly_fee[missing_fee] = np.nan
    return pd.DataFrame(
        {
            "tenure_months": tenure,
            "monthly_fee": monthly_fee.round(2),
            "support_calls_90d": support_calls,
            "plan_type": plan,
            "auto_pay": auto_pay,
            "churned": churned,
        }
    )


def main() -> None:
    path = ROOT / "datasets/processed/synthetic_churn.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    frame = generate_churn_data()
    frame.to_csv(path, index=False)
    print(f"Wrote {len(frame)} rows to {path}")
    print("synthetic positive rate:", round(frame["churned"].mean(), 3))


if __name__ == "__main__":
    main()

