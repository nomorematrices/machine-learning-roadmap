# Lesson 2 · Linear regression from objective to prediction

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_03_calculus_gradient_descent](../../02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** least squares, matrix calculus, gradient descent, residuals.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy matrix operations and sklearn linear-model Pipelines.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_03_logistic_regression](lesson_03_logistic_regression.md), [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Suy ra gradient least-squares, tính một bước cập nhật bằng số, fit estimator NumPy đã được kiểm thử và baseline scikit-learn, rồi diễn giải coefficients cùng residuals.

## B. Kiến thức tiên quyết

Cần đại số tuyến tính, calculus/gradient descent, xác suất cơ bản và quy trình ML tránh leakage. Kiểm tra shapes của ma trận trước khi bắt đầu.

## C. Trực giác

Linear regression chọn weighted sum của features sao cho dự đoán gần target số. Bình phương residual khiến dự đoán sai nhiều bị phạt mạnh hơn. Weights mô tả mối liên hệ khớp với mô hình và dữ liệu; tự chúng không chứng minh quan hệ nhân quả.

## D. Nền tảng toán học và phép suy ra

Với design matrix `A` đã gồm intercept và parameters `θ`, dự đoán là `Aθ`; residual `r=Aθ−y`. Least squares tối thiểu hóa `J(θ)=rᵀr/(2n)`.

1. Khai triển `rᵀr`; đạo hàm từng residual bình phương tạo `2r_i`.
2. Residual thay đổi theo parameters với hệ số là hàng tương ứng của `A`.
3. Áp dụng chain rule được `∇J=Aᵀr/n`.
4. Cho gradient bằng 0 thu được normal equations `AᵀAθ=Aᵀy`. Nên dùng numerical solver thay vì tính tường minh `(AᵀA)⁻¹`.

Với `x=[1,2]`, `y=[3,5]`, `A=[[1,1],[1,2]]`, đường thẳng khớp chính xác có intercept `1`, slope `2`, dự đoán `[3,5]` và MSE `0`. Bắt đầu tại 0 cho gradient `[-4,-6.5]`; bước gradient rate `0.1` đưa tham số thành `[0.4,0.65]`, half-MSE giảm từ `8.5` xuống `3.673125`.

## E. NumPy tự triển khai

```python
import numpy as np
from roadmap_ml import LinearRegressionGD

X = np.array([[1.0], [2.0], [3.0]])
y = np.array([3.0, 5.0, 7.0])
model = LinearRegressionGD(learning_rate=0.1, max_iter=500).fit(X, y)
assert np.allclose(model.predict(X), y, atol=0.02)
print(np.round([model.intercept_, *model.coef_], 2))
```

Class lưu coefficients, intercept và loss history. Khi dùng mô hình gradient-based hoặc distance-based với features khác scale, hãy chuẩn hóa bên trong pipeline.

## F. Bản thư viện

`LinearRegression` tìm nghiệm least-squares; `Ridge` thêm penalty L2. Chỉ fit sau khi chia dữ liệu và đặt preprocessing đã học bên trong scikit-learn Pipeline.

## G. Diễn giải

Với một feature, slope `2` nghĩa là dự đoán target tăng hai đơn vị khi feature tăng một đơn vị. Hãy xem residuals theo dự đoán và lát cắt feature. So held-out MAE/RMSE với baseline dự đoán mean từ train.

## H. Lỗi thường gặp

- Diễn giải coefficient mà bỏ qua đơn vị feature hoặc collinearity.
- Tính matrix inverse tường minh.
- Bỏ qua quan hệ phi tuyến hay heteroscedastic residual.
- Báo cáo train R² như hiệu quả dự đoán tương lai.

## I. Bài tập

Làm phần linear regression trong `../exercises/exercises.md`.

## J. Lời giải

Xem `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Vì sao giải `AᵀAθ=Aᵀy` tốt hơn tính inverse tường minh?
2. Slope của one-feature model có đơn vị gì?
3. Baseline nào phù hợp cho target số?

## L. Đọc thêm

- [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html)

## Extended regression: polynomial features and regularization

### Polynomial Regression

Polynomial Regression fits a linear model after expanding a feature into powers and, when appropriate, interactions. With one input x and degree 2, the design columns are [1, x, x²], so the prediction is θ₀+θ₁x+θ₂x². The model is nonlinear as a function of x but remains linear in its coefficients θ.

Worked example: points (0,1), (1,2), (2,5) are exactly fit by y=1+x². Their predictions are 1,2,5, so residuals and training MSE are zero. This perfect training fit does not guarantee good predictions outside this tiny sample.

Degree is a hyperparameter. Higher degree adds flexibility and variance; select degree using cross-validation, not training error. Center/scale after polynomial expansion inside a Pipeline because powers can have very different magnitudes. Keep the intercept unpenalized. Common errors are fitting the transformer before splitting, using a high degree without validation, and extrapolating a polynomial beyond the observed range.

### Ridge Regression (L2)

Ridge minimizes J(w,b)=||y-Xw-b||²/(2n) + λ||w||²/2. The penalty discourages large coefficients; λ=0 recovers least squares, while larger λ shrinks coefficients toward zero. With a single centered feature and two samples, consider the scaled objective J(w)=(1-w)² + λw²/2. Its derivative is 2(w-1)+λw. At λ=2, setting the derivative to zero gives 4w-2=0, so w=0.5 instead of the unpenalized w=1.

Ridge is useful when many predictors contribute weakly or are correlated. It usually retains all features, so it is not a feature selector. Standardize predictors when penalty strength should be comparable across units; do not penalize the intercept. Select λ by cross-validation. In sklearn use Ridge(alpha=...) inside a pipeline.

### Lasso Regression (L1)

Lasso minimizes ||y-Xw-b||²/(2n) + λ||w||₁. The absolute-value penalty has a sharp corner at zero, so some coefficients can become exactly zero. For the one-dimensional objective 0.5(w-z)²+λ|w|, the solution is soft-thresholding: sign(z) max(|z|-λ,0). If z=2 and λ=.5, the solution is 1.5; if z=.3, it is 0.

Lasso can create a sparse, compact model, but with highly correlated predictors it may select one somewhat arbitrarily and make coefficients unstable. Scale features and tune alpha inside CV. Do not interpret a zero coefficient as proof that a feature has no causal effect.

### ElasticNet

ElasticNet combines both penalties: squared error + λ[ρ||w||₁ + (1-ρ)||w||²/2], where ρ is l1_ratio from 0 to 1. At ρ=1 it behaves like Lasso; at ρ=0 it behaves like Ridge under matching scale conventions. The L1 term encourages sparsity while L2 can stabilize groups of correlated features.

Choose alpha and l1_ratio together using CV. The objective and learned coefficients depend on feature scale, so place scaling and any polynomial expansion inside the training pipeline. ElasticNet is useful when there are many correlated predictors and a sparse model is still desired.

### Leakage-safe Scikit-learn example

    from sklearn.linear_model import ElasticNet, Lasso, Ridge
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import PolynomialFeatures, StandardScaler
    from sklearn.model_selection import GridSearchCV
    from sklearn.datasets import make_regression
    X, y = make_regression(n_samples=120, n_features=1, noise=12, random_state=8)
    model = make_pipeline(PolynomialFeatures(include_bias=False), StandardScaler(), Ridge())
    search = GridSearchCV(model, {'polynomialfeatures__degree': [1, 2, 3],
                                 'ridge__alpha': [0.1, 1.0, 10.0]},
                          scoring='neg_mean_absolute_error', cv=5)
    search.fit(X, y)
    print(search.best_params_)

PolynomialFeatures, scaling, and model parameters are refit within each CV fold. For practical evaluation, compare with a mean-prediction baseline, report held-out MAE or RMSE, and inspect residuals against prediction and feature values.
