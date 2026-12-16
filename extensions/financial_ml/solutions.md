# Lời giải Financial ML

1. `high >= max(open, close)`, `low <= min(open, close)`; simple return là
   `close_t/close_(t−1)−1`. Signal tính sau close `t` được dùng dữ liệu đến close
   đó, không được dùng bar của phiên kế tiếp.
2. Helper chia unique dates rồi trả vị trí các dòng gốc. Giá close tương lai làm đổi
   chính target hoặc target về sau, không đổi lagged features đã biết. Gap purge
   horizon target ở sát biên.
3. Chỉ chọn threshold trên validation. Cost bằng turnover nhân bps rồi chia 10.000;
   báo cả gross lẫn net. Bootstrap blocks giữ thứ tự cục bộ, conformal coverage đo
   trên test và có thể suy giảm khi có phụ thuộc thời gian/drift.
4. Bỏ lịch sử tài sản delisted khỏi universe cuối tạo sample chỉ còn survivor; random
   split trộn quá khứ với tương lai; bỏ giao dịch khiến net result bị thổi phồng; drift
   làm calibration/validation cũ không còn đại diện.
