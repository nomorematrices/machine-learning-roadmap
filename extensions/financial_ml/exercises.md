# Bài tập Financial ML

1. **Cơ bản:** Kiểm tra điều kiện OHLCV cho high/low, tự tính một simple return và
   giải thích điều gì đã biết tại timestamp close.
2. **Trung cấp:** Tạo features 20 phiên, xem một rolling split, rồi chứng minh đổi
   close ở tương lai không làm đổi features ở quá khứ.
3. **Nâng cao:** So threshold cố định với threshold chọn trên validation qua rolling
   windows. Báo precision/recall, turnover, costs, net-return block interval và
   conformal coverage theo từng period.
4. **Research audit:** Giải thích symbol biến mất, random split, bỏ turnover và
   feature drift có thể làm backtest gây hiểu nhầm ra sao.
