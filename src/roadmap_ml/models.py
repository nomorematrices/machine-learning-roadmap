"""Readable NumPy implementations for selected lessons.

These estimators are educational references, not substitutes for optimized
production libraries. Inputs use the scikit-learn convention ``(samples, features)``.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

FloatArray = NDArray[np.float64]


def _validated_xy(
    features: ArrayLike, target: ArrayLike
) -> tuple[FloatArray, FloatArray]:
    """Return finite 2-D features and a matching one-dimensional target."""
    x = np.asarray(features, dtype=float)
    y = np.asarray(target, dtype=float)
    if x.ndim != 2 or x.shape[0] == 0 or x.shape[1] == 0:
        raise ValueError("features must be a non-empty 2-D array")
    if y.ndim != 1 or y.shape[0] != x.shape[0]:
        raise ValueError("target must be 1-D with one value per feature row")
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("features and target must contain only finite values")
    return x, y


class LinearRegressionGD:
    """Linear regression trained with batch gradient descent and squared loss."""

    def __init__(
        self,
        learning_rate: float = 0.01,
        max_iter: int = 1_000,
        fit_intercept: bool = True,
    ) -> None:
        if learning_rate <= 0 or max_iter < 1:
            raise ValueError("learning_rate must be positive and max_iter at least 1")
        self.learning_rate = learning_rate
        self.max_iter = max_iter
        self.fit_intercept = fit_intercept

    def fit(self, features: ArrayLike, target: ArrayLike) -> LinearRegressionGD:
        """Fit coefficients; ``loss_history_`` stores MSE after every update."""
        x, y = _validated_xy(features, target)
        design = np.column_stack((np.ones(x.shape[0]), x)) if self.fit_intercept else x
        weights = np.zeros(design.shape[1], dtype=float)
        self.loss_history_: list[float] = []
        for _ in range(self.max_iter):
            residual = design @ weights - y
            weights -= self.learning_rate * (2.0 / y.size) * (design.T @ residual)
            self.loss_history_.append(float(np.mean((design @ weights - y) ** 2)))
        if self.fit_intercept:
            self.intercept_ = float(weights[0])
            self.coef_ = weights[1:].copy()
        else:
            self.intercept_ = 0.0
            self.coef_ = weights.copy()
        self.n_features_in_ = x.shape[1]
        return self

    def predict(self, features: ArrayLike) -> FloatArray:
        """Predict targets for a 2-D feature matrix."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[1] != self.n_features_in_:
            raise ValueError("features must be 2-D and match the fitted feature count")
        return np.asarray(x @ self.coef_ + self.intercept_, dtype=float)


class LogisticRegressionGD:
    """Binary logistic regression with batch gradient descent and L2 penalty."""

    def __init__(
        self,
        learning_rate: float = 0.1,
        max_iter: int = 1_000,
        l2: float = 0.0,
        threshold: float = 0.5,
    ) -> None:
        if learning_rate <= 0 or max_iter < 1 or l2 < 0:
            raise ValueError(
                "learning_rate/max_iter must be positive and l2 non-negative"
            )
        if not 0 < threshold < 1:
            raise ValueError("threshold must be strictly between 0 and 1")
        self.learning_rate = learning_rate
        self.max_iter = max_iter
        self.l2 = l2
        self.threshold = threshold

    def fit(self, features: ArrayLike, target: ArrayLike) -> LogisticRegressionGD:
        """Fit a binary classifier; target labels must be exactly 0 and 1."""
        x, y = _validated_xy(features, target)
        if not np.isin(y, [0.0, 1.0]).all() or np.unique(y).size < 2:
            raise ValueError("target must contain both binary labels 0 and 1")
        design = np.column_stack((np.ones(x.shape[0]), x))
        weights = np.zeros(design.shape[1], dtype=float)
        self.loss_history_: list[float] = []
        penalty_mask = np.ones_like(weights)
        penalty_mask[0] = 0.0
        for _ in range(self.max_iter):
            logits = design @ weights
            probabilities = self._sigmoid(logits)
            gradient = (design.T @ (probabilities - y)) / y.size
            gradient += self.l2 * penalty_mask * weights
            weights -= self.learning_rate * gradient
            stable_logits = design @ weights
            loss = np.mean(np.logaddexp(0.0, stable_logits) - y * stable_logits)
            loss += 0.5 * self.l2 * float(np.sum((penalty_mask * weights) ** 2))
            self.loss_history_.append(float(loss))
        self.intercept_ = float(weights[0])
        self.coef_ = weights[1:].copy()
        self.n_features_in_ = x.shape[1]
        return self

    @staticmethod
    def _sigmoid(values: FloatArray) -> FloatArray:
        """Numerically stable logistic function."""
        clipped = np.clip(values, -500.0, 500.0)
        return np.asarray(1.0 / (1.0 + np.exp(-clipped)), dtype=float)

    def predict_proba(self, features: ArrayLike) -> FloatArray:
        """Return an ``(n_samples, 2)`` array of class probabilities."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[1] != self.n_features_in_:
            raise ValueError("features must be 2-D and match the fitted feature count")
        positive = self._sigmoid(x @ self.coef_ + self.intercept_)
        return np.column_stack((1.0 - positive, positive))

    def predict(self, features: ArrayLike) -> NDArray[np.int64]:
        """Predict class 1 when its estimated probability reaches threshold."""
        return (self.predict_proba(features)[:, 1] >= self.threshold).astype(np.int64)


class KMeansScratch:
    """K-means using Euclidean distance and deterministic seeded initialization."""

    def __init__(
        self, n_clusters: int = 2, max_iter: int = 100, random_state: int = 42
    ) -> None:
        if n_clusters < 1 or max_iter < 1:
            raise ValueError("n_clusters and max_iter must be positive")
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.random_state = random_state

    @staticmethod
    def _distances(x: FloatArray, centers: FloatArray) -> FloatArray:
        return np.sum((x[:, None, :] - centers[None, :, :]) ** 2, axis=2)

    def fit(self, features: ArrayLike) -> KMeansScratch:
        """Alternate nearest-center assignment and centroid updates."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[0] < self.n_clusters or x.shape[1] == 0:
            raise ValueError("features must be 2-D with at least n_clusters rows")
        if not np.isfinite(x).all():
            raise ValueError("features must contain only finite values")
        rng = np.random.default_rng(self.random_state)
        centers = x[rng.choice(x.shape[0], self.n_clusters, replace=False)].copy()
        for _ in range(self.max_iter):
            labels = np.argmin(self._distances(x, centers), axis=1)
            updated = centers.copy()
            nearest_distance = np.min(self._distances(x, centers), axis=1)
            for cluster_id in range(self.n_clusters):
                members = x[labels == cluster_id]
                if members.size:
                    updated[cluster_id] = members.mean(axis=0)
                else:
                    updated[cluster_id] = x[int(np.argmax(nearest_distance))]
            if np.allclose(updated, centers):
                centers = updated
                break
            centers = updated
        self.cluster_centers_ = centers
        self.labels_ = np.argmin(self._distances(x, centers), axis=1)
        final_distances = self._distances(x, centers)
        self.inertia_ = float(
            np.sum(final_distances[np.arange(x.shape[0]), self.labels_])
        )
        self.n_features_in_ = x.shape[1]
        return self

    def predict(self, features: ArrayLike) -> NDArray[np.int64]:
        """Assign each row to its nearest learned centroid."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[1] != self.n_features_in_:
            raise ValueError("features must be 2-D and match the fitted feature count")
        return np.argmin(self._distances(x, self.cluster_centers_), axis=1)


class PCAScratch:
    """Principal Component Analysis using a centered singular value decomposition."""

    def __init__(self, n_components: int) -> None:
        if n_components < 1:
            raise ValueError("n_components must be at least 1")
        self.n_components = n_components

    def fit(self, features: ArrayLike) -> PCAScratch:
        """Center data and keep the directions with greatest variance."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or min(x.shape) < self.n_components:
            raise ValueError("features must be 2-D with enough rows and columns")
        if not np.isfinite(x).all():
            raise ValueError("features must contain only finite values")
        self.mean_ = x.mean(axis=0)
        centered = x - self.mean_
        _, singular_values, right_vectors = np.linalg.svd(centered, full_matrices=False)
        self.components_ = right_vectors[: self.n_components].copy()
        variance = singular_values**2 / max(x.shape[0] - 1, 1)
        self.explained_variance_ = variance[: self.n_components]
        self.explained_variance_ratio_ = self.explained_variance_ / variance.sum()
        self.n_features_in_ = x.shape[1]
        return self

    def transform(self, features: ArrayLike) -> FloatArray:
        """Project observations into the retained principal-component basis."""
        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[1] != self.n_features_in_:
            raise ValueError("features must be 2-D and match the fitted feature count")
        return np.asarray((x - self.mean_) @ self.components_.T, dtype=float)

    def inverse_transform(self, projected: ArrayLike) -> FloatArray:
        """Reconstruct an approximation in the original feature space."""
        z = np.asarray(projected, dtype=float)
        if z.ndim != 2 or z.shape[1] != self.n_components:
            raise ValueError("projected data must have n_components columns")
        return np.asarray(z @ self.components_ + self.mean_, dtype=float)

