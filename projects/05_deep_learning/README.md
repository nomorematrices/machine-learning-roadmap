# Project 05 · Tiny CPU image classifier

## Problem and objectives

Classify 8×8 digit images with a small PyTorch network. Track tensor dimensions,
loss, validation performance, runtime and CPU execution; compare with a classical
baseline. This project requires optional PyTorch installation.

## Dataset and dictionary

`sklearn.datasets.load_digits` has 1,797 8×8 grayscale images with pixel intensities
and digit labels 0–9, bundled with scikit-learn.

## Structure and steps

Install `python -m pip install -e '.[deep-learning]'`, then run
`python projects/05_deep_learning/train.py`. The script uses a seeded stratified
split and a small two-layer MLP on CPU by default.

## Evaluation and deliverables

Report seed, split, input/logit shape, train/validation loss curve, test accuracy, a few
confusions and CPU runtime. Compare a `sklearn` logistic baseline.

## Pitfalls and extensions

Small image size limits conclusions; test data must not drive epoch choice. Watch
label dtype and logits/loss conventions. Extension: reshape to `(B,1,8,8)` and
compare a small CNN with early stopping.

