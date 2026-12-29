# Research Proposal — BẢN NHÁP v0.5

> Bản nháp v0.5 (27/12/2026) để xin ý kiến GVHD ngày 28/12. Các ô *[chờ …]* do nhóm/GVHD chốt. Người phụ trách từng mục ghi ở đầu mục; PL ghép và nộp.

**Tên đề tài (dự kiến):** Mô hình học máy xuyên kênh có dự đoán tốt hơn luật đơn giản hay không? Dự đoán video vượt mức xem thông thường của kênh YouTube cỡ vừa trên kênh chưa thấy
**Nhóm:** *[Tên nhóm]* — NCKH FALL 2026 · **Topic code:** *[RT-…]*
**Thành viên:** Lê Tuấn Kiệt (PL), Đặng Hồng Phước (DG), Cao Trần Anh Khoa (LR), Vũ Tiến Đơn (MS), Nguyễn Phan Huy Bách (RW)
**GVHD:** L.T.Q.Chi · **Version:** 0.5 · **Xung đột lợi ích:** Không có

## §1 Giới thiệu sơ lược (viết sau cùng, ≤ 250 từ)

*Người phụ trách: Lê Tuấn Kiệt (PL)*

*[Viết sau khi chốt §2–§8. Năm ý: bối cảnh → khoảng trống → RQ1 nguyên văn → cách làm (YouNiverse, LightGBM vs luật heuristic, accuracy theo kênh, Wilcoxon ghép cặp) → kết quả mong đợi. 4–6 từ khoá.]*

## §2 Problem Statement

*Người phụ trách: Nguyễn Phan Huy Bách (RW), Lê Tuấn Kiệt (PL)*

**Bối cảnh.** Creator kênh nhỏ và vừa cần biết trước khi đăng một video có khả năng làm tốt hơn mức thường lệ của kênh hay không. Các công cụ phân tích hiện chỉ báo số liệu quá khứ.

**Nghiên cứu đã làm.** Nhiều paper đạt kết quả cao khi dự đoán lượt xem YouTube bằng học máy, ví dụ Endait et al. 2025 (XGBoost R² 0,96), Chang & Chien 2025 (accuracy 99,24%), Sangwan & Bhatnagar 2025 (R² 0,986). Gần đề tài nhất là Tyulemissova et al. 2026, dùng YouNiverse và so LightGBM với baseline chỉ dùng số subscriber (R² 0,776 vs 0,548), nhưng ở cấp kênh.

**Khoảng trống.** (1) Các kết quả cao phụ thuộc dữ liệu sau khi đăng: Endait 2025 chỉ còn R² 0,04 khi chỉ dùng đặc trưng trước khi đăng. (2) Không paper nào trong 34 bài đánh giá trên kênh chưa thấy. (3) 29/34 bài không so với luật đơn giản theo lịch sử kênh. (4) Chưa bài nào làm ở cấp video kế tiếp với ngưỡng tương đối của chính kênh, cho kênh 10k–100k.

**Lợi ích nếu lấp khoảng trống.** *[câu lợi ích ở rq-validation.md mục 5]*

**Đóng góp dự kiến.** (1) Bằng chứng thực nghiệm ghép cặp: mô hình chung so với luật lịch sử kênh, trên kênh đã thấy và chưa thấy, báo cả khi không bác bỏ H0. (2) Danh sách kênh, script tạo nhãn và đặc trưng công khai để chạy lại. Nhãn tính mới: **extension** của Tyulemissova et al. 2026.

## §3 Related Work

*Người phụ trách: Nguyễn Phan Huy Bách (RW)*

Tổng hợp theo 4 nhóm (34 bài, chi tiết ở `evidence-table-merged.md`): (a) dự báo từ lượt xem sớm (LARM 2017, Trzciński 2017, F7NML 2020, Mishra 2018, Rizoiu 2017); (b) ML dạng bảng trên metadata + tương tác (Manikandan 2022, Endait 2025, Prachi 2024, Shaikh 2022); (c) nội dung/thumbnail (ViViD 2023, Jang 2024); (d) nhiều kênh, có đặc trưng kênh (Hoiles 2017, Chang & Chien 2025, Tyulemissova 2026).

**Bảng khác biệt với công trình gần nhất**

| Yếu tố | Tyulemissova et al. 2026 | Nhóm | Khác ở đâu |
|---|---|---|---|
| Dữ liệu | YouNiverse, 131.105 kênh > 10k subscriber | YouNiverse, kênh 10k–100k tại tuần đăng | Giới hạn cỡ kênh; subscriber lấy theo tuần, không theo lúc crawl |
| Đơn vị dự đoán | Kênh (peak weekly view growth; viral top 10%) | Video kế tiếp của kênh | Cấp video |
| Nhãn | Toàn cục theo category | Vượt median k video trước của chính kênh | Ngưỡng tương đối theo kênh |
| Đặc trưng | Thống kê chuỗi theo tuần (gồm time-to-peak, decay) | Chỉ thông tin có trước khi đăng + lịch sử kênh | Tránh rò rỉ |
| Đối chứng | Baseline tuyến tính chỉ subscriber | Luật heuristic theo lịch sử kênh | Đối chứng gần thực tế creator |
| Đánh giá | Ngẫu nhiên 80/20 + 5-fold; temporal split theo thời điểm peak | Theo thời gian (kênh đã thấy) và theo kênh — GroupKFold (kênh chưa thấy) | Có kênh chưa thấy |

*[Việc bắt buộc trước khi viết §3: tìm theo tên chuẩn của hiện tượng — cold-start, data leakage, group/entity split — và snowball từ bài gần nhất.]*

## §4 Research Questions

*Người phụ trách: Lê Tuấn Kiệt (PL)*

**RQ1 (giữ nguyên của GVHD):** For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

**H0 (kênh chưa thấy):** Accuracy theo kênh của mô hình ML **không khác** luật heuristic. **H1:** có khác. Kiểm định: Wilcoxon signed-rank ghép cặp theo kênh, hai phía, α = 0,05; lặp lại cho kênh đã thấy, hiệu chỉnh Holm cho 2 phép thử.

**Ngưỡng chấp nhận thực tiễn:** δ = 0,05 cho trung vị chênh lệch accuracy ghép cặp (ML trừ H-maj). Mức tăng 5 điểm phần trăm tương ứng thêm một dự đoán đúng trên 20 video ở kênh điển hình. Đây là tiêu chí thiết kế trước thực nghiệm chính, chưa được khảo sát với người dùng.

**Mục tiêu:** đo mức chênh lệch dự đoán giữa mô hình chung và luật đơn giản, tách theo kênh đã thấy / chưa thấy.
**Phạm vi:** kênh tiếng Anh 10k–100k subscriber trong YouNiverse, video 2017–2019; **không** gồm thumbnail, nội dung video, likes/comments, YouTube Shorts.

## §5 Experiment Protocol

*Người phụ trách: Cao Trần Anh Khoa (LR) — 5.1–5.2, 5.4–5.10 (đã hoàn thiện 29/12/2026); Đặng Hồng Phước (DG) — 5.3*

### 5.1. Công cụ, mô hình và môi trường tái lập

- **Môi trường khóa phiên bản** (theo `scripts/requirements.txt` và `scripts/README.md`, đã kiểm thử ngày 28/12/2026): Python 3.11.9, `numpy==2.4.6`, `pandas==3.1.2`, `scipy==1.15.3`, `pyarrow==27.0.0`, `lightgbm==4.6.0`. Khi bổ sung hai mô hình phụ ở Giai đoạn 3, khóa thêm phiên bản cố định của `scikit-learn` vào `scripts/requirements.txt` và `notes.md` trước khi chạy thực nghiệm chính.
- **Mô hình học máy:**
  - *Mô hình chính (dùng cho 2 kiểm định khẳng định ở §6.2–§6.3):* **LightGBM** (`objective="binary"`, xuất xác suất liên tục `score_ml` để tính ROC-AUC và nhãn nhị phân `pred_ml = 1[score_ml >= 0,5]`, chạy đơn luồng `num_threads=1` để bảo đảm tái lập từng byte).
  - *Mô hình phụ (mô tả và kiểm tra tính bền vững giữa các họ mô hình, không dùng để chọn p-value):* **Random Forest** và **Logistic Regression** (`scikit-learn`).
  - Không dùng mô hình ngôn ngữ lớn (LLM) trong bất kỳ bước dự đoán hay gán nhãn nào.
- **Mã nguồn chuẩn hóa và kiểm thử tự động (`scripts/`):**
  - `scripts/labels_and_heuristics.py`: tính `ref_median`, nhãn `label`, ba luật đối chứng (`h_maj`, `h_last`, `h_0`) và cờ trùng ngày đăng `flag_same_day_uploads`; đã duyệt và kiểm thử tự động qua 8 ca kiểm thử tổng hợp tại `scripts/tests/test_labels_and_heuristics.py` (gồm 3 ca tính tay trong `scripts/README.md`, điều kiện đủ $2k$ video lịch sử, chống rò rỉ giữa kênh và xử lý giá trị thiếu/âm).
  - `scripts/compute_metric.py`: tính accuracy/F1/AUC theo kênh, Wilcoxon signed-rank ghép cặp, rank-biserial $r$ và hiệu chỉnh Holm (`scripts/tests/test_compute_metric.py`).
  - `scripts/mini_pilot.py`: đường ống đầu-cuối trên dữ liệu YouNiverse gốc, đã chạy tái lập giống nhau từng byte trên 10 kênh (`team-synthesis/mini-pilot.md`, `scripts/tests/test_mini_pilot.py`).

### 5.2. Prompt

Không áp dụng. Thực nghiệm hoàn toàn dùng học máy dạng bảng có giám sát và các luật heuristic xác định; không sử dụng LLM để sinh dự đoán hay chấm nhãn.

### 5.3. Dữ liệu và pipeline *(phần của Đặng Hồng Phước — DG, giữ nguyên bản nháp chờ DG cập nhật)*

YouNiverse (Horta Ribeiro & West, ICWSM 2021; Zenodo 4650046; version 1.1, license CC BY 4.0). File dùng: `df_channels_en.tsv.gz` (6,0 MB), `df_timeseries_en.tsv.gz` (571,1 MB), `yt_metadata_helper.feather` (2.831 MB) — tổng ≈ 3,4 GB, không cần file comments (> 77 GB) hay file văn bản 13,6 GB trừ khi dùng đặc trưng tiêu đề/tag (xem `data/raw/README.md`). Chọn kênh: tất cả kênh có 10k–100k subscriber tại tuần đăng video *[hoặc lấy mẫu phân tầng theo category nếu quá lớn]*. Video: đăng 01/2017 – 07/2019 *[chờ chốt]* để lượt xem lúc crawl gần bão hoà. Nhãn: 1 nếu views > median views của **k = [10]** video liền trước cùng kênh. Đặc trưng: thời lượng, category, ngày/giờ đăng, độ dài tiêu đề/mô tả, số tag; lịch sử kênh (median/mean log-views k video trước, tỷ lệ vượt median gần đây, khoảng cách giữa hai lần đăng, subscriber tuần đăng, tuổi kênh).

### 5.4. Gán nhãn tự động và điều kiện lịch sử sạch

- Không cần gán nhãn tay; nhãn nhị phân $y_{c,t} \in \{0, 1\}$ được tính hoàn toàn tự động qua `scripts/labels_and_heuristics.py:add_labels()` trên dữ liệu đã sắp theo `(channel_id, upload_date, video_id)`:
  $$\text{ref\_median}_{c,t} = \operatorname{median}(v_{c,t-k}, \dots, v_{c,t-1}), \qquad y_{c,t} = \mathbb{I}\!\left[v_{c,t} > \text{ref\_median}_{c,t}\right]$$
  chỉ dùng đúng $k$ video hợp lệ liền trước (`shift(1)`, không bao gồm video đích) và bất đẳng thức chặt `>` (bằng đúng median gán `0`).
- **Xử lý thiếu/lỗi và độ dài lịch sử:** bất kỳ dòng nào thiếu đủ $k$ video hợp lệ trước đó, hoặc có `view_count` thiếu (`NaN`), âm hay không hữu hạn, đều nhận `label = NaN` (tuyệt đối không gán mặc định `0`). Vì `H-maj` đòi hỏi đủ $k$ nhãn quá khứ hợp lệ (`require_full_history=True`) và mỗi nhãn quá khứ lại cần $k$ video trước nó, video sớm nhất đủ điều kiện đưa vào đánh giá là video thứ $2k + 1$ của chuỗi sạch liên tiếp (với $k = 10$ là video thứ **21**, khớp §6.1).
- **Trùng ngày đăng:** do `yt_metadata_helper.feather` chỉ lưu `upload_date` ở mức ngày (`00:00:00`), thứ tự giữa hai video đăng cùng ngày của cùng một kênh không xác định được từ dữ liệu. Pipeline dùng `flag_same_day_uploads()` và loại mọi cửa sổ $2k + 1$ chứa ngày đăng trùng hoặc `video_id` trùng/thiếu, đồng thời ghi log số video và số kênh bị loại ở từng bước lọc.

### 5.5. Số lần chạy và kiểm soát tính ngẫu nhiên

- Chạy cố định **$K = 5$ seed** đã khóa trước cho mô hình ML (dãy liên tiếp từ seed gốc, ví dụ `20261228..20261232` như mini-pilot; cố định seed cho chia mẫu, bagging, chọn đặc trưng và `num_threads=1`). Các luật heuristic mang tính tất định nên không phụ thuộc seed.
- Ở mini-pilot, báo cáo **trung vị qua 5 seed** (kèm khoảng min–max) và kiểm tra độ ổn định theo từng seed (`mini-pilot.md`). Ở thực nghiệm chính, lấy **trung vị accuracy qua 5 seed trên cùng tập video của từng kênh** trước khi tính chênh lệch ghép cặp $d_i$ để mỗi chế độ chỉ kiểm định Wilcoxon đúng một lần (khớp §6.2). Tuyệt đối **không** gộp 5 seed trên cùng tập kênh thành $5N$ cặp độc lập và không chọn seed theo p-value.

### 5.6. Thứ tự chạy và quy trình thực thi

Mọi cấu hình chạy trên cùng tập kênh/video đã qua bước lọc và kiểm toán độc lập theo đúng 4 bước nối tiếp:

1. **Xác thực đầu vào và tạo nhãn:** kiểm tra SHA-256 của 3 file YouNiverse gốc (`data/raw/README.md`), ghép điều kiện tuần 10.000–100.000 subscriber, chạy `add_labels()` và `add_heuristics(require_full_history=True)`, lọc cửa sổ $2k+1$ sạch và chạy hàm kiểm toán độc lập `audit()` xác nhận lại từng nhãn và luật trên tập cuối.
2. **Tách tập theo hai chế độ:**
   - *Kênh đã thấy (`seen`):* tách theo thời gian nghiêm ngặt trong từng kênh ($\max t_{\text{train}} < \min t_{\text{test}}$).
   - *Kênh chưa thấy (`unseen`):* tách theo `GroupKFold` trên `channel_id` (tập kênh huấn luyện và kiểm tra hoàn toàn rời nhau; mọi bước imputation, encoding, scaling và chọn siêu tham số chỉ khớp trên fold huấn luyện).
3. **Huấn luyện và sinh dự đoán:** lần lượt huấn luyện mô hình chính (LightGBM) và mô hình phụ (RF, LR) qua đủ $K = 5$ seed; xuất dự đoán ngoài mẫu định dạng chuẩn (`split, channel_id, video_id, label, pred_ml, score_ml, h_maj, h_last, h_0`) vào thư mục chạy mới (từ chối ghi đè thư mục cũ).
4. **Đánh giá và lưu nhật ký:** chạy `scripts/compute_metric.py` để sinh `channels.csv`, `summary.csv`, `comparisons.csv`; ghi phiên bản thư viện, tham số, thời gian chạy và thống kê loại bỏ vào log và `notes.md`.

### 5.7. Đạo đức nghiên cứu

- Nghiên cứu không có người tham gia thí nghiệm và không can thiệp lên hệ thống YouTube đang vận hành.
- Toàn bộ dữ liệu sử dụng là tập công khai YouNiverse v1.1 (Zenodo 4650046, giấy phép CC BY 4.0, trích dẫn đầy đủ Horta Ribeiro & West, 2021); không thu thập bình luận hay dữ liệu định danh cá nhân người xem, không vượt cơ chế bảo vệ nền tảng.
- Cam kết công bố đầy đủ cả kết quả âm (nếu không bác bỏ $H_0$ hoặc ML kém hơn luật heuristic) và công khai mã nguồn/danh sách kênh để tái lập.

### 5.8. Đối chứng công bằng (thống nhất với §6.1–§6.2 và `scripts/compute_metric.py`)

Mọi mô hình ML và luật heuristic được chấm trên **cùng tập video kiểm tra hợp lệ** (đủ $2k$ video lịch sử sạch) trong cùng chế độ `seen`/`unseen`, không truy cập bất kỳ biến tương lai nào:

- **`H-maj` (đối chứng chính — khóa trước cho 2 phép kiểm định khẳng định + Holm ở §6.2–§6.3):** đoán `1` nếu có ít nhất $50\%$ trong đúng $k$ nhãn liền trước của chính kênh bằng `1` ($2 \sum_{j=1}^{k} y_{c,t-j} \ge k$, tính bằng tổng nguyên trong `labels_and_heuristics.py` để tránh sai số dấu phẩy động), ngược lại đoán `0`. Được chọn làm đối chứng chính vì dùng cùng độ dài lịch sử $k$ với định nghĩa nhãn.
- **`H-last` (đối chứng phụ, chỉ mô tả):** lặp lại nhãn của video liền trước cùng kênh ($\hat{y}_{c,t} = y_{c,t-1}$).
- **`H-0` (đối chứng phụ, chỉ mô tả — đã thống nhất với §6.1 và `compute_metric.py`):** luật hằng số **luôn đoán `0`** ("không vượt median"). Quy ước này nhất quán hoàn toàn với kiểm tra `h_0 == 0` trong `scripts/compute_metric.py`, tránh mơ hồ khi lớp đa số biến thiên theo từng kênh/fold, và phù hợp bản chất bất đẳng thức chặt `>` trên phân phối lượt xem lệch phải (mini-pilot ghi nhận tỷ lệ lớp `1` là 43,6% trên seen và 45,0% trên unseen). Nếu cần so thêm luật lớp đa số học từ tập huấn luyện, sẽ tách thành phân tích thăm dò riêng.

### 5.9. Metric không tự xác nhận và hàng rào chống rò rỉ đặc trưng

- Accuracy theo kênh (metric chính), F1 lớp 1 và ROC-AUC (metric phụ) đều tính trên nhãn suy trực tiếp từ `view_count` thật trong dữ liệu gốc, không dùng mô hình hay LLM làm giám khảo.
- **Hàng rào kiểm tra tự động trước khi huấn luyện:** assert loại bỏ tuyệt đối mọi trường sau khi đăng của video đích (`view_count`, `like_count`, `dislike_count`, `comment_count`), không dùng `subscribers_cc` lúc crawl làm đặc trưng hay bộ lọc, và không dùng thống kê tính trên cả tập kiểm tra.
- **Minh bạch tính hồi cứu (retrospective scope):** do `view_count` của cả video đích lẫn $k$ video lịch sử trong YouNiverse đều là ảnh chụp tại ngày crawl cuối 2019 (thiếu chuỗi lượt xem theo ngày của từng video), mọi đặc trưng lịch sử lượt xem và nhãn quá khứ đều được báo cáo rõ là **đánh giá hồi cứu** (khớp §6.1 và `mini-pilot.md`), không diễn giải quá mức thành hiệu quả triển khai thời gian thực trước khi đăng.

### 5.10. Phân loại thất bại (`fail_type`) và quy tắc dừng

- **Phân loại thất bại:** mọi lỗi hoặc ngoại lệ loại bỏ bản ghi trong quá trình chạy được gán mã `fail_type` cố định trong log và tóm tắt ở `notes.md`:
  - `DATA_INTEGRITY`: sai SHA-256 file gốc, thiếu cột bắt buộc, lỗi parse ngày, hoặc `view_count` thiếu/âm/không hữu hạn.
  - `HISTORY_INCOMPLETE`: kênh hoặc video không đủ $2k$ video lịch sử liên tiếp đạt điều kiện 10k–100k subscriber.
  - `AMBIGUOUS_ORDER`: trùng `upload_date` giữa các video trong cùng cửa sổ $2k+1$ của cùng kênh (phát hiện bởi `flag_same_day_uploads()`).
  - `SPLIT_LEAKAGE`: vi phạm mốc thời gian (`max_train >= min_test`), trùng `video_id`, hoặc có kênh giao nhau giữa train và unseen test — chương trình dừng ngay bằng `ValueError`.
  - `MODEL_RUNTIME`: lỗi huấn luyện, tràn bộ nhớ (OOM) hoặc vượt giới hạn thời gian chạy.
  - `METRIC_UNDEFINED`: kênh kiểm tra chỉ có một lớp (ROC-AUC không xác định) hoặc $2\text{TP}+\text{FP}+\text{FN}=0$ (F1 để trống `N/A` theo §6.2, không thay bằng 0).
- **Quy tắc dừng:** thực thi trọn vẹn toàn bộ $N$ kênh hợp lệ (sau khi chốt cỡ mẫu và $\delta$ theo §6.4) $\times$ $K = 5$ seed cho cả hai chế độ `seen` và `unseen`. Không dừng sớm khi quan sát thấy $p < 0{,}05$ và không bổ sung/lược bớt kênh hay seed sau khi đã xem kết quả kiểm định. Mọi điều chỉnh phạm vi do giới hạn phần cứng (như lấy mẫu phân tầng) phải ghi thành amendment trong `notes.md` trước khi chạy lại.

## §6 Evaluation Plan

*Người phụ trách: Vũ Tiến Đơn (MS)*

### 6.1. Đơn vị so sánh và tập kiểm tra

Mỗi video có một dự đoán ngoài mẫu cho từng phương pháp trong từng chế độ. Với kênh đã thấy, chỉ kiểm tra trên phần thời gian sau tập huấn luyện của chính kênh. Với kênh chưa thấy, ghép các dự đoán ngoài fold từ GroupKFold theo kênh. Không dùng video của kênh kiểm tra để khớp mô hình, tiền xử lý hay chọn siêu tham số. Lịch sử kênh mới chỉ dùng làm đầu vào khi thật sự quan sát được tại thời điểm dự đoán.

Giữ cùng tập video cho LightGBM, H-maj, H-last và H-0. H-0 cố định ở 0 như trong mini-pilot, đo hiệu quả của việc luôn dự đoán không vượt median mà không cần ước lượng tỷ lệ lớp. Phân tích chính dùng k = 10. Cần đủ k nhãn quá khứ để tính H-maj, mỗi nhãn lại cần k video trước đó. Nếu lịch sử đầy đủ, video sớm nhất đủ điều kiện là video thứ 21. Loại các hàng chưa đủ lịch sử trước khi tính điểm và báo số video, số kênh bị loại. Kiểm tra thời điểm khả dụng của từng đặc trưng và nhãn quá khứ. Lượt xem tại ngày crawl có thể chứa thông tin sau ngày đăng video đích. Khi thiếu mốc quan sát lịch sử, ghi rõ đây là đánh giá hồi cứu và không suy ra hiệu quả triển khai trước đăng.

### 6.2. Metric và đối chứng

Accuracy của mỗi kênh bằng số dự đoán đúng chia số video kiểm tra của kênh đó. Mỗi kênh đóng góp một cặp điểm, bất kể số video. Báo số kênh, số video, trung bình và trung vị accuracy theo kênh của từng phương pháp. Báo F1 lớp 1 theo kênh (N/A nếu 2TP + FP + FN = 0). AUC của ML dùng điểm liên tục trên kênh có cả hai lớp. Báo số kênh tính được mỗi metric phụ, không thay N/A bằng 0.

H-maj là đối chứng chính vì dùng cùng độ dài lịch sử với nhãn. Với thực nghiệm chính, lấy trung vị accuracy qua 5 seed trên cùng video của từng kênh trước khi tính chênh lệch. Mỗi chế độ chỉ kiểm định một lần. H-last, H-0 và các mô hình phụ dùng để mô tả, không chọn đối chứng theo p-value. Nếu nhóm muốn kiểm định khẳng định cả ba luật, phải sửa §3 và script trước khi phân tích, áp dụng Holm cho sáu phép so sánh.

### 6.3. Kiểm định và ý nghĩa thực tiễn

Trong mỗi chế độ, đặt dᵢ = accuracy ML − accuracy H-maj trên cùng kênh i. Kiểm tra tính độc lập giữa các kênh và độ đối xứng của chênh lệch. Dưới giả định đối xứng, H0 là phân phối chênh lệch có tâm 0, H1 là tâm khác 0. Dùng Wilcoxon signed-rank hai phía. Nếu chênh lệch bất đối xứng rõ, báo giới hạn diễn giải và đối chiếu bằng kiểm định dấu. Các kênh dùng chung mô hình theo fold nên kết quả suy luận có điều kiện trên cách chia và huấn luyện.

Báo trung vị d trên toàn bộ kênh, số cặp khác 0, W, p gốc, p hiệu chỉnh Holm và r rank-biserial ghép cặp = (T⁺ − T⁻)/(T⁺ + T⁻). Bỏ d = 0 khi xếp hạng, dùng hạng trung bình khi hòa. Khi tất cả bằng 0, ghi W = 0, p = 1 theo quy ước và r không xác định. Dùng hoán đổi dấu đầy đủ đến 16 cặp khác 0, sau đó xấp xỉ chuẩn có điều chỉnh hạng hòa. Báo rõ xấp xỉ khi mẫu nhỏ.

Bác bỏ H0 khi p Holm < 0,05. Chỉ kết luận ML cải thiện có ý nghĩa thực tiễn trong chế độ tương ứng khi hiệu ứng cùng chiều dương và trung vị d đạt ngưỡng δ > 0 đã chốt trước. Nếu không bác bỏ H0, báo chưa đủ bằng chứng về khác biệt. Kết luận tương đương cần biên và phép kiểm định riêng.

### 6.4. Cỡ mẫu và độ nhạy

Kiểm tra dữ liệu ngày 28/12 cho 110.999 kênh có ít nhất một video thỏa điều kiện tuần và 73.041 kênh có từ 21 dòng như vậy ([cách đếm](../data/raw/README.md)). Hai số này là giới hạn sơ bộ theo quy ước lọc trong kỳ, chưa phải số cặp kiểm định. [Mini-pilot hồi cứu](mini-pilot.md) dùng 381 video huấn luyện, 236 video kiểm tra trên 5 kênh đã thấy và 151 trên 5 kênh chưa thấy. Với 5 seed trên cùng mẫu, trung vị qua seed của trung vị chênh lệch accuracy từng kênh (LightGBM trừ H-maj) lần lượt là 0 và −5 điểm phần trăm. Độ lệch chuẩn mẫu của chênh lệch có trung vị 11,68 và 3,27 điểm phần trăm, số cặp hòa có trung vị 1 và 0. Mẫu nhỏ và lượt xem tại ngày crawl chỉ cho phép đánh giá khả thi hồi cứu. Mục tiêu **N = 200 kênh đánh giá hợp lệ mỗi chế độ**, gồm cả cặp hòa. Không nhân N với số seed. Chốt danh sách bằng seed cố định trước khi xem điểm, báo số kênh đủ điều kiện từng chế độ. Nếu thiếu, dùng toàn bộ kênh hợp lệ và ghi rõ phân tích thăm dò.

[Mô phỏng power](../scripts/power_analysis.py) gồm 10.000 lần mỗi kịch bản, Wilcoxon hai phía và Holm cho hai chế độ. Giả định chênh lệch giữa các kênh độc lập, phân phối chuẩn trước làm tròn theo bước 0,05 và giới hạn trong [−1, 1]. Một chế độ dịch +0,05, chế độ còn lại dịch 0. Với SD giả định 0,20 (cao hơn cả hai SD pilot), tỷ lệ bác bỏ giả thuyết không ở chế độ có dịch chuyển lần lượt là 46,70%, 66,66%, 79,62% và 88,76% cho N = 80, 120, 160 và 200. Chọn 200 để vượt mục tiêu 80% trên lưới này. Sai số chuẩn Monte Carlo tại N = 200 khoảng 0,32 điểm phần trăm. Nếu SD tăng lên 0,25, power giảm còn 70,22%. Power này đo khả năng phát hiện khác biệt thống kê, không bảo đảm trung vị quan sát đạt δ. Phụ thuộc do dùng chung mô hình giữa các kênh có thể làm thay đổi power.

Báo độ nhạy với k = 5, 10, 20 trên tập video chung đủ lịch sử và với hai ngưỡng δ − ε, δ + ε, trong đó ε = min(0,05, δ/2, (1 − δ)/2) với 0 < δ < 1. Nêu rõ nếu kết luận đảo chiều. Xác định trước nhóm con theo category_cc của kênh (thiếu giá trị xếp nhóm riêng), báo số kênh và trung vị chênh lệch theo từng nhóm. Mọi phân tích ngoài kế hoạch đều ghi nhãn thăm dò. Không dùng kết quả phụ để thay kết luận chính.

## §7 Threats to Validity

*Người phụ trách: Cao Trần Anh Khoa (LR — đã hoàn thiện 29/12/2026), Đặng Hồng Phước (DG — chờ rà soát bổ sung phần dữ liệu §5.3)*

| Loại | Threat (Nguy cơ đe dọa) | Cơ chế ảnh hưởng | Mitigation (Biện pháp giảm thiểu) |
|---|---|---|---|
| **Construct** | **Lượt xem là ảnh chụp lúc crawl cuối 2019 (retrospective snapshot)** | Video đăng trước vẫn có thể tích lũy lượt xem sau ngày dự đoán video đích; video mới đăng gần ngày crawl chưa bão hòa lượt xem. Cả nhãn $y$, đặc trưng lịch sử lượt xem lẫn `H-maj`/`H-last` đều chịu ảnh hưởng. | Giới hạn video đích đến hết `31/07/2019` (tối thiểu ~3 tháng trước đợt crawl 10–11/2019); so sánh trên cùng tập video giữa ML và heuristic; **khai báo rõ phạm vi đánh giá hồi cứu** và không suy rộng thành dự báo triển khai thời gian thực trước khi đăng. |
| **Construct** | **Độ lệch mốc tuần subscriber trong `df_timeseries_en.tsv.gz`** | Mốc thời gian tuần rơi vào 23:00 Chủ nhật hoặc 00:00–01:00 thứ Hai, chưa xác minh tuyệt đối đại diện đầu tuần hay cuối tuần; nếu là cuối tuần có thể chứa vài ngày sau ngày đăng. | Chuẩn hóa khóa tuần về thứ Hai gần nhất, không tự điền tuần thiếu; kiểm tra độ nhạy bằng mốc tuần đã kết thúc hoàn toàn trước ngày đăng (`t - 1 tuần`) khi dùng `subs` làm đặc trưng. |
| **Construct** | **Độ nhạy với độ dài cửa sổ $k$ và quy ước nhãn nhị phân** | Lựa chọn $k = 10$ và bất đẳng thức chặt `>` có thể làm thay đổi độ nhiễu nhãn và lợi thế của luật lịch sử. | Khóa $k = 10$ cho phân tích chính trước khi chạy và báo cáo bắt buộc phân tích độ nhạy với $k \in \{5, 10, 20\}$ trên cùng tập video đủ lịch sử (§6.4). |
| **Internal** | **Rò rỉ thông tin tương lai qua đặc trưng, chia tập hoặc tiền xử lý** | Dùng likes/comments/views của video đích, dùng `subscribers_cc` lúc crawl, để cùng kênh xuất hiện ở train và unseen test, hoặc chuẩn hóa/tinh chỉnh siêu tham số trên toàn dữ liệu sẽ thổi phồng ảo accuracy của ML. | Tách nghiêm ngặt theo thời gian (`max_train < min_test`) cho `seen` và `GroupKFold` theo `channel_id` cho `unseen`; khóa tiền xử lý và chọn siêu tham số bên trong fold huấn luyện; kiểm tra tự động qua `audit()` và bộ unit test (`scripts/tests/`). |
| **Internal** | **Thứ tự đăng mơ hồ khi nhiều video đăng cùng ngày** | `yt_metadata_helper.feather` chỉ có ngày đăng (`00:00:00`); sắp xếp theo `video_id` không bảo đảm thứ tự đăng thật giữa hai video cùng ngày, dễ làm lệch `ref_median` và `h_last`. | Dùng `flag_same_day_uploads()` phát hiện và loại mọi cửa sổ $2k + 1$ chứa ngày đăng trùng trong cùng kênh; báo cáo rõ số dòng/kênh bị loại. |
| **Internal** | **Thiếu đặc trưng văn bản/hình ảnh trong file metadata nhẹ** | `yt_metadata_helper.feather` không chứa tiêu đề, mô tả, tag hay thumbnail; mô hình ML có thể yếu thế hơn mức tối ưu nếu chỉ dùng đặc trưng cấu trúc và lịch sử kênh. | Nêu rõ phạm vi đặc trưng phi văn bản là cấu hình cơ sở công bằng và khả tái lập; nếu mở rộng sang độ dài tiêu đề/mô tả/số tag từ `yt_metadata_en.jsonl.gz` (13,6 GB), đăng ký trước thành nhánh đối chiếu riêng trên cùng tập kênh. |
| **External** | **Giới hạn ngôn ngữ, thời kỳ (2017–2019) và định dạng nền tảng** | YouNiverse chỉ gồm kênh tiếng Anh giai đoạn trước cuối 2019 (trước sự phổ biến của YouTube Shorts và thay đổi thuật toán gợi ý sau 2020) và có thiên lệch theo danh sách kênh xếp hạng SocialBlade. | Giới hạn rõ phạm vi kết luận cho kênh tiếng Anh 10k–100k giai đoạn 2017–2019 (không suy rộng sang Shorts hay hệ sinh thái hiện tại); báo cáo phân rã theo nhóm con `category_cc` định nghĩa trước. |
| **External** | **Thiên lệch sống sót và kênh hoạt động đều (activity bias)** | Yêu cầu chuỗi sạch $\ge 21$ video trong khoảng 10k–100k subscriber (và đủ số video ở cả hai kỳ cho `seen`) loại bỏ kênh mới lập, kênh đăng thưa hoặc kênh đã bị xóa trước ngày crawl. | Công bố đầy đủ phễu lọc số kênh/video qua từng bước (từ 136.470 → 110.999 → 73.041 → $N$ cuối) và giới hạn diễn giải cho nhóm kênh hoạt động ổn định. |
| **Conclusion** | **Đa kiểm định và nguy cơ chọn lọc kết quả sau khi xem số liệu** | Kiểm định đồng thời nhiều luật heuristic, nhiều mô hình phụ, nhiều seed và nhiều nhóm con làm tăng sai lầm loại I. | Khóa trước đúng **2 phép kiểm định khẳng định** (LightGBM vs `H-maj` cho `seen` và `unseen`), áp dụng hiệu chỉnh **Holm** ($\alpha = 0{,}05$); mọi so sánh khác (`H-last`, `H-0`, RF/LR, `category_cc`) chỉ mô tả/thăm dò; chạy cố định 5 seed và báo trung vị qua seed, không gộp thành $5N$ cặp độc lập. |
| **Conclusion** | **Thiếu lực mẫu (low power), bất đối xứng chênh lệch $d_i$ và ngưỡng $\delta$** | Cỡ mẫu nhỏ (như mini-pilot 5 kênh/nhóm chỉ đạt p tối thiểu 0,0625) không đủ lực phát hiện khác biệt thực; phân phối $d_i$ lệch mạnh làm giảm hiệu lực diễn giải trung vị Wilcoxon. | Chốt $\delta > 0$ và mô phỏng lực mẫu (nhắm power $\ge 0{,}80$, có tính tỷ lệ hòa) trước thực nghiệm chính (§6.4); đối chiếu thêm bằng kiểm định dấu nếu $d_i$ bất đối xứng rõ; báo độ nhạy ở $\delta \pm \varepsilon$ và xếp loại thăm dò nếu không đủ cỡ mẫu. |

## §8 Timeline, phân công, chi phí

*Người phụ trách: Lê Tuấn Kiệt (PL)*

| Giai đoạn | Việc | Người phụ trách | Mốc |
|---|---|---|---|
| 2 | rq-check, rq-validation, mini-pilot, proposal, bảo vệ | Cả nhóm, PL nộp | *[mốc GVHD]* |
| 3 | Tải dữ liệu, script, pilot | DG, LR, MS | *[…]* |
| 4 | Thực nghiệm đầy đủ, thống kê | LR, MS | *[…]* |
| 5 | Viết bài, slide | RW, PL | *[…]* |

**Chi phí:** 0 USD API. Tài nguyên: tải ≈ 3,4 GB YouNiverse (13,6 GB thêm nếu dùng đặc trưng văn bản), máy cá nhân/Colab.
**Dự phòng:** không tải được đủ dữ liệu → lấy mẫu phân tầng số kênh (qua amendment); dataset dự phòng: tự thu bằng YouTube Data API v3 (chỉ đổi qua amendment).
