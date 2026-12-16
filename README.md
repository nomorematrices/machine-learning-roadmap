# Machine Learning Roadmap

Một lộ trình học Machine Learning (ML) theo từng bước, từ Python và toán nền
tảng đến Deep Learning và dự án đầu cuối. Nội dung giải thích bằng tiếng Việt,
giữ thuật ngữ kỹ thuật tiếng Anh để bạn đọc tiếp tài liệu quốc tế.

Nguyên tắc xuyên suốt: **Understand → Derive → Implement → Experiment →
Evaluate → Build Projects**. Mỗi chặng nối với kiến thức trước đó và chuẩn bị
cho chặng kế tiếp.

## Curriculum

| # | Module | Trọng tâm |
|---|---|---|
| 00 | [Introduction](modules/00_introduction/README.md) | ML là gì, bài toán và quy trình |
| 01 | [Python](modules/01_python_programming/README.md) | Lập trình nền tảng và môi trường |
| 02 | [Mathematics](modules/02_mathematical_foundations/README.md) | Đại số tuyến tính, giải tích, toán rời rạc |
| 03 | [Statistics & Probability](modules/03_statistics_probability/README.md) | Mô tả dữ liệu, xác suất, suy luận |
| 04 | [Data Collection](modules/04_data_collection/README.md) | Nguồn dữ liệu, SQL/NoSQL, API, định dạng |
| 05 | [Data Science Libraries](modules/05_data_science_libraries/README.md) | NumPy, Pandas, trực quan hóa, SciPy |
| 06 | [ML Fundamentals](modules/06_machine_learning_fundamentals/README.md) | Paradigm, preprocessing, leakage, quy trình |
| 07 | [Supervised Learning](modules/07_supervised_learning/README.md) | Hồi quy và phân loại |
| 08 | [Unsupervised Learning](modules/08_unsupervised_learning/README.md) | Clustering, PCA, biểu diễn dữ liệu |
| 09 | [Model Evaluation](modules/09_model_evaluation/README.md) | Metrics, validation, error analysis |
| 10 | [Deep Learning](modules/10_deep_learning/README.md) | Mạng neural và kiến trúc hiện đại |
| 11 | [Advanced ML](modules/11_advanced_machine_learning/README.md) | XAI, NLP, embeddings, reinforcement learning |

Xem [lộ trình chi tiết](docs/learning_path.md), [bản đồ bao phủ curriculum](docs/curriculum_map.md),
và [các giả định về nguồn PDF](docs/source_notes.md). Xem thêm [đồ thị prerequisite từng lesson](docs/prerequisite_graph.md).

## Bắt đầu

Yêu cầu Python 3.11 trở lên. Các bài nhập môn chạy CPU; PyTorch là nhóm cài
thêm. Cài trong virtual environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev,notebooks]'
```

Để học Deep Learning bằng PyTorch, cài thêm `python -m pip install -e '.[deep-learning]'`.
Lệnh [setup script](scripts/setup_environment.py) cũng hỗ trợ cài nhóm dependency
đã chọn và từ chối cài vào Python toàn cục. Hướng dẫn đầy đủ: [installation](docs/installation.md).

## Học bài, notebook, bài tập

1. Đọc mục tiêu và prerequisites trong README của module.
2. Đọc theory theo thứ tự, tự chạy ví dụ nhỏ trước khi tăng độ khó.
3. Mở notebook tương ứng: `jupyter lab` từ thư mục gốc.
4. Làm bài beginner → intermediate → advanced trước khi xem lời giải riêng.
5. Hoàn thành quiz, sau đó cập nhật [learning tracker](progress/learning_tracker.md).

Notebook chạy độc lập từ thư mục gốc repo; nhóm nền tảng dùng CPU và không cần PyTorch. Bài cần PyTorch được đánh dấu optional. Các tập dữ liệu nhỏ được tạo cục bộ; setup không tải dataset.

Ba bài [financial ML research extension](extensions/financial_ml/README.md) dùng dữ liệu OHLCV tổng hợp, time-aware validation, chi phí giao dịch và uncertainty. Đây là cầu nối học thuật tùy chọn, không phải khuyến nghị đầu tư.

## Projects

Các project tăng dần độ tích hợp: [Python analysis](projects/01_python_data_analysis/README.md),
[EDA](projects/02_exploratory_data_analysis/README.md),
[supervised learning](projects/03_supervised_learning/README.md),
[unsupervised learning](projects/04_unsupervised_learning/README.md),
[deep learning](projects/05_deep_learning/README.md),
[capstone end-to-end](projects/06_end_to_end_ml/README.md), và
[market prediction tùy chọn](projects/07_optional_market_prediction/README.md).

## Tests và kiểm tra repo

```bash
python scripts/validate_repository.py --run-tests --run-notebooks
ruff check .
```

Validator kiểm tra cấu trúc, dependency graph, link nội bộ, Python syntax, notebook JSON, coverage map và chạy notebooks độc lập nếu dùng `--run-notebooks`. Pytest kiểm tra các hàm tiện ích và thuật toán NumPy từ scratch. Ghi nhận
tiến độ và kết quả kiểm tra của bạn; xem [study method](docs/study_method.md).


