# Module 10 · Quiz

1. Perceptron một tầng tạo decision boundary dạng nào?
2. Tensor ảnh vào CNN theo quy ước PyTorch thường có layout nào?
3. Với `batch_first=True`, RNN/GRU/LSTM nhận input shape nào?
4. Attention scores của sequence dài T có hai trục gắn với T ra sao?
5. Trước `backward()`, PyTorch cần xóa gradient cũ bằng thao tác nào?

**Đáp án:** tuyến tính; `(B,C,H,W)`; `(B,T,F)`; `(B,H,T,T)` với H head;
`optimizer.zero_grad()`.

