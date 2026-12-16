# Lesson 1 · Dự đoán giá trị và lớp

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_03_calculus_gradient_descent](../../02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** optimization, probability, distance, margins, regularization.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy estimators, sklearn fit/predict/Pipeline/CV.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_linear_regression](lesson_02_linear_regression.md), [lesson_03_logistic_regression](lesson_03_logistic_regression.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Derive linear/logistic regression cơ bản; phân biệt KNN/SVM/tree/ensemble; nêu
giả định, hyperparameter, strength/limitation và tình huống lỗi; so scratch với
scikit-learn trong pipeline không leakage.

## B. Kiến thức tiên quyết

Vector/matrix, derivative/gradient, probability, train/test split và pipeline.

## C. Trực giác

Regression dự đoán số; classification dự đoán lớp hoặc xác suất. Linear model
ghép feature có trọng số. Logistic model đưa tổ hợp tuyến tính qua sigmoid để
thành xác suất. KNN hỏi các điểm gần nhất; SVM tìm boundary có margin lớn; tree
chia feature theo rule; random forest trung bình nhiều cây; gradient boosting
xây learner tuần tự để sửa lỗi còn lại.

## D. Nền tảng toán học

Linear regression: `ŷ_i=wᵀx_i+b`. MSE `J=(1/n)Σ(ŷ_i−y_i)^2`; gradient theo `w`
là `2Xᵀ(Xw+b−y)/n`. L2/Ridge thêm `λ||w||²`, thu nhỏ coefficient; L1/Lasso thêm
`λΣ|w_j|`, có thể tạo coefficient bằng 0. ElasticNet kết hợp L1/L2. Polynomial
regression thêm powers/interactions vào features rồi fit linear model; boundary
phi tuyến theo input nhưng tuyến tính theo coefficient.

Logistic regression: `p(y=1|x)=σ(wᵀx+b)`, `σ(z)=1/(1+e^(−z))`; binary
cross-entropy `−Σ[y log p+(1−y)log(1−p)]/n`. Threshold đổi precision/recall.
L2 điều chuẩn weights; feature scale thường quan trọng.

KNN giả định khoảng cách có nghĩa; `k` và metric là hyperparameters, sensitive
to scale/high dimensions. SVM tối ưu margin; kernel tạo boundary linh hoạt,
nhưng `C`, kernel/gamma cần tune và probability không tự có. Tree không cần scale,
dễ giải thích nhưng sâu quá dễ overfit. Random Forest giảm variance qua averaging
các cây; boosting giảm residual tuần tự, có thể nhạy noise/tuning. Lasso/Ridge/
ElasticNet trade-off giữa bias, variance, sparsity.

## E. Triển khai bằng Python

```python
import numpy as np
from roadmap_ml import LinearRegressionGD, LogisticRegressionGD

X = np.array([[0.0], [1.0], [2.0], [3.0]])
y = np.array([1.0, 3.0, 5.0, 7.0])
regressor = LinearRegressionGD(learning_rate=0.05, max_iter=1_500).fit(X, y)
print(np.round(regressor.predict([[4.0]]), 2))  # approximately [9.]

labels = np.array([0, 0, 1, 1])
classifier = LogisticRegressionGD(max_iter=2_000).fit(X, labels)
print(classifier.predict([[0.0], [3.0]]))  # [0 1]
```

For library comparison, put `StandardScaler` and `LogisticRegression` in a
scikit-learn `Pipeline`; fit it after train/test split. Use `Ridge`, `Lasso`,
`ElasticNet`, `KNeighborsClassifier`, `SVC`, `DecisionTreeClassifier`,
`RandomForestClassifier`, or `HistGradientBoostingClassifier` as baselines.

## F. Tự cài đặt và dùng thư viện

Scratch estimators expose gradient/loss and are small enough to inspect. Libraries
add stable solvers, sparse data support, regularization details and optimized
validation. Do not compare raw score unless split, preprocessing and metric match.

## G. Ví dụ thực tế

Notebook creates a 1-D regression dataset and a 2-D classification dataset.
Compare linear and polynomial features; plot decision boundary for logistic/KNN;
compare tree and scaled linear model on train vs held-out data.

## H. Lỗi thường gặp

- Fitting a polynomial degree high enough to interpolate noise.
- Interpreting logistic threshold 0.5 as universally optimal.
- Using KNN/SVM without feature scale checks.
- Reading tree impurity importance as causal effect.
- Tuning dozens of models against the test set.
- Forgetting Lasso/Ridge strength is selected on validation/CV only.

## I. Bài tập

Complete beginner, intermediate and advanced tasks in `exercises/exercises.md`.

## J. Lời giải

Solutions compare assumptions and outputs in `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. What is the output of sigmoid: an unbounded score or probability-like value?
2. Which common methods are sensitive to scale?
3. Why can an unrestricted tree overfit?

## L. Đọc thêm

- [scikit-learn supervised learning](https://scikit-learn.org/stable/supervised_learning.html)
- [Linear models](https://scikit-learn.org/stable/modules/linear_model.html)

## G. Thuật toán khoảng cách và margin

### K-Nearest Neighbors (KNN, k láng giềng gần nhất)

KNN dự đoán từ nhãn của các ví dụ train ở gần nhất. Đây là lazy learner (mô hình
học lười): bước fit chủ yếu lưu dữ liệu, còn prediction mới cần tính khoảng cách.
Với hai điểm `x,z` có `p` chiều, Euclidean distance là
`sqrt(Σ_j (x_j−z_j)²)`. Sắp xếp khoảng cách, lấy `k` láng giềng rồi bỏ phiếu;
distance weighting làm láng giềng gần có ảnh hưởng lớn hơn.

Ví dụ train gồm `1:A`, `2:A`, `4:B`, query là `3.2`. Khoảng cách lần lượt là
`2.2`, `1.2`, `0.8`; `k=1` dự đoán B, còn `k=3` dự đoán A. Tham số `k` điều
khiển mức làm trơn: k nhỏ có bias thấp nhưng variance cao; k lớn tạo biên mượt
hơn nhưng có thể bỏ lỡ cấu trúc cục bộ. KNN giả định similarity cục bộ có ý
nghĩa; nó yếu khi số chiều lớn, feature nhiễu hoặc feature khác đơn vị đo.

Các hyperparameter chính là `n_neighbors`, `metric`, `weights`, `leaf_size`.
Chuẩn hóa feature bên trong `Pipeline`; NumPy broadcasting có thể minh họa phép
tính khoảng cách, còn `sklearn.neighbors.KNeighborsClassifier` phù hợp cho ứng
dụng. Đánh giá bằng stratified CV, confusion matrix và metric tương ứng mục tiêu.

### Support Vector Machine (SVM, máy vector hỗ trợ)

Linear SVM tìm hyperplane phân tách với margin rộng. Với nhãn
`y_i∈{−1,+1}`, soft-margin objective là
`0.5||w||² + C Σ_i max(0, 1−y_i(wᵀx_i+b))`. Hinge loss bằng 0 với điểm phân
loại đúng và nằm ngoài margin; điểm bên trong margin hoặc sai phía chịu penalty.
`C` cân bằng độ rộng margin với vi phạm trên train.

Ví dụ hai điểm `x=−2,y=−1` và `x=2,y=+1` được phân cách bởi `w=0.5,b=0`.
Signed margin `y(wx+b)` của mỗi điểm bằng 1; cả hai nằm trên ranh margin và
decision boundary ở `x=0`. Kernel hoặc feature transformation giúp biểu diễn
biên cong mà không cần viết ra tường minh mọi feature biến đổi.

Giả định nằm ở biểu diễn feature và loss được chọn, không phải một phân phối xác
suất cụ thể. Hyperparameter gồm `C`, `kernel`, `gamma`, `class_weight`. SVM hữu
ích với nhiều bài toán vừa/lớn số chiều nhưng tốn kém khi số mẫu rất lớn; margin
không tự là calibrated probability. Chuẩn hóa bên trong CV; nếu cần xác suất,
dùng hiệu chuẩn riêng. Thư viện gồm `sklearn.svm.SVC` và `LinearSVC`.

## H. Cây quyết định và tổ hợp mô hình

### Decision Tree (cây quyết định)

Classification tree chia feature đệ quy để các nút con thuần hơn. Gini impurity
với tỷ lệ lớp `p_k` là `1−Σ_k p_k²`; entropy là `−Σ_k p_k log(p_k)`. Một split
được chấm bằng impurity của nút cha trừ trung bình có trọng số impurity của các
nút con.

Ví dụ nút có ba positive, một negative thì Gini là
`1−(3/4)²−(1/4)²=0.375`. Split tạo hai nhóm thuần có impurity trung bình 0, nên
gain bằng 0.375. Cây chọn split tham lam rồi lặp cho đến tiêu chí dừng. Cây bắt
được tương tác phi tuyến và thường không cần scale; cây quá sâu có thể ghi nhớ
train. Khống chế bằng `max_depth`, `min_samples_leaf`, `min_samples_split`,
`max_features`, `class_weight` hoặc pruning, chọn theo validation. impurity
feature importance có thể ưu ái biến nhiều giá trị và không phải quan hệ nhân
quả.

### Random Forest (rừng ngẫu nhiên)

Random Forest fit nhiều cây được làm ít tương quan hơn: mỗi cây nhận một
bootstrap sample; mỗi split chỉ xem một tập con ngẫu nhiên của feature. Phân
lớp tổng hợp phiếu hoặc xác suất các cây, thường giảm variance của một cây đơn.
Out-of-bag samples là diagnostic nội bộ, không thay held-out test.

Hyperparameter gồm `n_estimators`, `max_features`, `max_depth`,
`min_samples_leaf`, `class_weight`. Rừng là baseline mạnh cho tương tác phi
tuyến dạng bảng, thường không cần scale; đổi lại model có thể lớn, khó tóm tắt
thành rule, và Random Forest regression ngoại suy kém ngoài miền target train.
Khi cần diễn giải, đo permutation importance trên dữ liệu giữ lại.

### Gradient Boosting Machine (tăng cường gradient)

Gradient boosting xây chuỗi cây nhỏ; mỗi cây mới cố sửa phần loss còn lại. Với
squared error, bắt đầu hằng số `F₀` bằng mean target train. Tính residual
`r_i=y_i−F₀(x_i)`, fit cây nông `h₁` lên residual rồi cập nhật
`F₁=F₀+ηh₁`. Tổng quát hơn, learner mới xấp xỉ negative gradient của loss theo
dự đoán hiện tại.

Ví dụ target `[2,4]` có mean ban đầu 3 và residual `[-1,1]`. Cây độ sâu 1 có thể
dự đoán −1 cho điểm đầu, +1 cho điểm sau, và ở learning rate 1 sẽ sửa khớp hai
điểm train. Thực tế thường dùng learning rate nhỏ hơn 1 và nhiều cây nông để
giảm overfit. Hyperparameter gồm `learning_rate`, `n_estimators`/`max_iter`,
`max_depth` hoặc `max_leaf_nodes`, `subsample`, `loss`. Boosting thường mạnh trên
tabular data nhưng nhạy với tuning, nhãn nhiễu và extrapolation. Dùng CV hoặc
early stopping validation, tuyệt đối không dùng test để dừng; so với dummy
baseline và xem calibration/threshold nếu cần.

## I. So sánh implementation bằng scikit-learn

Dùng cùng split và protocol chấm điểm cho mọi ứng viên. Scale KNN/SVM trong
pipeline riêng; cây/rừng thường dùng được scale gốc. Ví dụ:

```python
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

candidates = {
    "knn": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "svm": make_pipeline(StandardScaler(), SVC(C=1.0, kernel="rbf")),
    "forest": RandomForestClassifier(
        n_estimators=200, min_samples_leaf=2, random_state=7
    ),
    "boosting": HistGradientBoostingClassifier(max_iter=100, random_state=7),
}
```

So mean CV score và độ dao động, sau đó xem lỗi theo lớp/lát cắt quan trọng.
Accuracy không đủ khi lớp mất cân bằng. Chỉ chọn threshold từ validation và
để preprocessing trong pipeline để từng fold tự fit thống kê.

## J. Chọn thuật toán thực tế

- Bắt đầu với dummy baseline và linear/logistic model để có chuẩn dễ đọc.
- Thử KNN khi dữ liệu vừa phải và hình học cục bộ hợp lý.
- Thử SVM tuyến tính/kernel khi mục tiêu margin phù hợp scale dữ liệu.
- Dùng cây nông khi rule dễ giải thích quan trọng; thử rừng làm nonlinear baseline.
- Dùng boosting cho tabular data khi có thể kiểm soát validation và tuning.
- Lỗi thường gặp: so model trên split khác nhau, scale trước khi chia dữ liệu,
  tune trên test, hoặc chỉ báo một score mà không xem bất định và error analysis.

Làm bài tập tay và bài so sánh model trong file exercises riêng trước khi đọc
solutions.

### NumPy KNN tối giản để học phép gán láng giềng

KNN là thuật toán phù hợp để tự cài: không cần tối ưu tham số, chỉ cần tính
khoảng cách, chọn láng giềng và bỏ phiếu. Phiên bản sau giả định label là số
nguyên không âm; scikit-learn phù hợp ứng dụng thực tế nhờ hỗ trợ metric,
weighting, tie policy và kiểm tra input đa dạng hơn.

```python
import numpy as np


def predict_knn(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_query: np.ndarray,
    k: int = 3,
) -> np.ndarray:
    """Dự đoán label nguyên bằng majority vote của láng giềng Euclidean."""
    if X_train.ndim != 2 or X_query.ndim != 2:
        raise ValueError("X_train and X_query must be 2D arrays")
    if X_train.shape[1] != X_query.shape[1] or len(X_train) != len(y_train):
        raise ValueError("feature dimensions and training labels must align")
    if not 1 <= k <= len(X_train):
        raise ValueError("k must be between 1 and the number of training rows")
    delta = X_query[:, None, :] - X_train[None, :, :]
    distances = np.sqrt(np.sum(delta**2, axis=2))
    nearest = np.argsort(distances, axis=1)[:, :k]
    return np.array([np.bincount(y_train[index]).argmax() for index in nearest])


X_train = np.array([[1.0], [2.0], [4.0]])
y_train = np.array([0, 0, 1])
query = np.array([[3.2]])
assert predict_knn(X_train, y_train, query, k=1)[0] == 1
assert predict_knn(X_train, y_train, query, k=3)[0] == 0
```

Sai khác tạm thời có shape `(n_query,n_train,n_features)`. Với dữ liệu lớn, nó
tốn bộ nhớ; dùng neighbor index thư viện. Distance nhạy scale nên chuẩn hóa phải
fit trong training fold.

### So sánh các classifier thư viện bằng CV

Đây là ví dụ đầy đủ trên dữ liệu synthetic. CV chỉ nhìn train; KNN/SVM được scale
trong pipeline còn tree ensembles dùng scale gốc. Cuối cùng chọn theo F1 CV, fit
trên train rồi kiểm tra test đúng một lần.

```python
from sklearn.datasets import make_classification
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_classification(
    n_samples=600, n_features=10, weights=[0.8, 0.2], random_state=7
)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=7
)
candidates = {
    "knn": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "svm": make_pipeline(StandardScaler(), SVC(C=1.0, kernel="rbf")),
    "forest": RandomForestClassifier(
        n_estimators=100, min_samples_leaf=2, random_state=7
    ),
    "boosting": HistGradientBoostingClassifier(max_iter=100, random_state=7),
}
splitter = StratifiedKFold(n_splits=5, shuffle=True, random_state=7)
cv_results = {}
for name, estimator in candidates.items():
    scores = cross_validate(
        estimator, X_train, y_train, cv=splitter,
        scoring={"f1": "f1", "recall": "recall"},
    )
    cv_results[name] = scores["test_f1"].mean()
    print(name, round(cv_results[name], 3),
          round(scores["test_f1"].std(), 3),
          round(scores["test_recall"].mean(), 3))
winner = candidates[max(cv_results, key=cv_results.get)]
winner.fit(X_train, y_train)
print(classification_report(y_test, winner.predict(X_test), zero_division=0))
```

Score cụ thể có thể đổi theo phiên bản thư viện. Nếu cần threshold khác .5, chọn
trên validation probabilities trước khi mở test. `SVC` mặc định không xuất
probability; cần calibration đặt bên trong CV, ví dụ `CalibratedClassifierCV`,
không hiệu chỉnh dựa trên test.

