# Bài tập Module 08 · Tự làm trước khi mở lời giải

Dùng dữ liệu sinh/local và seed cố định. Cluster ID chỉ là tên tùy ý, không phải
nhãn có thứ tự. Lời giải giải thích ở `../solutions/solutions.md`.

## Bài học 1 · Clustering và giảm chiều

### Cơ bản

**08.1-B1 · Cụm cứng và chồng lấp**

- Bối cảnh: Khách hàng chỉ thuộc một phân khúc hoặc cùng quan tâm nhiều nhóm.
- Đầu vào: Một tác vụ gán đúng một nhãn; một tác vụ trả membership strength.
- Yêu cầu: Phân biệt exclusive/hard với overlapping/soft clustering và diễn giải.
- Tiêu chí: Membership không nhất thiết nhị phân.
- Gợi ý: Hỏi tổng membership có cần bằng 1 hay nhóm có thể cùng chồng lấp.

**08.1-B2 · Chọn distance metric**

- Bối cảnh: So hướng của vector text với vị trí địa lý.
- Đầu vào: Vector khác magnitude nhưng cùng hướng; tọa độ tính bằng km.
- Yêu cầu: Giải thích khi nào cosine, Euclidean, Manhattan hợp lý.
- Tiêu chí: Nêu giả định scale/hình học.
- Gợi ý: Euclidean thay đổi theo đơn vị và magnitude.

**08.1-B3 · Giới hạn cluster score**

- Bối cảnh: Hai cách phân cụm đạt silhouette .42 và .51.
- Đầu vào: Một dataset có nhóm cong, một có blob compact.
- Yêu cầu: Giải thích silhouette đo gì và vì sao score cao hơn chưa quyết định
  usefulness.
- Tiêu chí: Nhắc hình học metric và kiểm tra domain.
- Gợi ý: Internal score không biết hành động downstream.

### Trung cấp

**08.1-I1 · Hierarchical clustering**

- Bối cảnh: Analyst cần nhóm lồng nhau ở nhiều độ phân giải.
- Đầu vào: `d(A,B)=1`, `d(C,D)=1`, mọi khoảng cách chéo bằng 5.
- Yêu cầu: Thực hiện hai lần gộp đầu với single và complete linkage.
- Tiêu chí: Ghi cặp gộp và giải thích linkage lần hai.
- Gợi ý: Single lấy min, complete lấy max khoảng cách chéo.

**08.1-I2 · Membership xác suất**

- Bối cảnh: Điểm nằm giữa hai Gaussian component.
- Đầu vào: Likelihood .6 và .2, prior bằng nhau.
- Yêu cầu: Chuẩn hóa thành posterior membership và so với hard K-means.
- Tiêu chí: Xác suất tổng bằng 1.
- Gợi ý: Nhân likelihood với prior rồi chia evidence tổng.

### Nâng cao

**08.1-A1 · Chọn phương pháp clustering**

- Bối cảnh: Có spherical blob, nhóm lồng nhau và vùng density nối có noise.
- Đầu vào: K-means, hierarchical, Gaussian mixture hoặc DBSCAN.
- Yêu cầu: Chọn phương pháp theo hình học; nêu scale/metric, internal score,
  stability check, domain review.
- Tiêu chí: Không khẳng định algorithm tìm được nhóm “đúng tuyệt đối”.
- Gợi ý: Ghép inductive bias với dạng/density dự kiến.

## Bài học 2 · K-means

### Cơ bản

**08.2-B1 · Gán điểm**

- Bối cảnh: Gán số một chiều vào hai tâm.
- Đầu vào: Điểm `[0,2,10]`, centers `[1,9]`.
- Yêu cầu: Gán theo squared Euclidean distance.
- Tiêu chí: Cluster ID được phép đổi tên.
- Gợi ý: Bình phương giữ nguyên thứ tự nearest center.

**08.2-B2 · Cập nhật centroid**

- Bối cảnh: Một cụm có ba phép đo.
- Đầu vào: `[1,3,5]`.
- Yêu cầu: Tính centroid mean và tổng sai số bình phương trong cụm.
- Tiêu chí: Ghi deviation và tổng.
- Gợi ý: Mean tối thiểu hóa tổng squared distance.

**08.2-B3 · Inertia và số cụm k**

- Bối cảnh: Tăng k làm inertia thấp hơn.
- Đầu vào: Cùng dữ liệu fit k=2 và k=3.
- Yêu cầu: Giải thích xu hướng và nêu kiểm tra chọn k khác.
- Tiêu chí: Nhắc stability, silhouette caveat hoặc usefulness.
- Gợi ý: Nhiều tâm hơn có thể fit train sát hơn.

### Trung cấp

**08.2-I1 · Một vòng Lloyd đầy đủ**

- Bối cảnh: Tự tính một cập nhật K-means.
- Đầu vào: `X=[0,2,8,10]`, tâm đầu `[1,9]`.
- Yêu cầu: Gán, cập nhật mean và tính inertia mới.
- Tiêu chí: Ghi assignments và objective.
- Gợi ý: Tính lại khoảng cách sau update.

**08.2-I2 · Initialization và cụm rỗng**

- Bối cảnh: Random init đôi khi kẹt local solution hoặc tạo cluster rỗng.
- Đầu vào: Bốn điểm thành hai cặp rõ, k=2.
- Yêu cầu: So một random start với nhiều k-means++ start; giải thích xử lý cụm
  rỗng.
- Tiêu chí: Ghi seed và inertia từng lần chạy.
- Gợi ý: Initialization là một phần thí nghiệm.

### Nâng cao

**08.2-A1 · Scale và trực quan hóa**

- Bối cảnh: Một feature đo dollar, feature kia đo millimeter.
- Đầu vào: Bảng hai cụm seed cố định, đơn vị cố ý khác lớn.
- Yêu cầu: So K-means raw/standardized, plot và diễn giải liệu scale bằng nhau có
  ý nghĩa thực chất không.
- Tiêu chí: Fit scaler trên population phân tích hoặc train phù hợp; ghi seed.
- Gợi ý: Scaling đổi geometry, không chỉ cải thiện ổn định số.

## Bài học 3 · PCA

### Cơ bản

**08.3-B1 · Center và covariance**

- Bối cảnh: PCA hai feature.
- Đầu vào: `X=[[0,0],[1,2],[2,4]]`.
- Yêu cầu: Center cột và tính sample covariance.
- Tiêu chí: Sau center, mean bằng 0.
- Gợi ý: `C=Xc.T@Xc/(n−1)`.

**08.3-B2 · Eigenvector chính**

- Bối cảnh: Covariance matrix chéo.
- Đầu vào: `C=diag(4,1)`.
- Yêu cầu: Nêu eigenvector chính, eigenvalues và variance ratio thành phần đầu.
- Tiêu chí: Xếp component theo eigenvalue giảm dần.
- Gợi ý: Eigenvector của ma trận chéo nằm trên trục cơ sở.

**08.3-B3 · Explained variance**

- Bối cảnh: Singular values là [3,1].
- Đầu vào: Matrix đã center.
- Yêu cầu: Tính ratio thành phần đầu và cumulative ratio sau hai thành phần.
- Tiêu chí: Dùng bình phương singular values.
- Gợi ý: Covariance eigenvalues tỷ lệ sigma bình phương.

### Trung cấp

**08.3-I1 · Tối đa projected variance**

- Bối cảnh: Chọn vector đơn vị giữ variance lớn nhất.
- Đầu vào: `C=[[2,0],[0,1]]`.
- Yêu cầu: So variance theo v=[1,0] và [0,1], tìm hướng cực đại.
- Tiêu chí: Dùng `v.T@C@v`, xác nhận norm=1.
- Gợi ý: Ràng buộc là `v.T@v=1`.

**08.3-I2 · PCA và reconstruction**

- Bối cảnh: Nén điểm nằm trên đường thẳng.
- Đầu vào: `X=[[0,0],[1,2],[2,4],[3,6]]`.
- Yêu cầu: Fit một component, project, reconstruct, báo variance ratio và MSE.
- Tiêu chí: Reconstruction error gần sai số dấu phẩy động.
- Gợi ý: Centered matrix rank one.

### Nâng cao

**08.3-A1 · PCA là fitted transform**

- Bối cảnh: Giảm nhiều feature đã scale trước supervised model.
- Đầu vào: Split classification số có seed.
- Yêu cầu: So PCA trong Pipeline với PCA fit trước split; báo explained variance,
  CV/test score và lý do leakage.
- Tiêu chí: Chọn số component chỉ từ train validation.
- Gợi ý: PCA không dùng nhãn nhưng vẫn học phân phối feature test.
