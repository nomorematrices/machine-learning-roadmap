# Lời giải có giải thích · Module 10

## Bài học 1 · Neural networks

### 10.1-B1

`z=.5×2+2×(−1)+1=0`. ReLU(0)=0. Weighted sum là pre-activation, activation
phi tuyến tạo output neuron.

### 10.1-B2

`sigmoid(0)=.5`, `ReLU(−2)=0`, `tanh(0)=0`. Sigmoid cho (0,1); ReLU bằng 0
ở số âm và là hàm identity ở số dương; tanh nằm trong (−1,1).

### 10.1-B3

Với nhãn dương, BCE=`−ln(.8)≈.2231`; squared error=`(1−.8)²=.04`. BCE là
Bernoulli negative log-likelihood. Accuracy threshold xác suất rồi bỏ qua
confidence nên là objective khác.

### 10.1-I1

Với sigmoid+BCE, `dL/dz=p−y=−.5`. Vì `z=wx+b`, `dz/dw=x=2`, `dz/db=1` nên
`dL/dw=−1`, `dL/db=−.5`. Gradient descent trừ gradient, tăng logit để tăng
xác suất của positive sample.

### 10.1-I2

`W1=(10,16)`, `b1=(16,)`, hidden activation `(32,16)`; `W2=(16,3)`, `b2=(3,)`,
output `(32,3)`. Bias broadcast qua batch. Batch size 32 không đổi.

### 10.1-A1

Với mỗi parameter θ, finite difference trung tâm là
`(J(θ+h)−J(θ−h))/(2h)` với h khoảng `1e-5`; so với backprop trên cùng input,
label, tắt stochastic layer. Sai lệch max <1e-4 hợp lý cho toy code float64.
Train loss giảm nhưng validation tăng là overfit; giảm capacity/thêm
regularization/dừng theo validation. Không chọn epoch bằng test loss.

```python
import numpy as np

rng = np.random.default_rng(10)
X = rng.normal(size=(6, 2))
y = np.array([0., 1., 0., 1., 1., 0.])
W1 = rng.normal(scale=.2, size=(2, 3))
b1 = np.zeros(3)
W2 = rng.normal(scale=.2, size=(3, 1))
b2 = np.zeros(1)


def loss_value(first_weight):
    hidden = np.tanh(X @ first_weight + b1)
    logits = hidden @ W2 + b2
    return np.mean(np.logaddexp(0, logits) - y[:, None] * logits)


hidden = np.tanh(X @ W1 + b1)
logits = hidden @ W2 + b2
probability = 1 / (1 + np.exp(-logits))
d_logits = (probability - y[:, None]) / len(y)
d_hidden = d_logits @ W2.T
d_first = X.T @ (d_hidden * (1 - hidden**2))
step = 1e-5
plus, minus = W1.copy(), W1.copy()
plus[0, 0] += step
minus[0, 0] -= step
numeric = (loss_value(plus) - loss_value(minus)) / (2 * step)
print("analytic/numeric:", d_first[0, 0], numeric)
assert abs(d_first[0, 0] - numeric) < 1e-4
```

Các phép nhân `d_logits → d_hidden → d_first` là chain rule ngược qua output
linear, tanh và input linear. Thay `W1[0,0]` bằng `±step` độc lập xác nhận đạo
hàm. Để xem overfit và validation curve, chạy PyTorch lab tùy chọn hoặc project
05; train loss giảm đồng thời validation loss tăng là dấu hiệu cần giảm capacity,
regularize hoặc early-stop theo validation.

## Bài học 2 · CNN và sequence models

### 10.2-B1

`floor((32+2×2−5)/1)+1=32`, output không gian 32×32. Channel count do số filter
quyết định riêng.

### 10.2-B2

Deep-learning convolution thường tính cross-correlation, không lật K. Các cửa sổ
trên-trái/trên-phải/dưới-trái/dưới-phải lần lượt cho `0,-1,0,-1`, output
`[[0,-1],[0,-1]]`.

### 10.2-B3

Max là 5, output shape 1×1. Max pooling giữ activation mạnh nhất nhưng bỏ vị trí
chính xác và các giá trị còn lại.

### 10.2-I1

Input `(4,7,3)`; sequence output `(4,7,5)`. Một layer/một direction trả hidden
cuối `(1,4,5)`; layer axis vẫn còn. Bidirectional làm chiều cuối của sequence
output gấp đôi.

### 10.2-I2

`.5^10≈.000977`, gradient bị co về 0; `1.5^10≈57.665`, gradient bị phóng đại.
Gated cell/residual path/khởi tạo phù hợp giúp vanishing; gradient clipping và
learning rate/initialization ổn định giúp exploding.

### 10.2-A1

Một nghiệm phải định nghĩa tensor layout ở dataset; dùng `model.train()` khi cập
nhật và `model.eval()` cùng `torch.no_grad()` khi validation; ghi seed/device.
Assert logits/target shape và loss hữu hạn. Validation không tham gia gradient;
kiểm tra sample sai thay vì chỉ báo accuracy. Project CPU hoàn chỉnh là
`projects/05_deep_learning/train.py`.

## Bài học 3 · Attention và generation

### 10.3-B1

`QKᵀ` theo feature axis cho score `(2,5,5)`: mỗi 5 query so cả 5 key. Nhân
attention weights với V tạo context `(2,5,6)`.

### 10.3-B2

Scaled scores là `[1/sqrt(2),0]≈[.707,0]`; softmax gần `[.670,.330]`. Context
`[.670×10,.330×10]≈[6.70,3.30]`. Weight tổng 1 và ưu tiên key đầu.

### 10.3-B3

Query vị trí 0 chỉ nhìn key 0; query 1 nhìn 0,1; query 2 nhìn 0,1,2. Gán
future logits bằng `−inf` trước softmax khiến weights tương ứng bằng 0.

### 10.3-I1

Mỗi head width=`16/4=4`. Q/K/V projected thường shape `(2,4,6,4)`; score
`(2,4,6,6)`; concatenate head trả `(2,6,16)`. API có thể hoán vị thứ tự trục nội
bộ, miễn hiểu đúng ý nghĩa.

### 10.3-I2

Cộng positional information vào token embedding, multi-head self-attention,
residual + normalization, feed-forward, rồi residual/norm lần nữa tùy block.
Attention thuần permutation-equivariant nên thiếu position sẽ không phân biệt
thứ tự token. Residual cần cùng shape hoặc projection.

### 10.3-A1

Tính `logits=QKᵀ/sqrt(d_k)`, đặt future entries thành `−inf`, softmax. Assert
masked weights=0 và tổng mỗi hàng hợp lệ=1. Autoencoder tối thiểu reconstruction
error; mạng có thể học identity nếu không bottleneck/regularization. GAN đối
kháng generator với discriminator; training có thể dao động hoặc mode collapse.
Xem generated samples, held-out reconstruction/diversity thay vì chỉ generator
loss.
