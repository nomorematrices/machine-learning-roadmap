# Lesson 3 · Uncertainty, conformal intervals, and drift

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_data_and_validation](lesson_01_data_and_validation.md), [lesson_02_portfolio_backtest](lesson_02_portfolio_backtest.md), [lesson_02_sampling_inference](../../../modules/03_statistics_probability/theory/lesson_02_sampling_inference.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** block bootstrap, finite-sample conformal quantile, coverage.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy resampling, calibration/test arrays, Pandas shift reports.
- **Bài học nên học tiếp (Recommended next lessons):** Không có — đây là bài cuối của nhánh này.
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Ước lượng bất định của chuỗi returns bằng block bootstrap; lập prediction interval split conformal từ một calibration window trước đó; đo shift đơn giản; giải thích concept drift ảnh hưởng evaluation thế nào.

## B. Kiến thức tiên quyết

Cần bài probability/statistics inference và hai bài đầu của financial extension.

## C. Trực giác

Một backtest average che giấu biến động giữa các giai đoạn. Block bootstrap lấy các đoạn liên tiếp để giữ lại một phần phụ thuộc ngắn hạn. Split conformal dùng calibration residuals để quyết định độ rộng prediction interval. Bảo đảm coverage quen thuộc dựa trên exchangeability; chuỗi tài chính thường vi phạm giả định này. Distribution shift là phân phối features thay đổi, còn concept drift là quan hệ giữa features và outcomes thay đổi.

## D. Nền tảng toán học

Với calibration residuals `s_i=|y_i−ŷ_i|`, sắp xếp tăng dần và lấy order statistic ở vị trí `ceil((n+1)(1−α))`, giới hạn tối đa tại `n`. Với một test prediction `ŷ`, interval là `[ŷ−q, ŷ+q]`. Giai đoạn tương lai có thể khác phân phối calibration; vì vậy cần báo cáo test coverage quan sát được thay vì mặc định coverage sẽ đúng.

Block bootstrap lấy các block liên tiếp độ dài `b` có hoàn lại đến khi đủ chiều dài sample, tính statistic mỗi lần rồi lấy quantiles. Block dài giữ phụ thuộc lâu hơn nhưng số vị trí bắt đầu ít hơn; cần xem độ nhạy theo block size.

## E. Triển khai Python

```python
import numpy as np
from extensions.financial_ml import block_bootstrap_ci, split_conformal_interval

returns = np.array([-0.02, 0.01, 0.00, 0.03, -0.01, 0.02] * 10)
interval = block_bootstrap_ci(returns, block_size=4, random_state=42)
lower, upper = split_conformal_interval(
    [0.1, -0.2, 0.0, 0.3, -0.1],
    [0.0, 0.0, 0.1, 0.1, 0.0],
    [0.05, -0.05],
    alpha=0.2,
)
assert np.all(lower <= upper)
print("bootstrap mean interval:", np.round(interval, 4))
print("conformal intervals:", np.round(lower, 2), np.round(upper, 2))
```

## F. Tự triển khai và thư viện

NumPy giúp nhìn rõ cách resample và tính quantile. Scikit-learn có time splitter và prediction estimators; interval cho chuỗi thời gian vẫn cần calibration design hợp lý cùng chẩn đoán coverage.

## G. Ví dụ thực hành

Research script calibration trên validation block trước đó và đo coverage trên test block sau đó. Script cũng so mean feature của reference/current theo đơn vị reference standard deviation. Shift lớn là lý do mở validation study mới; nó không tự tạo ra quy tắc retraining an toàn.

## H. Lỗi thường gặp

- Resample từng daily return độc lập và phá phụ thuộc theo chuỗi.
- Dùng test outcomes để chọn interval width.
- Khẳng định conformal coverage còn đúng khi drift mà không kiểm tra giả định.
- Nhầm covariate shift với concept drift.
- Báo uncertainty của backtest đã chọn sau nhiều lần tìm model mà không tính model search.

## I. Bài tập

Làm bài uncertainty/drift trong `../exercises.md`.

## J. Lời giải

Xem `../solutions.md`.

## K. Kiểm tra kiến thức

1. Block bootstrap cố giữ lại loại phụ thuộc nào?
2. Split-conformal residuals lấy từ dữ liệu nào?
3. Covariate shift khác concept drift ra sao?

## L. Đọc thêm

- [Conformal prediction: a gentle introduction](https://arxiv.org/abs/2107.07511)
- [Time-series cross-validation](https://otexts.com/fpp3/tscv.html)
