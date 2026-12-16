# Lời giải có giải thích · Module 07

Lời giải theo ID bài tập, gồm kết quả mong đợi và reasoning. Kết quả code có thể
dao động theo phiên bản thư viện; giữ split/seed nhất quán.

## Bài học 1 · Supervised models

### 07.1-B1

Khoảng cách từ 3.2 là `|3.2−1|=2.2`, `|3.2−2|=1.2`, `|3.2−4|=.8`. Gần nhất
gắn nhãn B nên k=1 dự đoán B. Với k=3 có hai A, một B nên dự đoán A. Tăng k
làm quyết định ít nhạy với điểm lân cận riêng lẻ.

### 07.1-B2

Parent Gini=`1−(3/4)²−(1/4)²=1−9/16−1/16=6/16=.375`. Mỗi child thuần có Gini
0; weighted child impurity cũng 0 nên gain=.375. Khi child không cùng kích
thước, phải nhân theo tỷ lệ số hàng từng child.

### 07.1-B3

Baseline là `DummyClassifier(strategy="most_frequent")`. So với LogisticRegression
đã scale và model cây như RandomForest. Dùng stratified holdout/CV vì chỉ 8%
positive. Báo recall và precision cùng nhau; có thể đặt recall tối thiểu rồi
đo false alert. Mọi preprocessing fit trong train fold.

### 07.1-I1

Với `x=-2,y=-1`, score `wx+b=-1`, margin `y(wx+b)=1`, hinge=`max(0,1−1)=0`.
Với `x=2,y=+1`, score=1, margin=1, hinge=0. Hai điểm nằm trên margin boundary
nên là support vectors trong ví dụ hai điểm. Regularizer `.5w²=.125`.

### 07.1-I2

Dùng StratifiedKFold 5 fold trên train. KNN/SVC mỗi cái nằm sau StandardScaler
trong Pipeline riêng; forest/HistGradientBoosting có thể dùng scale gốc. Gọi
`cross_validate` với `scoring={"f1":"f1","recall":"recall"}` và báo mean,
standard deviation qua fold. Sau chọn model mới refit train rồi đánh giá test một
lần.

### 07.1-A1

Từng threshold tính validation confusion matrix và cost tương ứng, chọn trước khi
mở test. Báo độ dao động giữa CV folds; spread lớn báo hiệu bất ổn. So lỗi nhóm
khi có đủ sample, nêu uncertainty. Calibration kiểm tra probability có khớp tần
suất quan sát không; threshold performance không chứng minh calibration.

## Bài học 2 · Regression và regularization

### 07.2-B1

Slope=`(5−1)/(2−0)=2`; intercept=1 vì tại x=0, y=1. Model `ŷ=1+2x` dự đoán
`[1,5]`, residual `[0,0]`, MSE=0. Đơn vị slope là target-unit/input-unit.

### 07.2-B2

Các hàng basis tại x=0,1,2 lần lượt là `[1,0,0]`, `[1,1,1]`, `[1,2,4]`, nên
design matrix shape `(3,3)`. Tại x=2, coefficient `[1,0,1]` cho
`1+0×2+1×4=5`.

### 07.2-B3

`J'(w)=2(w−1)+λw`. Với λ=2, `2w−2+2w=0`, nên w=.5. Khi λ=0, w=1. Ridge
shrink coefficient nhưng thường không đưa đúng về 0.

### 07.2-I1

Với z=2, λ=.5, soft threshold là `1×max(2−.5,0)=1.5`. Với z=.3, magnitude
nhỏ hơn λ nên `max(.3−.5,0)=0`. L1 có điểm không khả vi tại 0, nhờ đó hệ số
có thể sparse chính xác.

### 07.2-I2

Một nghiệm tái lập:

```python
from sklearn.datasets import make_regression
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

X, y = make_regression(n_samples=120, n_features=1, noise=12, random_state=8)
pipe = make_pipeline(PolynomialFeatures(include_bias=False), StandardScaler(), Ridge())
search = GridSearchCV(
    pipe,
    {"polynomialfeatures__degree": [1, 2, 5], "ridge__alpha": [.1, 1, 10]},
    scoring="neg_mean_absolute_error", cv=5,
).fit(X, y)
print(search.best_params_, -search.best_score_)
```

Best setting phụ thuộc version; ghi output thực tế, không hard-code. Learned
transform fit trong mỗi fold. Chỉ tính test sau khi chọn xong.

### 07.2-A1

Sinh x1 có seed, đặt `x2=x1+small_noise`, `y=3*x1+noise`; so MAE và độ biến
thiên coefficients qua split/CV. OLS có thể chia trọng số không ổn định giữa
các cột gần trùng. Ridge thường ổn định hơn; Lasso có thể chọn một cột tùy ý;
ElasticNet ghép sparsity và L2 stability. Báo kết quả quan sát được theo seed;
coefficient 0 là hành vi predictive model chứ không phải kết luận nhân quả.

## Bài học 3 · Logistic regression

### 07.3-B1

`σ(0)=1/(1+1)=.5`. Với `z=ln 3`, `σ(z)=1/(1+1/3)=.75`. Sigmoid tăng đơn
điệu và ánh xạ score hữu hạn vào khoảng (0,1).

### 07.3-B2

Precision=`8/(8+2)=.8`, recall=`8/(8+2)=.8`, F1=`2PR/(P+R)=.8`. Tăng threshold
thường giảm số dự đoán positive, thường giảm recall và tăng precision; ties có
thể làm empirical curve không đơn giản.

### 07.3-B3

Với y=1, BCE=`−ln(.8)≈.2231`. Với p=.01, loss=`−ln(.01)≈4.6052`: model phạt
mạnh khi gán xác suất rất thấp cho lớp thật. Implementation số học nên dùng logit
loss ổn định hoặc clipping thích hợp.

### 07.3-I1

`L=−y ln(p)−(1−y)ln(1−p)`, `p=σ(z)`. Chain rule cho
`dL/dp=(p−y)/(p(1−p))`, còn `dp/dz=p(1−p)`, nên `dL/dz=p−y`. Vì
`z=wᵀx+b`, `∇w=(p−y)x`, `∂L/∂b=p−y`; lấy trung bình n sample được
`Xᵀ(p−y)/n` và `mean(p−y)`.

### 07.3-I2

Dùng `train_test_split(..., stratify=y, random_state=9)` và
`Pipeline([("scale", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])`.
Fit train, dự đoán test một lần. Report class count, confusion matrix,
precision/recall/F1. So với `DummyClassifier`, vì majority accuracy có thể cao
trong khi recall kém.

### 07.3-A1

Với từng t trên validation, tạo nhãn `p>=t`, tính confusion matrix và cost
`4*FN+FP`; chọn minimum rồi khóa t, đánh giá test một lần. Báo test confusion
matrix/cost, không chọn t trên test. Calibration kiểm tra riêng bằng Brier score
hoặc reliability diagram. So subgroup chỉ khi đủ mẫu và ghi số lượng.
