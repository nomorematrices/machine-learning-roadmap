# Đáp án có giải thích · Bài thi module

Hãy làm đề tương ứng trước. Chấp nhận cách viết khác nếu kết quả và reasoning
đúng.

## Module 00

1. AI là mục tiêu năng lực rộng; ML học ánh xạ từ dữ liệu; deep learning là ML
   dùng mạng nhiều tầng. Ví dụ: AI hỗ trợ lọc thư; ML fit spam classifier từ
   email gắn nhãn; DL có thể học biểu diễn trực tiếp từ text.
2. Đây là supervised regression. Target là nhu cầu tương lai; feature có thể là
   demand gần đây đã biết tại thời điểm phát dự báo.
3. Chia dữ liệu → fit preprocessing trên train → train/tune → test một lần →
   deploy → monitor. Monitor cần lặp lại vì data/outcome có thể shift.
4. ML engineering tập trung data/model training/inference đáng tin; AI
   engineering thường tích hợp năng lực model vào product. Phạm vi có thể chồng
   lấp.
5. Một test set có thể không đại diện tương lai, hoặc deployment có thể gặp data
   drift, feedback loop hay người dùng khác.

## Module 01

1. Set giữ phần tử duy nhất; list giữ thứ tự và lặp; tuple bất biến có thứ tự;
   dict ánh xạ key sang value.
2. ```python
   def safe_mean(values):
       if not values:
           raise ValueError("values must not be empty")
       return sum(values) / len(values)
   ```
3. `[name for name, score in scores.items() if score >= 6]`; nếu input là
   `{"An": 8, "Binh": 5}` kết quả là `["An"]`.
4. Parameter là tên input trong định nghĩa hàm; argument là giá trị truyền khi
   gọi; `return` gửi kết quả về caller.
5. Mở file bằng `with open(path, encoding="utf-8") as f:` để luôn đóng; bắt
   `FileNotFoundError` nếu file có thể vắng và báo path/lý do.

## Module 02

1. `ndim=2`, `shape=(2,3)`, `size=6`: ndim đếm trục, shape ghi độ dài từng trục.
2. Dot=`1×3+2×4=11`, scalar, shape `()`. Nếu dùng matrix nhân vector thì kết
   quả phụ thuộc ma trận; không đổi phép dot thành vector tùy ý.
3. `f'(w)=2(w−3)`, tại w=1 là −4. Cập nhật `1−.1×(−4)=1.4`.
4. `Av=λv` với v khác 0; eigenvector cho hướng bất biến khi A biến đổi. PCA dùng
   eigenvectors covariance (hoặc singular vectors của centered data) làm hướng
   variance.
5. Determinant 0 nghĩa matrix singular, các cột phụ thuộc tuyến tính nên mapping
   không khả nghịch và inverse không tồn tại.

## Module 03

1. Mean=4, median=3, range=6. Mean chịu ảnh hưởng giá trị lớn hơn median.
2. True positive=`200×.9=180`; false positive=`9800×.1=980`; posterior
   `180/(180+980)=180/1160≈.155`. Sensitivity .9 không phải xác suất bệnh sau
   test dương.
3. Binomial mean=`np=1`; variance=`np(1−p)=.8`.
4. Nếu lặp lấy mẫu và dựng interval bằng đúng phương pháp/giả định, khoảng 95%
   các interval sẽ chứa fixed population parameter. Không có nghĩa interval đã
   quan sát chứa parameter với xác suất 95% theo diễn giải frequentist.
5. p-value không phải xác suất null đúng, không đo độ lớn/ý nghĩa thực tế, và
   không chứng minh nhân quả.

## Module 04

1. JSON thể hiện nested object/list trực tiếp; CSV hợp bảng phẳng; Parquet hợp
   bảng typed/columnar dung lượng lớn.
2. `SELECT device_id, value FROM readings WHERE value IS NOT NULL ORDER BY timestamp;`
3. Kiểm tra header/kiểu cột và parse timestamp; thêm uniqueness key, range,
   null rate, row count.
4. Timeout giới hạn thời gian chờ request; status bắt HTTP failure; schema check
   bắt field thiếu hoặc response đổi cấu trúc.
5. Giữ raw string, parse số hợp lệ; ô rỗng biểu diễn missing; chuỗi số sai thành
   parse-error riêng cùng row ID. Không đổi cả hai thành 0.

## Module 05

1. Size=`8×3=24`; `x[:,1]` shape `(8,)`.
2. Mean theo `axis=0` shape `(3,)`, broadcast qua hàng để trừ mean tương ứng mỗi
   feature.
3. `loc` chọn theo label; `iloc` theo vị trí số; boolean filter giữ hàng thỏa
   điều kiện.
4. `frame.groupby("group")["value"].mean()`.
5. Histogram thể hiện dạng phân phối/đuôi biến lệch; scatterplot thể hiện quan
   hệ giữa hai biến số, phi tuyến, cụm và outlier.

## Module 06

1. Train ước lượng parameter; validation chọn model/hyperparameter/threshold; test
   ước lượng generalization cuối khi lựa chọn đã khóa.
2. Chia trước; fit scaler trong Pipeline trên training fold. Fit toàn bộ data
   làm lộ phân phối validation/test.
3. Min-max `(x−min)/(max−min)`; standardization `(x−mean)/sd`. Học thống kê từ
   train.
4. Có khả năng overfit/variance cao. Thử regularization, model/feature đơn giản,
   thêm dữ liệu đại diện, early stopping theo validation.
5. Mỗi CV fold fit preprocessing trên subset train rồi transform held-out fold;
   thống kê validation không chảy vào phép biến đổi.

## Module 07

1. Slope=`(5−1)/(2−0)=2`, intercept=1; `ŷ=1+2x`, residual đều 0, MSE=0.
2. Threshold .5 dự đoán positive; .8 dự đoán negative. Tăng threshold thường giảm
   recall, có thể tăng precision; chọn trên validation theo chi phí.
3. KNN dựa khoảng cách nên feature đơn vị lớn có thể lấn át. Scale trong training
   Pipeline.
4. Ridge dùng L2, thường co hệ số; Lasso dùng L1 và có thể tạo coefficient đúng
   bằng 0.
5. SVM phụ thuộc representation/scale; tree đơn có thể overfit; boosting cần
   tuning kỹ. So trong CV cùng split/metric, chọn trên validation rồi test một
   lần.

## Module 08

1. Distance tới tâm 1 là 1,1,9; tới tâm 9 là 9,7,1. Hai điểm đầu vào tâm 1,
   điểm cuối vào tâm 9.
2. Centroid=3; squared deviation=4,0,4 nên tổng=8.
3. Feature scale lớn chi phối Euclidean distance. Scaling đổi geometry, cần
   phản ánh liệu mỗi đơn vị/độ lệch chuẩn có ý nghĩa ngang nhau không.
4. Variance có thể là noise hoặc scale nuisance. PCA tối ưu variance đầu vào,
   không tối ưu khả năng dự đoán target.
5. Silhouette đo geometry theo một metric, không đo actionability, stability,
   chi phí hay diễn giải domain.

## Module 09

1. N=100; accuracy=.96; precision=.8; recall=.8; F1=.8.
2. Model bỏ lỡ mọi positive. Xem recall/precision, confusion matrix, PR curve/AP
   và cost tại threshold được chọn có lý do.
3. K-fold fit k model và lần lượt giữ nhiều fold; LOOCV fit n lần, tốn kém và
   estimate có thể variance cao.
4. MAE=`(|1|+|−1|+|3|)/3=5/3`; MSE=`(1+1+9)/3=11/3`. Squared loss làm lỗi 3
   đóng góp 9.
5. Tuning lặp thích nghi với kết quả test; test không còn là bằng chứng độc lập,
   final score bị optimistic.

## Module 10

1. `W=(10,4)`, bias `(4,)`, output `X@W+b` shape `(32,4)`.
2. BCE=`−ln(.8)≈.223`; p tiến tới 1 với y=1 thì loss tiến tới 0.
3. `floor((28−3)/1)+1=26`, output không gian 26×26.
4. Q/K tính pairwise similarity; V mang content. Với batch B và H head, score
   shape `(B,H,T,T)`; scale theo `sqrt(d_k)` trước softmax.
5. Vanishing có thể do đạo hàm <1 nhân lặp; gated/residual path giúp. Exploding
   có thể do đạo hàm >1 lặp; gradient clipping/initialization ổn định giúp.

## Module 11

1. Một whitespace tokenization toy cho `[models, learn, from, data]`; nó xử lý
   punctuation, contractions và morphology kém.
2. Stemming cắt hậu tố heuristic và có thể tạo nonword; lemmatization dùng từ
   vựng/morphology, ví dụ `studies → study`.
3. Mỗi feature đóng góp .5 dù vào trước hay sau nên Shapley value=.5.
4. Autoencoder: encoder nén, decoder tái tạo. GAN: generator tạo mẫu,
   discriminator phân biệt mẫu tạo với dữ liệu thật.
5. Target=`2+.9×3=4.7`; update=`1+.5×(4.7−1)=2.85`. Target gồm reward đã nhận
   và discounted future value ước lượng cao nhất.
