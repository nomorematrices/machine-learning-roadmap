# Bài tập Module 10 · Tự làm trước khi mở lời giải

Giữ đúng tensor layout ghi trong đề. Bài PyTorch dùng CPU và seed cố định. Lời
giải riêng ở `../solutions/solutions.md`.

## Bài học 1 · Neuron và huấn luyện neural network

### Cơ bản

**10.1-B1 · Forward pass một neuron**

- Bối cảnh: Neuron ghép hai feature.
- Đầu vào: `x=[2,-1]`, `w=[.5,2]`, bias=1, activation ReLU.
- Yêu cầu: Tính pre-activation z và output.
- Tiêu chí: Ghi từng phép nhân-cộng.
- Gợi ý: `z=w·x+b`.

**10.1-B2 · Hành vi activation**

- Bối cảnh: So nonlinearities trước khi chọn output layer.
- Đầu vào: z=`[-2,0,2]`; ReLU, sigmoid và tanh.
- Yêu cầu: Tính tại 0 và mô tả range/monotonicity.
- Tiêu chí: Cho sigmoid(0), ReLU(-2), tanh(0).
- Gợi ý: Activation áp dụng từng phần tử.

**10.1-B3 · Chọn loss**

- Bối cảnh: Binary classifier cho positive ví dụ probability .8.
- Đầu vào: y=1, p=.8.
- Yêu cầu: Tính BCE và squared error; cho biết loss nào là likelihood loss.
- Tiêu chí: Phân biệt loss với accuracy sau threshold.
- Gợi ý: Với y=1, BCE=`−log(p)`.

### Trung cấp

**10.1-I1 · Suy ra gradient logistic neuron**

- Bối cảnh: Train một logistic neuron với nhãn nhị phân.
- Đầu vào: `z=w*x+b`, x=2, p=.5, y=1.
- Yêu cầu: Suy ra BCE `dL/dz`; tính `dL/dw`,`dL/db`.
- Tiêu chí: Dùng chain rule và sigmoid derivative.
- Gợi ý: `dL/dz=p−y`.

**10.1-I2 · Theo dõi shape MLP**

- Bối cảnh: Batch qua perceptron hai layer.
- Đầu vào: X shape `(32,10)`, Linear(10,16), ReLU, Linear(16,3).
- Yêu cầu: Ghi shape weight, bias, activation và output.
- Tiêu chí: Batch size vẫn 32.
- Gợi ý: Batch hàng: `output=X@W+b`.

### Nâng cao

**10.1-A1 · Gradient check và chẩn đoán overfit**

- Bối cảnh: Kiểm tra backprop và model trên tập nhỏ.
- Đầu vào: Network một hidden layer, seed cố định, sample phân loại toy.
- Yêu cầu: So gradient tham số với finite difference trung tâm; train và plot
  train/validation loss.
- Tiêu chí: Sai lệch gradient max <1e-4; mô tả gap overfit.
- Gợi ý: Network nhỏ và CPU deterministic.

## Bài học 2 · CNN và sequence models

### Cơ bản

**10.2-B1 · Kích thước output convolution**

- Bối cảnh: Conv xử lý ảnh vuông.
- Đầu vào: 32×32, kernel=5, padding=2, stride=1.
- Yêu cầu: Tính height/width output.
- Tiêu chí: Dùng `floor((n+2p−k)/s)+1`.
- Gợi ý: Channel độc lập kích thước không gian.

**10.2-B2 · Áp dụng kernel nhỏ**

- Bối cảnh: Kernel phản hồi pattern cục bộ.
- Đầu vào: `X=[[1,2,0],[0,1,3],[1,0,2]]`,
  `K=[[1,0],[0,-1]]`, valid stride=1.
- Yêu cầu: Tính cross-correlation 2×2 như convention thư viện deep learning.
- Tiêu chí: Nêu quy ước và cả bốn giá trị.
- Gợi ý: Nhân từng phần tử cửa sổ rồi cộng.

**10.2-B3 · Pooling**

- Bối cảnh: Giảm kích thước feature map.
- Đầu vào: `[[1,5],[3,2]]`, một cửa sổ max-pool 2×2.
- Yêu cầu: Tính output và nói chi tiết không gian bị bỏ.
- Tiêu chí: Shape output 1×1.
- Gợi ý: Pooling tổng hợp vùng cục bộ.

### Trung cấp

**10.2-I1 · Theo dõi shape RNN**

- Bối cảnh: Recurrent model đọc batch sequence.
- Đầu vào: batch=4, time=7, feature=3, hidden=5, `batch_first=True`.
- Yêu cầu: Nêu shape input, sequence output và hidden cuối của vanilla RNN.
- Tiêu chí: Nói hidden có giữ layer axis không.
- Gợi ý: PyTorch trả output mọi timestep và hidden cuối.

**10.2-I2 · Gradient vanishing/exploding**

- Bối cảnh: Recurrent Jacobian nhân lặp qua thời gian.
- Đầu vào: Đạo hàm scalar .5 hoặc 1.5, lặp 10 lần.
- Yêu cầu: Tính tích và giải thích; nêu mitigation.
- Tiêu chí: Xấp xỉ `.5^10`, `1.5^10`.
- Gợi ý: Sai khác scale nhỏ được lũy tích.

### Nâng cao

**10.2-A1 · Thí nghiệm ảnh/chuỗi CPU**

- Bối cảnh: Train CNN nhỏ hoặc GRU trên dữ liệu sinh/local.
- Đầu vào: CPU tensors seed cố định, ghi rõ batch/channel/time dimensions.
- Yêu cầu: Viết train/eval, loss, optimizer, validation và ít nhất năm lỗi dự đoán.
- Tiêu chí: Loss hữu hạn, assert dimensions, ghi seed/device, không GPU/download.
- Gợi ý: Tắt gradient lúc eval; validation không cập nhật optimizer.

## Bài học 3 · Attention, Transformers và generation

### Cơ bản

**10.3-B1 · Shape Q,K,V**

- Bối cảnh: Self-attention biến đổi batch token vectors.
- Đầu vào: Q,K shape `(2,5,8)`, V shape `(2,5,6)`.
- Yêu cầu: Ghi score/context shape.
- Tiêu chí: Mỗi query so với mọi key.
- Gợi ý: Nhân Q với K transpose theo feature axis.

**10.3-B2 · Tính attention một query**

- Bối cảnh: Query nhìn hai key.
- Đầu vào: `q=[1,0]`, keys `[[1,0],[0,1]]`, values `[[10,0],[0,10]]`,
  `d_k=2`.
- Yêu cầu: Tính scaled score, softmax gần đúng và context.
- Tiêu chí: Weight cộng 1 và nghiêng về value đầu.
- Gợi ý: Chia dot product cho `sqrt(2)`.

**10.3-B3 · Causal mask**

- Bối cảnh: Language model dự đoán token kế.
- Đầu vào: Vị trí token 0,1,2.
- Yêu cầu: Ghi query nào được nhìn key nào với causal mask.
- Tiêu chí: Không nhìn token tương lai.
- Gợi ý: Query i chỉ dùng key j≤i.

### Trung cấp

**10.3-I1 · Multi-head attention**

- Bối cảnh: Chia embedding thành bốn head.
- Đầu vào: embedding size 16, heads=4, length=6, batch=2.
- Yêu cầu: Ghi width/head, projected tensor shape và concat output shape.
- Tiêu chí: Head widths ghép lại thành 16.
- Gợi ý: Mỗi head có projection học riêng.

**10.3-I2 · Data flow Transformer**

- Bối cảnh: Token đi vào Transformer encoder block.
- Đầu vào: Embeddings + position, self-attention, residual, normalization,
  feed-forward.
- Yêu cầu: Xếp thứ tự và giải thích positional information.
- Tiêu chí: Residual block giữ shape.
- Gợi ý: Self-attention đơn lẻ permutation-equivariant.

### Nâng cao

**10.3-A1 · Masked attention và so model sinh**

- Bối cảnh: Viết attention causal toy, so objective autoencoder/GAN.
- Đầu vào: Q/K/V seed cố định và observation synthetic chưa nhãn.
- Yêu cầu: Assert weight nhìn tương lai bằng 0; mô tả reconstruction/adversarial
  training và một failure mode mỗi loại.
- Tiêu chí: CPU runnable; không suy ra generation quality từ train loss đơn thuần.
- Gợi ý: Mask logits trước softmax; xem sample và validation behavior.
