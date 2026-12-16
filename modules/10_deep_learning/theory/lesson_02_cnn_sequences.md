# Lesson 2 · CNN và mô hình chuỗi

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_neural_networks](lesson_01_neural_networks.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** convolution shapes, recurrence, gated state updates.
- **Khái niệm lập trình liên quan (Related programming concepts):** PyTorch Conv2d, RNN, GRU, LSTM and tensor shape inspection.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_03_attention_generation](lesson_03_attention_generation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Đọc shape convolution/pooling; giải thích local receptive field, padding và
stride; phân biệt RNN, GRU, LSTM; nêu gradient/sequence limitations và chạy
shape demo CPU.

## B. Kiến thức tiên quyết

Dense layer, matrix shapes, derivative intuition, sequential data.

## C. Trực giác

CNN dùng cùng bộ lọc trượt trên vùng lân cận ảnh để nhận pattern dù vị trí dịch
chuyển. Pooling giảm spatial resolution. RNN đọc thứ tự từng bước và truyền hidden
state; GRU/LSTM dùng gates để giữ hoặc quên thông tin, giảm khó khăn học phụ thuộc
dài. Không architecture nào mặc định phù hợp mọi dữ liệu.

## D. Nền tảng toán học

Với input ảnh `(B,C_in,H,W)`, convolution có output `(B,C_out,H_out,W_out)`.
Mỗi output cộng weighted local patch. Với kernel `K`, stride `S`, padding `P`,
`H_out=floor((H+2P−K)/S)+1` (tương tự W). Padding giữ boundary; stride lớn giảm
resolution. Pooling gộp neighborhood, không có learned weights phổ biến.

RNN recurrence `h_t=φ(W_x x_t + W_h h_(t−1)+b)`; weight sharing xử lý time steps.
Backprop through time chuỗi dài có thể vanishing/exploding gradients. GRU gates
update/reset; LSTM cell state plus input/forget/output gates. Gate equations
được học từ sequence; shape batch-first thường `(B,T,F)` vào RNN, output hidden
`(B,T,H)`.

## E. Triển khai bằng PyTorch

```python
import torch
from torch import nn

image_batch = torch.randn(8, 1, 28, 28)  # B,C,H,W
conv = nn.Conv2d(1, 4, kernel_size=3, padding=1)
features = conv(image_batch)              # (8,4,28,28)
pooled = nn.MaxPool2d(2)(features)        # (8,4,14,14)
sequence = torch.randn(8, 12, 5)           # B,T,F
recurrent = nn.GRU(input_size=5, hidden_size=16, batch_first=True)
sequence_features, final_state = recurrent(sequence)
print(tuple(sequence_features.shape))     # (8,12,16)
```

`nn.LSTM` returns both hidden and cell state; `nn.GRU` returns hidden state.
CNN image classification combines conv/activation/pooling then flatten/dense head.

## F. Tự cài đặt và dùng thư viện

Manual convolution on a 4×4 array makes indexing visible; `nn.Conv2d` uses optimized
kernels. Implementing full CNN/RNN backward distracts from first principles, so
derive small operations and use PyTorch for architecture experiments.

## G. Ví dụ thực tế

For computer vision, examples include image classification, image segmentation
and video recognition. Recommendation systems can use user/item embeddings and
sequence models; they are not necessarily CNN-only applications.

## H. Lỗi thường gặp

- Using wrong channel order or forgetting flatten input size.
- Omitting padding and losing border dimensions unexpectedly.
- Padding sequences without a mask/packed sequence treatment.
- Assuming LSTM always beats simple temporal baselines.
- Claiming long memory despite truncated sequence or hidden-state reset.

## I. Bài tập

Complete three levels in `exercises/exercises.md`.

## J. Lời giải

Shape calculations and code reasoning in `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Output H when H=28, K=3, S=1, P=1?
2. What shapes enter a batch-first RNN?
3. What gating feature distinguishes LSTM/GRU from a plain RNN?

## L. Đọc thêm

- [PyTorch Conv2d](https://pytorch.org/docs/stable/generated/torch.nn.Conv2d.html)
- [PyTorch recurrent layers](https://pytorch.org/docs/stable/nn.html#recurrent-layers)

