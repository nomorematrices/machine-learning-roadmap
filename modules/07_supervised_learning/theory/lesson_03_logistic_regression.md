# Lesson 3 · Logistic regression and probability

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_02_linear_regression](lesson_02_linear_regression.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** log-odds, sigmoid, Bernoulli likelihood, cross-entropy gradient.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy probability arrays, sklearn Pipeline, validation thresholds.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_01_nlp_xai_rl](../../11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Suy ra sigmoid model và gradient binary cross-entropy, tính một numerical update, so sánh NumPy với scikit-learn và phân biệt probability ranking với quyết định sau threshold.

## B. Kiến thức tiên quyết

Cần bài linear regression, xác suất/Bayes, calculus/gradient descent và bài ML workflow.

## C. Trực giác

Linear regression có thể dự đoán nhỏ hơn 0 hoặc lớn hơn 1 nên không phù hợp làm mô hình probability. Logistic regression đưa linear score qua sigmoid để ánh xạ thành số từ 0 đến 1. Threshold là quyết định riêng, phản ánh trade-off giữa các loại lỗi.

## D. Nền tảng toán học và phép suy ra

Với `z=wᵀx+b`, sigmoid `p=σ(z)=1/(1+e^(−z))`. Odds là `p/(1−p)=e^z`, nên log-odds tuyến tính: `log(p/(1−p))=z`. Với nhãn nhị phân `y∈{0,1}`, negative log-likelihood của Bernoulli là cross-entropy `L=−[y log(p)+(1−y)log(1−p)]`.

Từ `dσ/dz=p(1−p)` và chain rule suy ra `dL/dz=p−y`. Với `n` mẫu, `∇w=Xᵀ(p−y)/n` và `∂L/∂b=mean(p−y)`; batch descent dùng các gradient đó.

**Ví dụ số:** một mẫu `x=[1,2]`, `y=1`, weights và bias bằng 0 cho `z=0`, `p=0.5`, loss `−log(0.5)≈0.6931`, `dL/dz=−0.5`. Với learning rate `0.1`, cập nhật ra `w=[0.05,0.10]`, `b=0.05`; score mới là `0.30`, probability `σ(0.30)≈0.5744`, tức mô hình tăng xác suất cho nhãn đúng.

## E. NumPy tự triển khai

```python
import numpy as np
from roadmap_ml import LogisticRegressionGD

X = np.array([[-2.0], [-1.0], [1.0], [2.0]])
y = np.array([0, 0, 1, 1])
model = LogisticRegressionGD(learning_rate=0.2, max_iter=1_000).fit(X, y)
probabilities = model.predict_proba(X)[:, 1]
assert probabilities[0] < probabilities[-1]
assert np.array_equal(model.predict(X), y)
```

## F. Bản thư viện

Dùng `StandardScaler` và `LogisticRegression` trong scikit-learn `Pipeline`. Thư viện cung cấp solver, regularization và xử lý multiclass. Calibration xác suất và lựa chọn threshold phải dùng validation data.

## G. Diễn giải

`predict_proba` ước lượng xác suất lớp dương theo model; `predict` áp dụng threshold. ROC-AUC đo thứ hạng trên nhiều threshold, còn precision/recall mô tả quyết định tại threshold đang chọn. Cần kiểm tra calibration trước khi phân bổ tài nguyên dựa trên probability.

## H. Lỗi thường gặp

- Tự áp sigmoid trước loss thư viện vốn nhận logits.
- Coi 0.5 là threshold đúng cho mọi bối cảnh.
- Fit vocabulary, scaler hay feature selection trước split.
- Xem association là causal hoặc probability là bảo đảm cho một trường hợp riêng.

## I. Bài tập

Làm bài logistic regression trong `../exercises/exercises.md`.

## J. Lời giải

Xem `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Logit bằng 0 được sigmoid ánh xạ thành gì?
2. Vì sao cross-entropy phạt mạnh xác suất sai nhưng quá tự tin?
3. Nên chọn classification threshold ở tập nào?

## L. Đọc thêm

- [scikit-learn logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
