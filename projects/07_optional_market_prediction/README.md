# Optional project 07 · Educational market-direction experiment

## Problem and objectives

Practice lagged features and chronological evaluation for a next-period market
direction classification task. This is an educational time-series experiment only.
It does not estimate investable returns, account for transaction costs, or provide
financial advice.

## Dataset and data dictionary

By default the script creates a seeded synthetic price series with `date` and
`close`. To use data, pass a local CSV with those columns; the learner is
responsible for its source, permission, timezone, adjustments and missing dates.
No market data is downloaded automatically.

## Structure and steps

Run `python projects/07_optional_market_prediction/market_demo.py`; optionally
add a CSV path. The script sorts dates, constructs prior-return lags, predicts the
next-period direction, uses an expanding chronological split with a one-row purge
at fold/holdout boundaries, and reports a majority baseline alongside metrics.

## Evaluation and deliverables

Record data source, date range, timestamp convention, feature cutoff, split dates,
baseline, balanced accuracy and ROC-AUC. The main deliverable is a leakage audit
and reproducible evaluation report, not a trading strategy.

## Pitfalls and extensions

Random splits, future adjustment leakage, survivorship bias, fees/slippage, regime
change and multiple testing can make market results misleading. Extensions can
use a walk-forward retraining protocol and paper-trading simulation. Never infer
future investment performance from this toy exercise.

