# Cumulative module test

Given a small tabular dataset (or `projects/06_end_to_end_ml/generate_data.py`):

1. State prediction time, sample, feature and target; identify leakage candidates.
2. Inspect missing values, types, class balance and duplicates without changing raw data.
3. Split train/test with a fixed seed and stratify only when IID classification applies.
4. Build a `Pipeline` with train-fitted imputation/scaling and a baseline/model.
5. Compare two candidates by cross-validation on train; state metric and trade-off.
6. Evaluate chosen workflow once on test; inspect confusion matrix or residual slices.
7. Save a short report with environment, seed, feature list and known limitations.

**Scoring (20 points):** framing 3; data audit 3; split/leakage safety 4; pipeline
and reproducibility 4; metric choice 3; error analysis/limitations 3. A polished
score with leakage earns no points for split safety.

