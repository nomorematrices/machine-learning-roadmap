# Lời giải có giải thích · Module 09

## 09-B1

Accuracy=`(TP+TN)/N=(8+88)/100=.96`. Precision=`TP/(TP+FP)=8/10=.8`;
recall=`TP/(TP+FN)=8/10=.8`; F1=`2PR/(P+R)=.8`. Cùng confusion matrix có thể
cho ý nghĩa khác nếu đổi positive class, nên phải nêu label đang đo.

## 09-B2

Residual `y−ŷ=[.5,-.5,0,-1]`. MAE=`(.5+.5+0+1)/4=.5`; MSE=`(.25+.25+0+1)/4
=.375`; RMSE=`sqrt(.375)≈.612`. MAE và RMSE cùng đơn vị target; MSE có đơn vị
bình phương. Bình phương khiến lỗi -1 đóng góp 1, lớn hơn lỗi .5 đóng góp .25.

## 09-B3

Accuracy=`990/1000=.99`, recall positive=`0/10=0`. Đây là majority baseline có
accuracy cao nhưng bỏ lỡ mọi positive. Bổ sung confusion matrix, precision,
recall, F1, PR-AUC và/hoặc cost theo hoạt động; báo prevalence. Metric chọn theo
hậu quả của false positive/negative.

## 09-I1

Dùng `roc_curve(y_true, y_score)` và `precision_recall_curve`, sau đó vẽ TPR/FPR
và precision/recall qua thresholds; tính `roc_auc_score` và `average_precision_score`.
ROC-AUC đo ranking qua nhiều threshold, nhưng nhiều negative có thể làm FPR có vẻ
nhỏ; PR cho thấy chất lượng positive và baseline precision chịu ảnh hưởng trực
tiếp prevalence. Threshold chọn quyết định class cụ thể; AUC không tự chọn nó.

## 09-I2

Tạo `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`. Candidate
logistic là `Pipeline([("scale", StandardScaler()), ("model",
LogisticRegression())])`; forest có thể bỏ scaler. Dùng `cross_validate` với
`scoring={"f1":"f1", "recall":"recall"}` trên toàn pipeline và báo mean cùng
standard deviation qua folds. Mọi preprocessing được fit trong train fold.

## 09-A1

Với từng threshold validation, tính nhãn `score>=t`, confusion matrix và
`4*FN+FP`; khóa threshold có cost nhỏ nhất trước khi mở test. Báo test confusion
matrix, precision, recall, F1 và cost một lần. So FP/FN theo nhóm cùng cỡ mẫu và
uncertainty; kiểm tra calibration bằng reliability curve/Brier score riêng vì
threshold score không nói xác suất có calibrated hay không. Nhóm nhỏ có thể làm
error rate rất bất định; nêu giới hạn này.
