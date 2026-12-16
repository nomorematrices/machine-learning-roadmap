# Troubleshooting

| Dấu hiệu | Nguyên nhân thường gặp | Cách kiểm tra |
|---|---|---|
| `ModuleNotFoundError` | Chưa kích hoạt `.venv` hoặc chưa cài extra cần dùng | `which python`; chạy lệnh pip trong đúng venv |
| `jupyter: command not found` | Chưa cài nhóm notebooks | `python -m pip install -e '.[notebooks]'` |
| Import `torch` thất bại | Chưa cài deep-learning extra | `python -m pip install -e '.[deep-learning]'` |
| Shape mismatch | Nhầm hàng/cột, vector 1-D và ma trận 2-D | In `.shape`, `.ndim`; kiểm tra `(samples, features)` |
| Gradient descent không hội tụ | Feature scale lớn hoặc learning rate quá cao | Chuẩn hóa trong pipeline, vẽ loss theo iteration |
| Kết quả khác lần trước | Seed chưa đặt hoặc phép toán GPU không deterministic | Ghi seed, thiết bị, phiên bản thư viện |
| CV score tốt bất thường | Leakage, split không phù hợp, hoặc lặp test set | Kiểm tra pipeline và thứ tự split; khóa test đến cuối |
| Accuracy cao nhưng model bỏ sót lớp hiếm | Class imbalance | Xem confusion matrix, recall, precision-recall curve |
| Notebook không tìm thấy file | Notebook chạy từ working directory khác | Mở JupyterLab tại root repo |

Nếu issue vẫn còn, ghi lại phiên bản Python, lệnh đã chạy, traceback đầy đủ và
seed/data settings trước khi báo lỗi.

