# Financial ML · cầu nối nghiên cứu tùy chọn

Extension này nối tiếp curriculum cốt lõi. Bài dùng OHLCV tạo sinh và các thử
nghiệm cục bộ; cài đặt không tải dữ liệu thị trường và không gọi API trả phí.
Mục đích là học đánh giá theo thời gian và cách hạch toán portfolio, không phải
khuyến nghị đầu tư hay tuyên bố có lợi nhuận.

## Ba bài học

1. [OHLCV, returns, features và time splits](lessons/lesson_01_data_and_validation.md)
2. [Backtest, turnover và transaction costs](lessons/lesson_02_portfolio_backtest.md)
3. [Uncertainty, conformal intervals và drift](lessons/lesson_03_uncertainty_drift.md)

Có notebook tự chứa cho từng bài trong [`notebooks/`](notebooks/README.md).
Chạy thí nghiệm tổng hợp từ repository root:

```bash
python -m extensions.financial_ml.run_research
```

Script tạo 800 phiên ngày làm việc cho ba symbols. `SYN_C` dừng 200 phiên trước
ngày cuối để người học nhận ra survivorship bias. Feature lookback mặc định là
20 phiên; validation/test windows dài 80 phiên với purge một phiên. Script báo
classification metrics, ledger long-only có chi phí, conformal coverage và feature
shift. Không xem số liệu tổng hợp là bằng chứng có lợi thế trên thị trường.

## Data contract

Generator trả một dòng cho mỗi cặp `(date, symbol)` quan sát được. `open/high/low/close/volume`
đều dương; `high >= max(open, close)`, `low <= min(open, close)`. Features dùng
close returns trễ, rolling volatility và volume change đã biết tại close hiện tại.
Target là close-to-close return kế tiếp. Dòng đầu trong lookback và dòng cuối của
mỗi tài sản bị loại khi feature hoặc target chưa đủ.

## Quy trình nghiên cứu

- Giữ mọi symbol của cùng một phiên trong cùng train/validation/test partition.
- Dùng rolling windows theo thứ tự thời gian và purge một phiên; không shuffle.
- Chọn threshold và interval width trên validation/calibration, sau đó chỉ báo test
  muộn hơn một lần.
- Báo turnover và transaction costs cùng gross/net returns. Weights phải không âm,
  tổng không quá một; vốn còn lại được giữ dạng cash.
- Dùng block bootstrap cho summary của returns phụ thuộc theo thời gian. Split
  conformal dựa trên exchangeability; time dependence hoặc drift có thể làm coverage
  không còn đạt như kỳ vọng.
- Theo dõi feature distributions và label behavior; shift cần một validation period
  mới để nghiên cứu, không chỉ đổi threshold.

Symbol tổng hợp biến mất minh họa survivorship bias: chỉ đánh giá tài sản còn tồn tại
ở cuối kỳ sẽ xóa lịch sử của những tài sản đã thất bại/delist. Nghiên cứu thực tế còn
cần point-in-time constituent membership, quy ước adjustment, căn timestamp, fees,
slippage, giới hạn thanh khoản và giấy phép dữ liệu.
