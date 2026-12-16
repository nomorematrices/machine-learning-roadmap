# Lời giải có giải thích · Module 11

## 11-B1

Một tokenizer toy có thể lowercase rồi dùng regex để lấy chuỗi chữ, cho
`["máy","chạy","nhanh","pin","tốt"]`; cách giữ punctuation tạo token khác
như `"tốt!"`. Cần nêu đây chỉ là minh họa: tiếng Việt có từ ghép nhiều tiếng,
dấu câu, emoji và chuẩn hóa Unicode; tokenizer production nên phù hợp corpus/model.

## 11-B2

Fit `TfidfVectorizer` chỉ trên câu train, sau đó gọi `transform` lên test. Từ
chưa có trong vocabulary không tạo cột mới; pipeline tránh vocabulary test chảy
vào quá trình học. Một câu test chỉ có OOV terms có thể thành vector zero, nên
kiểm tra coverage và chọn tokenizer/vocabulary phù hợp.

## 11-B3

Khi hai feature tương quan, model có thể dựa vào feature còn lại sau khi một cột
bị permute; mức score drop riêng từng cột sẽ thấp dù cặp feature quan trọng.
Permutation importance đo model reliance trên phân phối được đánh giá, không
đo causal effect. Thử permutation theo nhóm/cụm feature, ablation hoặc đo trên
held-out slices; kiểm tra stability qua nhiều shuffle và không diễn giải nhân quả.

## 11-I1

TD target=`1+.9×3=3.7`; TD error=`3.7−2=1.7`; cập nhật
`2+.5×1.7=2.85`. Nếu transition terminal, target chỉ còn reward=1, nên Q mới
`2+.5×(1−2)=1.5`. Terminal không có state tương lai cần bootstrap.

## 11-I2

Một stemmer heuristic có thể rút hậu tố `-ed` hoặc `-ing`; kết quả như
`connect`, `connect`, `connect` là quy tắc toy, không phổ quát. Lemmatizer dùng
từ điển/ngữ cảnh để đưa biến thể về lemma hợp lệ; với ba từ trong ví dụ có thể
cùng là `connect`. Embedding ánh xạ mỗi token thành vector học từ ngữ cảnh, trong
đó gần nhau thường biểu thị một dạng similarity của corpus. Embedding không
đồng nghĩa cùng nghĩa chính xác và không chứng minh quan hệ nguyên nhân.

## 11-A1

Định nghĩa câu hỏi trước: global explanation mô tả reliance trung bình trên
held-out data; local attribution phân rã một prediction theo baseline/phương
pháp; ablation kiểm tra tác động khi bỏ một feature hoặc nhóm. Lặp shuffle/seed
để kiểm tra stability, nhóm correlated features, báo sample count và đánh giá
out-of-distribution slices. Với RL, báo reward distribution cùng failure/safety
cases qua nhiều episode và test simulator perturbations; reward cao trong
simulator không bảo đảm an toàn ngoài đời. Nêu rằng feature attribution là
diagnostic, không phải causal proof, và attribution phụ thuộc background data,
model và cách phân phối correlated features.
