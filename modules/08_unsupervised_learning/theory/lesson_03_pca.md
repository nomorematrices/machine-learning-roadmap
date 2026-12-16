# Lesson 3 · PCA from variance to projection

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_clustering_reduction](lesson_01_clustering_reduction.md), [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** covariance, constrained variance maximization, eigenvalues, SVD.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy linalg, projections, sklearn PCA Pipelines.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_01_neural_networks](../../10_deep_learning/theory/lesson_01_neural_networks.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tính covariance/eigenvectors, suy ra principal direction, tự triển khai projection và reconstruction, so sánh với scikit-learn, diễn giải explained variance.

## B. Kiến thức tiên quyết

Cần linear algebra, descriptive statistics, NumPy/Pandas và overview của unsupervised learning.

## C. Trực giác

PCA tìm các hướng trực giao chứa nhiều biến thiên dữ liệu nhất. Chiếu lên ít hướng hơn giúp nén dữ liệu; thông tin bị bỏ đi chính là những phần không được giữ trong subspace.

## D. Nền tảng toán học và phép suy ra

Đưa `X` về trung tâm bằng cách trừ mean theo từng cột. Covariance là `C=XᵀX/(n−1)`. Với hướng đơn vị `v`, variance sau phép chiếu là `vᵀCv`. Tối đa hóa biểu thức này dưới điều kiện `vᵀv=1` bằng Lagrange multiplier cho `Cv=λv`; nghiệm tối ưu là eigenvector ứng với eigenvalue lớn nhất. Các hướng tiếp theo là eigenvectors trực giao có eigenvalue kế tiếp.

**Ví dụ số:** dữ liệu nằm trên đường `y=2x` có hướng chính tỷ lệ với `[1,2]`. Chuẩn hóa được `[1/√5,2/√5]`. Dữ liệu rank-one này nằm hoàn toàn trên hướng đó nên một thành phần giữ toàn bộ variance.

Projection là `Z=X_centered V_k`; reconstruction là `ZV_kᵀ + mean`. Explained variance ratio bằng tổng eigenvalues giữ lại chia tổng eigenvalues.

## E. NumPy tự triển khai

```python
import numpy as np
from roadmap_ml import PCAScratch

X = np.array([[0.0, 0.0], [1.0, 2.0], [2.0, 4.0], [3.0, 6.0]])
model = PCAScratch(n_components=1).fit(X)
Z = model.transform(X)
reconstructed = model.inverse_transform(Z)
print(model.explained_variance_ratio_[0], np.mean((X - reconstructed) ** 2))
```

## F. Bản thư viện

`sklearn.decomposition.PCA` dùng SVD để ổn định số tốt hơn so với tự đảo ma trận covariance và có các lựa chọn solver. Scaling là lựa chọn theo mục tiêu: chuẩn hóa khi muốn đơn vị đo không chi phối variance.

## G. Diễn giải

Explained variance mô tả khả năng tái tạo biến thiên đầu vào. Nó không phải feature importance cho target có giám sát, causal explanation, hay bảo đảm rằng những hướng variance thấp không liên quan đến mục tiêu.

## H. Lỗi thường gặp

- Fit PCA trước train/test split khi đánh giá khả năng tổng quát hóa.
- So components mà chưa cân nhắc đơn vị và scaling của features.
- Coi dấu của component là cố định; eigenvector `v` và `−v` tương đương.
- Chọn số chiều chỉ theo cumulative variance mà không kiểm tra mục tiêu thực tế.

## I. Bài tập

Làm bài PCA trong `../exercises/exercises.md`.

## J. Lời giải

Xem `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Vì sao eigenvector đầu tiên tối đa hóa projected variance?
2. Singular values cho biết gì về variance?
3. Explained variance 95% có đảm bảo giữ 95% thông tin dự đoán không?

## L. Đọc thêm

- [scikit-learn PCA](https://scikit-learn.org/stable/modules/decomposition.html#pca)
