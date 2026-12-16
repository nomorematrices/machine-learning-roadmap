"""Compare a seeded K-means clustering with a PCA projection."""

from sklearn.cluster import KMeans
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def main() -> None:
    dataset = load_wine()
    scaled = StandardScaler().fit_transform(dataset.data)
    model = KMeans(n_clusters=3, n_init=10, random_state=42).fit(scaled)
    projection = PCA(n_components=2, random_state=42).fit_transform(scaled)
    labels = model.labels_.tolist()
    cluster_sizes = [labels.count(cluster_id) for cluster_id in range(3)]
    print("cluster sizes:", cluster_sizes)
    print("silhouette:", round(silhouette_score(scaled, model.labels_), 3))
    print("2-component PCA sample:\n", projection[:5].round(2))


if __name__ == "__main__":
    main()

