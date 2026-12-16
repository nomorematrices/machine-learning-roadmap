# Lesson 1 · Neuron, forward pass và backpropagation

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_03_calculus_gradient_descent](../../02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../../03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_03_logistic_regression](../../07_supervised_learning/theory/lesson_03_logistic_regression.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** matrix chain rule, sigmoid, cross-entropy, backpropagation.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy vectorization, seeded initialization, PyTorch optional tensors/autograd.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_cnn_sequences](lesson_02_cnn_sequences.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tính perceptron/MLP forward pass; theo dõi batch/feature/hidden shape; giải thích
activation, loss, chain rule, backpropagation và gradient-based optimization;
train model PyTorch nhỏ với validation.

## B. Kiến thức tiên quyết

Vector/matrix multiplication, partial derivatives/chain rule, probability và
train/validation split.

## C. Trực giác

Một neuron tạo weighted sum, cộng bias rồi qua activation. Perceptron dùng một
linear boundary; MLP xếp nhiều linear layers và nonlinearities để xây biểu diễn
phức tạp. Backpropagation áp chain rule để tính đóng góp của từng weight vào loss;
optimizer cập nhật weights.

## D. Nền tảng toán học

Dense layer với batch input `X (B,d_in)`, weight `W (d_in,d_out)`, bias
`b (d_out)` tạo `Z=XW+b (B,d_out)`. Activation `A=φ(Z)` giữ shape. Sigmoid phù
hợp binary output; ReLU `max(0,z)` thường dùng hidden layers; softmax chuẩn hóa
logits thành multiclass probabilities. MSE phù hợp regression; binary
cross-entropy dùng logits cho binary labels; cross-entropy logits cho multiclass.

Hai layer: `H=φ(XW₁+b₁)`, `logits=HW₂+b₂`. Loss gradient đi ngược graph: tính
`∂L/∂W₂`, sau đó qua `φ` để tính `∂L/∂W₁`. SGD update `W←W−η∇W L`; mini-batch
giảm chi phí mỗi bước nhưng gradient có noise. Validation loss tăng trong khi
train loss giảm là tín hiệu overfit; dropout, weight decay, early stopping/data
augmentation có thể giúp.

**Ví dụ số cho một neuron:** với `x=[1,2]`, `w=[0.1,−0.2]`, `b=0.1`, ta có
`z=wᵀx+b=−0.2`; qua sigmoid được `p≈0.4502`. Nhãn dương `y=1` có binary
cross-entropy `−log(p)≈0.7981`, đạo hàm theo logit là `p−y≈−0.5498`. Vì thế
`∂L/∂w=(p−y)x≈[−0.5498,−1.0997]`, `∂L/∂b≈−0.5498`. Một bước SGD rate
`0.1` cho `w≈[0.1550,−0.0900]`, `b≈0.1550`, score `0.13`, probability
`≈0.5325`. Update đã tăng xác suất gán cho lớp đúng.

## E. Triển khai bằng NumPy

```mermaid
flowchart LR
    X[Đầu vào B × d] --> D1[Linear d → h]
    D1 --> A[ReLU]
    A --> D2[Linear h → c]
    D2 --> L[Loss so với target]
    L -->|gradient lan truyền ngược| D2
```

```python
import numpy as np

features = np.array([1.0, 2.0])
weights = np.array([0.1, -0.2])
bias, target, learning_rate = 0.1, 1.0, 0.1
logit = features @ weights + bias
probability = 1.0 / (1.0 + np.exp(-logit))
logit_gradient = probability - target
weight_gradient = logit_gradient * features
bias_gradient = logit_gradient
weights -= learning_rate * weight_gradient
bias -= learning_rate * bias_gradient
assert probability < 0.5 and features @ weights + bias > logit
print(round(float(probability), 4), np.round(weights, 4), round(float(bias), 4))
```

## F. Tự cài đặt và dùng thư viện

Ví dụ NumPy cho thấy chain rule của một neuron. PyTorch autograd tổng quát hóa
cùng phép tính qua computational graph và batch:

```python
import torch
from torch import nn

model = nn.Sequential(nn.Linear(2, 1))
sample = torch.tensor([[1.0, 2.0]])
target_tensor = torch.tensor([[1.0]])
loss = nn.BCEWithLogitsLoss()(model(sample), target_tensor)
loss.backward()
print(tuple(model(sample).shape))  # (1, 1)
```

Trong vòng lặp huấn luyện, gọi `optimizer.zero_grad()`, forward, tính loss,
backward rồi optimizer step. Validation dùng `model.eval()` và
`torch.no_grad()`; không cập nhật weight trên validation data. TensorFlow/Keras
cung cấp cùng ý tưởng qua API khác. Finite-difference trên ví dụ nhỏ kiểm tra
độc lập trước khi tin training loop dùng autograd.

## G. Ví dụ thực tế

Notebook synthetic classification theo dõi train/validation loss và shape qua
layers. Chạy CPU; dùng seed; giảm epoch/batch trước khi thử dataset ảnh.

## H. Lỗi thường gặp

- Dùng `softmax` rồi `CrossEntropyLoss` vốn mong logits.
- Bỏ `optimizer.zero_grad()` khiến gradient tích lũy.
- Gọi `model.eval()`/`torch.no_grad()` sai lúc training.
- Nhầm `(B,C,H,W)` với `(B,H,W,C)` trong image tensor.
- So train accuracy với test metric không cùng protocol.

## I. Bài tập

Thực hành cơ bản/trung cấp/nâng cao trong `exercises/exercises.md`.

## J. Lời giải

Solutions giải thích shape/backprop tại `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Shape của `X(B,4) @ W(4,8)`?
2. Activation phi tuyến thêm điều gì so với chồng hai linear layer?
3. Autograd dùng chain rule ở bước nào?

## L. Đọc thêm

- [PyTorch beginner tutorials](https://pytorch.org/tutorials/beginner/basics/intro.html)
- [Dive into Deep Learning](https://d2l.ai/)

## Chọn loss và optimizer

Loss phải khớp loại target: regression thường bắt đầu với MSE; regression có
outlier cân nhắc MAE/Huber; binary classification dùng `BCEWithLogitsLoss`;
multiclass single-label dùng `CrossEntropyLoss` với integer class IDs và raw
logits. PyTorch loss nhận logits ổn định số học hơn so với tự softmax/sigmoid rồi
tính log. Không dùng BCE cho multiclass mutually-exclusive labels nếu chưa chuyển
đúng formulation.

Stochastic Gradient Descent (SGD, hạ gradient ngẫu nhiên) cập nhật tham số từ
mini-batch gradient. Momentum tích lũy hướng gradient trước để giảm zig-zag;
Adam duy trì moving average bậc nhất và bậc hai của gradient rồi scale update
theo từng parameter. Adam thường là điểm bắt đầu tiện lợi, không phải luôn tốt
hơn SGD. Learning rate vẫn quan trọng với mọi optimizer; chọn bằng validation,
ghi scheduler/weight decay và không so model nếu số bước train khác nhau mà không
nêu rõ.

```python
import torch
from torch import nn

network = nn.Sequential(nn.Linear(8, 16), nn.ReLU(), nn.Linear(16, 3))
optimizer = torch.optim.AdamW(network.parameters(), lr=1e-3, weight_decay=1e-4)
criterion = nn.CrossEntropyLoss()
features = torch.randn(4, 8)
labels = torch.tensor([0, 2, 1, 0])
logits = network(features)  # (batch=4, classes=3)
loss = criterion(logits, labels)
optimizer.zero_grad()
loss.backward()
optimizer.step()
assert logits.shape == (4, 3) and torch.isfinite(loss)
```

Một training step gồm zero gradients → forward → loss → backward → optimizer
step. Trong evaluation, chuyển `eval()` và vô gradient; không cập nhật optimizer.

