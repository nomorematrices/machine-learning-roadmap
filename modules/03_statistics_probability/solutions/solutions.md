# Lời giải có giải thích · Module 03

Ghi rõ giả định; suy luận thống kê không bù được cho cách lấy mẫu thiên lệch.

## Bài học 1 · Xác suất và thống kê mô tả

### 03.1-B1

Mean=`16/4=4`; sau sắp xếp, median=`(2+4)/2=3`; mode=2; range=`8−2=6`.
Độ lệch khỏi mean là `[-2,-2,0,4]`; bình phương cộng `4+4+0+16=24`, nên
population variance=`24/4=6`.

### 03.1-B2

Trong 10,000 người, 200 mắc và 9,800 không mắc. True positive=`200×.9=180`;
false positive=`9,800×.1=980`. Vậy posterior=`180/(180+980)≈.155`. Sensitivity
là `P(+|bệnh)=.9`, không phải `P(bệnh|+)`.

### 03.1-B3

Support là 0 tới 5. `P(X=0)=C(5,0)(.2)^0(.8)^5=.32768`. Mean=`np=1`;
variance=`np(1−p)=.8`.

### 03.1-I1

Poisson X rời rạc với PMF `P(X=k)=exp(−3)3^k/k!`; do đó
`P(X=0)=exp(−3)≈.0498`. Uniform Z liên tục trên [0,2], density=1/2, CDF=z/2
trong đoạn này; `P(Z<=1)=.5`. PDF có đơn vị và không phải xác suất tại một điểm.

### 03.1-I2

```python
import numpy as np

rng = np.random.default_rng(42)
draws = rng.binomial(5, .2, size=100_000)
print(draws.mean(), draws.var())
```

Moments lý thuyết là 1 và .8. Estimate mẫu dao động quanh giá trị đó; seed làm
minh họa lặp lại được, tolerance chấp nhận biến thiên hữu hạn. Không đòi bằng
chính xác vì sample ngẫu nhiên hữu hạn.

### 03.1-A1

Homogeneous Poisson process giả định increments độc lập và rate ổn định; count
mỗi giờ theo Poisson(λ=3), inter-arrival time theo Exponential(rate=3/giờ).
Kiểm tra count qua các giờ tương đương, variance so mean và rate theo thời gian.
Overdispersion hoặc rate đổi có thể do seasonality/burst/mixture thay vì một
process rate cố định.

## Bài học 2 · Sampling và suy luận

### 03.2-B1

Population là toàn bộ 20,000 thiết bị; sample là 50 thiết bị thử; parameter là
mean tuổi thọ thật của lô; statistic là sample mean. Chọn thiết bị chỉ từ một
ca hoặc batch dễ test gây bias selection.

### 03.2-B2

`SE=4/sqrt(100)=.4` phút. CI xấp xỉ là
`12±1.96×.4=[11.216,12.784]` phút. Cần sample đại diện và độc lập; nếu sample
nhỏ, dùng t critical value và xem phân phối.

### 03.2-B3

Null phù hợp: mean trước bằng mean sau (hoặc mean paired change=0 nếu đo cặp).
`p=.03` nghĩa là nếu H0 và giả định test đúng, xác suất statistic cực đoan như
hoặc hơn quan sát là .03. Đây không phải xác suất H0 đúng hay thay đổi có lợi.

### 03.2-I1

```python
import numpy as np

values = np.array([1, 2, 2, 3, 10])
rng = np.random.default_rng(42)
boot = np.median(rng.choice(values, size=(10_000, 5), replace=True), axis=1)
interval = np.percentile(boot, [2.5, 97.5])
print(interval)  # với percentile method mặc định: [1., 10.]
```

Interval rộng vì n=5 rất nhỏ. Resampling phản ánh biến thiên của empirical
sample nhưng không khôi phục nhóm population chưa quan sát và không loại được
selection bias.

### 03.2-I2

Báo effect-size và interval, không chỉ p-value. Welch two-sample test chịu được
variance khác nhau dưới điều kiện sample độc lập và mean inference phù hợp; với
n khoảng 12 và dữ liệu lệch, kết luận có thể mong manh. Cân nhắc bootstrap đã
lập kế hoạch hoặc phương pháp robust, giữ study design, báo sensitivity. Nếu thử
nhiều outcome thì điều chỉnh/control multiple comparisons.

### 03.2-A1

Resample từng ngày độc lập phá serial dependence và seasonality. Giữ đoạn mới
nhất liên tiếp làm future holdout. Ước lượng uncertainty bằng contiguous blocks
dài đủ giữ scale dependence hoặc rolling-origin forecast; mọi transform/model
chỉ dùng quan sát có sẵn trước origin. Structural change có thể làm interval lịch
sử đánh giá thấp uncertainty tương lai, vì vậy báo sensitivity theo regime.
