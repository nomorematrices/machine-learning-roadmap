# Study method

## Understand → Derive → Implement → Experiment → Evaluate → Build

1. **Understand:** viết lại câu hỏi mô hình giải quyết, ví dụ đầu vào/đầu ra và
   giả định bằng lời của bạn.
2. **Derive:** giải thích ký hiệu, đơn vị, shape và cách đi từ objective đến
   công thức cập nhật. Nếu bài không cần công thức, mô tả quy tắc quyết định.
3. **Implement:** theo dõi một mẫu nhỏ bằng tay rồi chạy NumPy/library version.
4. **Experiment:** thay seed, noise, learning rate hoặc threshold — mỗi lần chỉ
   đổi một yếu tố.
5. **Evaluate:** chọn metric theo chi phí sai lầm; xem prediction sai nào và vì
   sao.
6. **Build:** hoàn thành mini-project và ghi lại cách tái chạy.

Không chép đáp án ngay. Với mỗi exercise: dành vài phút mô tả hướng giải, ghi
shape và điều mong đợi, chạy một trường hợp nhỏ, rồi mới xem lời giải nếu kẹt.
Sau khi xem, đóng lời giải và tự dựng lại từ đầu.

## Thí nghiệm có thể tái lập

- Ghi seed, dataset, split, preprocessing, model settings và metric.
- Fit imputer/scaler/selector chỉ trên training fold; dùng pipeline để giữ đúng
  thứ tự trong cross-validation.
- Giữ test set cho đánh giá cuối. Dùng validation/CV để chọn mô hình.
- So sánh với baseline đơn giản trước khi tăng độ phức tạp.
- Kết quả trên synthetic data chứng minh code path, không chứng minh mô hình
  phù hợp với thế giới thực.

Mỗi tuần hoàn thành một bài toán nhỏ, một lần tự giải thích lại và một mục
progress tracker. Chất lượng giải thích quan trọng hơn số notebook đã mở.

