# Lesson 1 · Shape, vector và gradient

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_ml_problem](../../00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** algebra, scalar/vector/matrix, dot product, matrix multiplication, eigenvectors and SVD.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy arrays, shape, indexing, broadcasting, vectorization.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_03_calculus_gradient_descent](lesson_03_calculus_gradient_descent.md), [lesson_01_numpy_pandas](../../05_data_science_libraries/theory/lesson_01_numpy_pandas.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Phân biệt số chiều mảng (`ndim`) với `shape`; nhân vector/matrix đúng quy tắc;
giải thích đạo hàm, partial derivative, chain rule, gradient, Jacobian và Hessian;
liên hệ gradient descent với giảm loss.

## B. Kiến thức tiên quyết

Biết phép cộng/nhân số và hàm một biến. Python list/NumPy cơ bản từ module 01.

## C. Trực giác

Scalar là một số; vector là danh sách có hướng; matrix là bảng biến đổi/ghép
các vector; tensor là cách gọi chung cho mảng nhiều chiều. Gradient chỉ về hướng
mà hàm tăng nhanh nhất. Muốn giảm hàm, đi một bước ngược gradient. Shape là số
mẫu số trên mỗi trục, còn `ndim` là số trục: array shape `(2, 3, 4)` có `ndim=3`.

## D. Nền tảng toán học

Với `x ∈ R^p`, linear model `f_w(x)=wᵀx+b`. Nếu `y` là target, loss bình phương
một mẫu là `L=(wᵀx+b−y)^2`. Đặt `e=wᵀx+b−y`. Chain rule cho
`∂L/∂w_j = (∂L/∂e)(∂e/∂w_j)=2e x_j`; `∂L/∂b=2e`. Với nhiều mẫu lấy trung bình
các gradient. Cập nhật `w ← w−η∇J(w)`, trong đó `η>0` là learning rate. Quá lớn
có thể vượt qua đáy; quá nhỏ tiến chậm.

**Ví dụ:** `J(w)=(w−3)^2`, tại `w=1`, đạo hàm là `2(1−3)=−4`. Với `η=0.1`,
bước kế là `1−0.1(−4)=1.4`, gần nghiệm `3` hơn. Đạo hàm đo độ nhạy cục bộ.

Một hàm vector `f:R^p→R^q` có Jacobian shape `(q,p)`, chứa mọi partial
derivative. Hessian là ma trận đạo hàm bậc hai của scalar function; độ cong ảnh
hưởng đến tốc độ/hướng tối ưu. Giới hạn và liên tục tạo nền cho định nghĩa đạo
hàm: `lim_(h→0) [f(x+h)-f(x)]/h` là tốc độ thay đổi tức thời khi bước `h` tiến
về 0. Finite difference xấp xỉ limit bằng một `h` nhỏ; xem references trước khi
dùng lập luận tối ưu nâng cao.

Eigenvector thỏa `Av=λv`: hướng đó được biến đổi chỉ bằng scale `λ`. SVD viết
`A=UΣVᵀ`, áp dụng cho mọi matrix và là nền cho PCA. Determinant bằng 0 báo matrix
vuông suy biến, không có inverse. Không cần tính inverse trực tiếp để giải hồi
quy; numerical solver ổn định hơn.

## E. Triển khai bằng NumPy

```python
import numpy as np

features = np.array([[1.0, 2.0], [3.0, 4.0]])
weights = np.array([0.5, -1.0])
prediction = features @ weights
print(features.ndim, features.shape, features.size)  # 2 (2, 2) 4
print(prediction)  # [-1.5 -2.5]
```

`@` là matrix multiplication; `*` là phần tử theo phần tử. Broadcasting cho
phép `features + weights` vì vector length 2 khớp trục cuối. Vectorization dùng
phép toán mảng thay vòng lặp Python, thường ngắn và nhanh hơn.

## F. Tự cài đặt và dùng thư viện

Notebook tính gradient giải tích và so với finite difference
`(J(w+h)−J(w−h))/(2h)`. Sai khác nhỏ là phép kiểm tra code; finite difference
không phải thay thế công thức chính xác trong model lớn.

## G. Ví dụ thực tế

Tính dự đoán cho batch bằng `X @ w`; theo dõi shape trước và sau phép nhân.
NumPy indexing/slicing lấy mẫu hoặc cột mà không viết vòng lặp thủ công.

## H. Lỗi thường gặp

- Nhầm `shape` với `ndim`, hoặc vector hàng `(1,p)` với vector cột `(p,1)`.
- Dùng `*` khi muốn matrix product.
- Broadcast được nhưng cộng nhầm trục có cùng độ dài.
- Tính inverse của matrix để giải hệ khi `np.linalg.solve` phù hợp hơn.
- Quên bias/intercept hoặc factor 2 khi đạo hàm squared error.

## I. Bài tập

Beginner → advanced trong `exercises/exercises.md`; viết rõ shape cạnh từng phép toán.

## J. Lời giải

Xem `solutions/solutions.md`; đối chiếu output với phép tính tay.

## K. Kiểm tra kiến thức

1. `(5, 2, 3)` có bao nhiêu chiều và bao nhiêu phần tử?
2. Với `z=wx+b`, `L=(z−y)^2`, `∂L/∂w` là gì?
3. Khi nào square matrix không có inverse?

## L. Đọc thêm

- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [Matrix calculus for deep learning](https://explained.ai/matrix-calculus/)

## Đại số tuyến tính: từ shape đến phân tích ma trận

### Scalar, vector, matrix và tensor

Scalar (đại lượng vô hướng) là một số, vector là một dãy có thứ tự, matrix là
bảng hai trục, còn tensor là tên chung cho array nhiều trục. `shape` ghi độ dài
mỗi trục, `ndim` đếm số trục. Array shape `(2, 3, 4)` có `ndim=3` và `size=24`;
“ba chiều” ở đây nói về hình dạng array, không nhất thiết là không gian vật lý.

Trong ML, hàng thường là observations và cột là features. Vì vậy `X` shape
`(n,p)` có `n` observations và `p` features; `y` thường shape `(n,)`. Một vector
feature có thể được biểu diễn dạng `(p,)`, ma trận hàng `(1,p)` hoặc ma trận cột
`(p,1)`. NumPy không xem ba shape này là tương đương.

### Phép toán và tính tay

Cộng/trừ là theo từng phần tử khi shape tương thích. Dot product của `[1,2]` và
`[3,4]` là `1×3+2×4=11`. Nhân ma trận ghép mỗi hàng của `A` với mỗi cột của `B`
và yêu cầu `A.shape[1] == B.shape[0]`. Với
`A=[[1,2],[3,4]]`, `B=[[2,0],[1,2]]`, ta được `AB=[[4,4],[10,8]]`. Transpose
đổi hai trục. Vector NumPy một chiều không có phân biệt hướng hàng/cột, nên
`v.T` vẫn shape `(p,)`.

Broadcasting (mở rộng theo quy tắc trục) so các chiều từ phải sang trái. Hai
chiều tương thích nếu bằng nhau hoặc một chiều bằng 1. Khi trừ mean shape `(p,)`
khỏi `X` shape `(n,p)`, NumPy lặp mean qua `n` hàng. Reshape đổi shape nhưng giữ
nguyên số phần tử; dùng `-1` chỉ khi các chiều còn lại xác định duy nhất kích
thước bị thiếu.

### Định thức, nghịch đảo, hạng và cơ sở

Với ma trận vuông `[[a,b],[c,d]]`, determinant (định thức) là `ad−bc`. Nếu khác
0, inverse (nghịch đảo) là
`1/(ad−bc) × [[d,−b],[−c,a]]`. Với `[[2,1],[1,1]]`, determinant bằng 1 và
inverse là `[[1,−1],[−1,2]]`; nhân hai ma trận cho ma trận đơn vị. Determinant
gần 0 cũng có thể báo bất ổn số dù không đúng bằng 0.

Rank (hạng) là số hàng/cột độc lập tuyến tính, tương đương số chiều của không
gian cột. Các cột độc lập nếu chỉ tổ hợp tuyến tính với mọi hệ số bằng 0 mới cho
vector 0. Basis (cơ sở) là tập vector độc lập có thể tạo mọi vector trong không
gian bằng tổ hợp tuyến tính. Nếu rank thấp hơn số cột, có hướng feature dư thừa;
nghịch đảo duy nhất không tồn tại. Khi giải `Ax=b`, dùng `np.linalg.solve` thay
vì tính `A⁻¹b`; với matrix suy biến, dùng least-squares hoặc SVD.

### Eigenvalue, eigenvector và chéo hóa

Với ma trận vuông `A`, vector khác 0 là eigenvector (vector riêng) nếu
`Av=λv`; scalar `λ` là eigenvalue (giá trị riêng). Ví dụ `A=diag(3,1)` biến
`[1,0]` thành `3[1,0]`, nên vector này có eigenvalue 3. Nếu `A` có đủ
eigenvector độc lập, xếp chúng thành cột của `Q` thì `A=QΛQ⁻¹`, với `Λ` chứa
eigenvalue trên đường chéo. Không phải ma trận nào cũng chéo hóa được.

Trong PCA, eigenvector của covariance matrix (ma trận hiệp phương sai) từ dữ
liệu đã center chỉ phương sai theo hướng; eigenvalue cho biết độ lớn phương sai
đó. Dấu của eigenvector tùy ý. Nếu nhiều eigenvalue lặp nhau, có thể chọn nhiều
cơ sở tương đương trong không gian con tương ứng.

### Singular Value Decomposition (SVD)

Mọi ma trận thực `m×n` có thể phân tích thành `X=UΣVᵀ`. Cột của `U`,`V` vuông
góc chuẩn hóa; `Σ` chứa singular values (giá trị kỳ dị) không âm, xếp giảm dần.
Mỗi thành phần `σ_i u_i v_iᵀ` thêm một hướng rank-one. Giữ `k` singular values
lớn nhất tạo xấp xỉ rank-k tốt nhất theo sai số bình phương Frobenius.

SVD dùng được cho ma trận chữ nhật và thiếu hạng, thường ổn định hơn tạo
nghịch đảo tường minh. Với `X` đã center, right singular vectors trong `V` là
hướng PCA; covariance eigenvalues bằng `σ_i²/(n−1)`. Truncated SVD nén dữ liệu
nhưng loại bỏ một phần thông tin.

### Bài thực hành NumPy

```python
import numpy as np

X = np.array([[1., 2., 3.], [4., 5., 6.]])
print(X.ndim, X.shape, X.size)  # 2, (2, 3), 6
print(X[0, 1], X[:, 1], X[:, 1].shape)
centered = X - X.mean(axis=0)
flat = X.reshape(-1)
assert flat.size == X.size
A = np.array([[1., 2.], [3., 4.]])
B = np.array([[2., 0.], [1., 2.]])
assert np.array_equal(A @ B, [[4., 4.], [10., 8.]])
assert np.allclose(A @ np.linalg.inv(A), np.eye(2))
U, singular_values, Vt = np.linalg.svd(centered, full_matrices=False)
print(centered.shape, U.shape, singular_values.shape, Vt.shape)
```

Vectorization (tính vector hóa) thay vòng lặp Python qua hàng bằng phép toán
array như `X @ w`; thường rõ và nhanh hơn. Tuy vậy, hãy xác nhận ý nghĩa axis và
shape, đừng dựa vào broadcasting tình cờ. Khi ước lượng center/scale cho một
model, chỉ học các thống kê đó từ phần train.

### Lỗi thường gặp

- Nhầm số trục với độ dài được ghi trong shape.
- Nghĩ transpose của vector một chiều sẽ đổi shape.
- Dùng `*` khi cần nhân ma trận `@`.
- Reshape đúng số phần tử nhưng đổi nhầm ý nghĩa hàng/feature.
- Coi ma trận suy biến là khả nghịch hoặc dùng inverse để giải least squares.
- Fit các phép center/scale trên toàn bộ train và test cùng lúc.

