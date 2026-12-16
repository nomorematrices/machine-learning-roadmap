# Lesson 3 · Attention, Transformer và mô hình sinh

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_neural_networks](lesson_01_neural_networks.md), [lesson_02_cnn_sequences](lesson_02_cnn_sequences.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** dot-product attention, softmax, sequence masks, reconstruction and adversarial losses.
- **Khái niệm lập trình liên quan (Related programming concepts):** PyTorch attention, transformer blocks, autoencoder and GAN training loops.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_nlp_xai_rl](../../11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tính scaled dot-product attention shape; giải thích self-attention/multi-head,
Transformer blocks, autoencoder và GAN; chọn validation/regularization cho model
sinh; nhận ra chi phí data/compute.

## B. Kiến thức tiên quyết

Dense layers, embeddings, sequence masks, probability, loss/optimization.

## C. Trực giác

Attention cho mỗi token nhìn những token liên quan trong context thay vì chỉ giữ
một trạng thái tuần tự. Transformer xếp self-attention và feed-forward blocks;
positional information bổ sung thứ tự. Autoencoder nén rồi tái tạo input. GAN có
generator tạo mẫu và discriminator phân biệt thật/giả trong một trò chơi tối ưu.

## D. Nền tảng toán học

Từ query `Q`, key `K`, value `V`, scaled dot-product attention là
`softmax(QKᵀ/√d_k)V`. Với batch `B`, heads `H`, sequence `T`, key dim `d_k`,
Q/K shape `(B,H,T,d_k)`, scores `(B,H,T,T)`, output `(B,H,T,d_v)`. Causal mask
chặn token tương lai; attention cost theo sequence length khoảng O(T²).
Multi-head chạy nhiều subspace song song rồi concatenate/project.

Transformer encoder thường có attention, residual, normalization, feed-forward;
decoder có causal masking và cross-attention tùy kiến trúc. GAN objective cân
bằng hai mạng; training có thể unstable/mode collapse. Autoencoder minimize
reconstruction loss; bottleneck/regularization tạo representation nhưng không
bảo đảm latent dimension mang ý nghĩa.

```mermaid
flowchart LR
    T[Tokens] --> E[Token + position embeddings]
    E --> A[Multi-head self-attention]
    A --> R[Residual + normalization]
    R --> F[Feed-forward block]
    F --> O[Output logits]
```

## E. Triển khai bằng PyTorch

```python
import torch
import torch.nn.functional as F

query = torch.randn(2, 4, 6, 8)  # B,H,T,d_k
key = torch.randn(2, 4, 6, 8)
value = torch.randn(2, 4, 6, 5)  # B,H,T,d_v
scores = query @ key.transpose(-2, -1) / (8**0.5)  # B,H,T,T
weights = F.softmax(scores, dim=-1)
context = weights @ value                     # B,H,T,d_v
print(tuple(context.shape))                    # (2,4,6,5)
```

PyTorch `nn.MultiheadAttention`/`nn.TransformerEncoderLayer` cung cấp implementation
đã tối ưu. Kiểm tra `batch_first`, masks và padding polarity theo API.

## F. Tự cài đặt và dùng thư viện

Phép attention ngắn đủ để hiểu shape và mask; viết nguyên Transformer/GAN training
framework từ đầu dễ thêm lỗi tối ưu hóa không cần thiết. Dùng framework, log
validation curves, checkpoints và seed.

## G. Ví dụ thực tế

Notebook minh họa attention weights trên chuỗi toy. Module 11 áp dụng embeddings
và tokenization cho NLP. Autoencoder/GAN là architecture families; evaluation
phải tính theo downstream goal/sample quality.

## H. Lỗi thường gặp

- Quên chia `√d_k`, softmax trên sai axis hoặc không mask padding.
- Dùng causal model nhưng để target token tự chú ý đến tương lai.
- Coi attention weight là giải thích nhân quả.
- Chỉ xem generator samples mà không ghi failure/diversity.
- Tập model quá lớn với validation set nhỏ rồi diễn giải score chắc chắn.

## I. Bài tập

Ba cấp độ trong `exercises/exercises.md`.

## J. Lời giải

Shape/mask reasoning tại `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Scores attention có shape gì theo `T`?
2. Tại sao Transformer language model cần causal mask?
3. Nêu một failure mode của GAN.

## L. Đọc thêm

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [PyTorch Transformer](https://pytorch.org/docs/stable/generated/torch.nn.Transformer.html)

