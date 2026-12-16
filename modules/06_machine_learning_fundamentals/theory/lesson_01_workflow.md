# Lesson 1 · Quy trình ML không rò rỉ thông tin

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_ml_problem](../../00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** sampling, generalization, loss, bias-variance, class proportions.
- **Khái niệm lập trình liên quan (Related programming concepts):** Pandas split/indexing, sklearn Pipeline, ColumnTransformer, seeded experiments.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_supervised_models](../../07_supervised_learning/theory/lesson_01_supervised_models.md), [lesson_01_clustering_reduction](../../08_unsupervised_learning/theory/lesson_01_clustering_reduction.md), [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Vẽ workflow dự đoán; phân biệt supervised, unsupervised, semi-supervised,
self-supervised và reinforcement learning; chia train/validation/test; dựng
pipeline preprocessing; giải thích leakage, generalization, bias–variance.

## B. Kiến thức tiên quyết

Python, bảng dữ liệu, thống kê mô tả, NumPy/Pandas và khái niệm feature/target.

## C. Trực giác

Ta muốn mô phỏng lần model gặp tương lai. Bởi vậy, mọi quyết định học từ dữ liệu
(mean imputation, scaling, feature selection, tuning) phải chỉ nhìn training
portion của fold. Nếu scaler nhìn cả test, thống kê test đã ảnh hưởng phép biến
đổi dù label chưa vào model: đó vẫn là leakage.

## D. Nền tảng khái niệm

Workflow: collection → exploration → cleaning → feature engineering → split →
preprocess → train → tune → evaluate → error analysis → predict. Split theo
thời gian/group khi random split không mô phỏng deployed use. Validation chọn
model; test giữ cho đánh giá cuối.

**Paradigms:** supervised dùng `(X,y)`; unsupervised tìm structure không label;
semi-supervised kết hợp ít label với nhiều unlabeled; self-supervised tạo target
từ dữ liệu (ví dụ dự đoán token bị che); reinforcement learning học policy từ
reward qua tương tác. Đây là các setup học, không phải loại model cố định.

Overfitting là train tốt nhưng dữ liệu mới kém; underfitting là chưa nắm tín
hiệu. Bias–variance là lăng kính về lỗi do giả định đơn giản và nhạy với sample.
Thêm regularization/dữ liệu/đơn giản hóa có thể giúp nhưng cần validation.
Imbalance làm accuracy che lớp hiếm; chọn metric theo chi phí false positive/
negative. Feature scaling quan trọng với khoảng cách/gradient, thường ít quan
trọng với tree. Feature selection nếu fit trước split gây leakage.

Reproducibility gồm seed, split, versions, preprocessing và metric. Seed không
đảm bảo mọi GPU/library operation deterministic; ghi cả environment.

## E. Triển khai bằng scikit-learn

```python
from sklearn.datasets import make_classification
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=6, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
model = make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
print(round(model.score(X_test, y_test), 3))
```

Pipeline fit imputer, scaler, model trên train. Với CV, đặt toàn bộ pipeline bên
trong cross-validation để mỗi fold fit preprocessing riêng.

## F. Tự cài đặt và dùng thư viện

Tự viết một split giúp hiểu index và leakage. `train_test_split`, `Pipeline` và
`ColumnTransformer` giảm lỗi bookkeeping; luôn kiểm tra splitter phù hợp với
thời gian, group hoặc lớp hiếm.

## G. Ví dụ thực tế

Notebook cố ý so sánh scaler fit trước split với pipeline đúng trên synthetic
data. Score chênh ít không chứng minh leakage an toàn; quy tắc phải đúng theo
data flow, không dựa trên score mong muốn.

## H. Lỗi thường gặp

- Impute/scale/select features trước khi tách hoặc ngoài CV fold.
- Tune trên test nhiều lần rồi vẫn gọi đó test độc lập.
- Dùng random split cho chuỗi thời gian.
- Bỏ `stratify` khi class imbalance và dữ liệu IID.
- So sánh model khác nhau trên split/metric khác nhau.
- Không có baseline hoặc không ghi seed.

## I. Bài tập

Thực hành ba cấp độ tại `exercises/exercises.md`.

## J. Lời giải

Solutions có pipeline và split rationale trong `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Tại sao scaler phải fit trong pipeline cross-validation?
2. Dữ liệu có thời gian cần split thế nào?
3. Kể một tình huống accuracy gây hiểu nhầm.

## L. Đọc thêm

- [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)
- [Google: data leakage](https://developers.google.com/machine-learning/data-prep/construct/sampling-splitting)

## Preprocessing, engineering và selection

Feature Engineering (kỹ thuật tạo đặc trưng) chuyển raw fields thành tín hiệu mà
model có thể dùng: timestamp thành thứ/ngày nghỉ; khoảng cách thành log-distance;
hai phép đo thành tỷ lệ nếu mẫu số có ý nghĩa. Việc tạo feature vẫn phải tôn
trọng prediction cutoff. Không dùng `status_after_resolution` để dự đoán kết quả
trước khi case được giải quyết.

Feature scaling (co giãn đặc trưng) quan trọng với distance-based KNN/SVM và
gradient-based linear/NN models, vì đơn vị lớn hơn có thể chi phối khoảng cách
hoặc gradient. Tree split thường ít nhạy với scale. Hai phép biến đổi thường
dùng:

- Min-max normalization: `x'=(x−min)/(max−min)`; đưa train range về [0,1]. Nếu
  `max=min`, cột hằng số cần giữ riêng hoặc loại bỏ an toàn.
- Standardization: `z=(x−mean)/SD`; train mean thành gần 0, SD gần 1. Đây không
  phải yêu cầu mọi feature phân phối Normal.

Fit `min`, `max`, `mean`, `SD` chỉ trên training fold; test value có thể vượt
[0,1] nếu ở ngoài train range. Đừng clip ngoài range trừ khi rule nghiệp vụ yêu
cầu; clipping che distribution shift.

Feature Selection (chọn đặc trưng) giữ subset nhằm giảm nhiễu/chi phí hoặc tăng
khả năng giải thích. Filter method dùng thống kê đơn giản (variance, correlation,
chi-square); wrapper method tìm subset theo score CV; embedded method chọn feature
trong quá trình fit (L1/Lasso, tree split). Mỗi selector học từ dữ liệu; đặt nó
trong Pipeline bên trong CV để tránh leakage. Correlated feature có thể làm
selection không ổn định dù dự đoán ổn.

Dimensionality Reduction (giảm chiều) biến nhiều feature thành representation
ít chiều. PCA tìm hướng variance lớn không dùng nhãn; dùng để nén/visualize hoặc
giúp model nhạy scale, nhưng hướng variance cao không nhất thiết dự đoán target.
Nếu dùng cho supervised model, đặt scaler + PCA + estimator trong cùng Pipeline;
chọn số components bằng CV và giữ test cho đánh giá cuối. `explained_variance_ratio_`
diễn giải lượng biến thiên X giữ lại, không phải accuracy hay information gain về y.

### Ví dụ pipeline hỗn hợp

Với numeric/categorical columns, `ColumnTransformer` có thể impute và scale số,
one-hot encode category, sau đó fit model:

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

numeric = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
categorical = make_pipeline(
    SimpleImputer(strategy="most_frequent"),
    OneHotEncoder(handle_unknown="ignore"),
)
preprocess = ColumnTransformer([
    ("num", numeric, ["age", "monthly_fee"]),
    ("cat", categorical, ["plan"]),
])
classifier = make_pipeline(preprocess, LogisticRegression(max_iter=1000))
X = pd.DataFrame({
    "age": [25, 40, None, 35, 55, 28, 45, 32],
    "monthly_fee": [20, 40, 22, 35, 55, 18, 48, 30],
    "plan": ["basic", "pro", "basic", "pro", "pro", "basic", "pro", "basic"],
})
y = [0, 1, 0, 1, 1, 0, 1, 0]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=4
)
classifier.fit(X_train, y_train)
print(classifier.predict(X_test))
assert classifier.predict(X_test).shape == (2,)
```

Hãy gọi `classifier.fit` sau khi train/validation/test đã được chia phù hợp. Khi
CV chạy `cross_validate(classifier, X_train, y_train, cv=...)`, imputer, scaler
và encoder được fit riêng trong từng fold. Unknown category ở validation/test
được xử lý bởi `handle_unknown="ignore"` mà không cần nhìn trước vocabulary.

