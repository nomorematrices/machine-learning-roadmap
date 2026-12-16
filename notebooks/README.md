# Notebooks

Mỗi module có notebook bài học riêng. Các notebook nền tảng cho Python, đại số tuyến tính, giải tích, xác suất/thống kê, linear/logistic regression, K-means, PCA và neural networks tự chứa từ phần giải thích đến bài tập. Chạy JupyterLab từ repository root.

Các notebook core chỉ dùng dependency trong nhóm cài mặc định và chạy trên CPU. `modules/10_deep_learning/notebooks/pytorch_mlp_optional.ipynb`, `lesson_02_architectures.ipynb`, và `lesson_03_attention.ipynb` yêu cầu nhóm `deep-learning`.

Ba notebook tài chính tùy chọn nằm trong [`extensions/financial_ml/notebooks/`](../extensions/financial_ml/notebooks/README.md); chúng dùng synthetic OHLCV và không tải dữ liệu thị trường. Kiểm tra cấu trúc và chạy các notebook không optional:

```bash
python scripts/validate_repository.py --run-notebooks
```
