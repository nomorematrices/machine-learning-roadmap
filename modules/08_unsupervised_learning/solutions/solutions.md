# Lời giải có giải thích · Module 08

## Bài học 1 · Clustering và giảm chiều

### 08.1-B1

Mỗi khách hàng có một nhãn là exclusive/hard clustering. Membership strengths
trên nhiều sở thích là soft/overlapping; chuẩn hóa phụ thuộc model và không nhất
thiết có nghĩa causal affinity.

### 08.1-B2

Cosine distance so hướng, phù hợp khi magnitude không nên chi phối, như một số
vector text. Euclidean đo độ dài đường thẳng và nhạy đơn vị; scale tọa độ nếu
muốn mỗi feature đóng góp tương đương. Manhattan cộng trị tuyệt đối sai khác,
có thể hợp geometry theo trục. Metric là một giả định modeling.

### 08.1-B3

Silhouette so độ cohesion trong cụm với cụm thay thế gần nhất theo distance đã
chọn. Điểm cao hơn thể hiện separation tốt hơn với geometry đó, không chứng minh
ý nghĩa nghiệp vụ. Cụm cong có thể thấp dưới Euclidean; kiểm tra stability,
diễn giải domain và hành động downstream.

### 08.1-I1

Cả hai linkage trước tiên gộp A-B và C-D ở khoảng cách 1. Lần gộp tiếp theo nối
`{A,B}` với `{C,D}`; mọi khoảng cách chéo bằng 5 nên single và complete đều cho
5 trong input này. Tổng quát, single lấy min, complete lấy max khoảng cách chéo
nên có thể tạo cây khác nhau.

### 08.1-I2

Prior bằng nhau cho unnormalized weights .6 và .2; chia tổng .8 thành posterior
`.75,.25`. Hard assignment chọn component đầu và bỏ phần uncertainty của
component thứ hai.

### 08.1-A1

K-means hợp cụm compact, gần spherical, scale/density tương đương. Hierarchical
trả nhóm lồng nhau với linkage theo geometry. Gaussian mixture trả component
elliptical có xác suất theo giả định mixture. DBSCAN tìm vùng density nối và
noise nhưng nhạy epsilon/mật độ đổi. Scale có lý do, dùng internal score như
diagnostic, lặp seed/subsample xem stability, hỏi chuyên gia domain segment có
hữu ích không.

## Bài học 2 · K-means

### 08.2-B1

Squared distance đến tâm 1 là `[1,1,81]`, đến tâm 9 là `[81,49,1]`. Gán hai
điểm đầu vào tâm 1, điểm cuối tâm 9. Có thể đổi tên cluster ID mà không đổi
nghiệm.

### 08.2-B2

Centroid=`(1+3+5)/3=3`. Squared deviation là `4,0,4`, tổng within-cluster error
bằng 8.

### 08.2-B3

Inertia không tăng theo k vì thêm tâm không buộc assignment tốt nhất kém hơn; nó
thường giảm cơ học. Chọn k bằng stability/held-out check, silhouette có caveat
hình học và usefulness, không chọn inertia nhỏ nhất.

### 08.2-I1

Assignments `[0,0,1,1]`; mean vẫn `[1,9]`. Squared residual mỗi điểm bằng 1 nên
inertia=4. Distance sau update vẫn giữ assignment đó.

### 08.2-I2

Chạy nhiều initialization và lưu từng inertia, không chỉ score tốt nhất.
K-means++ rải tâm khởi đầu để giảm start kém. Nếu cụm rỗng, implementation có
thể khởi động lại tâm hoặc bảo vệ update theo policy khác nhau; ghi policy vì nó
có thể đổi kết quả. So assignment sau khi tính hoán vị ID.

### 08.2-A1

Fit scaler trên dữ liệu dùng tìm cụm, transform rồi fit KMeans; so assignment và
plot centroid raw với standardized. Nếu đổi nhiều, unit chi phối Euclidean
geometry. Standardize hợp lý khi thay đổi một standard deviation ở mỗi feature
nên có trọng số tương đương; nếu không, dùng domain scaling hoặc metric khác.

## Bài học 3 · PCA

### 08.3-B1

Column means `[1,2]`; hàng sau center `[-1,-2]`, `[0,0]`, `[1,2]`. Sample
covariance `Xc.T@Xc/(3−1)=[[1,2],[2,4]]`.

### 08.3-B2

Eigenvalues là 4 và 1 với eigenvectors `[1,0]`,`[0,1]`. Component đầu `[1,0]`,
variance ratio=`4/(4+1)=.8`.

### 08.3-B3

Singular values bình phương là 9 và 1, tổng 10. Ratio đầu=.9; cumulative sau cả
hai=1.0. Covariance eigenvalues cùng tỷ lệ vì chia cho n−1 triệt tiêu.

### 08.3-I1

Cả hai vector có norm 1. `[1,0]` cho `v.T@C@v=2`; `[0,1]` cho 1. Hướng đầu
tối đa variance giữa hai lựa chọn và là leading eigenvector.

### 08.3-I2

Centered matrix rank one vì cột hai bằng hai lần cột một. Một component giải
thích gần 100% sample variance; reconstruction trả các điểm gốc với sai số dấu
phẩy động, MSE gần 0.

### 08.3-A1

Đặt StandardScaler và PCA trong model Pipeline; CV trên train, test chỉ transform
bằng pipeline đã fit. Fit PCA trước split làm lộ phân phối feature test dù không
có label. Chọn số component bằng CV/validation train, báo riêng variance ratio
và supervised score vì variance giữ lại không phải predictive value.
