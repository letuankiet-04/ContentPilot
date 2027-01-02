# scripts/

Công cụ cho proposal §5–§6. Người phụ trách: Cao Trần Anh Khoa (LR) cho `labels_and_heuristics.py`, Vũ Tiến Đơn (MS) cho `compute_metric.py` — duyệt, sửa và chạy trên dữ liệu thật.

| File | Việc | Người phụ trách |
|---|---|---|
| `labels_and_heuristics.py` | Tạo nhãn "vượt median của k video trước cùng kênh"; dự đoán của luật H-maj, H-last, H-0 và cờ trùng ngày đăng `flag_same_day_uploads` (8 unit test ở `scripts/tests/test_labels_and_heuristics.py`) | LR |
| `compute_metric.py` | Accuracy/F1/AUC theo kênh, Wilcoxon ghép cặp, rank-biserial r, hiệu chỉnh Holm | MS |

Yêu cầu: Python ≥ 3.10, pandas, numpy, scipy (ghi version vào proposal §5.1).

## Ba trường hợp tính tay (kiểm `labels_and_heuristics.py`, k = 5)

Kênh X, lượt xem theo thứ tự đăng: 10, 20, 30, 40, 50, 35, 60, 5.

| Video | Lượt xem | 5 video trước | Median | Nhãn |
|---|---|---|---|---|
| thứ 6 | 35 | 10, 20, 30, 40, 50 | 30 | 1 |
| thứ 7 | 60 | 20, 30, 40, 50, 35 | 35 | 1 |
| thứ 8 | 5 | 30, 40, 50, 35, 60 | 40 | 0 |

Script cho đúng 3 kết quả trên (đã chạy 27/12).

## Chạy đánh giá theo kênh

Từ thư mục gốc, dùng Python 3.11 với pandas, NumPy và SciPy. Môi trường đã kiểm thử ngày 28/12/2026 dùng Python 3.11.9, pandas 3.1.2, NumPy 2.4.6 và SciPy 1.15.3.

```powershell
.venv/Scripts/python.exe -m unittest discover -s scripts/tests -v
.venv/Scripts/python.exe scripts/compute_metric.py predictions.csv results/run01
```

Dùng một thư mục kết quả mới cho mỗi lần chạy. Các ca kiểm thử chỉ dùng dữ liệu tổng hợp.

Mỗi dòng CSV là một dự đoán ngoài mẫu, gồm `split` (seen hoặc unseen), `channel_id`, `video_id`, `label`, `pred_ml`, `h_maj`, `h_last`. Bốn cột cuối chỉ nhận 0 hoặc 1. H-0 tự sinh. Có thể thêm `score_ml` liên tục (điểm càng cao càng thiên về lớp 1) để tính AUC. Giữ một dòng cho mỗi cặp split và video_id. Không trộn các mô hình, k hoặc lần lặp trong một file.

Đổi tên channel_id từ cột channel khi ghép bảng kênh, đổi display_id thành video_id. Dùng upload_date theo thời gian và kiểm tra thứ tự khi nhiều video đăng cùng ngày (dùng `flag_same_day_uploads()` trong `labels_and_heuristics.py`). Từ bản chuẩn hóa 29/12/2026, `add_heuristics(..., require_full_history=True)` mặc định đòi hỏi đủ `k` nhãn hợp lệ liền trước để tính `h_maj` và sinh sẵn cột `h_0` (hằng số `0.0`), khớp §5.8 và §6.1 (chỉ khi cần kiểm tra cửa sổ chưa đủ `k` như ví dụ tính tay 8 dòng mới truyền `require_full_history=False`). Chỉ dùng nhãn và đặc trưng đã có tại thời điểm dự đoán. Script đánh giá không kiểm chứng được điều này từ file dự đoán.

- `channels.csv` ghi số video, số nhãn dương, accuracy, F1 từng phương pháp và AUC của ML nếu có điểm. Ô trống chỉ metric không xác định.
- `comparisons.csv` ghi sáu cặp split × luật. Chênh lệch = ML trừ luật, làm tròn 12 chữ số trước khi xếp hạng để tránh tách các giá trị hòa vì sai số dấu phẩy động. Chỉ hai hàng primary có p_holm. Các p khác chỉ để thăm dò. Xem [proposal §6](../team-synthesis/proposal.md).
- `summary.csv` ghi số kênh hợp lệ, trung bình và trung vị theo từng metric và chế độ. Các kênh có trọng số bằng nhau.

Tham khảo [Wilcoxon trong SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wilcoxon.html).

## Mini-pilot YouNiverse

Chạy từ gốc repo với Python 3.11.9. Chuẩn bị [ba file gốc và kiểm tra SHA-256](../data/raw/README.md). Cài dependencies trong môi trường ảo đang kích hoạt.

```powershell
python -m pip install -r scripts/requirements.txt
python -m unittest discover -s scripts/tests -v
python scripts/mini_pilot.py --out results/replay01
```

Có thể chỉ định `--raw` nếu dữ liệu ở nơi khác. Khi bỏ `--out`, mặc định là `results/mini-pilot`. Script từ chối ghi đè thư mục có sẵn. Dùng thư mục mới khi chạy lại. So sánh ba file cùng tên bằng `Get-FileHash` trên cùng môi trường.

[Báo cáo mini-pilot](../team-synthesis/mini-pilot.md) mô tả chọn mẫu, ngưỡng và giới hạn hồi cứu. `channel_results.csv` chứa metric theo kênh và seed. `summary.csv` tổng hợp theo seed và nhóm, với `n_train` là kích thước tập huấn luyện chung, `median_delta` và `sd_delta` tính cho ML trừ H-maj theo kênh. `statistical_tests.csv` có p Holm cho H-maj trong từng seed. Không cộng dồn số quan sát giữa các seed.

## Cỡ mẫu cho §6.4

Chạy `python scripts/power_analysis.py` từ thư mục gốc. Script chỉ tạo mô phỏng thiết kế, không sử dụng quan sát thực nghiệm. Mỗi dòng là 10.000 lần lặp với seed gốc 20261229. N tính theo kênh trong mỗi chế độ. Hai cột chênh lệch được sinh độc lập, cột thứ nhất có dịch chuyển `shift`, cột kia có dịch chuyển 0. `sigma` là SD trước làm tròn theo `step`. `zero_rate` là tỷ lệ cặp hòa của cột thứ nhất. `rejection` là tỷ lệ bác bỏ ở cột thứ nhất sau Holm (α gia đình 0,05), `mc_se` là sai số chuẩn Monte Carlo. Khi shift = 0, rejection đo sai lầm loại I của riêng cột thứ nhất. Kết quả chỉ áp dụng dưới các giả định đã nêu.

## G3 · ROC-AUC (nháp 31/12)

Giữ nguyên script accuracy để tái lập pilot v0.6. Xem [§6](../team-synthesis/proposal.md) cho thiết kế mới. Kiểm thử bằng `python -m unittest discover -s scripts/tests`. Chạy `python scripts/auc_power.py` để in lại [bảng mô phỏng](../results/auc_power_synthetic.csv), seed 20261231. Không cần dữ liệu thật. Các cột positive_one/both là tỷ lệ cận dưới bootstrap vượt 0 ở một/cả hai chế độ. margin_both yêu cầu thêm Δ ≥ 0,03 ở cả hai. fold_positive_both kiểm tra hai cận dưới t trên trung bình fold. margin_and_fold_both đòi hỏi cả margin_both và fold_positive_both. Các kịch bản cùng N và số fold dùng lại nhiễu khi thay đổi shift. Trọng số bootstrap dùng chung trong từng lô 100 lần mô phỏng. Kết quả là ước lượng thăm dò.

Giao diện sau khi mở gate: `python scripts/auc_evaluation.py predictions.csv results/auc-run01`. Một file cho một cấu hình chính, với cột `phase,split,channel_id,video_id,seed,fold,label,p1,p2,r1,r2`. phase là validation hoặc test, split là seen hoặc unseen. Mỗi video cần 5 seed giống nhau, nhãn 0/1 và 4 điểm hữu hạn (cao hơn nghĩa là khả năng vượt median cao hơn). Hai luật cố định qua seed. Cần xác minh ID tách tập, cutoff và provenance upstream. Chạy với validation cố định khi phân tích độ nhạy để giữ cùng cặp. Script sinh channels.csv và auc.csv trong thư mục mới. meets_split chỉ kiểm tra điều kiện của một chế độ. fold_low/high dùng sai số chuẩn cụm với hiệu chỉnh G/(G−1) và t với G−1 bậc tự do, bỏ trống nếu chỉ một cụm. Không tự quyết định adoption.

## G1 · lọc kênh v2

Từ gốc repo, cài `python -m pip install -r scripts/requirements.txt`. Cần dung lượng tạm cho DuckDB, ưu tiên ổ chứa thư mục .venv. Xem [điều kiện từng bước](../team-synthesis/feature-dictionary.md).

- `python scripts/filter_v2.py --helper` dùng H, Ch, TS, xuất `results/v2_filter_helper.csv` (sơ bộ).
- `python scripts/filter_v2.py` dùng M, Ch, TS, xác minh byte và MD5 của M, xuất `results/v2_filter_full.csv` có SHA-256. Không giải nén ra đĩa. Chạy lại thay bảng cùng tên.
- `lag_days=7` là tuần trước, `0` là tuần đăng. Các dòng 5 là phương án song song trên bước 4, gồm `5_both` (đủ tiêu đề và tag), `5_title` (có tiêu đề), `5_either` (ít nhất một trường). Chỉ kiểm văn bản của video đích. Kết quả là số đếm khả thi, chưa phải tập huấn luyện hoặc kiểm tra.

## G3 · Kiểm tra khả thi trước khi khóa split

Chạy từ gốc repo trong môi trường .venv với dependencies của scripts/requirements.txt. Cần file M đã xác minh, Ch, TS và kết quả G1. Hai lệnh chỉ đếm điều kiện dữ liệu và tính cỡ mẫu theo giả định.

```powershell
python -B scripts/auc_targets.py
python -B scripts/auc_feasibility.py
```

Bước đầu dùng lại bộ lọc G1 tuần đã kết thúc, k = 20. Tính nhãn snapshot trước khi lọc video đích theo subscriber, title hoặc tag để không làm thay đổi 20 video lịch sử. Đối chiếu SHA-256, tổng số kênh và video với cả hai dòng 5_title và 5_both. File .venv/v2_targets.parquet chỉ dùng cục bộ. Chạy lại bước đầu khi đổi dữ liệu hoặc bộ lọc. Không công bố ID hay nhãn.

[Phân bố khả thi](../results/auc_feasibility.csv) có hai điều kiện văn bản và ba thiết kế tạm. within dùng các biên floor(0,7n), floor(0,8n) theo thứ tự thời gian từng kênh. calendar bắt đầu validation 01/10/2018, test 01/01/2019. earlier bắt đầu tương ứng 01/07/2018 và 01/10/2018. Các ngày biên thuộc kỳ sau. Ngày dựa trên thời điểm đăng, không đảm bảo lượt xem snapshot đã có trước cutoff. Các mức tối thiểu train/validation/test là 1/1/2 (kiểm tra biên), 20/5/10 và 20/5/20. Đây là tiền kiểm trên lịch sử từng kênh để tìm tập đích chung. Với unseen, lịch sử trước cutoff của kênh test không được dùng để fit hoặc tuning. Validation unseen phải dành kênh khác.

enough đếm kênh đủ số đích. test_zero và test_one đếm kênh test chỉ có lớp 0 hoặc chỉ lớp 1. auc_valid đếm kênh test có hai lớp. test_videos đếm đích test của các kênh này. val_and_test_mixed là thông tin bổ sung về độ phủ cho seen. Không lấy mẫu dựa trên nhãn test. Chọn ID theo điều kiện lịch sử, giữ kênh một lớp trong báo cáo mẫu số và các metric tính được. Phải loại kênh pilot khỏi final test trước khi khóa ID. Các số đếm chưa trừ pilot hay kênh dành riêng cho validation.

[Bảng cỡ mẫu](../results/auc_n_planning.csv) lấy available từ both/calendar/20–5–10. required_n là số kênh có AUC xác định cần cho từng chế độ, theo bội số cụm cân bằng. Khi không đạt mục tiêu, để trống required_n và báo kết quả ở evaluated_n lớn nhất khả thi. Với G cụm độc lập, m = N/G và ICC = ρ, SE = SD × sqrt((ρ + (1−ρ)/m)/G). Giả sử trung bình cụm chuẩn độc lập, dùng t không trung tâm G−1 bậc tự do, tham số Δ/SE. positive_one là xác suất cận dưới CI t 95% vượt 0 khi Δ = 0,03. null_one kiểm tra cùng xác suất khi Δ = 0. joint_lower = max(0, 2 × positive_one − 1) là cận dưới xác suất cả hai chế độ có cận dưới dương dưới cùng giả định biên. Không cần giả định hai chế độ độc lập. Cách tính này bổ sung kiểm tra độ nhạy theo cụm, không đánh giá xác suất đạt toàn bộ điều kiện adoption hay thay thế bootstrap kênh. Không coi các fold có train chồng lấn là cụm độc lập mặc định. Hai cột at_1200_one và at_1200_joint_lower dùng N kế hoạch 1.200 khi khả dụng.
