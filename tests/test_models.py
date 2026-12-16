import numpy as np
import pytest

from roadmap_ml import (
    KMeansScratch,
    LinearRegressionGD,
    LogisticRegressionGD,
    PCAScratch,
)


def test_linear_regression_learns_line() -> None:
    x = np.arange(6, dtype=float).reshape(-1, 1)
    y = 3.0 * x[:, 0] + 2.0
    model = LinearRegressionGD(learning_rate=0.03, max_iter=2_000).fit(x, y)
    assert model.coef_[0] == pytest.approx(3.0, abs=0.02)
    assert model.intercept_ == pytest.approx(2.0, abs=0.05)
    assert model.loss_history_[-1] < model.loss_history_[0]


def test_logistic_regression_separates_two_groups() -> None:
    x = np.array([[-3.0], [-2.0], [-1.0], [1.0], [2.0], [3.0]])
    y = np.array([0, 0, 0, 1, 1, 1])
    model = LogisticRegressionGD(learning_rate=0.2, max_iter=1_000).fit(x, y)
    assert np.array_equal(model.predict(x), y)
    assert model.predict_proba(x).shape == (6, 2)


def test_kmeans_is_reproducible_and_finds_two_blobs() -> None:
    x = np.array([[0.0, 0.0], [0.1, 0.0], [5.0, 5.0], [5.1, 5.0]])
    first = KMeansScratch(n_clusters=2, random_state=7).fit(x)
    second = KMeansScratch(n_clusters=2, random_state=7).fit(x)
    assert first.inertia_ == pytest.approx(0.01)
    assert np.array_equal(first.cluster_centers_, second.cluster_centers_)
    assert len(set(first.labels_)) == 2


def test_pca_projects_and_reconstructs_rank_one_data() -> None:
    x = np.array([[0.0, 0.0], [1.0, 2.0], [2.0, 4.0], [3.0, 6.0]])
    model = PCAScratch(n_components=1).fit(x)
    reconstructed = model.inverse_transform(model.transform(x))
    assert model.explained_variance_ratio_[0] == pytest.approx(1.0)
    assert reconstructed == pytest.approx(x)


def test_models_reject_bad_shapes_and_targets() -> None:
    with pytest.raises(ValueError, match="non-empty 2-D"):
        LinearRegressionGD().fit([1, 2], [1, 2])
    with pytest.raises(ValueError, match="binary labels"):
        LogisticRegressionGD().fit([[0], [1]], [1, 1])
    with pytest.raises(ValueError, match="at least n_clusters"):
        KMeansScratch(n_clusters=3).fit([[0.0], [1.0]])

