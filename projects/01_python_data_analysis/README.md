# Project 01 · Study-session analysis

## Problem and objectives

Summarize a small learning log to answer which topics take the most time and
whether longer sessions coincide with completion. Practice Python file paths,
functions, Pandas loading and descriptive statistics.

## Dataset and dictionary

`datasets/raw/study_sessions.csv` is a synthetic, ten-row local fixture. `date`
is session date; `topic` is a category; `minutes` is duration; `completed` is a
boolean outcome. It describes no real learner.

## Structure and steps

Run `python projects/01_python_data_analysis/analysis.py` from repository root.
The script reads immutable raw CSV, parses date/boolean, prints summaries, and
does not need a network/API.

## Evaluation and deliverables

Deliver a summary table, two observations backed by counts/means, and a small
chart or equivalent table. Correctness means parsed types and group totals match
the raw rows; do not imply causation from ten synthetic records.

## Pitfalls and extensions

Check missing values and date parsing; avoid string-sorting numeric duration.
Extension: add a rolling average and compare mean with median by topic.

