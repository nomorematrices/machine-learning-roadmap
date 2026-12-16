# Lời giải có giải thích · Module 05

## 05-B1

`X.ndim == 2`, `X.shape == (6,4)`, `X.size == 24`. Cột thứ hai theo chỉ số
Python là `X[:,1]`, shape `(6,)`. `X.mean(axis=0)` tính một mean cho mỗi cột,
shape `(4,)`; với arange(24) reshape theo hàng, kết quả là `[10,11,12,13]`.

## 05-B2

`filtered = df[df["units"] >= 2]` giữ ba hàng A=2, A=3, B=4. Sau
`filtered.groupby("store")["units"].sum()` kết quả A=5, B=4. B=1 không được
tính vì nhỏ hơn ngưỡng. Giữ nhãn cửa hàng giúp tránh nhầm thứ tự kết quả.

## 05-B3

Histogram dùng để xem hình dạng phân phối `value`, nên trục x ghi đơn vị đo và
trục y ghi count hoặc density. Line plot đặt thời gian trên trục x và giá trị
trên trục y để xem trend/seasonality. Nên ghi khoảng thời gian và số quan sát;
đồ thị mô tả dữ liệu quan sát, không xác lập nguyên nhân.

## 05-I1

`transactions.merge(stores, on="store", validate="many_to_one")` đảm bảo mỗi
giao dịch khớp tối đa một dòng lookup. Ghi số dòng trước/sau và kiểm tra
`stores["store"].duplicated().any()`. Nếu lookup có hai hàng cùng store, pandas
ném `MergeError` thay vì âm thầm nhân bản giao dịch. Sau đó đối chiếu tổng số
units trước/sau join để xác nhận không đổi.

## 05-I2

Sắp xếp theo ngày, báo số missing rồi chọn chính sách dựa trên ý nghĩa dữ liệu:
loại hàng, điền bằng giá trị quá khứ hoặc giữ missing. Dùng
`prior = df["value"].shift(1)` rồi `prior.rolling(3, min_periods=1).mean()` để
feature ở ngày t chỉ dùng đến ngày t−1. Ghi rõ warm-up có thể có ít hơn ba
quan sát; không forward-fill từ một giá trị tương lai.

## 05-A1

Một lời giải tốt tạo `load_data`, `validate`, `summarize`, `plot_report`; giữ raw
DataFrame chỉ đọc và tạo cleaned copy. Kiểm tra schema/kiểu, duplicate key,
missing, phạm vi giá trị và timezone. Báo số hàng trước/sau mỗi bước. Tạo ít
nhất histogram, scatter và line/box plot có title, trục, đơn vị, caption. Các
summary có thể gồm quantile, groupby theo category và merge lookup với kiểm tra
many-to-one. Xuất CSV/ảnh vào thư mục output, seed generator và nêu giới hạn của
mẫu. Kết quả cụ thể tùy fixture, nhưng phải chạy lại cho output giống nhau.
