"""Synthetic OHLCV generation and strictly lagged financial features."""

from __future__ import annotations

import numpy as np
import pandas as pd

OHLCV_COLUMNS = ("date", "symbol", "open", "high", "low", "close", "volume")


def generate_synthetic_ohlcv(
    n_periods: int = 800,
    symbols: tuple[str, ...] = ("SYN_A", "SYN_B", "SYN_C"),
    random_state: int = 42,
) -> pd.DataFrame:
    """Generate reproducible daily OHLCV; the last symbol delists before the end.

    The long-format result has one row per observed ``date``/``symbol`` pair.
    ``SYN_C`` stops 200 sessions before the end to make survivorship bias visible.
    """
    if n_periods < 60:
        raise ValueError("n_periods must be at least 60")
    if not symbols or len(set(symbols)) != len(symbols):
        raise ValueError("symbols must be a non-empty sequence of unique names")
    rng = np.random.default_rng(random_state)
    dates = pd.date_range("2018-01-01", periods=n_periods, freq="B", name="date")
    asset_frames = []
    common_returns = rng.normal(0.0001, 0.008, size=n_periods)
    for symbol_index, symbol in enumerate(symbols):
        idiosyncratic = rng.normal(0.00005, 0.009, size=n_periods)
        returns = common_returns * 0.35 + idiosyncratic
        close = (50.0 + 20 * symbol_index) * np.exp(np.cumsum(returns))
        previous_close = np.concatenate(([close[0]], close[:-1]))
        overnight = rng.normal(0.0, 0.002, size=n_periods)
        open_price = previous_close * (1.0 + overnight)
        intraday_range = rng.uniform(0.001, 0.02, size=n_periods)
        high = np.maximum(open_price, close) * (1.0 + intraday_range)
        low = np.minimum(open_price, close) * (1.0 - intraday_range)
        volume = rng.lognormal(mean=10.0 + symbol_index * 0.1, sigma=0.35, size=n_periods)
        frame = pd.DataFrame(
            {
                "date": dates,
                "symbol": symbol,
                "open": open_price,
                "high": high,
                "low": low,
                "close": close,
                "volume": volume,
            }
        )
        if symbol_index == len(symbols) - 1:
            delisting_index = max(30, n_periods - 200)
            frame = frame.iloc[:delisting_index]
        asset_frames.append(frame)
    result = pd.concat(asset_frames, ignore_index=True).sort_values(
        ["date", "symbol"], kind="stable"
    )
    return result.reset_index(drop=True)


def validate_ohlcv(data: pd.DataFrame) -> None:
    """Raise ``ValueError`` when long-format OHLCV invariants are violated."""
    missing = set(OHLCV_COLUMNS) - set(data.columns)
    if missing:
        raise ValueError(f"OHLCV data is missing columns: {sorted(missing)}")
    if data.duplicated(["date", "symbol"]).any():
        raise ValueError("each date/symbol pair must be unique")
    numeric = data[["open", "high", "low", "close", "volume"]].to_numpy(dtype=float)
    if not np.isfinite(numeric).all():
        raise ValueError("OHLCV values must be finite")
    if (data[["open", "high", "low", "close", "volume"]] <= 0).any().any():
        raise ValueError("prices and volume must be positive")
    if (data["high"] < data[["open", "close"]].max(axis=1)).any():
        raise ValueError("high must be at least max(open, close)")
    if (data["low"] > data[["open", "close"]].min(axis=1)).any():
        raise ValueError("low must be at most min(open, close)")
    if (data["high"] < data["low"]).any():
        raise ValueError("high must be greater than or equal to low")


def build_features(
    ohlcv: pd.DataFrame, lookback: int = 20
) -> tuple[pd.DataFrame, pd.Series]:
    """Return lagged return/volatility/volume features and next-session returns.

    Features are indexed by ``(date, symbol)`` and use values observable at that
    session's close. The target is the following observed close-to-close return.
    The initial lookback rows and each asset's last row are dropped.
    """
    if lookback < 2:
        raise ValueError("lookback must be at least 2")
    validate_ohlcv(ohlcv)
    data = ohlcv.copy()
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    data = data.sort_values(["symbol", "date"], kind="stable").reset_index(drop=True)
    grouped = data.groupby("symbol", sort=False)
    data["return_0"] = grouped["close"].pct_change()
    returns = data.groupby("symbol", sort=False)["return_0"]
    feature_columns = []
    for lag in range(5):
        name = f"return_lag_{lag}"
        data[name] = returns.shift(lag)
        feature_columns.append(name)
    data["rolling_volatility"] = returns.transform(
        lambda values: values.rolling(lookback, min_periods=lookback).std()
    )
    data["log_volume_change"] = data.groupby("symbol", sort=False)["volume"].transform(
        lambda values: np.log(values / values.shift(1))
    )
    feature_columns.extend(["rolling_volatility", "log_volume_change"])
    data["next_return"] = returns.shift(-1)
    usable = data[feature_columns + ["next_return"]].notna().all(axis=1)
    selected = data.loc[usable].sort_values(["date", "symbol"], kind="stable")
    index = pd.MultiIndex.from_frame(selected[["date", "symbol"]], names=["date", "symbol"])
    X = selected[feature_columns].set_axis(index)
    target = selected["next_return"].set_axis(index).rename("next_return")
    return X.astype(float), target.astype(float)

