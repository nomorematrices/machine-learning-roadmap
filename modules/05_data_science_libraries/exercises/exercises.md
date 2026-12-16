# Bài tập Module 05 · Tự làm trước khi xem lời giải

Thực hành trên fixture tạo trong code; không cần file riêng. Lời giải và reasoning
ở `../solutions/solutions.md`.

## Bài học 1 · NumPy, Pandas và trực quan hóa

### Cơ bản

**05-B1 · Kiểm tra shape NumPy**

- Bối cảnh: Mỗi hàng là một quan sát, mỗi cột là một feature.
- Đầu vào: `X=np.arange(24).reshape(6,4)`.
- Yêu cầu: In `ndim`, `shape`, `size`; lấy cột thứ hai và tính mean từng cột.
- Tiêu chí: Cột có shape `(6,)`, mean có shape `(4,)`.
- Gợi ý: `axis=0` gộp theo hàng.

**05-B2 · Lọc và groupby**

- Bối cảnh: Cần tính số sản phẩm bán theo cửa hàng.
- Đầu vào: DataFrame 4 hàng có `store=[A,A,B,B]`, `units=[2,3,1,4]`.
- Yêu cầu: Lọc đơn `units>=2`, sau đó groupby cửa hàng và tổng hợp units.
- Tiêu chí: Tổng sau lọc là A=5, B=4.
- Gợi ý: Gọi `.groupby("store").units.sum()` sau điều kiện.

**05-B3 · Chọn đồ thị**

- Bối cảnh: Bạn kiểm tra phân phối một cảm biến và xu hướng theo thời gian.
- Đầu vào: Cột số `value` và timestamp theo thứ tự.
- Yêu cầu: Chọn histogram và line plot; ghi trục/đơn vị và một câu diễn giải.
- Tiêu chí: Không dùng histogram để kết luận quan hệ nhân quả.
- Gợi ý: Mỗi chart trả lời một loại câu hỏi khác nhau.

### Trung cấp

**05-I1 · Join có kiểm tra cardinality**

- Bối cảnh: Gắn vùng cửa hàng vào từng giao dịch.
- Đầu vào: Bảng giao dịch nhiều dòng mỗi store; bảng store-region dự kiến một dòng
  mỗi store.
- Yêu cầu: Merge bằng khóa, kiểm tra cardinality, so row count và phát hiện store
  bị lặp trong lookup.
- Tiêu chí: Dùng `validate="many_to_one"`; không nhân đôi giao dịch.
- Gợi ý: `merge` mặc định có thể nhân số dòng nếu lookup key trùng.

**05-I2 · Missing và rolling feature**

- Bối cảnh: Dự đoán ngày kế tiếp từ chuỗi theo ngày.
- Đầu vào: Chuỗi 10 ngày có một value trống.
- Yêu cầu: Nêu chính sách missing, sắp xếp thời gian, tính rolling mean 3 ngày
  chỉ từ dữ liệu đã có trước thời điểm dự đoán.
- Tiêu chí: Không nhìn target tương lai; ghi rõ cửa sổ và min_periods.
- Gợi ý: Shift trước rồi rolling khi feature dùng quá khứ.

### Nâng cao

**05-A1 · Báo cáo EDA tái lập**

- Bối cảnh: Một nhóm nhận bảng CSV mới mỗi tuần.
- Đầu vào: Tạo bảng có numeric/category/time, missing, duplicate và ngoại lệ.
- Yêu cầu: Viết phân tích kiểm tra schema, chất lượng, summary, groupby, join
  lookup và ít nhất ba biểu đồ; xuất kết quả có giải thích.
- Tiêu chí: Seed cố định nếu sinh dữ liệu; không sửa raw input; ghi số hàng mỗi
  bước và giả định làm sạch.
- Gợi ý: Tách hàm load, validate, summarize và plot.
