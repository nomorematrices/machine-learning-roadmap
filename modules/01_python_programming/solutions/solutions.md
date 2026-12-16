# Lời giải có giải thích · Module 01

Code minh họa dùng Python 3.11+; ưu tiên tên biến rõ và validate ở ranh giới input.

## 01-B1

`float("18.5")` trả `18.5`. `float("bad")` ném `ValueError` vì chuỗi không biểu
diễn số. Catch lỗi và giữ/báo source value; ép thành 0 tạo số đo giả.

## 01-B2

`list(dict.fromkeys(names))` giữ unique theo thứ tự và trả `['An','Binh']`.
Tra `scores['An']`, `scores['Binh']` được 8 và 5. Set hợp membership/uniqueness,
list hợp thứ tự, dict hợp ánh xạ key sang value.

## 01-B3

Khởi tạo `total=invalid=0`. Với mỗi value âm thì tăng invalid; nếu không, cộng
vào total. Giá trị hợp lệ là 20, 0, 35 nên total=55 và invalid=1. Số 0 hợp lệ
theo ràng buộc bài.

## 01-I1

```python
def parse_lines(lines: list[str]) -> tuple[list[int], int]:
    accepted: list[int] = []
    rejected = 0
    for line in lines:
        try:
            accepted.append(int(line.strip()))
        except ValueError:
            rejected += 1
    return accepted, rejected
```

Dùng `with open(path, encoding="utf-8") as file:` rồi gọi hàm. Bắt
`FileNotFoundError` ở CLI boundary để nêu path bị thiếu. Fixture trả
`([12, 7], 1)`; context manager đóng file kể cả khi phát sinh lỗi.

## 01-I2

Base class có thể lưu identifier qua property từ chối chuỗi rỗng.
`TemperatureSensor` thừa kế identity và triển khai
`fahrenheit(celsius)=celsius*9/5+32`, sau khi kiểm tra đầu vào số hữu hạn. Với 0
độ C trả 32 độ F. Tránh inheritance chỉ để tái sử dụng code không liên quan;
composition cũng là lựa chọn hợp lệ.

## 01-A1

Dùng `csv.DictReader` và mở bằng
`open(path, newline="", encoding="utf-8")`. Validate topic không trống,
chuyển minutes sang số, từ chối thời lượng âm; ghi riêng row number/lý do. Gom
giá trị hợp lệ vào dict các list rồi tính `sum(values)/len(values)` theo topic.
Bắt lỗi file thiếu ở boundary, không nuốt exception trong parser. Test fixture
tốt, từng lỗi, input rỗng và file thiếu; trả summary cùng error report để cleanup
có thể audit và deterministic.
