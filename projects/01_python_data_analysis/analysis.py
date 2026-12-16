"""Summarize the local synthetic study-session CSV."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]


def analyze_sessions(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return topic-level count/minutes/completion summaries and raw rows."""
    frame = pd.read_csv(path, parse_dates=["date"])
    completion_values = {True: True, False: False, "true": True, "false": False}
    frame["completed"] = frame["completed"].map(completion_values)
    if frame["completed"].isna().any() or (frame["minutes"] < 0).any():
        raise ValueError("completed must be boolean and minutes must be non-negative")
    summary = frame.groupby("topic").agg(
        sessions=("minutes", "size"),
        mean_minutes=("minutes", "mean"),
        completion_rate=("completed", "mean"),
    )
    return summary, frame


def main() -> None:
    summary, frame = analyze_sessions(ROOT / "datasets/raw/study_sessions.csv")
    start_date = frame.date.min().date()
    end_date = frame.date.max().date()
    print(f"rows={len(frame)}; date range={start_date} to {end_date}")
    print(summary.round(2))


if __name__ == "__main__":
    main()

