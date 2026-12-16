# Project 04 · Unsupervised wine-feature exploration

## Problem and objectives

Explore whether feature vectors form useful geometric groups without using class
labels during fitting. Practice scaling, K-means, PCA, silhouette and the distinction
between a cluster and a known category.

## Dataset and dictionary

`sklearn.datasets.load_wine` has 178 samples and 13 measured numeric features.
The bundled target classes are held aside for optional post-hoc comparison only;
they do not train clustering.

## Structure and steps

Run `python projects/04_unsupervised_learning/cluster.py`. The script scales
features, fits seeded K-means, reduces with PCA and reports silhouette.

## Evaluation and deliverables

Deliver cluster sizes, silhouette, PCA variance ratios and a plot/table summary.
Explain that the score measures geometric separation under this representation,
not whether discovered groups are objectively correct.

## Pitfalls and extensions

Never infer target labels from cluster IDs directly. Scaling changes distances;
silhouette favors some shapes. Extension: compare hierarchical and Gaussian-mixture
soft assignments.

