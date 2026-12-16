# Lesson 1 · Array shape và bảng dữ liệu

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md), [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_sources_formats](../../04_data_collection/theory/lesson_01_sources_formats.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** array axes, dot products, means and broadcast-compatible shapes.
- **Khái niệm lập trình liên quan (Related programming concepts):** NumPy, Pandas, Matplotlib, Seaborn, SciPy, Statsmodels.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Đọc `ndim`, `shape`, `size`; slice theo trục; broadcast đúng ý; vectorize phép
tính; dùng Pandas để lọc/group/merge; chọn chart có đơn vị và kiểm tra missing.

## B. Kiến thức tiên quyết

List/dict/loops từ Python và shape notation từ module 02.

## C. Trực giác

NumPy lưu nhiều số cùng loại theo trục và chạy phép toán trên cả mảng. Pandas
gắn nhãn hàng/cột để thao tác bảng dễ hiểu hơn. Shape là hợp đồng: `(n,p)` nghĩa
là `n` observations và `p` features; broadcast chỉ đúng khi trục tương thích.

## D. Nền tảng toán học

Dot product `aᵀb=Σ_j a_jb_j` cộng mức đóng góp theo feature. Với matrix `X` shape
`(n,p)` và `w` shape `(p,)`, `X @ w` có shape `(n,)`; mỗi output là dot product
của một hàng với `w`. Transpose đổi shape `(n,p)` thành `(p,n)`. Matrix
multiplication không giao hoán nói chung: `AB` khác `BA` hoặc một phép nhân có
thể không xác định.

Broadcasting so chiều từ phải sang trái; mỗi cặp bằng nhau hoặc một chiều bằng 1.
`X (n,p) + w (p,)` hợp lệ vì `w` broadcast qua `n` hàng. Vectorization biểu diễn
phép tính bằng array operations thay vòng lặp Python, nhưng không làm phép toán
sai shape trở nên đúng về mặt ý nghĩa.

## E. Triển khai bằng Python

```python
import numpy as np

matrix = np.arange(12).reshape(3, 4)
column_means = matrix.mean(axis=0)
centered = matrix - column_means
print(matrix.ndim, matrix.shape, matrix.size)  # 2 (3, 4) 12
print(centered.mean(axis=0))  # [0. 0. 0. 0.]
```

`axis=0` gộp các hàng để còn một giá trị mỗi cột; `axis=1` gộp các cột mỗi hàng.
Pandas `groupby` làm thao tác tương tự nhưng giữ nhãn cột.

## F. Tự cài đặt và dùng thư viện

Vòng lặp Python giúp trace từng sample; vectorized code gọn hơn và tận dụng array
kernel. So sánh hai cách trên input nhỏ và kiểm tra equality trước khi tối ưu.

## G. Ví dụ thực tế

Notebook tạo DataFrame, kiểm tra `.isna()`, `groupby`, rồi vẽ scatter plot có
label. Seaborn giúp nhóm màu; Matplotlib điều khiển axes.

## H. Lỗi thường gặp

- `axis=0`/`axis=1` bị hiểu ngược.
- Chọn cột theo vị trí sau khi merge mà không kiểm tra tên.
- Dùng `iterrows` cho phép tính bảng có thể vectorize.
- Impute hoặc scale cả data trước khi split.
- Plot histogram nhưng không ghi đơn vị hoặc sample size.

## I. Bài tập

Ba mức ở `exercises/exercises.md`.

## J. Lời giải

Xem `solutions/solutions.md`; kiểm tra shape sau mỗi thao tác.

## K. Kiểm tra kiến thức

1. `ndarray` shape `(10,4)` có bao nhiêu dimensions?
2. Shape của `(10,4) @ (4,)`?
3. `mean(axis=0)` trả một mean mỗi cột hay mỗi hàng?

## L. Đọc thêm

- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [Pandas getting started](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)

## Thực hành mở rộng: từ mảng đến báo cáo dữ liệu

NumPy phù hợp với phép tính số trên mảng đồng nhất; Pandas bổ sung nhãn hàng và
cột để xử lý bảng. Hãy tạo dữ liệu nhỏ trước để biết chính xác mỗi phép biến đổi
đã làm gì. Ví dụ dưới đây có một giá trị bị thiếu và hai bảng cần nối:

```python
import numpy as np
import pandas as pd

sales = pd.DataFrame({
    "store": ["Bắc", "Bắc", "Nam", "Nam"],
    "day": pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-01", "2025-01-02"]),
    "units": [10, np.nan, 7, 12],
})
stores = pd.DataFrame({"store": ["Bắc", "Nam"], "region_code": [1, 2]})
sales["units"] = sales["units"].fillna(sales["units"].median())
sales = sales.merge(stores, on="store", validate="many_to_one")
daily = sales.groupby("day", as_index=False).agg(
    total_units=("units", "sum"), stores=("store", "nunique")
)
print(daily.to_dict(orient="records"))
assert sales["units"].isna().sum() == 0
assert len(sales) == 4  # validate phát hiện join vô tình nhân bản hàng
```

`merge` tương ứng join theo khóa. `validate="many_to_one"` nêu giả định rằng
nhiều hàng bán có thể thuộc một cửa hàng nhưng mỗi mã cửa hàng chỉ xuất hiện một
lần trong bảng tra cứu. Nếu khóa không duy nhất, phép join có thể nhân bản hàng
và làm tổng doanh số sai mà không gây exception. `groupby` chia hàng thành nhóm,
tính các summary riêng cho từng nhóm; `agg` giúp đặt tên và chọn phép tổng hợp.

NumPy broadcasting và vectorization hữu ích khi cùng một công thức áp dụng lên
nhiều quan sát. `axis=0` gộp theo hàng để còn một kết quả mỗi cột; `axis=1` gộp
theo cột để còn một kết quả mỗi hàng. Luôn kiểm tra shape và vài phần tử đầu:

```python
values = np.array([[2.0, 20.0], [4.0, 40.0], [6.0, 60.0]])
column_mean = values.mean(axis=0)
standardized = (values - column_mean) / values.std(axis=0, ddof=0)
print(values.ndim, values.shape, values.size)  # 2, (3, 2), 6
assert standardized.shape == values.shape
assert np.allclose(standardized.mean(axis=0), 0.0)
```

Với dữ liệu thời gian, hãy sắp xếp timestamp, giữ đúng timezone và xác định
frequency trước khi resample hoặc tạo rolling feature. `rolling(7).mean()` dùng
cửa sổ bảy hàng trước đó; nếu dự đoán tại ngày hiện tại, phải quyết định rõ có
bao gồm quan sát ngày hiện tại hay không để tránh nhìn trước target. Không chia
chuỗi thời gian ngẫu nhiên như một bảng IID.

### Chọn đồ thị và thư viện

- Line plot phù hợp với thời gian hoặc thứ tự có ý nghĩa; scatter plot cho quan
  hệ giữa hai đại lượng; histogram cho hình dạng phân phối; box plot so sánh
  trung vị/IQR và điểm xa; heatmap cho bảng hai chiều.
- Matplotlib điều khiển Figure/Axes chi tiết và phù hợp để xây biểu đồ có chú
  thích, đơn vị và bố cục. Seaborn cung cấp giao diện thống kê dựa trên Matplotlib
  như `histplot`, `boxplot` và `heatmap`.
- SciPy cung cấp thuật toán khoa học, phân phối và kiểm định; Statsmodels tập
  trung vào mô hình thống kê với bảng hệ số, sai số chuẩn, khoảng tin cậy và
  summary. Các thư viện trả kết quả có điều kiện theo giả định của phương pháp.

Ví dụ thống kê hồi quy đơn bằng Statsmodels (nếu thư viện đã cài):

```python
import numpy as np
import statsmodels.api as sm

x = np.array([1.0, 2.0, 3.0, 4.0])
y = np.array([2.1, 3.9, 6.2, 7.8])
design = sm.add_constant(x)  # Statsmodels không tự thêm intercept mặc định
fit = sm.OLS(y, design).fit()
print(np.round(fit.params, 2))  # gần [0.15, 1.94]
```

`summary()` chứa kiểm định và giả định thống kê; không nên đọc p-value như bằng
chứng nhân quả hoặc chỉ chọn mô hình theo một cột có dấu sao. Với đồ thị, luôn
ghi đơn vị trục, kích thước mẫu và cách xử lý missing; trục bị cắt hoặc palette
không phân biệt được có thể thay đổi cách người xem hiểu dữ liệu.

### Bài tập nhỏ tự kiểm tra

1. Thay median imputation bằng loại bỏ hàng; so số hàng và tổng theo ngày.
2. Thêm một dòng trùng trong `stores`; quan sát `validate="many_to_one"` báo lỗi.
3. Vẽ histogram `units` trước/sau imputation và giải thích dấu vết của giá trị
   được điền.
4. Tạo `rolling(2).mean()` theo `store`; ghi rõ hàng nào được dùng cho mỗi
   dự đoán và kiểm tra thứ tự thời gian trước khi tính.

