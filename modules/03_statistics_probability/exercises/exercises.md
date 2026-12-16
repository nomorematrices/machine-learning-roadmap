# Bài tập Module 03 · Tự làm trước khi mở lời giải

Chỉ cần máy tính hoặc Python để kiểm tra; hãy ghi giả định và bước tính. Lời giải
đầy đủ reasoning nằm tại `../solutions/solutions.md`.

## Bài học 1 · Xác suất và thống kê mô tả

### Cơ bản

**03.1-B1 · Vị trí trung tâm và độ phân tán**

- Bối cảnh: Tóm tắt số phút học mỗi ngày.
- Đầu vào: `[2,2,4,8]`.
- Yêu cầu: Tính mean, median, mode, range và population variance.
- Tiêu chí: Ghi deviation trước khi bình phương.
- Gợi ý: Mean=4; mô tả population thì chia variance cho 4.

**03.1-B2 · Xác suất có điều kiện và Bayes**

- Bối cảnh: Xét nghiệm một bệnh ít gặp.
- Đầu vào: Prevalence .02, sensitivity .9, false-positive rate .1.
- Yêu cầu: Tính `P(bệnh|test dương)` bằng bảng 10,000 người.
- Tiêu chí: Phân biệt sensitivity với posterior probability.
- Gợi ý: Chia true positive cho tất cả test dương.

**03.1-B3 · Phân phối rời rạc**

- Bối cảnh: Năm lần thử độc lập, mỗi lần thành công xác suất .2.
- Đầu vào: `X~Binomial(n=5,p=.2)`.
- Yêu cầu: Tính `P(X=0)`, `E[X]`, `Var(X)`.
- Tiêu chí: Ghi support và công thức binomial.
- Gợi ý: `P(X=0)=(1−p)^n`.

### Trung cấp

**03.1-I1 · PMF, PDF, CDF**

- Bối cảnh: So count với phép đo liên tục.
- Đầu vào: `X~Poisson(λ=3)`, `Z~Uniform(0,2)`.
- Yêu cầu: Ghi support/type hàm xác suất, tính `P(X=0)` và `P(Z<=1)`.
- Tiêu chí: PDF height không phải probability tại một điểm.
- Gợi ý: Uniform có mật độ hằng trên đoạn.

**03.1-I2 · Mô phỏng có seed**

- Bối cảnh: Kiểm tra moments binomial bằng thực nghiệm.
- Đầu vào: 100,000 mẫu từ Binomial(5,.2), seed cố định.
- Yêu cầu: Tính empirical mean/variance và so với 1/.8.
- Tiêu chí: Dùng tolerance, không đòi equality tuyệt đối.
- Gợi ý: Sai số trung bình giảm khi cỡ mẫu tăng.

### Nâng cao

**03.1-A1 · Chọn mô hình count hoặc waiting time**

- Bối cảnh: Dịch vụ ghi số request mỗi giờ và thời gian giữa arrivals.
- Đầu vào: Count trung bình 3/giờ; waiting time lệch phải.
- Yêu cầu: Nêu khi nào Poisson/exponential phù hợp, giả định và diagnostic.
- Tiêu chí: Bàn rate ổn định, độc lập và overdispersion.
- Gợi ý: Rate đổi có thể làm count biến động hơn Poisson.

## Bài học 2 · Sampling và suy luận

### Cơ bản

**03.2-B1 · Population và sample**

- Bối cảnh: Ước lượng tuổi thọ pin từ thiết bị kiểm tra.
- Đầu vào: Lấy 50 thiết bị từ lô 20,000.
- Yêu cầu: Xác định population, sample, parameter, statistic và một sampling bias.
- Tiêu chí: Parameter cố định chưa biết; statistic phụ thuộc sample.
- Gợi ý: Kết luận cần đại diện cho nhóm thiết bị nào?

**03.2-B2 · Standard error và khoảng tin cậy**

- Bối cảnh: Ước lượng mean delivery time từ quan sát độc lập.
- Đầu vào: `n=100`, mean=12 phút, sample SD=4 phút.
- Yêu cầu: Tính SE và xấp xỉ CI 95% với multiplier 1.96.
- Tiêu chí: Nêu giả định độc lập/đại diện.
- Gợi ý: `SE=s/sqrt(n)`.

**03.2-B3 · Hypothesis và p-value**

- Bối cảnh: So response time trước/sau thay đổi hệ thống.
- Đầu vào: Kiểm định hai phía báo `p=.03`.
- Yêu cầu: Viết null hypothesis phù hợp, giải thích p-value bằng lời.
- Tiêu chí: Không nói có 97% xác suất thay đổi hiệu quả.
- Gợi ý: Xác suất được tính có điều kiện theo null và giả định kiểm định.

### Trung cấp

**03.2-I1 · Bootstrap median**

- Bối cảnh: Sample lệch phải khiến interval Normal đáng nghi.
- Đầu vào: `[1,2,2,3,10]`.
- Yêu cầu: Mô tả percentile-bootstrap interval có seed và điều resampling không
  thể khắc phục.
- Tiêu chí: Lấy mẫu lại hàng có hoàn lại rồi tính median.
- Gợi ý: Interval dựa trên empirical sample có tính đại diện hay không.

**03.2-I2 · Giả định test và effect size**

- Bối cảnh: So hai nhóm điều trị độc lập.
- Đầu vào: Cỡ nhóm 12 và 15, kết quả lệch phải, variance khác nhau.
- Yêu cầu: Đề xuất test/interval hoặc phương án robust; nêu thứ cần báo ngoài
  p-value.
- Tiêu chí: Bàn independence, effect size, uncertainty, multiple comparisons.
- Gợi ý: Welch xử lý unequal variance nhưng không sửa dependence/bias.

### Nâng cao

**03.2-A1 · Kế hoạch uncertainty theo thời gian**

- Bối cảnh: Ước lượng demand quý tới từ chuỗi mùa vụ.
- Đầu vào: Quan sát ngày có thứ tự, autocorrelation và structural change.
- Yêu cầu: Giải thích IID row bootstrap sai ở đâu; thiết kế block/time resampling
  và future holdout.
- Tiêu chí: Giữ local dependence, không dùng tương lai dự đoán quá khứ.
- Gợi ý: Resample block liên tiếp hoặc dùng rolling-origin evaluation.
