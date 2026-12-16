# Lesson 1 · Từ dòng lệnh đến hàm Python

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_ml_problem](../../00_introduction/theory/lesson_01_ml_problem.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** arithmetic, mean, Boolean conditions.
- **Khái niệm lập trình liên quan (Related programming concepts):** variables, collections, control flow, functions, files, exceptions, OOP.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_linear_algebra_calculus](../../02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_sources_formats](../../04_data_collection/theory/lesson_01_sources_formats.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

Bạn sẽ chọn kiểu dữ liệu phù hợp; dùng `if`, `for`, hàm và comprehension; đọc
CSV/text; bắt exception đúng chỗ; mô tả trách nhiệm của class; tạo môi trường
ảo và lần theo lỗi cơ bản.

## B. Kiến thức tiên quyết

Python 3.11+, terminal và editor. Nếu chưa cài, hoàn tất `docs/installation.md`.

## C. Trực giác

Chương trình là chuỗi biến đổi dữ liệu có thể lặp lại. Biến đặt tên cho giá trị;
hàm đóng gói một biến đổi để dùng lại; exception báo dữ liệu không đúng kỳ vọng.
Ưu tiên hàm ngắn, đầu vào/đầu ra rõ trước khi dùng OOP.

## D. Nền tảng khái niệm

- `int`, `float`, `str`, `bool`, `None` là scalar types phổ biến.
- `list` có thứ tự và sửa được; `tuple` có thứ tự và thường bất biến; `set`
  giữ phần tử duy nhất; `dict` ánh xạ key sang value.
- `if/elif/else` chọn nhánh; `for` duyệt iterable; `while` lặp theo điều kiện.
- Hàm có thể kiểm tra input và trả output. Side effect như ghi file nên nhìn thấy
  rõ trong tên/hợp đồng hàm.
- Module là một file Python; package gom module. `with open(...)` tự đóng file.
- OOP hữu ích khi trạng thái và hành vi thuộc về một đối tượng; không cần tạo
  class cho mỗi hàm.

## E. Triển khai bằng Python

```python
from pathlib import Path


def mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of a non-empty list."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


scores = [72.0, 88.0, 91.0]
passed = [score for score in scores if score >= 80]
output_path = Path("scores.txt")
output_path.write_text(f"mean={mean(scores):.1f}\n", encoding="utf-8")
print(passed)  # [88.0, 91.0]
```

`Path` biểu diễn đường dẫn trên nhiều hệ điều hành. Với CSV lớn, chuyển sang
Pandas thay vì tự `split(',')`, vì giá trị có thể chứa dấu phẩy/quote.

## F. Tự cài đặt và dùng thư viện

Hàm mean ở trên giúp hiểu contract và edge case. `statistics.mean` là lựa chọn
thư viện đáng tin hơn khi code thực tế cần hành vi chuẩn và tài liệu rõ.

## G. Ví dụ thực tế

Notebook đọc một chuỗi điểm, lọc điểm hợp lệ, tính thống kê và chủ động báo input
rỗng. Tạo virtual environment tách package của project khỏi Python hệ thống.

## H. Lỗi thường gặp

- Dùng mutable list làm default argument (`items=[]`).
- Bắt `except Exception` rồi bỏ qua lỗi, che lỗi dữ liệu.
- Gọi hàm bằng positional arguments khó đọc khi có nhiều tùy chọn.
- Dùng class để bọc một phép tính thuần không có trạng thái.
- Ghép path bằng string khiến code hỏng trên hệ điều hành khác.

## I. Bài tập

Ba mức độ trong `exercises/exercises.md`; tự chạy cả trường hợp hợp lệ lẫn input lỗi.

## J. Lời giải

Code và giải thích ở `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Khi nào tuple phù hợp hơn list?
2. Vì sao nên raise `ValueError` với list rỗng trong hàm mean?
3. `with open` đảm bảo điều gì?

## L. Đọc thêm

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Python virtual environments](https://docs.python.org/3/library/venv.html)

## Expanded Python reference

### Environment and syntax

Use Python 3.11 or later in a virtual environment so this repository's dependencies do not change the system interpreter:

    python3.11 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e '.[dev,notebooks]'

Windows PowerShell activates with .venv\Scripts\Activate.ps1. The prompt usually shows the active environment. Run python --version and python -m pip --version to confirm both commands use the same interpreter. Python uses indentation to define blocks; keep four spaces per level and use a formatter rather than mixing tabs and spaces.

### Values, conversion, operators, and strings

Variables are names bound to objects, not typed storage boxes. int, float, str, bool, and None are common built-in types. Conversion is explicit: int('12') works, while int('12.5') raises ValueError. Validate before conversion when input may be invalid.

Arithmetic includes +, -, *, /, //, %, and **. Comparisons produce booleans; and/or short-circuit; `in` checks membership. Use parentheses when operator precedence may be unclear. Strings are immutable Unicode sequences: text.strip() removes surrounding whitespace, text.lower() normalizes case, and f-strings format named values such as f'{score:.2f}'. A slice text[start:stop:step] excludes stop.

### Collections and common operations

Use a list for ordered mutable values, a tuple for a fixed record, a set for uniqueness/membership, and a dictionary for key-to-value lookup. Examples:

    measurements = [18.2, 19.1, 17.8]
    first_two = measurements[:2]
    point = (4.0, 7.0)
    known_ids = {'a1', 'b2'}
    labels = {'a1': 'normal', 'b2': 'alert'}
    valid = [value for value in measurements if value >= 18.0]
    unique_values = set(measurements)

Dictionary keys must be hashable; mutable lists cannot be keys. A comprehension is concise when it expresses one transformation/filter, but nested comprehensions become hard to debug.

### Branches, loops, functions, and modules

if/elif/else selects a path. A for loop processes each item in an iterable; while repeats while a condition remains true and needs a progress condition to avoid an infinite loop. Prefer for when the number or collection of items is known.

A function contract defines inputs, output, side effects, and errors. Positional and keyword arguments bind values to parameters. Use defaults only for immutable values; a mutable default is created once and shared across calls. Return results rather than printing them so callers can test and reuse the function. A lambda is a short anonymous function, useful for simple keys such as sorted(rows, key=lambda row: row[1]); use def for logic needing a name, documentation, or multiple steps.

Import a module with import statistics or selected names with from pathlib import Path. Keep executable work behind if __name__ == '__main__' so importing a module does not unexpectedly read files or train a model. A package is a directory of importable modules; install the local project in editable mode for development.

### Files, errors, and debugging

Use pathlib.Path for portable paths. Open text with an explicit encoding and context manager. Use csv.DictReader for quoted CSV; naive splitting on commas fails when a field itself contains a comma. Catch only errors you can handle, close to the failing operation, and include useful context. Do not catch Exception just to continue with corrupted data.

Debug from the first failing line: inspect type, shape/length, and a small representative value; reduce the input; reproduce with a fixed seed; then add an assertion or test for the discovered edge case. A useful assertion checks a contract, for example assert len(scores) == len(labels).

### Classes, inheritance, and encapsulation

A class defines behavior and state; an instance is one object created from that class. __init__ establishes valid state. Encapsulation means callers use a small public interface instead of depending on internal representation; Python uses conventions such as a leading underscore rather than strict private fields.

    class Sensor:
        def __init__(self, sensor_id: str) -> None:
            if not sensor_id.strip():
                raise ValueError('sensor_id must be non-empty')
            self._sensor_id = sensor_id

        @property
        def sensor_id(self) -> str:
            return self._sensor_id

    class TemperatureSensor(Sensor):
        @staticmethod
        def fahrenheit(celsius: float) -> float:
            return celsius * 9 / 5 + 32

TemperatureSensor inherits identity validation and adds a temperature conversion. Prefer composition when one object merely uses another object's capability; inheritance should express a genuine is-a relationship. Use a class when several operations share meaningful state, not simply to wrap one function.

### Practical interpretation

Before adding abstractions, write a short pure function and test normal, empty, and invalid inputs. As data grows, use the standard library for small scripts and NumPy/Pandas for vectorized numerical or table operations. Keep file/network operations at the boundary and pass parsed values into functions that are easy to test.

