# scripts/

Bản nháp 27/12/2026 cho proposal §5–§6. Người phụ trách: Cao Trần Anh Khoa (LR) cho `labels_and_heuristics.py`, Vũ Tiến Đơn (MS) cho `compute_metric.py` — duyệt, sửa và chạy trên dữ liệu thật.

| File | Việc | Người phụ trách |
|---|---|---|
| `labels_and_heuristics.py` | Tạo nhãn "vượt median của k video trước cùng kênh"; dự đoán của luật H-maj, H-last | LR |
| `compute_metric.py` | Accuracy/F1 theo kênh, Wilcoxon ghép cặp, rank-biserial r, hiệu chỉnh Holm | MS |

Yêu cầu: Python ≥ 3.10, pandas, numpy, scipy (ghi version vào proposal §5.1).

## Ba trường hợp tính tay (kiểm `labels_and_heuristics.py`, k = 5)

Kênh X, lượt xem theo thứ tự đăng: 10, 20, 30, 40, 50, 35, 60, 5.

| Video | Lượt xem | 5 video trước | Median | Nhãn |
|---|---|---|---|---|
| thứ 6 | 35 | 10, 20, 30, 40, 50 | 30 | 1 |
| thứ 7 | 60 | 20, 30, 40, 50, 35 | 35 | 1 |
| thứ 8 | 5 | 30, 40, 50, 35, 60 | 40 | 0 |

Script cho đúng 3 kết quả trên (đã chạy 27/12). Kiểm `compute_metric.py`: dữ liệu giả 200 kênh, ML đúng 65%, luật đúng 60% → median chênh 0,028, p < 0,001, r = 0,37.
