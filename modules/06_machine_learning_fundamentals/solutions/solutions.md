# Lời giải có giải thích · Module 06

## 06-B1

Feature có thể gồm khoảng cách, khu vực, giờ nhận đơn nếu biết tại thời điểm dự
đoán; target là thời gian giao thực tế. Mã vận đơn là identifier thường bỏ khỏi
feature vì có thể ghi nhớ record và rò rỉ quy trình. Thời gian giao thực tế chắc
chắn là leakage nếu dự đoán trước khi hoàn tất giao hàng.

## 06-B2

Với dữ liệu IID, dùng stratified 70/15/15 hoặc giữ test 20% rồi CV trên phần
train. Train fit model; validation/CV chọn model và threshold; test chỉ đánh giá
cuối. Ghi seed, metric, class counts và split indices. Không xem test score giữa
chừng để điều chỉnh feature/model.

## 06-B3

Model B là lựa chọn tạm thời: validation score .80 cao hơn A (.72) và gap nhỏ
hơn (`.82−.80=.02` so với `.99−.72=.27`). A có vẻ overfit/variance cao; B có
thể bias lớn hơn nhưng generalize tốt hơn trong validation. Cần lặp CV và kiểm
tra test cuối trước khi kết luận.

## 06-I1

Dùng `Pipeline([("impute", SimpleImputer()), ("scale", StandardScaler()),
("model", LogisticRegression())])`; tạo `StratifiedKFold(5, shuffle=True,
random_state=42)`, rồi truyền pipeline vào `cross_validate`. Mỗi fold clone và
fit pipeline trên fold train, nên giá trị impute/mean/std không nhìn fold
validation. Fit preprocessing trước CV sẽ rò rỉ thống kê validation.

## 06-I2

Random split có thể để dữ liệu tương lai vào train rồi dự đoán quá khứ hoặc đặt
cùng user ở cả hai phía. Dùng time-based split khi dự đoán tương lai; dùng
GroupKFold/GroupShuffleSplit khi mục tiêu là người dùng mới. Nếu muốn đo cả hai
điều kiện, thiết kế hai đánh giá riêng và nói rõ deployment nào mỗi kết quả mô
phỏng.

## 06-A1

Lập dummy baseline; tách test cuối theo thời gian/group phù hợp; trên phần phát
triển dùng pipeline imputer/scaler/selector và CV lồng đúng thứ tự. Tune metric
gắn với chi phí, chọn threshold bằng validation, freeze pipeline/threshold rồi
đánh giá test một lần. Phân tích FP/FN theo nhóm có cỡ mẫu; ghi calibration,
confidence interval hoặc fold spread. Triển khai chỉ khi đạt tiêu chí đã đặt;
monitor missingness, feature/label drift, recall/cost và giữ model trước đó để
rollback khi điều kiện ngưỡng bị vi phạm. Nêu giới hạn quyền riêng tư, data
quality và độ ổn định của metric.
