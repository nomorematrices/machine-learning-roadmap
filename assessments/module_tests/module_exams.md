# Bài thi kết thúc từng module

Hãy làm đề trước khi mở [đáp án có giải thích](module_exam_solutions.md). Mỗi
module có 5 câu, mỗi câu 2 điểm: 1 điểm kết quả và 1 điểm reasoning. Đạt 8/10 là
mốc nên ôn lại, không tự động chứng nhận mastery.

## Module 00 · Giới thiệu {#module-00}

1. Phân biệt AI, ML và deep learning bằng một ví dụ thực tế.
2. Framing bài toán dự báo nhu cầu điện: target, learning setting, một feature
   có sẵn tại prediction time.
3. Sắp xếp split, preprocessing, training, evaluation, deployment, monitoring.
4. So sánh một trách nhiệm của ML Engineer với AI Engineer.
5. Nêu một rủi ro khi xem test performance là bảo đảm triển khai.

## Module 01 · Python {#module-01}

1. Giải thích khác nhau giữa set, list, tuple, dictionary.
2. Viết `safe_mean` từ chối input rỗng.
3. Lọc dictionary điểm để lấy tên có điểm ít nhất 6.
4. Giải thích parameter, argument và giá trị return.
5. Mô tả cách đọc file an toàn và xử lý file thiếu.

## Module 02 · Toán nền tảng {#module-02}

1. Với array 2×3, nêu `ndim`, `shape`, `size`.
2. Tính dot product `[1,2]·[3,4]`, kèm shape.
3. Lấy đạo hàm `f(w)=(w−3)²`; cập nhật w=1 một bước với rate .1.
4. Định nghĩa eigenvector và vai trò của nó trong PCA.
5. Giải thích determinant 0 làm matrix không có inverse.

## Module 03 · Thống kê và xác suất {#module-03}

1. Với `[2,2,4,8]`, tính mean, median, range.
2. Prevalence .02, sensitivity .9, false-positive rate .1: ước lượng xác suất
   bệnh khi test dương trên 10,000 người.
3. Nêu kỳ vọng và phương sai của Binomial(5,.2).
4. Giải thích diễn giải repeated-sampling của confidence interval 95%.
5. Nêu điều p-value không chứng minh.

## Module 04 · Thu thập dữ liệu {#module-04}

1. Chọn định dạng cho record API lồng nhau và giải thích.
2. Viết SQL chọn readings không null, sắp xếp theo timestamp.
3. Nêu hai schema/data-quality check khi ingest CSV hằng ngày.
4. Giải thích HTTP timeout, status validation và schema validation.
5. Giữ string số sai và ô trống thành hai quality event riêng.

## Module 05 · Thư viện Data Science {#module-05}

1. Với shape `(8,3)`, nêu size và shape của `x[:,1]`.
2. Giải thích broadcasting trong `X-X.mean(axis=0)`.
3. Phân biệt Pandas `loc`, `iloc`, boolean filter.
4. Viết phép group-by mean.
5. Chọn đồ thị cho biến lệch và cặp numeric variables.

## Module 06 · ML fundamentals {#module-06}

1. Nêu vai trò train, validation, test.
2. Chẩn đoán scale trước split và cách sửa.
3. Định nghĩa min-max normalization và standardization.
4. Train error thấp, validation error cao: chẩn đoán và nêu hai cách xử lý.
5. Giải thích Pipeline tránh preprocessing leakage giữa các fold ra sao.

## Module 07 · Supervised learning {#module-07}

1. Fit đường thẳng qua `(0,1)`, `(2,5)` và tính MSE.
2. Với positive probability .7, dự đoán threshold .5 và .8; giải thích trade-off.
3. Giải thích KNN nhạy với scale feature.
4. So sánh Ridge và Lasso; model nào có thể đưa coefficient đúng về 0?
5. Nêu một hạn chế của SVM, tree, boosting và cách so sánh công bằng.

## Module 08 · Unsupervised learning {#module-08}

1. Gán `[0,2,10]` vào centroid `[1,9]` theo Euclidean distance.
2. Với thành viên `[1,3,5]`, tính centroid và squared error trong cụm.
3. Giải thích đơn vị feature ảnh hưởng K-means thế nào.
4. Giải thích variance cao không nhất thiết là thông tin dự đoán hữu ích.
5. Vì sao silhouette không chứng minh segment có ích trong domain?

## Module 09 · Đánh giá model {#module-09}

1. TP=8, FP=2, FN=2, TN=88: tính accuracy, precision, recall, F1.
2. Vì sao dự đoán toàn negative đạt 99% accuracy có thể gây hiểu lầm?
3. So chi phí và variance của K-fold với leave-one-out.
4. Với residual `[1,-1,3]`, tính MAE và MSE.
5. Giải thích tune lặp trên test làm sai lệch final performance thế nào.

## Module 10 · Deep learning {#module-10}

1. Batch 32, input 10, output 4: nêu shape weight, bias và output.
2. Sigmoid p=.8, y=1: tính binary cross-entropy.
3. Input 28×28, kernel 3×3, stride 1, không padding: tính output size.
4. Giải thích Q/K/V và shape attention score với sequence length T.
5. Nêu một nguyên nhân và biện pháp cho gradient vanishing/exploding.

## Module 11 · ML nâng cao {#module-11}

1. Tokenize câu “Models learn from data” thành lowercase words; nêu giới hạn.
2. So stemming với lemmatization bằng ví dụ.
3. Với `f(S)=|S|/2` trên hai feature, tính một Shapley contribution.
4. Giải thích thành phần autoencoder và GAN.
5. `Q=1`, reward=2, gamma=.9, next max Q=3, alpha=.5: cập nhật Q và giải
   thích target.
