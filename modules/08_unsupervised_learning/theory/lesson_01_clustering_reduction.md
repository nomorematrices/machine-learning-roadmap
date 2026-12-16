# Lesson 1 · Nhóm và nén dữ liệu không nhãn

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** Euclidean distance, means, covariance, eigenvectors, SVD.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy arrays, scaling Pipelines, sklearn clustering/metrics.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_kmeans](lesson_02_kmeans.md), [lesson_03_pca](lesson_03_pca.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Giải thích clustering và dimensionality reduction; chạy K-means/PCA từ scratch;
phân biệt hard, overlapping, hierarchical và probabilistic clustering; đánh giá
cluster bằng stability/domain checks.

## B. Kiến thức tiên quyết

Vectors, Euclidean distance, mean/variance, scaling và train/test data workflow.

## C. Trực giác

Không có nhãn chuẩn để trả lời nhóm “đúng”. K-means đặt k tâm, gán mỗi điểm vào
tâm gần nhất rồi cập nhật tâm bằng mean. PCA xoay trục để trục đầu giải thích
variance lớn nhất và có thể nén dữ liệu. Cả hai trả về cấu trúc phụ thuộc metric,
scale và cách quan sát; diễn giải cần hiểu mục tiêu sử dụng.

## D. Nền tảng toán học

K-means giảm within-cluster sum of squares
`Σ_i ||x_i−μ_{c_i}||²`. Khởi tạo ngẫu nhiên ảnh hưởng nghiệm; `k`, distance,
scale là hyperparameters/choices. Cluster rỗng và outlier cần xử lý. Hard/exclusive
clustering cho đúng một cluster; overlapping/soft membership cho nhiều mức thuộc.
Hierarchical clustering xây merge/split tree (dendrogram), linkage quyết định
distance cụm. Probabilistic Gaussian Mixture mô hình hóa mixture density và trả
membership probability; giả định Gaussian/shape ảnh hưởng kết quả. DBSCAN tìm
dense regions, có thể nhận noise nhưng nhạy `eps`.

PCA lấy principal directions từ centered covariance eigendecomposition hoặc SVD.
Giữ `k` vectors tối đa hóa projected variance; đây là linear compression, không
đảm bảo feature quan trọng với target. Autoencoder học encoder/decoder phi tuyến
để tái tạo input, yêu cầu neural-network regularization/data và được mở rộng ở
module 10.

## E. Triển khai bằng Python

```python
import numpy as np
from roadmap_ml import KMeansScratch, PCAScratch

points = np.array([[0.0, 0.0], [0.2, 0.1], [5.0, 5.0], [5.2, 4.9]])
clusters = KMeansScratch(n_clusters=2, random_state=3).fit(points)
projection = PCAScratch(n_components=1).fit(points)
print(clusters.labels_.tolist())  # two groups, label IDs may be swapped
print(projection.transform(points).shape)  # (4, 1)
```

scikit-learn provides `KMeans`, `AgglomerativeClustering`, `DBSCAN`, `GaussianMixture`
and `PCA`. Put scaling before distance-based methods; inspect the pipeline and
choose `n_clusters` without fitting anything to held-out labels.

## F. Tự cài đặt và dùng thư viện

Scratch K-means shows assignment/update mechanics; scratch PCA shows SVD projection.
Libraries add multiple initializations, convergence guards, sparse methods and
diagnostics. Compare implementation output up to arbitrary cluster label ordering.

## G. Ví dụ thực tế

Notebook clusters two generated blobs, prints silhouette score, then projects to
one principal component. A plot can reveal geometric separation; it cannot prove
business usefulness or causal segments.

## H. Lỗi thường gặp

- Comparing raw features with incomparable units.
- Treating numeric cluster IDs as ordered labels.
- Choosing `k` only because silhouette is highest.
- Interpreting explained variance as predictive value.
- Evaluating fitted clusters on the same points without considering stability.
- Assuming every cluster is spherical and same density.

## I. Bài tập

Three levels in `exercises/exercises.md`.

## J. Lời giải

Xem `solutions/solutions.md` để đối chiếu reasoning về silhouette và PCA.

## K. Kiểm tra kiến thức

1. Is K-means hard/exclusive or soft/overlapping by default?
2. Can PCA retain low-variance features predictive of a target?
3. What does GMM add compared with hard K-means assignments?

## L. Đọc thêm

- [scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html)
- [PCA decomposition](https://scikit-learn.org/stable/modules/decomposition.html#pca)

## Autoencoders (bộ tự mã hóa): nén có học

Autoencoder là neural network được huấn luyện để tái tạo input. Encoder ánh xạ
`x` thành code ít chiều `z=fθ(x)`; decoder ánh xạ `z` thành reconstruction
`x̂=gφ(z)`. Objective thường là mean squared reconstruction error
`mean(||x−x̂||²)`. Bottleneck nhỏ hơn input hạn chế việc sao chép từng tọa độ;
denoising autoencoder còn làm nhiễu input rồi yêu cầu model khôi phục quan sát
ban đầu.

Nếu các quan sát nằm trên một đường trong không gian hai feature, một tọa độ dọc
đường đó có thể đủ để dựng lại cả hai. Linear autoencoder với squared error và
bottleneck một chiều học cùng principal subspace như PCA (khác dấu/rotation),
còn activation phi tuyến có thể biểu diễn cấu trúc cong.

Autoencoder dùng để nén, học representation hoặc thử anomaly score. Reconstruction
error nhỏ không đảm bảo representation hữu ích cho bài toán sau; mạng quá lớn có
thể học identity map. Với anomaly detection, train trên tập normal đại diện và
chọn threshold bằng validation riêng. Reconstruction error không tự động là
xác suất đã calibration.

Ví dụ CPU nhỏ dùng `MLPRegressor` nhiều output làm encoder-decoder. Hidden layer
là code tiềm ẩn:

```python
import numpy as np
from sklearn.datasets import make_moons
from sklearn.neural_network import MLPRegressor

X, groups = make_moons(n_samples=160, noise=0.06, random_state=14)
autoencoder = MLPRegressor(
    hidden_layer_sizes=(1,), activation="tanh", solver="lbfgs",
    alpha=0.01, max_iter=1500, random_state=14,
).fit(X, X)
latent = np.tanh(X @ autoencoder.coefs_[0] + autoencoder.intercepts_[0])
reconstruction = autoencoder.predict(X)
error = np.mean((X - reconstruction) ** 2)
assert latent.shape == (160, 1)
assert np.isfinite(error)
```

Khi vẽ input và latent code, màu nhãn chỉ để quan sát, không được truyền vào
fit. So reconstruction error với baseline vector trung bình; đánh giá tiếp xem
code có giúp một downstream task giữ lại hay không. Autoencoder tích chập và
denoising dùng PyTorch được giới thiệu trong module 10.

## Phân cụm phân cấp và gán mềm

K-means tạo exclusive clusters (cụm loại trừ): mỗi điểm thuộc đúng một cụm.
Hierarchical clustering (phân cụm phân cấp) tạo cây gộp/tách. Agglomerative
clustering bắt đầu từ mỗi điểm thành một cụm rồi gộp hai cụm gần nhất. Single
linkage dùng khoảng cách nhỏ nhất giữa cặp điểm; complete linkage dùng cặp xa
nhất; average linkage dùng trung bình; Ward chọn gộp làm tăng ít nhất tổng bình
phương sai nội cụm. Linkage thay đổi dạng cụm được ưa thích.

Probabilistic clustering (phân cụm xác suất) ước lượng xác suất mỗi điểm thuộc
từng nhóm thay vì chỉ trả nhãn cứng. Gaussian Mixture Model (GMM) giả sử dữ liệu
đến từ hỗn hợp Gaussian; Expectation-Maximization (EM) luân phiên tính
membership posterior (bước E) và cập nhật trọng số, mean, covariance (bước M).
Một điểm nằm giữa hai cụm có thể nhận xác suất `[0.52, 0.48]`. Cách này biểu diễn
độ không chắc chắn và hỗ trợ cụm elip tốt hơn K-means.

Overlapping clustering (phân cụm chồng lấp) cho phép một điểm cùng thuộc nhiều
nhóm. Fuzzy C-means là ví dụ: mỗi điểm có membership `u_ik∈[0,1]` với tổng qua
các cụm bằng 1; khoảng cách nhỏ hơn thường cho membership lớn hơn. GMM cũng trả
soft assignment nhưng membership có diễn giải theo mô hình Gaussian; fuzzy
membership thường đến từ một hàm mục tiêu khoảng cách. Cả hai không tự chứng minh
rằng nhóm có ý nghĩa ứng dụng.

```python
import numpy as np
from sklearn.cluster import AgglomerativeClustering
from sklearn.datasets import make_blobs
from sklearn.mixture import GaussianMixture

X, known_group = make_blobs(
    n_samples=120, centers=3, cluster_std=0.55, random_state=31
)
hierarchical = AgglomerativeClustering(n_clusters=3, linkage="ward").fit(X)
mixture = GaussianMixture(n_components=3, covariance_type="full", random_state=31)
mixture.fit(X)
membership = mixture.predict_proba(X)
print(np.bincount(hierarchical.labels_))
print(np.round(membership[0], 3), membership[0].sum())
assert membership.shape == (120, 3)
assert np.allclose(membership.sum(axis=1), 1.0)
```

Silhouette là metric nội tại dựa trên khoảng cách và hình học cụm; không có metric
duy nhất tốt nhất cho mọi nhóm. Nếu có nhãn tham chiếu, Adjusted Rand Index đo
mức đồng thuận nhưng không thay việc diễn giải. Hãy thử linkage, covariance type
và scale khác nhau; so độ ổn định, outlier và ý nghĩa thực tế. Đừng chọn số cụm
chỉ theo một score lớn nhất.

