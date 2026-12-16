# Lesson 1 · Từ mẫu đến bất định

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md), [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** mean, median, variance, conditional probability, Bayes, distributions.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy arrays, seeded random sampling, SciPy distributions.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_02_sampling_inference](lesson_02_sampling_inference.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Tính mean/median/variance/standard deviation; đọc random variable và phân phối;
dùng conditional probability/Bayes; phân biệt population với sample; diễn giải
confidence interval và p-value ở mức nhập môn.

## B. Kiến thức tiên quyết

Phép tính phân số, trung bình cộng và ký hiệu tổng. Module 02 đã giới thiệu vector.

## C. Trực giác

Dataset quan sát được chỉ là một mẫu từ một quá trình rộng hơn. Nếu chọn lại mẫu,
mean có thể thay đổi. Thống kê mô tả nói về mẫu đang có; suy luận thống kê mô tả
độ bất định khi khái quát từ mẫu sang population. Một probability distribution
mô tả xác suất cho kết quả có thể xảy ra.

## D. Nền tảng toán học

Với `n` giá trị `x_i`, mean `x̄=Σx_i/n`; median là giá trị giữa sau khi sắp xếp.
Sample variance `s²=Σ(x_i−x̄)²/(n−1)` ước lượng độ phân tán của population;
standard deviation `s=√s²` dùng cùng đơn vị dữ liệu. Chia `n−1` điều chỉnh việc
mean đã được ước lượng từ cùng mẫu.

**Ví dụ:** sample `[2,4,6]` có mean `4`; sample variance là
`((−2)^2+0²+2²)/(3−1)=4`, standard deviation `2`.

Conditional probability `P(A|B)=P(A∩B)/P(B)` khi `P(B)>0`. Bayes đảo điều kiện:
`P(A|B)=P(B|A)P(A)/P(B)`. Ví dụ bệnh có prevalence 1%; test sensitivity 90%,
false-positive rate 5%. Trong 10,000 người, khoảng 90 positive thật và 495
false positive; xác suất mắc bệnh khi test dương là `90/(90+495)≈15.4%`, không
phải 90%. Base rate quan trọng.

Random variable gán số cho kết quả ngẫu nhiên. Bernoulli biểu diễn nhãn 0/1;
Normal liên tục, Poisson đếm sự kiện. PDF là mật độ, không phải xác suất tại
một điểm; diện tích dưới đoạn là xác suất. Sampling distribution mô tả thống kê
qua các mẫu lặp lại.

Một 95% confidence interval theo phương pháp lặp mẫu sẽ chứa tham số population
trong khoảng 95% các interval tạo theo cùng thủ tục. Nó không có nghĩa là sau
khi quan sát đúng interval, tham số cố định có 95% xác suất nằm trong đó.
Hypothesis test so sánh dữ liệu với null model; p-value là xác suất dữ liệu ít
nhất cực đoan như quan sát nếu null đúng, không phải xác suất null đúng.

## E. Triển khai bằng Python

```python
import numpy as np

sample = np.array([2.0, 4.0, 6.0])
print(sample.mean(), np.median(sample))  # 4.0 4.0
print(sample.var(ddof=1), sample.std(ddof=1))  # 4.0 2.0
```

`ddof=1` yêu cầu sample variance. Với mô hình xác suất Normal trong SciPy,
`scipy.stats.norm.cdf` trả cumulative probability đến ngưỡng.

## F. Tự cài đặt và dùng thư viện

Mô phỏng bootstrap giúp thấy interval biến động; SciPy/Statsmodels có distribution
và inference đã được kiểm chứng. Nêu phương pháp trước khi báo con số.

## G. Ví dụ thực tế

Notebook lấy nhiều bootstrap samples từ danh sách nhỏ, tính mean mỗi lần và vẽ
phân phối sampling. Đây là minh họa biến động, không phải kết luận nghiên cứu.

## H. Lỗi thường gặp

- Nhầm standard deviation với standard error của mean.
- Báo p-value như xác suất giả thuyết null đúng.
- Dùng mean cho phân phối có outlier nặng mà không xem median/quantile.
- Bỏ qua base rate khi giải thích positive test.
- Thử nhiều giả thuyết rồi chỉ báo kết quả thuận lợi.

## I. Bài tập

Chọn ba cấp độ tại `exercises/exercises.md`.

## J. Lời giải

Lời giải số học và reasoning tại `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Vì sao sample variance chia `n−1`?
2. Test dương trong ví dụ Bayes có nghĩa là xác suất bệnh 90% không?
3. p-value điều kiện trên giả định nào?

## L. Đọc thêm

- [SciPy statistics](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [OpenIntro Statistics](https://www.openintro.org/book/os/)

## Phân phối xác suất và thống kê mô tả

Random variable (biến ngẫu nhiên) gán một con số cho mỗi kết quả ngẫu nhiên.
Probability mass function (PMF, hàm khối xác suất) gán xác suất cho từng giá
trị rời rạc và tổng các xác suất bằng 1. Probability density function (PDF,
hàm mật độ xác suất) dùng cho biến liên tục; xác suất là diện tích trên một
khoảng chứ không phải chiều cao tại một điểm. Cumulative distribution function
(CDF, hàm phân phối tích lũy) là `F(x)=P(X≤x)` cho cả hai loại biến.

Expected value (kỳ vọng) là trung bình dài hạn có trọng số:
`E[X]=Σ x p(x)` cho biến rời rạc và `∫x f(x)dx` cho biến liên tục. Variance
(phương sai) là `E[(X−E[X])²]`; standard deviation (độ lệch chuẩn) là căn bậc
hai phương sai và có cùng đơn vị với dữ liệu. Khi dùng mẫu độc lập để ước lượng
phương sai population, mẫu thường chia cho `n−1`.

| Phân phối | Miền giá trị và tham số | Kỳ vọng | Phương sai | Ví dụ thường gặp |
|---|---|---:|---:|---|
| Bernoulli | `{0,1}`; xác suất thành công `p` | `p` | `p(1−p)` | Một kết quả có/không |
| Binomial | `k=0…n`; `n` lần thử, xác suất `p` | `np` | `np(1−p)` | Số lần thành công qua số phép thử cố định |
| Poisson | `k=0,1,…`; rate `λ` mỗi khoảng | `λ` | `λ` | Số sự kiện trong khoảng thời gian |
| Uniform | `[a,b]` | `(a+b)/2` | `(b−a)²/12` | Mật độ đều trên đoạn hữu hạn |
| Normal | mọi số thực; mean `μ`, SD `σ` | `μ` | `σ²` | Nhiễu đo lường và xấp xỉ sampling |
| Exponential | `x≥0`; rate `λ` | `1/λ` | `1/λ²` | Thời gian chờ giữa các sự kiện Poisson |

Đây là các mô hình chứ không phải nhãn gắn máy móc. Binomial giả định số lần
thử cố định, độc lập và cùng xác suất thành công. Poisson giả định một quá trình
đếm phù hợp và rate ổn định trong khoảng. Kiểm tra miền giá trị và giả định so
với cách dữ liệu thực sự được thu thập.

Thống kê mô tả tóm tắt dataset; nó chưa suy luận một sự thật population. Mean và
median mô tả vị trí trung tâm; mode là giá trị xuất hiện thường nhất; percentile
và quartile mô tả thứ hạng. `IQR=Q3−Q1` bao phủ nửa giữa. Covariance
`cov(X,Y)=E[(X−μx)(Y−μy)]` ghi mức biến thiên tuyến tính chung theo đơn vị tích.
Correlation (tương quan) chia covariance cho hai độ lệch chuẩn nên nằm trong
`[−1,1]` và không có đơn vị; correlation không chứng minh quan hệ nhân quả.

Ví dụ xét nghiệm: trong 10.000 người, prevalence 2% cho 200 người mắc bệnh.
Sensitivity 90% tạo 180 true positive. Trong 9.800 người không bệnh, false
positive rate 10% tạo 980 false positive. Vậy
`P(bệnh|test dương)=180/(180+980)=0.155`. Kết quả dương tăng nguy cơ từ 2% lên
khoảng 15.5%, chứ không phải 90%; mẫu số có cả false positive.

## Mô phỏng có thể lặp lại

```python
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(17)
trials = rng.binomial(n=5, p=0.2, size=100_000)
assert abs(trials.mean() - 1.0) < 0.03
assert abs(trials.var() - 0.8) < 0.04
normal_sample = rng.normal(loc=10, scale=2, size=50_000)
empirical = np.mean(normal_sample <= 12)
theoretical = norm.cdf(12, loc=10, scale=2)
assert abs(empirical - theoretical) < 0.015
print(round(trials.mean(), 3), round(empirical, 3), round(theoretical, 3))
```

Với Poisson count, dùng `rng.poisson(lam=3, size=...)` và xem empirical mean
tiến gần 3 khi cỡ mẫu tăng. Để kiểm tra CDF, so tỷ lệ sample nhỏ hơn hoặc bằng
mốc với `scipy.stats.cdf`. Kết quả ngẫu nhiên dao động, nên đặt seed và tolerance
hợp lý thay vì đòi output chính xác tuyệt đối.

