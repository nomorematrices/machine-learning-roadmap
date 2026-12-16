# Lesson 3 · Calculus and gradient descent

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_linear_algebra_calculus](lesson_01_linear_algebra_calculus.md), [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** functions, limits, derivatives, chain rule, gradients, squared loss.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy dot products, arrays, loops, finite differences.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_linear_regression](../../07_supervised_learning/theory/lesson_02_linear_regression.md), [lesson_01_neural_networks](../../10_deep_learning/theory/lesson_01_neural_networks.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Sau bài này, bạn có thể suy ra gradient của squared error, kiểm tra bằng finite differences, tự tính một bước gradient descent và so sánh cách fit bằng NumPy với scikit-learn.

## B. Kiến thức tiên quyết

Hãy học bài đại số tuyến tính và Python trước, hoặc tự chứng minh được mình hiểu shape, dot product, indexing mảng và function trong notebook. Hoàn thành module chưa đồng nghĩa đã nắm các kỹ năng này.

## C. Trực giác

Đạo hàm đo tốc độ thay đổi cục bộ. Với nhiều tham số, gradient tập hợp đạo hàm riêng theo từng tham số. Gradient descent cập nhật tham số theo hướng làm objective giảm cục bộ. Learning rate quyết định độ dài bước: bước quá lớn có thể nhảy qua cực tiểu liên tục; bước quá nhỏ khiến tiến triển chậm.

## D. Nền tảng toán học và phép suy ra

Cho `X ∈ R^(n×p)` là features và `y ∈ R^n` là targets. Thêm cột toàn số 1 để đưa intercept vào design matrix `A`. Khi đó `ŷ=Aθ`, trong đó `θ` chứa intercept và coefficients. Đặt `J(θ)=||Aθ−y||²/(2n)` và residual `r=Aθ−y`.

1. Viết chuẩn bình phương thành `J=(1/(2n))rᵀr`.
2. Residual thay đổi theo tham số với Jacobian `A`; áp dụng chain rule được `∇θJ=Aᵀr/n`.
3. Cập nhật đồng thời mọi tham số: `θ_(t+1)=θ_t−η Aᵀ(Aθ_t−y)/n`.
4. Lặp đến điều kiện dừng hoặc hết số vòng; vẫn cần đánh giá trên dữ liệu giữ lại, không kết luận chỉ từ training loss.

**Ví dụ số:** cho `A=[[1,1],[1,2]]`, `y=[3,5]`, bắt đầu tại `θ=[0,0]`. Ta có `r=[−3,−5]`, `∇J=Aᵀr/2=[−4,−6.5]`, và `J=8.5`. Với `η=0.1`, tham số mới là `[0.4,0.65]`; dự đoán thành `[1.05,1.70]`, loss giảm còn `3.673125`. Mô hình đang tiến về intercept 1 và slope 2.

Với squared loss trơn và lồi, mỗi bước đi theo chiều ngược gradient. Learning rate ổn định phụ thuộc scale của features và độ cong lớn nhất của objective. Khi cần, chuẩn hóa features bằng dữ liệu train trong một pipeline.

## E. Triển khai bằng NumPy

```python
import numpy as np

X = np.array([[1.0], [2.0], [3.0]])
y = np.array([3.0, 5.0, 7.0])
A = np.column_stack((np.ones(len(X)), X))
theta = np.zeros(2)
learning_rate = 0.1
loss_history = []
for _ in range(500):
    residual = A @ theta - y
    gradient = A.T @ residual / len(y)
    theta -= learning_rate * gradient
    loss_history.append(float(np.mean((A @ theta - y) ** 2) / 2))

assert loss_history[-1] < loss_history[0]
print(np.round(theta, 3))  # xấp xỉ [1. 2.]
```

Notebook kiểm tra một tọa độ bằng centered finite differences và vẽ loss curve. Bản triển khai tái sử dụng được là `LinearRegressionGD`.

## F. So sánh với thư viện

`sklearn.linear_model.LinearRegression` tìm nghiệm least-squares bằng solver số ổn định, không cần chọn learning rate cho bài toán lồi này. Gradient descent vẫn hữu ích để hiểu tối ưu lặp và những objective không có nghiệm đóng đơn giản.

## G. Diễn giải

Intercept là dự đoán khi feature bằng 0; coefficient cho biết target dự đoán đổi bao nhiêu mỗi khi feature tăng một đơn vị trong ví dụ một feature. Training loss giảm chứng minh quá trình tối ưu có tiến triển, không chứng minh khả năng tổng quát hóa. Hãy so sánh test error với baseline dự đoán giá trị trung bình.

## H. Lỗi thường gặp

- Bỏ hệ số `1/n` hoặc `1/2`, rồi hiểu sai tác dụng của learning rate.
- Dùng learning rate không ổn định với scale của feature.
- Cập nhật bằng residual cũ thay vì batch gradient.
- Fit scaler trước khi chia train/test.
- Xem training loss thấp như một kết quả test.

## I. Bài tập

Làm bài calculus/gradient trong `../exercises/exercises.md` trước khi xem lời giải riêng.

## J. Lời giải

Xem lời giải gradient descent trong `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Gradient tại điểm bắt đầu của ví dụ là bao nhiêu?
2. Bước cập nhật đầu tiên làm loss thay đổi thế nào?
3. Vì sao cùng learning rate có thể hoạt động khác sau khi đổi scale feature?

## L. Đọc thêm

- [NumPy linear algebra](https://numpy.org/doc/stable/reference/routines.linalg.html)
- [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html)

## Các quy tắc đạo hàm cần dùng trong ML

Derivative (đạo hàm) là giới hạn của tốc độ thay đổi khi khoảng dịch chuyển tiến
về 0. Ví dụ `f(x)=x²`,
`f'(2)=lim_(h→0)[(2+h)²−2²]/h=lim_(h→0)(4h+h²)/h=4`. Hàm liên tục tại `a` nếu
`lim_(x→a) f(x)=f(a)`; nếu giới hạn không bằng giá trị hàm hoặc không tồn tại,
hàm gián đoạn tại đó. Hàm `(x²−1)/(x−1)` không xác định tại x=1 nhưng khi x≠1
thì rút gọn thành x+1, nên giới hạn khi x tiến tới 1 bằng 2; giới hạn có thể
tồn tại dù hàm chưa liên tục tại điểm đó.

| Quy tắc | Công thức | Ví dụ |
|---|---|---|
| Hằng số | `(c)'=0` | `(7)'=0` |
| Lũy thừa | `(x^n)'=n x^(n−1)` | `(x³)'=3x²` |
| Tổng | `(f+g)'=f'+g'` | `(x²+2x)'=2x+2` |
| Tích | `(fg)'=f'g+fg'` | `(x·x²)'=x²+2x²=3x²` |
| Thương | `(f/g)'=(f'g−fg')/g²` | Chỉ dùng khi `g≠0` |
| Chain rule | `(f(g(x)))'=f'(g(x))g'(x)` | `(sigmoid(wx))'=σ(wx)(1−σ(wx))w` |

Partial derivative (đạo hàm riêng) lấy theo một biến và giữ các biến khác cố
định. Với `L(a,b)=a²+3b²`,
`∂L/∂a=2a`, `∂L/∂b=6b`. Tại `(1,2)`, gradient là `[2,12]`. Hessian là ma trận
đạo hàm bậc hai:
`H=[[∂²L/∂a²,∂²L/∂a∂b],[∂²L/∂b∂a,∂²L/∂b²]]=[[2,0],[0,6]]`; curvature lớn hơn
theo b. Với vector function `f:R^p→R^q`, Jacobian `J_f` có shape `(q,p)`; mỗi
hàng là gradient của một output. Gradient của scalar loss là trường hợp `q=1`.

### Liên hệ chain rule với neural network

Mạng nhiều tầng là một hàm hợp. Nếu `z₁=W₁x+b₁`, `h=φ(z₁)`,
`z₂=W₂h+b₂`, `L=loss(z₂,y)`, thì backpropagation tính gradient từ loss ngược
qua `z₂`, `h`, `z₁` bằng chain rule. Ở mỗi tầng, local derivative được nhân với
gradient đi từ tầng sau. Vì vậy shape của gradient tương ứng shape tham số và
forward/backward phải theo cùng computational graph.

Centered finite difference kiểm tra đạo hàm một biến bằng
`[f(w+h)−f(w−h)]/(2h)`. Với `f(w)=(w−3)²`, `w=1`, kết quả gần −4 khi h nhỏ.
Chọn h quá lớn tạo sai số xấp xỉ; h quá nhỏ làm round-off đáng kể. Đây là công
cụ kiểm tra trên model nhỏ, không phải cách huấn luyện hiệu quả.

```python
import numpy as np

def loss(w: float) -> float:
    return (w - 3.0) ** 2

w, step = 1.0, 1e-5
analytic = 2 * (w - 3.0)
numeric = (loss(w + step) - loss(w - step)) / (2 * step)
assert np.isclose(analytic, numeric, atol=1e-8)
print(analytic, numeric)  # gần -4, -4
```

Khi tối ưu một objective lồi trơn, gradient descent lặp
`θ_(t+1)=θ_t−η∇J(θ_t)`. Learning rate ổn định còn liên quan độ cong lớn nhất
(eigenvalue lớn nhất Hessian) của objective. Scale feature không đồng nhất có
thể làm các hướng có curvature khác nhau, khiến một rate chung khó chọn; scale
trong pipeline dựa trên train giúp điều kiện tối ưu dễ hơn.
