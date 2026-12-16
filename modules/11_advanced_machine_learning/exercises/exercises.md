# Bài tập Module 11 · Tự làm trước khi mở lời giải

Code cơ bản chạy offline; không yêu cầu tải model lớn hay dịch vụ trả phí. Lời
giải có reasoning ở `../solutions/solutions.md`.

## Bài học 1 · NLP, XAI và Reinforcement Learning

### Cơ bản

**11-B1 · Tách token và chuẩn hóa**

- Bối cảnh: Tạo baseline text classifier cho câu ngắn.
- Đầu vào: `"Máy chạy nhanh, pin tốt!"`.
- Yêu cầu: Viết tokenizer đơn giản, so sánh token chữ thường với token giữ dấu
  câu; nêu giới hạn của cách này với tiếng Việt.
- Tiêu chí: Không gọi regex/split là tokenizer phổ quát.
- Gợi ý: Ranh giới từ trong tiếng Việt không luôn tương đương khoảng trắng.

**11-B2 · TF-IDF và vocabulary leakage**

- Bối cảnh: Phân loại đánh giá sản phẩm bằng văn bản.
- Đầu vào: Hai câu train và một câu test có từ chưa từng thấy.
- Yêu cầu: Fit vectorizer trên train, transform test, giải thích OOV/vocabulary.
- Tiêu chí: Test không được tham gia xây vocabulary.
- Gợi ý: Dùng `TfidfVectorizer` trong Pipeline.

**11-B3 · Giới hạn feature importance**

- Bối cảnh: Hai feature đo gần cùng một đại lượng.
- Đầu vào: Model đạt score cao; permutation importance riêng từng cột thấp.
- Yêu cầu: Giải thích tương quan feature che importance và vì sao không thể kết
  luận nhân quả.
- Tiêu chí: Đề xuất held-out diagnostic bổ sung.
- Gợi ý: Khi xáo một cột, cột tương quan còn lại vẫn giữ tín hiệu.

### Trung cấp

**11-I1 · Q-learning update**

- Bối cảnh: Agent cập nhật action-value sau một transition.
- Đầu vào: `Q(s,a)=2`, reward=1, `max Q(s',.)=3`, α=.5, γ=.9; state không terminal.
- Yêu cầu: Tính TD target/error/Q mới; lặp nếu transition terminal.
- Tiêu chí: Terminal target chỉ reward, không bootstrap.
- Gợi ý: `Q←Q+α[r+γ max Q'−Q]`.

**11-I2 · So sánh stem, lemma và embedding**

- Bối cảnh: Muốn gộp biến thể hình thái của từ trước phân loại.
- Đầu vào: `connect`, `connected`, `connecting`; vocabulary toy.
- Yêu cầu: Mô tả stemmer heuristic, lemmatizer dựa từ vựng/ngữ cảnh và embedding
  dạng vector; so đầu ra kỳ vọng.
- Tiêu chí: Không khẳng định stem luôn là từ hợp lệ hay embedding mang quan hệ
  nhân quả.
- Gợi ý: Dùng dictionary toy để thể hiện lemma, nêu cần tokenizer phù hợp.

### Nâng cao

**11-A1 · Báo cáo XAI / RL có giới hạn**

- Bối cảnh: Dự đoán y tế có feature correlated hoặc agent đạt reward cao trong
  simulator.
- Đầu vào: Held-out data, model scores/feature attribution hoặc reward qua episode.
- Yêu cầu: Thiết kế giải thích global và local; kiểm tra stability/correlation;
  nêu đánh giá an toàn và shift ngoài simulator.
- Tiêu chí: Nêu rõ explanation không phải causal proof; báo confidence/sample
  count và failure modes.
- Gợi ý: Permutation, SHAP-style attribution, ablation và stress test trả lời
  các câu hỏi khác nhau.
