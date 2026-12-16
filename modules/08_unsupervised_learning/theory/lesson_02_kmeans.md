# Lesson 2 · K-means by hand and by implementation

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_clustering_reduction](lesson_01_clustering_reduction.md), [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** squared Euclidean distance, centroid mean, minimization.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy broadcasting, deterministic initialization, sklearn KMeans.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_03_pca](lesson_03_pca.md), [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tối thiểu hóa tổng bình phương khoảng cách trong cluster bằng phép gán và cập nhật luân phiên; tự tính một vòng; fit scratch/library và đánh giá độ ổn định cùng giả định hình học.

## B. Kiến thức tiên quyết

Cần khoảng cách trong linear algebra, descriptive statistics, NumPy/Pandas và preprocessing trong bài ML workflow.

## C. Trực giác

K-means đặt `k` centers. Mỗi điểm được gán cho center gần nhất; mỗi center chuyển đến mean của các điểm được gán. Với một initialization cố định, các bước không làm objective tăng, nhưng các điểm bắt đầu khác nhau có thể hội tụ tới local minimum khác. Cluster ID không có thứ tự tự nhiên.

## D. Nền tảng toán học và ví dụ

Với assignments `c_i` và centroids `μ_k`, mục tiêu là `Σ_i ||x_i−μ_(c_i)||²`. Giữ centroids cố định thì chọn center gần nhất làm tổng nhỏ nhất. Giữ assignments cố định thì mean của cluster tối thiểu hóa tổng bình phương khoảng cách tới center.

**Một bước bằng tay:** dữ liệu `[0,2,8,10]`, centers ban đầu `[1,9]`. Assignments là `[0,0,1,1]`; cập nhật means vẫn ra `[1,9]`. Inertia là `1²+1²+1²+1²=4`.

## E. NumPy tự triển khai

```python
import numpy as np
from roadmap_ml import KMeansScratch

X = np.array([[0.0, 0.0], [0.1, 0.0], [5.0, 5.0], [5.1, 5.0]])
model = KMeansScratch(n_clusters=2, random_state=7).fit(X)
print(np.round(model.cluster_centers_, 2), model.inertia_)
```

Teaching implementation dùng NumPy để lộ rõ initialization, broadcasting khoảng cách, cập nhật centroid và inertia. Các lần chạy cùng seed cho cùng kết quả.

## F. Bản thư viện

`sklearn.cluster.KMeans` có k-means++ initialization, nhiều restart và routine tối ưu hóa. `n_init` cùng `random_state` nên được ghi lại. Chuẩn hóa nếu các feature units cần đóng góp ngang nhau vào khoảng cách.

## G. Diễn giải

Strengths: đơn giản, nhanh trên cluster compact và dễ giải thích centroid. Hạn chế: cần chọn `k`, nhạy với scale/outlier/initialization, không mô tả tốt cluster có hình dạng phức tạp hay mật độ khác nhau. Inertia giảm khi thêm cluster nên không đủ để chọn `k`.

## H. Lỗi thường gặp

- Bỏ scaling dù feature có đơn vị rất khác nhau.
- Đọc cluster ID như nhãn có ý nghĩa thứ tự.
- Chỉ chạy một initialization.
- Dùng inertia thấp để khẳng định cluster có ý nghĩa.
- Đánh giá clustering như supervised classification dù không có nhãn chuẩn.

## I. Bài tập

Làm các bài K-means trong `../exercises/exercises.md`.

## J. Lời giải

Xem `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Vì sao bước gán điểm chọn center gần nhất?
2. Vì sao centroid update dùng mean?
3. Tại sao inertia không đủ để chọn `k`?

## L. Đọc thêm

- [scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html#k-means)
