# Datasets

`raw/` holds tiny, committed synthetic fixtures; source files are never overwritten.
`processed/` is for outputs generated locally and is ignored by Git. `external/`
is reserved for learner-supplied, freely accessible files; no project downloads
data automatically.

Projects 03–05 use small datasets packaged with scikit-learn (`load_breast_cancer`,
`load_wine`, `load_digits`), which are available after installing the library.
Projects 01/02 use `raw/study_sessions.csv` and `raw/device_readings.csv`.
Project 06 generates synthetic churn data with a recorded seed. The optional market
exercise accepts a local CSV with `date,close` or creates a synthetic series.

These datasets are instructional. They carry no claim about people, companies,
medical outcomes or financial returns.

