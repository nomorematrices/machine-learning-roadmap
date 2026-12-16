# Project 03 · Supervised classification and regression

## Brief and objectives

Use two small datasets bundled with scikit-learn to build supervised workflows.
Practice problem framing, train/test separation, preprocessing pipelines,
cross-validation, model comparison, classification metrics, regression metrics,
and error interpretation. The breast-cancer example is an educational benchmark,
not a diagnostic system.

## Data and dictionaries

### Classification: Wisconsin Diagnostic Breast Cancer

`load_breast_cancer(as_frame=True)` supplies 569 observations and 30 numeric
features computed from digitized cell nuclei images. Feature names describe
measurements such as radius, texture, perimeter, area, smoothness, and concavity.
The binary target indicates malignant or benign class. The dataset is distributed
with scikit-learn; inspect its bundled description and license before reuse.

### Regression: diabetes progression

`load_diabetes(as_frame=True)` supplies 442 observations, ten baseline numeric
features, and a quantitative target measuring disease progression one year later.
Feature columns are standardized in the bundled dataset. The target is continuous;
larger prediction errors can be compared in its target units.

## Source and execution

The complete implementation is `train.py`. From the repository root run:

    python projects/03_supervised_learning/train.py

The script uses fixed random seeds, stratified classification splitting, five-fold
cross-validation on training data, a final untouched holdout, and train-fitted
scaling for models that need it. It prints CV mean/spread, a classification
confusion matrix and report, and regression MAE, RMSE, and R-squared.

## Evaluation and interpretation

Classification compares a majority baseline, Logistic Regression, and Random
Forest using F1 and recall. Regression compares a mean baseline, Ridge, and
Random Forest using MAE in cross-validation. The selected candidate is refit on
training rows and assessed once on the test rows. Compare errors, not just ranks;
the dataset is small and scores vary across splits.

## Common pitfalls

- Do not fit a scaler on the full dataset or choose settings from test scores.
- Accuracy can hide missed positives; inspect recall, precision, F1, and the matrix.
- R-squared is not an error in target units; pair it with MAE or RMSE.
- Coefficients and feature importance do not prove causation.
- Never present the classification result as a clinical decision aid.

## Extensions

Compare SVM, KNN, and Gradient Boosting inside the same CV protocol; select a
classification threshold using validation probabilities; inspect residual slices
for regression; and write a short report describing sample limits and uncertainty.
