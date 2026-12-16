# Installation

## Môi trường đề xuất

Python 3.11 trở lên. Dùng virtual environment để dependency của curriculum
không làm thay đổi Python hệ thống:

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e '.[dev,notebooks]'
```

Hoặc sau khi đã kích hoạt `.venv`, chạy `python scripts/setup_environment.py
--group dev`. Các lựa chọn là `core`, `notebooks`, `dev`, `deep-learning`,
`data-formats`, `all`. Script từ chối chạy ở interpreter toàn cục.

Cài PyTorch riêng khi bắt đầu module 10: `python -m pip install -e
'.[deep-learning]'`. Chọn wheel CPU/GPU phù hợp nếu trang cài đặt PyTorch yêu
cầu cấu hình khác. Introductory notebooks không yêu cầu GPU.

Để thực hành đọc Excel/Parquet bằng Pandas, cài `python -m pip install -e
'.[data-formats]'`; bài CSV/JSON/SQLite không cần nhóm này.

## Chạy

```bash
python --version
python -c "import numpy, pandas, sklearn; print('environment ready')"
jupyter lab
python scripts/validate_repository.py --run-tests
ruff check .
```

Notebook dùng đường dẫn tương đối từ repository root. Không cần tải dataset khi
cài. Dữ liệu nhân tạo được tạo với seed trong scripts của project; một số ví dụ
dùng dataset nhỏ được phân phối cùng scikit-learn.

