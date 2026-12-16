# Lesson 2 · Sampling, estimates, and uncertainty

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_uncertainty](lesson_01_uncertainty.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** sampling distributions, standard error, confidence intervals, null hypotheses.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy bootstrap, SciPy quantiles, seeded resampling.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_03_uncertainty_drift](../../../extensions/financial_ml/lessons/lesson_03_uncertainty_drift.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Phân biệt đại lượng của population với sample estimate; định lượng biến thiên do lấy mẫu; lập và diễn giải bootstrap interval; giải thích ý nghĩa cũng như giới hạn của p-value.

## B. Kiến thức tiên quyết

Học bài xác suất/thống kê trước hoặc chứng minh được mình tính sample mean, variance và lấy mẫu ngẫu nhiên trong notebook.

## C. Trực giác

Một metric tính trên một sample chỉ là một estimate. Nếu lặp lại cùng quy trình lấy mẫu, estimate sẽ thay đổi. Confidence interval mô tả hành vi dài hạn của một thủ tục; bootstrap xấp xỉ biến thiên đó bằng cách lấy lại các ví dụ đã quan sát có hoàn lại. Không phương pháp nào sửa được sample thiên lệch hoặc population triển khai không phù hợp.

## D. Nền tảng toán học và phép suy ra

Với các quan sát IID có population variance `σ²`, sample mean có variance `σ²/n` và standard error `σ/√n`. Thường `σ` chưa biết nên dùng `s/√n`. Khi phân phối xấp xỉ chuẩn hoặc sample đủ lớn, khoảng 95% xấp xỉ là `x̄ ± 1.96 s/√n`.

**Ví dụ số:** `[2,4,6,8]` có mean `5`, sample standard deviation `s≈2.582`, standard error ước lượng `≈1.291`; khoảng xấp xỉ là `[2.47,7.53]`. Diễn giải coverage là về nhiều interval được tạo bằng cùng thủ tục, không phải xác suất hậu nghiệm 95% rằng tham số cố định nằm trong interval vừa tính.

Bootstrap mean interval được tính bằng cách lấy `n` dòng có hoàn lại, tính mean, lặp `B` lần rồi lấy quantile `α/2` và `1−α/2`. Cách này xấp xỉ sampling distribution nếu empirical sample đại diện tương đối tốt cho population đích. Với dữ liệu thời gian, lấy dòng độc lập phá vỡ phụ thuộc; phần mở rộng tài chính dùng block resampling.

Hypothesis test bắt đầu với null model `H₀`, chọn statistic, rồi tính xác suất dưới `H₀` để quan sát kết quả cực đoan ít nhất như dữ liệu. P-value nhỏ có thể là bằng chứng chống lại `H₀`; nó không phải `P(H₀ | data)` và không đo effect size hay ý nghĩa thực tế.

## E. Triển khai NumPy/SciPy

```python
import numpy as np
from scipy.stats import norm

sample = np.array([2.0, 4.0, 6.0, 8.0])
standard_error = sample.std(ddof=1) / np.sqrt(sample.size)
interval = sample.mean() + np.array([-1, 1]) * norm.ppf(0.975) * standard_error
print(np.round(interval, 2))  # xấp xỉ [2.47 7.53]

rng = np.random.default_rng(42)
bootstrap_means = np.array(
    [rng.choice(sample, size=sample.size, replace=True).mean() for _ in range(2_000)]
)
print(np.round(np.quantile(bootstrap_means, [0.025, 0.975]), 2))
```

## F. So sánh với thư viện

SciPy cung cấp distribution quantiles; Statsmodels cung cấp các kiểm định và interval phổ biến. Trước khi áp dụng thủ tục phức tạp, hãy so sánh kết quả thư viện với công thức minh bạch trên ví dụ nhỏ.

## G. Diễn giải

Interval giải tích dựa trên giả định lấy mẫu; bootstrap phản ánh biến thiên khi resample các dòng quan sát. Nếu hai kết quả khác nhiều, cần kiểm tra sample size, skew, outlier và cách lấy mẫu.

## H. Lỗi thường gặp

- Nhầm standard deviation với standard error.
- Nói confidence interval 95% có nghĩa tham số cố định có 95% xác suất nằm bên trong.
- Xem p-value như xác suất null hypothesis đúng.
- Lấy mẫu lại từng dòng độc lập dù quan sát phụ thuộc theo thời gian.
- Coi interval hẹp là bằng chứng sample không bị selection bias hay lỗi đo lường.

## I. Bài tập

Làm bài inference trong `../exercises/exercises.md`.

## J. Lời giải

Lời giải nằm trong `../solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Sample size tăng gấp bốn thì điều gì xảy ra nếu lấy mẫu IID?
2. Giả định nào giúp bootstrap interval có ích?
3. P-value mô tả xác suất nào?

## L. Đọc thêm

- [SciPy statistics](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [OpenIntro Statistics](https://www.openintro.org/book/os/)

## Sampling và suy luận: đại lượng nào biến thiên?

Population là toàn bộ nhóm mà câu hỏi muốn mô tả; sample là tập quan sát được.
Parameter như population mean `μ` cố định nhưng chưa biết; statistic như sample
mean `x̄` thay đổi khi lấy sample khác. Lấy mẫu ngẫu nhiên tạo mô hình xác suất
cho biến thiên đó. Convenience/volunteer sample vẫn có thể thiên lệch dù rất
lớn; tăng cỡ mẫu giảm sampling noise nhưng không tự sửa selection bias.

Một số cách lấy mẫu:

- Simple random sampling chọn mỗi đơn vị với xác suất đã biết; cần sampling frame
  đầy đủ.
- Stratified sampling chia thành strata rồi lấy mẫu trong từng nhóm; bảo đảm
  đại diện nhóm hiếm tốt hơn nếu dùng trọng số đúng.
- Cluster sampling chọn cụm như trường/cửa hàng rồi khảo sát đơn vị trong cụm;
  rẻ hơn nhưng quan sát cùng cụm thường tương quan.
- Systematic sampling chọn mỗi phần tử thứ `k` sau điểm bắt đầu; chu kỳ trong
  danh sách có thể gây bias.
- Convenience sampling chọn người dễ tiếp cận; nhanh nhưng thường khó suy rộng.

Sampling distribution là phân phối của statistic qua các lần sample lặp lại.
Với quan sát IID, phương sai hữu hạn `σ²`, sample mean có standard error
`σ/√n`. Central Limit Theorem cho xấp xỉ Normal của sampling distribution sau
chuẩn hóa dưới điều kiện phù hợp; dữ liệu lệch/heavy-tail có thể cần sample lớn.
Bootstrap xấp xỉ sampling variability bằng lấy mẫu có hoàn lại từ sample đã có,
nhưng không thể sửa sample không đại diện.

### Ví dụ confidence interval

Giả sử có 100 quan sát độc lập, sample mean 12 và sample SD 4. Ước lượng
`SE=4/√100=.4`. Dùng multiplier gần đúng 1.96 cho
`12±1.96×.4=[11.216,12.784]`. Khoảng này dựa trên sample đại diện, độc lập và
xấp xỉ phân phối phù hợp. Khi population SD chưa biết và n nhỏ, dùng critical
value t với `n−1` bậc tự do.

Thủ tục confidence interval có coverage dài hạn 95% nếu lặp lại dưới đúng giả
định. Sau khi đã thấy một interval, tham số frequentist là cố định; không nói
tham số có 95% xác suất nằm trong chính interval này. Bayesian credible interval
có diễn giải khác và cần prior.

### Hypothesis testing và p-value

Viết null `H₀` và alternative trước khi xem kết quả, chọn statistic và sampling
model dưới H₀. P-value là xác suất quan sát statistic cực đoan ít nhất như kết
quả nhận được, với điều kiện H₀ cùng giả định model đúng. P-value nhỏ báo dữ
liệu không tương thích với H₀; không phải `P(H₀ đúng)`, ý nghĩa thực tế hay xác
suất kết quả lặp lại.

Ví dụ so mean hai nhóm với `H₀: μ_A=μ_B`. `p=.03` nghĩa là nếu hai mean bằng
nhau và giả định test đúng, kết quả cực đoan như vậy xảy ra khoảng 3% số lần.
Không có nghĩa treatment có 97% cơ hội hiệu quả. Báo effect size và interval,
điều chỉnh multiple testing, phân biệt statistical với practical significance.

### Mô phỏng sampling uncertainty

```python
import numpy as np

rng = np.random.default_rng(23)
population = rng.exponential(scale=2.0, size=200_000)
means = np.array([
    rng.choice(population, size=100, replace=True).mean()
    for _ in range(2_000)
])
print(round(means.mean(), 2), round(means.std(ddof=1), 2))
assert abs(means.mean() - 2.0) < 0.12
```

Độ lệch chuẩn của bootstrap means ước lượng standard error dưới empirical
population. Tăng cỡ mỗi sample lên 400 sẽ làm phân phối mean hẹp gần hệ số
`sqrt(4)=2` nếu giả định IID hợp lý. So histogram để thấy hội tụ và phần lệch
còn lại.

Bootstrap interval hữu ích khi statistic khó có công thức giải tích, nhưng đơn
vị resampling phải khớp thiết kế: data có cluster cần resample cluster; time
series cần block giữ phụ thuộc, không xáo hàng ngẫu nhiên.
