# Lesson 1 · Chọn cách đo chất lượng model

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_02_sampling_inference](../../03_statistics_probability/theory/lesson_02_sampling_inference.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md), [lesson_03_logistic_regression](../../07_supervised_learning/theory/lesson_03_logistic_regression.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** conditional rates, confusion matrix, probability losses, sampling variability.
- **Khái niệm lập trình liên quan (Related programming concepts):** sklearn metrics, cross_validate, pipelines, threshold selection.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_neural_networks](../../10_deep_learning/theory/lesson_01_neural_networks.md), [lesson_01_nlp_xai_rl](../../11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md), [lesson_01_data_and_validation](../../../extensions/financial_ml/lessons/lesson_01_data_and_validation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tính confusion-matrix metrics; so accuracy, precision, recall, F1, ROC-AUC và
log loss; chọn split/CV phù hợp; làm error analysis và báo giới hạn ước lượng.

## B. Kiến thức tiên quyết

Binary classification, probability, sampling và leakage-aware pipeline.

## C. Trực giác

Metric là góc nhìn về lỗi. Accuracy đếm phần đúng nhưng có thể che lớp hiếm.
Precision hỏi “trong dự đoán positive, bao nhiêu đúng?”; recall hỏi “trong
positive thật, model tìm được bao nhiêu?”. Threshold và metric phải hợp với chi
phí thực tế. Xác suất được xếp hạng tốt chưa chắc đã calibrated.

## D. Nền tảng toán học

Confusion matrix đếm TP, FP, TN, FN. Accuracy `(TP+TN)/N`; precision
`TP/(TP+FP)`; recall `TP/(TP+FN)`; F1 `2PR/(P+R)`. Nếu mẫu số 0, metric undefined;
library cần explicit zero-division policy.

ROC curve vẽ TPR theo FPR qua thresholds; ROC-AUC đo ranking discrimination và
không chọn threshold. Với rare positive, precision-recall curve thường cho góc
nhìn thực tế hơn. Log loss cho xác suất `p`: `−[y log p+(1−y)log(1−p)]`, phạt
mạnh confident wrong predictions; clip xử lý số học nhưng không sửa model.

K-fold chia data thành `k` phần, train trên `k−1`, validate phần còn lại, lặp
mỗi fold. LOOCV là `k=n`: dùng gần hết dữ liệu để train, tốn n lần và estimate
có thể variance cao. Split phải giữ group/time boundary nếu deployment cần.
Preprocessing fit trong từng train fold. Báo mean và spread của scores, không chỉ
fold tốt nhất. Error analysis nhóm false positive/negative, slices và missingness.

## E. Triển khai bằng Python

```python
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    log_loss,
    precision_score,
    recall_score,
)

truth = [1, 1, 1, 0, 0, 0]
prediction = [1, 0, 1, 1, 0, 0]
print(confusion_matrix(truth, prediction).tolist())  # [[2, 1], [1, 2]]
print(precision_score(truth, prediction), recall_score(truth, prediction))  # 0.667, 0.667
```

Pass `predict_proba` for ROC-AUC/log loss; pass predicted classes for confusion
matrix/F1 at a selected threshold. For repeated CV use `cross_validate` with
multiple scoring metrics and a pipeline.

## F. Tự cài đặt và dùng thư viện

Tính một confusion matrix bằng tay giúp bắt positive-label convention. scikit-learn
metrics tránh nhầm mẫu số và hỗ trợ multiclass/weighting. Xác minh `pos_label` và
class ordering trước khi giải thích.

## G. Ví dụ thực tế

Notebook tạo imbalanced labels, so majority baseline với logistic classifier;
hiển thị confusion matrix, PR trade-off và K-fold score. Không đánh giá bằng cùng
data đã dùng để chọn threshold.

## H. Lỗi thường gặp

- Dùng accuracy cho lớp hiếm mà không xem confusion matrix.
- Nhầm recall với precision hoặc `pos_label`.
- So sánh ROC-AUC của classifier không tạo scores phù hợp.
- Chọn threshold trên test set.
- CV preprocessing trước fold split.
- Coi CV folds độc lập hoàn toàn hoặc metric là bất biến theo population.

## I. Bài tập

Làm ba cấp độ trong `exercises/exercises.md`.

## J. Lời giải

Lý do metric/split ở `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Với false negatives đắt, ưu tiên metric nào?
2. ROC-AUC có chọn threshold không?
3. Vì sao K-fold pipeline cần chứa scaler?

## L. Đọc thêm

- [scikit-learn metrics](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)

## Ví dụ tính tay: lỗi hồi quy và lớp hiếm

### MAE, MSE, RMSE và R-squared

Với target thật `y=[3, -0.5, 2, 7]` và dự đoán
`ŷ=[2.5, 0, 2, 8]`, sai số `e=y-ŷ=[0.5,-0.5,0,-1]`:

- `MAE = (|0.5|+|−0.5|+|0|+|−1|)/4 = 0.5`. Đại lượng này giữ nguyên đơn vị
  target và ít bị một lỗi rất lớn chi phối hơn MSE.
- `MSE = (0.25+0.25+0+1)/4 = 0.375`; `RMSE=√0.375≈0.612`. Bình phương phạt
  mạnh lỗi lớn nhưng MSE có đơn vị bình phương, còn RMSE trở lại đơn vị target.
- Trung bình target là `(3−0.5+2+7)/4=2.875`. Tổng bình phương sai số mô hình
  là `1.5`; tổng bình phương quanh mean là
  `(3−2.875)²+(−0.5−2.875)²+(2−2.875)²+(7−2.875)²=29.1875`. Vì vậy
  `R²=1−1.5/29.1875≈0.949`.

R-squared so mô hình với baseline dự đoán mean trên cùng tập đánh giá. Nó không
phải tỷ lệ phần trăm dự đoán đúng, có thể âm trên test set, và không tự chứng
minh mối quan hệ tuyến tính hay tính nhân quả. Khi target có đơn vị cần hiểu,
báo MAE/RMSE cùng baseline và đồ thị residual; nếu lỗi lớn hiếm nhưng tốn kém,
RMSE hoặc quantile loss có thể phản ánh chi phí phù hợp hơn.

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

y_true = np.array([3.0, -0.5, 2.0, 7.0])
y_pred = np.array([2.5, 0.0, 2.0, 8.0])
mae = mean_absolute_error(y_true, y_pred)
mse = mean_squared_error(y_true, y_pred)
rmse = np.sqrt(mse)
r_squared = r2_score(y_true, y_pred)
assert np.isclose(mae, 0.5) and np.isclose(mse, 0.375)
print(round(mae, 3), round(rmse, 3), round(r_squared, 3))
```

### Accuracy khi lớp dương chiếm 1%

Trong 1,000 quan sát có 10 positive và 990 negative, classifier luôn đoán
negative đạt `990/1000=99%` accuracy, nhưng recall positive bằng `0/10=0`.
Nếu một classifier khác tìm ra 8 positive, tạo 20 false positive và không bỏ
sót negative nào khác, thì `precision=8/(8+20)=0.286`, `recall=8/10=0.8` và
`F1=2·0.286·0.8/(0.286+0.8)≈0.421`. Classifier này giảm false negatives nhưng
đưa nhiều cảnh báo sai hơn. Chọn threshold phụ thuộc chi phí rà soát và chi phí
bỏ sót; cần chọn trên validation data rồi đánh giá một lần trên test.

ROC curve biểu diễn TPR theo FPR khi threshold thay đổi. ROC-AUC hữu ích để so
khả năng xếp hạng trên nhiều ngưỡng nhưng có thể trông lạc quan khi negative rất
nhiều; precision-recall curve tập trung vào hiệu năng positive và nên được đọc
cùng prevalence của positive. Log loss đánh giá chất lượng xác suất, không chỉ
thứ tự; classifier cần calibration khi xác suất được dùng như rủi ro.

### Cross-validation và lựa chọn hyperparameter

Với `K=5`, mỗi fold một lần giữ khoảng 20% để validation và fit trên 80%; mọi
sample được dùng validation một lần. Báo mean cùng standard deviation hoặc từng
fold, đồng thời nhớ các fold training chồng lấn nên scores không phải những quan
sát độc lập hoàn toàn. Leave-One-Out (LOOCV) đặt `K=n`: mỗi vòng chỉ một sample
validation, gần như tận dụng hết dữ liệu train nhưng tốn `n` lần fit và từng
score có phương sai cao. Với nhóm bệnh nhân/cửa hàng hoặc chuỗi thời gian, dùng
group/time-aware split thay K-Fold ngẫu nhiên.

`GridSearchCV` thử một lưới hyperparameter bên trong CV. Pipeline phải bao gồm
imputer/scaler/feature selector để mỗi training fold học phép biến đổi riêng.
Khi cần unbiased performance sau tuning, dùng một test set chưa tham gia chọn
model hoặc nested cross-validation; không mở test đi mở lại sau mỗi thay đổi.

