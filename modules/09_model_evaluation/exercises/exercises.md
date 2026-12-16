# Bài tập Module 09 · Tự làm trước khi xem lời giải

Mọi metric cần ghi rõ mẫu số, positive label và tập dữ liệu dùng để chọn
threshold. Lời giải riêng ở `../solutions/solutions.md`.

## Bài học 1 · Metrics và validation

### Cơ bản

**09-B1 · Tính metrics từ confusion matrix**

- Bối cảnh: Phân loại cảnh báo cần tìm lớp positive.
- Đầu vào: TP=8, FP=2, FN=2, TN=88.
- Yêu cầu: Tính accuracy, precision, recall, F1.
- Tiêu chí: Nêu từng công thức và mẫu số; không nhầm positive label.
- Gợi ý: F1 là trung bình điều hòa của precision và recall.

**09-B2 · Regression error**

- Bối cảnh: Đánh giá dự đoán số.
- Đầu vào: y=[3,-0.5,2,7], ŷ=[2.5,0,2,8].
- Yêu cầu: Tính MAE, MSE, RMSE; nêu đơn vị và tác động của lỗi lớn.
- Tiêu chí: Tính residual trước rồi bình phương/trị tuyệt đối.
- Gợi ý: Có một lỗi -1, hai lỗi ±0.5 và một lỗi 0.

**09-B3 · Accuracy lớp hiếm**

- Bối cảnh: 1% sự kiện là positive.
- Đầu vào: 1,000 hàng, 10 positive; model luôn dự đoán negative.
- Yêu cầu: Tính accuracy/recall, nêu baseline và metric bổ sung.
- Tiêu chí: Giải thích tại sao score cao chưa có ích.
- Gợi ý: Bao nhiêu positive được tìm thấy?

### Trung cấp

**09-I1 · So ROC và Precision-Recall**

- Bối cảnh: So model phát hiện gian lận với prevalence thấp.
- Đầu vào: Cùng y_true và y_score cho hai classifier.
- Yêu cầu: Vẽ ROC/PR, tính AUC/AP, giải thích ảnh hưởng prevalence và threshold.
- Tiêu chí: Dùng score xác suất/decision, không dùng nhãn dự đoán cứng cho ROC.
- Gợi ý: PR curve cho thấy precision khi recall thay đổi.

**09-I2 · Cross-validation không leakage**

- Bối cảnh: So scaler + logistic với Random Forest trên nhãn không cân bằng.
- Đầu vào: Dataset classification cố định seed.
- Yêu cầu: Dùng StratifiedKFold và cross_validate với F1, recall; pipeline có
  scaling chỉ cho logistic.
- Tiêu chí: Report mean/spread, không chọn theo test.
- Gợi ý: Bọc scaler và classifier trong một Pipeline.

### Nâng cao

**09-A1 · Threshold, error analysis và test cuối**

- Bối cảnh: False negative đắt gấp bốn false positive.
- Đầu vào: Validation probabilities, labels và thresholds .1 đến .9; test giữ kín.
- Yêu cầu: Chọn threshold theo validation cost, đóng băng, đánh giá test một lần;
  so lỗi theo nhóm và calibration.
- Tiêu chí: Báo cost, confusion matrix, class metric, số mẫu mỗi nhóm và hạn chế.
- Gợi ý: Cost=4×FN+FP; không xem test để chọn threshold.
