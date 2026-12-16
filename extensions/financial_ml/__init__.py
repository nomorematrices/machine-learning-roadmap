"""Optional financial machine-learning research bridge using synthetic OHLCV."""

from extensions.financial_ml.financial_data import build_features, generate_synthetic_ohlcv
from extensions.financial_ml.financial_methods import (
    TimeWindow,
    backtest_long_only,
    block_bootstrap_ci,
    distribution_shift_report,
    rolling_time_splits,
    split_conformal_interval,
)

__all__ = [
    "TimeWindow",
    "backtest_long_only",
    "block_bootstrap_ci",
    "build_features",
    "distribution_shift_report",
    "generate_synthetic_ohlcv",
    "rolling_time_splits",
    "split_conformal_interval",
]

