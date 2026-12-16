# Bài tập Module 06 · Tự làm trước khi xem lời giải

Tập trung vào quy trình và kiểm soát leakage. Mã bài được đối chiếu trong
`../solutions/solutions.md`.

## Bài học 1 · Workflow và generalization

### Cơ bản

**06-B1 · Phân biệt feature và target**

- Bối cảnh: Dự đoán thời gian giao hàng.
- Đầu vào: Bảng có khoảng cách, khu vực, giờ nhận đơn, thời gian giao thực tế và
  mã vận đơn.
- Yêu cầu: Chọn feature, target, cột định danh; nêu một cột có nguy cơ leakage.
- Tiêu chí: Giải thích target phải tồn tại sau thời điểm prediction.
- Gợi ý: Thời gian giao thực tế không thể làm đầu vào trước khi giao xong.

**06-B2 · Train, validation và test**

- Bối cảnh: Bạn so sánh ba mô hình rồi cần ước lượng hiệu quả cuối.
- Đầu vào: 1,000 hàng IID có tỷ lệ positive 20%.
- Yêu cầu: Đề xuất cách chia dữ liệu, vai trò từng phần và seed.
- Tiêu chí: Test không được dùng chọn model hoặc threshold; giữ tỷ lệ lớp.
- Gợi ý: Dùng stratified holdout và validation hoặc CV trên train.

**06-B3 · Nhận diện overfit**

- Bối cảnh: Hai model có score train/test khác nhau.
- Đầu vào: A: train .99, validation .72; B: train .82, validation .80.
- Yêu cầu: Chọn ứng viên tạm thời và giải thích bias/variance trade-off.
- Tiêu chí: Không kết luận chỉ từ train score.
- Gợi ý: Cân nhắc generalization gap.

### Trung cấp

**06-I1 · Loại leakage trong pipeline**

- Bối cảnh: Bảng có missing numeric và scale chênh lớn.
- Đầu vào: Dữ liệu classification cần cross-validation.
- Yêu cầu: Xây Pipeline gồm imputer, scaler và model; đưa vào StratifiedKFold.
- Tiêu chí: Mỗi fold chỉ fit preprocessing trên phần training của fold.
- Gợi ý: `cross_validate(pipeline, X, y, cv=splitter)`.

**06-I2 · Chọn split phù hợp**

- Bối cảnh: So sánh dự đoán giao dịch tương lai; cùng người dùng có nhiều hàng.
- Đầu vào: Mỗi hàng có timestamp và user_id.
- Yêu cầu: Nêu rủi ro của random split, đề xuất split theo thời gian hoặc nhóm.
- Tiêu chí: Không để cùng người dùng/tương lai lọt sang train nếu deployment
  cần generalize sang người dùng/thời điểm mới.
- Gợi ý: Split phải mô phỏng cách model được dùng.

### Nâng cao

**06-A1 · Thiết kế đánh giá end-to-end**

- Bối cảnh: Lớp hiếm, nhiều feature, model cần triển khai hàng tuần.
- Đầu vào: Dữ liệu có source timestamps, groups, missing, target và chi phí
  false positive/negative.
- Yêu cầu: Viết protocol từ baseline, split, preprocessing, feature selection,
  tuning đến error analysis và release metric.
- Tiêu chí: Từng bước fit chỉ trên train fold; quy định drift monitoring và
  rollback criterion.
- Gợi ý: Tách model score khỏi quyết định threshold và chi phí vận hành.
