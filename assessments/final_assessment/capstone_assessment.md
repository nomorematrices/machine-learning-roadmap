# Final assessment · Reproducible prediction study

Use the synthetic churn dataset generator in `projects/06_end_to_end_ml/`.

## Required deliverables

- Problem statement, prediction cutoff, data dictionary and leakage audit.
- EDA with at least two plots and an explanation of missingness/class balance.
- A baseline and two candidate models in leakage-safe pipelines.
- Fixed train/test split plus cross-validation used for selection.
- Metric rationale, final test report and at least three error examples/slices.
- Reproducible command, seed, dependency list and short limitations section.

## Acceptance

The report can be regenerated from raw synthetic data; test data does not inform
preprocessing or model selection; metric reflects a stated use case; a reader can
trace each output to a script or notebook. Advanced extension: calibrate
probabilities or compare a small PyTorch model to the classical baseline.

