# Lesson 1 · OHLCV, returns, and time-aware validation

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_workflow](../../../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md), [lesson_01_uncertainty](../../../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_metrics_validation](../../../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** returns, rolling variance, sampling windows.
- **Khái niệm lập trình liên quan (Related programming concepts):** Pandas groupby/rolling, date-indexed panel splits.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_portfolio_backtest](lesson_02_portfolio_backtest.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Đọc bảng OHLCV; tính close return và rolling volatility; tạo features chỉ dùng dữ liệu trễ; giải thích look-ahead bias, data leakage và survivorship bias; kiểm tra rolling train/validation/test split có purge gap.

## B. Kiến thức tiên quyết

Cần Python/Pandas, descriptive statistics, supervised-learning split/pipeline và model evaluation. Hãy nhớ các mã tài sản trong cùng một phiên giao dịch phải đi cùng một partition.

## C. Trực giác

Một dòng OHLCV ghi open, high, low, close và volume trong một khoảng thời gian. Signal tính sau close phiên `t` có thể dự báo return sau thời điểm `t`; dùng high/close của `t+1` để tạo feature tại `t` là look-ahead. Random split trộn các khoảng thời gian gần nhau nên không đại diện cho dự đoán tương lai. Survivorship bias xảy ra khi universe chỉ giữ tài sản còn tồn tại hiện nay và bỏ qua tài sản thất bại.

## D. Nền tảng toán học

Simple return là `r_t=C_t/C_(t−1)−1`; log return là `log(C_t/C_(t−1))`. Rolling volatility trên `m` returns là `s_t=sqrt(Σ_(i=t−m+1)^t (r_i−r̄_t)^2/(m−1))`. Từng số hạng phải quan sát được tại timestamp của feature. Với target horizon một phiên, `y_t=r_(t+1)`; dòng cuối không có target nên phải loại.

Rolling split dùng một cửa sổ quá khứ để train, cửa sổ kế để validation, bỏ `g` phiên, rồi test ở giai đoạn muộn hơn. Gap giúp target ở gần biên không chồng lấn partition kế. Chia theo unique date giữ nguyên một phiên đa tài sản.

## E. Triển khai Python

```python
from extensions.financial_ml import build_features, generate_synthetic_ohlcv

ohlcv = generate_synthetic_ohlcv(n_periods=800, random_state=42)
features, next_returns = build_features(ohlcv, lookback=20)
print(ohlcv.columns.tolist())
print(features.index.names, features.shape, next_returns.shape)
assert features.index.equals(next_returns.index)
```

`rolling_time_splits` trả về các mảng vị trí dòng train, validation và test. Mọi tài sản cùng ngày được đặt trong cùng partition.

## F. Tự tính và dùng thư viện

Pandas `groupby`, `pct_change` và `rolling` giúp kiểm tra từng phép tính. Scikit-learn có time-series splitter tiện cho một chuỗi; dữ liệu panel cần nhóm theo date để tài sản trong cùng phiên không lọt sang fold khác.

## G. Ví dụ thực hành

Dữ liệu tạo sinh có ba symbols; một mã ngừng giao dịch trước ngày cuối. So sánh số symbol đầu kỳ và cuối kỳ. Nếu chỉ giữ những mã còn lại ở hiện tại, lịch sử của mã đã delist sẽ bị xóa và kết quả nghiên cứu bị méo.

## H. Lỗi thường gặp

- Tạo target từ giá tương lai rồi vô tình giữ target trong features.
- Dùng random train/test split hoặc fit transformation trên toàn timeline.
- Chia symbol cùng ngày sang nhiều partition.
- Điền giá tương lai giả cho giai đoạn sau delisting.
- Bỏ qua timestamp close, điều chỉnh giá hoặc phiên bị thiếu.

## I. Bài tập

Làm bài data/validation trong `../exercises.md` trước khi xem lời giải.

## J. Lời giải

Xem `../solutions.md`.

## K. Kiểm tra kiến thức

1. Signal tạo tại close của phiên `t` được phép biết giá nào?
2. Vì sao cần purge một phiên với target một bước về trước?
3. Tài sản đã delist giúp nhận ra survivorship bias thế nào?

## L. Đọc thêm

- [Pandas time series](https://pandas.pydata.org/docs/user_guide/timeseries.html)
- [scikit-learn time-series validation](https://scikit-learn.org/stable/modules/cross_validation.html#time-series-split)
