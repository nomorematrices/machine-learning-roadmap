# Lời giải có giải thích · Module 02

Các ID khớp file bài tập. Theo dõi shape và trung gian phép tính để có thể tự
kiểm tra thay vì chỉ ghi đáp số.

## Bài học 1 · Đại số tuyến tính

### 02.1-B1

`X.ndim=2`, `shape=(5,2)`, `size=10`. Hàng thứ ba theo chỉ số 0 là
`X[2,:]=[3,30]`; feature thứ hai ở hàng đó là `X[2,1]=30`. `ndim` đếm trục,
còn `shape` ghi độ dài mỗi trục.

### 02.1-B2

`x·w=2×4+3×(−1)=5`. Nhân ma trận cho
`A@A=[[7,10],[15,22]]`; mỗi phần tử là dot product của hàng với cột.

### 02.1-B3

Cột hai là `[10,20,30]`, shape `(3,)`; mean theo cột là `[2,20]`. Trừ mean
được các hàng `[-1,-10]`, `[0,0]`, `[1,10]`; mean từng cột bằng 0. Reshape
chỉ đổi cách chia trục, vẫn có sáu phần tử.

### 02.1-I1

`det(A)=2×1−1×1=1`; inverse `[[1,−1],[−1,2]]`. Nghiệm `x=[2,1]`, vì
`A@x=[5,3]=b`. Ma trận vuông có determinant khác 0 có các cột độc lập nên ánh
xạ khả nghịch và hệ có nghiệm duy nhất.

### 02.1-I2

Với `A=diag(3,1)`, eigenpairs là `([1,0],3)` và `([0,1],1)`. Chọn `Q=I`,
`Λ=diag(3,1)` thì `QΛQ⁻¹=A`. `np.linalg.eig(A)` trả cùng eigenvalue; thứ tự
và dấu vector có thể đổi mà vẫn tương đương.

### 02.1-A1

Cột hai bằng hai lần cột một nên rank=1. Singular values là `sqrt(70)≈8.367`
và một giá trị gần 0 do sai số số học. Giữ thành phần đầu dựng lại X với
Frobenius error gần 0. Factor rút gọn có shape `U[:,:1]=(3,1)`, `S[:1]=(1,)`,
`Vt[:1,:]=(1,2)`.

## Bài học 2 · Toán rời rạc

### 02.2-B1

`missing=required−actual=∅`; `extra=actual−required={site}`. Set difference
biểu diễn trực tiếp field membership và không phụ thuộc thứ tự.

### 02.2-B2

`accepted=True AND False=False`; `rejected=NOT False=True`. De Morgan cho
`NOT has_id OR NOT has_time = False OR True = True`.

### 02.2-B3

Đây không phải function: input `a` ánh xạ tới cả 0 lẫn 1. Function phải cho
mỗi phần tử domain đúng một output.

### 02.2-I1

Chọn không thứ tự có `C(5,2)=5!/(2!3!)=10` cách. Gán vai thứ nhất/thứ hai có
`P(5,2)=5×4=20` cách vì đổi vị trí tạo assignment khác.

### 02.2-I2

Từ A tới trực tiếp B,C rồi tới D qua một trong hai nhánh. Một thứ tự topo hợp lệ
là `A,B,C,D`. Nếu có directed cycle thì không thể sắp xếp mọi prerequisite đứng
trước node phụ thuộc.

### 02.2-A1

Với mỗi hàng r và feature timestamp t, yêu cầu `t<=prediction_cutoff[r]`.
Predicate vectorized là `np.all(feature_times <= cutoffs[:, None])`; reject hoặc
quarantine hàng vi phạm. Event sau cutoff chứa thông tin chưa có lúc prediction
được tạo.

## Bài học 3 · Calculus và tối ưu hóa

### 02.3-B1

`f'(w)=2(w−3)`. Tại w=1, đạo hàm −4; tăng w một lượng nhỏ sẽ làm loss giảm quanh
điểm đó.

### 02.3-B2

`∂L/∂a=2a`, `∂L/∂b=6b`; tại (1,2), gradient `[2,12]`. Với chuẩn Euclidean,
gradient chỉ hướng tăng dốc nhất tại điểm đó.

### 02.3-B3

`z=wx=2`, `L=(2−5)²=9`; `dL/dz=2(z−y)=−6`; `dz/dw=x=2`, vậy
`dL/dw=−12`. Chain rule nhân các đạo hàm cục bộ.

### 02.3-I1

Tại w=1, gradient=−4; `w_new=1−.1×(−4)=1.4`. Loss từ `(1−3)²=4` xuống
`(1.4−3)²=2.56`.

### 02.3-I2

Jacobian có các hàng là gradient của từng output:
`[[1,1],[x2,x1],[2x1,0]]`. Tại (2,3) là `[[1,1],[3,2],[4,0]]`, shape (3,2).
Hessian riêng mỗi output có shape 2×2; xếp chung thành tensor (3,2,2).

### 02.3-A1

Với `J=||Xw−y||²/(2n)`, gradient=`X.T@(Xw−y)/n`. Tại w=[0,0], residual
`[-1,-3]`, nên gradient `[-2,-1.5]`. Finite difference trung tâm với
`h=1e-6` phải khớp trong 1e-5. Hessian=`X.T@X/n=[[1,.5],[.5,.5]]`; eigenvalue
lớn nhất ≈1.309, nên bước cố định ổn định tối đa là khoảng `2/1.309≈1.53`.
Rate .1 làm loss giảm; rate 2 vượt giới hạn và có thể tăng/phân kỳ. Kiểm tra loss
thực nghiệm thay vì cho rằng rate lớn luôn tốt.
