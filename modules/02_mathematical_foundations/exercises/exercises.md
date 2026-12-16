# Bài tập Module 02 · Tự làm trước khi mở lời giải

Mỗi bài cho dữ liệu, yêu cầu, tiêu chí kiểm tra và gợi ý. Lời giải có reasoning
được giữ riêng tại `../solutions/solutions.md`.

## Bài học 1 · Đại số tuyến tính và array shape

### Cơ bản

**02.1-B1 · Đọc metadata array**

- Bối cảnh: Batch có 5 ví dụ, mỗi ví dụ hai phép đo.
- Đầu vào: `X=[[1,10],[2,20],[3,30],[4,40],[5,50]]`.
- Yêu cầu: Nêu `ndim`, `shape`, `size`; lấy hàng thứ ba và cột thứ hai.
- Tiêu chí: Ghi shape của hàng và giá trị scalar.
- Gợi ý: Đếm số trục riêng với số phần tử.

**02.1-B2 · Dot và matrix product**

- Bối cảnh: Linear predictor gán trọng số cho hai feature.
- Đầu vào: `x=[2,3]`, `w=[4,-1]`, `A=[[1,2],[3,4]]`.
- Yêu cầu: Tính `x·w` và `A@A`.
- Tiêu chí: Nêu scalar và ma trận 2×2 kết quả.
- Gợi ý: Matrix product ghép hàng với cột.

**02.1-B3 · Slice, reshape và broadcast**

- Bối cảnh: Center ba ví dụ có hai feature.
- Đầu vào: `X=[[1,10],[2,20],[3,30]]`.
- Yêu cầu: Tính `X[:,1]`, shape, feature mean và centered array.
- Tiêu chí: Mean từng cột sau center bằng 0; reshape giữ sáu phần tử.
- Gợi ý: `mean(axis=0)` cho một mean mỗi feature.

### Trung cấp

**02.1-I1 · Determinant, inverse và rank**

- Bối cảnh: Giải hệ hiệu chỉnh gồm hai phương trình.
- Đầu vào: `A=[[2,1],[1,1]]`, `b=[5,3]`.
- Yêu cầu: Tính định thức, inverse và nghiệm x; kiểm tra `A@x=b`.
- Tiêu chí: Giải thích determinant khác 0 cho nghiệm duy nhất.
- Gợi ý: Với bài toán lớn, dùng `np.linalg.solve`, không tính inverse trực tiếp.

**02.1-I2 · Eigenpairs và diagonalization**

- Bối cảnh: Phép biến đổi kéo giãn hai trục độc lập.
- Đầu vào: `A=diag(3,1)`.
- Yêu cầu: Viết eigenpairs và `A=QΛQ⁻¹`; kiểm tra bằng NumPy.
- Tiêu chí: Cột Q là eigenvector độc lập.
- Gợi ý: Với ma trận chéo, eigenvectors hiện ngay trên các trục cơ sở.

### Nâng cao

**02.1-A1 · SVD và xấp xỉ hạng thấp**

- Bối cảnh: Nén ma trận đo nhưng giữ cấu trúc chính.
- Đầu vào: `X=[[1,2],[2,4],[3,6]]`.
- Yêu cầu: Tính SVD, dựng lại từ một singular component, so sai số với dựng lại
  đầy đủ.
- Tiêu chí: Báo shape, reconstruction error rank-one gần 0 và ý nghĩa singular
  value bị bỏ.
- Gợi ý: Hai cột phụ thuộc tuyến tính.

## Bài học 2 · Toán rời rạc

### Cơ bản

**02.2-B1 · Set và cột bắt buộc**

- Bối cảnh: Kiểm tra schema CSV.
- Đầu vào: Required `{id,time,label}`; actual `{id,time,label,site}`.
- Yêu cầu: Tìm field thiếu và field thừa.
- Tiêu chí: Kết quả là set; tập thiếu rỗng.
- Gợi ý: Dùng hiệu hai tập.

**02.2-B2 · Boolean logic**

- Bối cảnh: Từ chối hàng thiếu ID hoặc timestamp.
- Đầu vào: `has_id=True`, `has_time=False`.
- Yêu cầu: Tính accepted=`has_id AND has_time`, rejected=`NOT accepted` và viết
  tương đương De Morgan.
- Tiêu chí: Ghi giá trị True/False.
- Gợi ý: `NOT(A AND B)=NOT A OR NOT B`.

**02.2-B3 · Relations và functions**

- Bối cảnh: Map record ID tới nhãn.
- Đầu vào: Cặp `(a,0),(b,1),(a,1)`.
- Yêu cầu: Quyết định relation có phải function từ ID sang nhãn không.
- Tiêu chí: Giải thích ràng buộc một output cho mỗi input.
- Gợi ý: Một input lặp lại với output khác nhau vi phạm định nghĩa.

### Trung cấp

**02.2-I1 · Đếm khả năng**

- Bối cảnh: Chọn hai reviewer trong năm, không phân vai.
- Đầu vào: Năm người riêng biệt.
- Yêu cầu: Tính số cách; so với gán vai reviewer thứ nhất và thứ hai.
- Tiêu chí: Phân biệt combination và permutation.
- Gợi ý: Số cách có thứ tự chia số thứ tự hoán vị.

**02.2-I2 · Reachability trong graph**

- Bối cảnh: Các dependency tạo thành data pipeline.
- Đầu vào: Cạnh A→B, A→C, B→D, C→D.
- Yêu cầu: Liệt kê node reachable từ A; giải thích cycle làm khó thứ tự chạy ra sao.
- Tiêu chí: Tập reachable `{B,C,D}`; A là start.
- Gợi ý: Theo các cạnh đi ra.

### Nâng cao

**02.2-A1 · Leakage biểu diễn bằng relation**

- Bối cảnh: Feature tạo từ event có timestamp.
- Đầu vào: Prediction cutoff ngày 10; một feature dùng event ngày 12.
- Yêu cầu: Định nghĩa invariant timestamp hợp lệ và predicate kiểm tra mọi hàng.
- Tiêu chí: Nêu điều kiện chạy được và giải thích tương lai bị rò vào quá khứ.
- Gợi ý: Timestamp của mọi feature phải không sau cutoff của hàng đó.

## Bài học 3 · Calculus và gradient descent

### Cơ bản

**02.3-B1 · Đạo hàm và slope**

- Bối cảnh: Đo thay đổi cục bộ của loss một biến.
- Đầu vào: `f(w)=(w−3)²`.
- Yêu cầu: Lấy đạo hàm và tính tại w=1.
- Tiêu chí: Ghi biểu thức và giá trị.
- Gợi ý: `d(u²)/dw=2u·du/dw`.

**02.3-B2 · Partial derivatives**

- Bối cảnh: Loss hai tham số `L(a,b)=a²+3b²`.
- Đầu vào: `(a,b)=(1,2)`.
- Yêu cầu: Tính hai đạo hàm riêng và vector gradient.
- Tiêu chí: Giữ biến còn lại cố định khi lấy mỗi đạo hàm.
- Gợi ý: Gradient liệt kê một partial cho mỗi tham số.

**02.3-B3 · Chain rule**

- Bối cảnh: Neuron tính `z=wx`, loss `L=(z−y)²`.
- Đầu vào: x=2,w=1,y=5.
- Yêu cầu: Tính z, `dL/dz`, `dz/dw`, `dL/dw`.
- Tiêu chí: Cho thấy tích các đạo hàm cục bộ.
- Gợi ý: `dL/dw=(dL/dz)(dz/dw)`.

### Trung cấp

**02.3-I1 · Một bước gradient descent**

- Bối cảnh: Tối thiểu hóa `f(w)=(w−3)²`.
- Đầu vào: w bắt đầu 1, learning rate .1.
- Yêu cầu: Cập nhật một bước, so loss trước/sau.
- Tiêu chí: w mới=1.4; ghi hai loss.
- Gợi ý: `w_new=w−rate×gradient`.

**02.3-I2 · Shape Jacobian và Hessian**

- Bối cảnh: Hàm vector map hai input sang ba output.
- Đầu vào: `f(x1,x2)=[x1+x2,x1*x2,x1²]`.
- Yêu cầu: Ghi shape Jacobian/Hessian và tính Jacobian tại (2,3).
- Tiêu chí: Jacobian 3×2; mỗi hàng đạo hàm của một output.
- Gợi ý: Lấy từng output theo từng input.

### Nâng cao

**02.3-A1 · Gradient check và learning rate**

- Bối cảnh: Kiểm tra gradient model squared-error hai weight.
- Đầu vào: `X=[[1,0],[1,1]]`, `y=[1,3]`, `w=[0,0]`,
  `J=||Xw−y||²/(2n)`.
- Yêu cầu: Suy ra gradient giải tích, so finite difference trung tâm, thử rate nhỏ
  và rate quá lớn.
- Tiêu chí: Sai khác max <1e-5; giải thích diễn biến loss.
- Gợi ý: Xấp xỉ `(J(w+h)−J(w−h))/(2h)`.
