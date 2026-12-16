# Project 06 · End-to-end churn-risk workflow

## Problem and objectives

Build a reproducible educational workflow that estimates whether a synthetic
customer record will churn. Integrate generation, data dictionary, EDA, feature
engineering, train/validation/test separation, model selection, evaluation and
error analysis. The generated labels are not a claim about a real business.

## Dataset and data dictionary

Run `python projects/06_end_to_end_ml/generate_data.py` to create 1,200 seeded
rows at `datasets/processed/synthetic_churn.csv`.

| Column | Meaning |
|---|---|
| `tenure_months` | Completed months at observation cutoff |
| `monthly_fee` | Synthetic monthly charge units |
| `support_calls_90d` | Calls in the preceding 90 days |
| `support_call_rate` | Derived calls per 10 months of tenure |
| `plan_type` | Categorical plan at cutoff (`basic`, `plus`, `premium`) |
| `auto_pay` | Whether automatic payment is enabled at cutoff |
| `churned` | Binary synthetic outcome after cutoff; target only |

## Structure and implementation steps

1. Generate data with a fixed seed; retain target timing in mind.
2. Audit schema, missingness, class ratio and descriptive distributions; derive a
   support-call rate using only pre-cutoff fields.
3. Split before fitting any preprocessing into training, validation, and final
   test portions; stratify because this generated example is IID classification.
4. Compare majority baseline, logistic regression and random forest using a
   `ColumnTransformer` inside `Pipeline` and CV on the training portion.
5. Select by CV ROC-AUC, choose a threshold on validation to target recall of at
   least 0.8, refit on train+validation, evaluate the held-out test once, and inspect
   confusion matrix and examples of false positives/negatives.

Run `python projects/06_end_to_end_ml/train_capstone.py` after generating data.

## Evaluation and deliverables

Commit or submit a report with data dictionary, EDA, seed/split, CV results, final
test metrics, error analysis and limitations. Acceptance requires no preprocessing
fit on full data, fixed reproducible outputs, and an explainable baseline comparison.

## Pitfalls and extension challenges

Do not use future status as a feature; CV preprocessing must stay inside the
pipeline; numeric synthetic signals are deliberately simplified. Extensions:
calibration, threshold selection on validation, temporal drift simulation, or a
small PyTorch model. Do not interpret a synthetic score as production performance.

