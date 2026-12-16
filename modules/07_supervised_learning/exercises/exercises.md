# Bài tập Module 07 · Tự làm trước khi xem lời giải

Mỗi bài có bối cảnh, dữ liệu, nhiệm vụ, tiêu chí và gợi ý. Bài tính tay kiểm tra
intuition; bài code dùng dữ liệu sinh có seed. Lời giải chi tiết nằm riêng tại
`../solutions/solutions.md`.

## Bài học 1 · Các mô hình supervised

### Cơ bản

**07.1-B1 · KNN tính tay**

- Bối cảnh: Kỹ thuật viên dùng sensor gần nhất để phân loại cảnh báo.
- Đầu vào: Train `1:A, 2:A, 4:B`; query `3.2`; khoảng cách tuyệt đối.
- Yêu cầu: Xếp hạng láng giềng và dự đoán với k=1, k=3.
- Tiêu chí: Ghi khoảng cách và hai nhãn; không có tie.
- Gợi ý: Với k=3, đếm nhãn cả ba mẫu.

**07.1-B2 · Gini impurity**

- Bối cảnh: Cây xem một split có tách hai lớp thuần hơn không.
- Đầu vào: Parent có 3 positive, 1 negative; hai child đều thuần.
- Yêu cầu: Tính Gini parent, weighted child Gini và impurity reduction.
- Tiêu chí: Dùng `G=1−Σp_k²`, ghi trọng số child.
- Gợi ý: Tỷ lệ parent là 3/4 và 1/4.

**07.1-B3 · Chọn baseline**

- Bối cảnh: Bảng 2,000 hàng, 12 cột số, 8% nhãn dương.
- Đầu vào: Cần tìm positive nhưng false alarm cũng tốn nhân lực.
- Yêu cầu: Đề xuất dummy baseline, hai model, metric và chiến lược split.
- Tiêu chí: Giải thích stratification, recall/precision, giới hạn accuracy.
- Gợi ý: Bắt đầu bằng logistic và một tree ensemble.

### Trung cấp

**07.1-I1 · SVM margin và hinge loss**

- Bối cảnh: Đánh giá separator tuyến tính trên hai điểm.
- Đầu vào: `x=−2,y=−1`; `x=2,y=+1`; `w=.5,b=0,C=1`.
- Yêu cầu: Tính signed margin và hinge loss từng điểm; xác định support vector.
- Tiêu chí: Thể hiện `y(wx+b)` và `max(0,1−margin)`.
- Gợi ý: Điểm nằm đúng trên margin có hinge loss 0.

**07.1-I2 · So model không leakage**

- Bối cảnh: Chọn KNN, RBF SVM, Random Forest, Histogram Gradient Boosting.
- Đầu vào: Numeric classification có test giữ riêng và train partition.
- Yêu cầu: Tạo pipeline, Stratified 5-fold CV trên train; report mean/spread F1,
  recall.
- Tiêu chí: Scale KNN/SVM trong pipeline, không fit test.
- Gợi ý: Đặt random_state cho estimator ngẫu nhiên.

### Nâng cao

**07.1-A1 · Báo cáo chọn model và lỗi**

- Bối cảnh: Recall cao nhưng nhiều false alert; score thay đổi qua fold.
- Đầu vào: CV scores, confusion matrix ở threshold .3/.5/.7 và group labels.
- Yêu cầu: Chọn threshold validation-only, so lỗi theo nhóm, bàn calibration và
  stability, quy định test report cuối.
- Tiêu chí: Nêu cost rationale, độ dao động và giới hạn.
- Gợi ý: Threshold là decision rule, không phải model được train lại.

## Bài học 2 · Regression và regularization

### Cơ bản

**07.2-B1 · Fit đường thẳng qua hai điểm**

- Bối cảnh: Hiệu chỉnh thiết bị ánh xạ input sang số đo.
- Đầu vào: `(0,1)` và `(2,5)`.
- Yêu cầu: Tìm slope/intercept, dự đoán hai điểm, tính MSE.
- Tiêu chí: Ghi đơn vị slope và residual.
- Gợi ý: Slope là đổi target chia đổi feature.

**07.2-B2 · Polynomial design matrix**

- Bối cảnh: Xu hướng cong có thể cần feature bậc hai.
- Đầu vào: `x=0,1,2`; basis bậc hai `[1,x,x²]`.
- Yêu cầu: Viết design matrix và dự đoán tại x=2 với coefficient `[1,0,1]`.
- Tiêu chí: Ghi shape và phép tính dự đoán.
- Gợi ý: Model vẫn tuyến tính theo coefficient.

**07.2-B3 · Ridge shrinkage**

- Bối cảnh: Regularization giảm magnitude coefficient.
- Đầu vào: `J(w)=(1−w)²+λw²/2`, `λ=2`.
- Yêu cầu: Lấy đạo hàm, tìm nghiệm và so với λ=0.
- Tiêu chí: Ghi derivative và minimizer.
- Gợi ý: Cho derivative bằng 0.

### Trung cấp

**07.2-I1 · Lasso soft-threshold**

- Bối cảnh: Sparse model có thể bỏ feature yếu.
- Đầu vào: `sign(z)max(|z|−λ,0)` với `(z,λ)=(2,.5),(.3,.5)`.
- Yêu cầu: Tính hai coefficient, giải thích kết quả 0.
- Tiêu chí: So magnitude với threshold trước khi lấy dấu.
- Gợi ý: L1 có góc nhọn tại 0.

**07.2-I2 · So pipeline regularization**

- Bối cảnh: Dữ liệu một feature có trend phi tuyến và noise.
- Đầu vào: Sinh dữ liệu seed cố định; degree 1,2,5; Ridge/Lasso/ElasticNet.
- Yêu cầu: Polynomial expansion và scaling trong pipeline; so CV MAE, chọn model,
  báo held-out score.
- Tiêu chí: Ghi seed, hyperparameter, CV và chỉ mở test sau chọn xong.
- Gợi ý: `GridSearchCV` dùng `neg_mean_absolute_error`.

### Nâng cao

**07.2-A1 · Predictor tương quan và độ ổn định**

- Bối cảnh: Hai phép đo gần trùng; coefficient đổi nhiều giữa các sample.
- Đầu vào: `x2=x1+noise` nhỏ; target=`3*x1+noise`.
- Yêu cầu: So OLS/Ridge/Lasso/ElasticNet qua vài split seed, held-out error và
  coefficient.
- Tiêu chí: Không xem coefficient 0 là bằng chứng nhân quả.
- Gợi ý: Theo dõi coefficient khi alpha đổi.

## Bài học 3 · Logistic regression

### Cơ bản

**07.3-B1 · Sigmoid và logit**

- Bối cảnh: Logistic chuyển score thành probability.
- Đầu vào: `z=0`, rồi `z=ln(3)`.
- Yêu cầu: Tính sigmoid và diễn giải hai kết quả.
- Tiêu chí: Xác suất thuộc (0,1) và tăng theo z.
- Gợi ý: `σ(z)=1/(1+exp(−z))`.

**07.3-B2 · Confusion matrix theo threshold**

- Bối cảnh: Validation có event dương hiếm.
- Đầu vào: Threshold .5 cho TP=8, FP=2, FN=2, TN=88.
- Yêu cầu: Tính precision/recall/F1; nêu tác động có thể có khi tăng threshold.
- Tiêu chí: Ghi denominator, không cho rằng threshold luôn tối ưu.
- Gợi ý: Recall chia TP+FN.

**07.3-B3 · Binary cross-entropy**

- Bối cảnh: Model gán probability p cho lớp thật dương.
- Đầu vào: `y=1,p=.8`; so thêm p=.01.
- Yêu cầu: Tính loss và giải thích phạt dự đoán sai tự tin.
- Tiêu chí: Dùng `−[y log p+(1−y)log(1−p)]`.
- Gợi ý: Xác suất rất nhỏ cho lớp thật tạo loss lớn.

### Trung cấp

**07.3-I1 · Suy ra gradient một mẫu**

- Bối cảnh: Fit logit tuyến tính để tăng likelihood.
- Đầu vào: `z=wᵀx+b`, `p=σ(z)`, nhãn nhị phân y.
- Yêu cầu: Dùng chain rule chứng minh `dL/dz=p−y`, viết gradient w,b.
- Tiêu chí: Ghi sigmoid derivative và BCE derivative.
- Gợi ý: `dσ/dz=p(1−p)`.

**07.3-I2 · Classifier không leakage**

- Bối cảnh: Dự đoán nhãn từ hai feature số.
- Đầu vào: `make_classification(n_samples=500,n_features=2,weights=[.8,.2],random_state=9)`.
- Yêu cầu: Stratified split, scale + LogisticRegression trong Pipeline; báo
  confusion matrix và class metrics.
- Tiêu chí: In shape, class counts, seed; preprocessing chỉ fit train.
- Gợi ý: Dùng `stratify=y`.

### Nâng cao

**07.3-A1 · Chọn operating threshold**

- Bối cảnh: False negative tốn gấp bốn false positive.
- Đầu vào: Validation labels/probabilities và candidate thresholds .1–.9.
- Yêu cầu: Tối thiểu hóa cost trên validation, khóa threshold rồi đánh giá test;
  bàn calibration và subgroup errors.
- Tiêu chí: Báo cost, confusion matrix, test metrics và giới hạn.
- Gợi ý: Không chọn threshold trên test.
