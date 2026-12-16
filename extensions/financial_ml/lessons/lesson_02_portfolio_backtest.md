# Lesson 2 · Long-only backtests, turnover, and costs

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_data_and_validation](lesson_01_data_and_validation.md), [lesson_03_logistic_regression](../../../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md), [lesson_01_metrics_validation](../../../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** weighted return, absolute turnover, basis-point costs.
- **Khái niệm lập trình liên quan (Related programming concepts):** aligned pandas panels, long-only constraint checks, ledger calculations.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_03_uncertainty_drift](lesson_03_uncertainty_drift.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Chuyển dự đoán đã chọn ở validation thành long-only weights; tính turnover và transaction cost; phân biệt gross/net return; nêu các giả định làm backtest quá lạc quan.

## B. Kiến thức tiên quyết

Cần hoàn tất bài 1 của extension, kiến thức supervised classification/regression và model evaluation.

## C. Trực giác

Prediction chưa phải portfolio. Backtest cần quy tắc biến prediction thành exposure, thời điểm vị thế bắt đầu có hiệu lực và chi phí khi thay đổi holdings. Long-only nghĩa là không có weight âm; tổng exposure tối đa một để phần vốn còn lại ở dạng cash.

## D. Nền tảng toán học

Với weights `w_(t,j)` và returns kế tiếp `r_(t+1,j)`, gross portfolio return là `R_g,t=Σ_j w_(t,j)r_(t+1,j)`. Tổng traded notional (mua cộng bán) là `TO_t=Σ_j|w_(t,j)−w_(t−1,j)|`; lần phân bổ đầu tiên tính vốn trước đó là cash nên weights cũ bằng 0. Với cost `c` basis points, `cost_t=TO_t·c/10,000` và `R_net,t=R_g,t−cost_t`.

**Ví dụ số:** chuyển từ cash sang 50% một tài sản rồi chuyển 50% sang tài sản khác. Turnover lần lượt là `0.5` và `1.0`. Ở 10 basis points, cost bằng `0.0005` và `0.0010` giá trị portfolio, chưa tính return. Giao dịch thường xuyên có thể ăn hết một edge nhỏ.

## E. Triển khai Python

```python
import pandas as pd
from extensions.financial_ml import backtest_long_only

index = pd.date_range("2025-01-01", periods=2)
weights = pd.DataFrame({"A": [0.5, 0.0], "B": [0.0, 0.5]}, index=index)
forward = pd.DataFrame({"A": [0.02, 0.01], "B": [0.01, 0.03]}, index=index)
ledger = backtest_long_only(weights, forward, transaction_cost_bps=10)
assert ledger.loc[index[0], "transaction_cost"] == 0.0005
print(ledger[["gross_return", "turnover", "transaction_cost", "net_return"]])
```

Hàm kiểm tra date/symbol axes phải khớp và từ chối leverage, short weights hay giá trị không hữu hạn. Kết quả là một ledger có thể kiểm toán thay vì một điểm performance đơn lẻ.

## F. Tự tính và giới hạn mô phỏng

Phần accounting ngắn nên có thể tự tính và unit-test với ví dụ bằng tay. Production simulator còn cần mô hình hóa thời điểm đặt lệnh, spread, slippage, market impact, tài trợ vốn, thuế, thanh khoản, corporate actions và lệnh thất bại; extension này không giả định đã mô phỏng chúng.

## G. Ví dụ thực hành

Trên từng test period, biến probability đã chọn từ validation thành phân bổ cash hoặc long, chuẩn hóa weights đến tổng exposure một, rồi áp dụng lên returns kế tiếp. So gross/net return và cumulative turnover; giữ các test window độc lập để tránh mang vị thế ẩn từ fold này sang fold khác.

## H. Lỗi thường gặp

- Áp signal từ close lên return đã kết thúc tại chính close đó.
- Bỏ turnover costs hoặc chỉ tính phí cho lệnh thua.
- Cho weights vượt tổng 1 hoặc âm trong kết quả “long-only”.
- Bỏ qua tài sản delisted, spread, thanh khoản, corporate actions hay market impact.
- Coi metric backtest là bằng chứng lợi nhuận tương lai.

## I. Bài tập

Xem bài portfolio trong `../exercises.md`.

## J. Lời giải

Xem `../solutions.md`.

## K. Kiểm tra kiến thức

1. Tính turnover lần đầu ra sao khi vốn trước đó là cash?
2. Gross return khác net return thế nào?
3. Ràng buộc nào khiến helper thực sự long-only?

## L. Đọc thêm

- [Portfolio turnover overview](https://www.investor.gov/introduction-investing/investing-basics/glossary/portfolio-turnover)
