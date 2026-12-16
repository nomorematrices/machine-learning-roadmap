# Lesson 2 · Logic, sets and counting

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_ml_problem](../../00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** sets, Boolean logic, counting, combinations, graph concepts.
- **Khái niệm lập trình liên quan (Related programming concepts):** sets, booleans, itertools, collection membership.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_sources_formats](../../04_data_collection/theory/lesson_01_sources_formats.md), [lesson_01_workflow](../../06_machine_learning_fundamentals/theory/lesson_01_workflow.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Biểu diễn điều kiện bằng Boolean logic; dùng set để diễn tả unique membership;
tính các trường hợp đơn giản bằng rule of product/combination; đọc graph như
nodes/edges. Đây là nền cho kiểm tra dữ liệu, classification metrics, search và
graph learning.

## B. Kiến thức tiên quyết

Cần số học cơ bản và `if`/`set` từ Python.

## C. Trực giác

Continuous calculus mô tả thay đổi liên tục; discrete mathematics nghiên cứu cấu
trúc đếm được như nhãn, tập hợp, logic, permutations/combinations và graph. Mỗi
bản ghi có thể xem là node; liên kết tương tác tạo edge.

## D. Nền tảng toán học

Mệnh đề `A AND B` đúng khi cả hai đúng; `A OR B` đúng khi ít nhất một đúng;
`NOT A` đảo giá trị. Chẳng hạn “đủ tuổi **và** có consent” là
`age_ok and consent`. Set intersection giữ phần tử chung; union gộp phần tử;
difference loại phần tử có trong tập thứ hai.

Nếu một quy trình có `m` lựa chọn bước đầu và `n` lựa chọn bước hai độc lập, có
`m·n` cặp (rule of product). Số cách chọn `k` phần tử không thứ tự từ `n` là
`C(n,k)=n!/[k!(n−k)!]`; nếu thứ tự quan trọng là `P(n,k)=n!/(n−k)!`.
Ví dụ chọn 2 mẫu kiểm tra từ 5, không xét thứ tự: `C(5,2)=10`. Chia train/test
ngẫu nhiên tạo nhiều split có thể xem như chọn tập con, dù split thực tế cần
tôn trọng group/time.

## E. Triển khai bằng Python

```python
required = {"user_id", "timestamp", "label"}
columns = {"user_id", "timestamp", "label", "region"}
missing = required - columns
eligible = True
consent = True
print(missing, eligible and consent)  # set() True
```

`set` kiểm tra unique membership nhanh và phát hiện missing columns; Boolean
conditions mô tả eligibility. Không dùng Boolean logic thay cho kiểm tra đạo đức
hay quyền sử dụng dữ liệu.

## F. Tự cài đặt và dùng thư viện

Tự đếm combinations nhỏ giúp xác minh `itertools.combinations`; thư viện tránh
viết lại enumeration cho n lớn.

## G. Ví dụ thực tế

Notebook liệt kê 2-of-5 choices và dùng set để tìm cột bị thiếu trước khi fit model.

## H. Lỗi thường gặp

Nhầm combination với permutation; dùng `or` thay `and`; quên missing label; coi
mọi split đều độc lập hoặc bỏ qua group boundary.

## I. Bài tập

Làm bài 4–6 trong `../exercises/exercises.md`; giữ lời giải ở file riêng.

## J. Lời giải

Xem đáp án 4–6 tại `../solutions/solutions.md`; tự làm trước khi đọc.

## K. Kiểm tra kiến thức

1. `NOT(A AND B)` tương đương biểu thức nào theo De Morgan?
2. Có bao nhiêu cách chọn 2 phần tử từ 5 khi thứ tự không quan trọng?
3. Vì sao interaction có timestamp sau target cutoff gây leakage?

## L. Đọc thêm

- [Python set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Python itertools](https://docs.python.org/3/library/itertools.html)

