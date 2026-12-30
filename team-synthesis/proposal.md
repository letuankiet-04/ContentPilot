# Research Proposal — BẢN NHÁP v0.6

> Bản nháp v0.6 (29/12/2026), cập nhật sau mini-pilot 10 kênh. Các ô *[chờ …]* do nhóm/GVHD chốt. Người phụ trách từng mục ghi ở đầu mục; PL ghép và nộp.

**Tên đề tài (dự kiến):** Mô hình học máy xuyên kênh có dự đoán tốt hơn luật đơn giản hay không? Dự đoán video vượt mức xem thông thường của kênh YouTube cỡ vừa trên kênh chưa thấy
**Nhóm:** *[Tên nhóm]* — NCKH FALL 2026 · **Topic code:** *[RT-…]*
**Thành viên:** Lê Tuấn Kiệt (PL), Đặng Hồng Phước (DG), Cao Trần Anh Khoa (LR), Vũ Tiến Đơn (MS), Nguyễn Phan Huy Bách (RW)
**GVHD:** L.T.Q.Chi · **Version:** 0.6 · **Xung đột lợi ích:** Không có

## §1 Giới thiệu sơ lược (viết sau cùng, ≤ 250 từ)

*Người phụ trách: Lê Tuấn Kiệt (PL)*

Creator kênh YouTube cỡ vừa cần biết trước khi đăng liệu một video có làm tốt hơn mức thường lệ của kênh hay không. Nhiều nghiên cứu dự đoán lượt xem bằng học máy báo kết quả cao, nhưng chủ yếu nhờ dữ liệu sau khi đăng (likes, comments, lượt xem sớm), chia dữ liệu ngẫu nhiên theo video, và hầu như không so với luật đơn giản theo lịch sử kênh. Trong 34 bài nhóm tổng hợp, không bài nào đánh giá trên kênh chưa có trong tập huấn luyện.

Đề tài trả lời câu hỏi: với các kênh có 10.000–100.000 subscriber trong YouNiverse, một mô hình học máy chung cho nhiều kênh có dự đoán tốt hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem của 10 video gần nhất cùng kênh hay không, trên cả kênh đã thấy và kênh chưa thấy khi huấn luyện.

Nhóm so LightGBM với ba luật (H-maj, H-last, H-0) trên cùng tập video, chỉ dùng thông tin có trước khi đăng. Kênh đã thấy được chia theo thời gian, kênh chưa thấy được tách bằng GroupKFold. Metric chính là accuracy theo kênh, so bằng Wilcoxon signed-rank ghép cặp và hiệu chỉnh Holm. Mini-pilot 10 kênh cho thấy quy trình chạy được; luật H-last đạt accuracy cao nhất trong mẫu nhỏ này. Vì lượt xem là ảnh chụp lúc crawl, kết quả được diễn giải là đánh giá hồi cứu. Kết quả cho biết mô hình chung có đáng dùng cho kênh mới hay không, kể cả khi câu trả lời là không.

**Từ khoá:** YouTube, dự đoán lượt xem, đánh giá kênh chưa thấy, baseline heuristic, YouNiverse, LightGBM

## §2 Problem Statement

*Người phụ trách: Nguyễn Phan Huy Bách (RW), Lê Tuấn Kiệt (PL). Từ 28/12 Kiệt viết thay phần của Bách theo quy tắc 48 giờ (notes.md).*

**Bối cảnh.** Creator kênh nhỏ và vừa cần biết trước khi đăng một video có khả năng làm tốt hơn mức thường lệ của kênh hay không. Các công cụ phân tích hiện chỉ báo số liệu quá khứ.

**Nghiên cứu đã làm.** Nhiều paper đạt kết quả cao khi dự đoán lượt xem YouTube bằng học máy, ví dụ Endait et al. 2025 (XGBoost R² 0,96), Chang & Chien 2025 (accuracy 99,24%), Sangwan & Bhatnagar 2025 (R² 0,986). Gần đề tài nhất là Tyulemissova et al. 2026, dùng YouNiverse và so LightGBM với baseline chỉ dùng số subscriber (R² 0,776 vs 0,548), nhưng ở cấp kênh.

**Khoảng trống.** (1) Các kết quả cao phụ thuộc dữ liệu sau khi đăng: Endait 2025 chỉ còn R² 0,04 khi chỉ dùng đặc trưng trước khi đăng. (2) Không paper nào trong 34 bài đánh giá trên kênh chưa thấy. (3) 29/34 bài không so với luật đơn giản theo lịch sử kênh. (4) Chưa bài nào làm ở cấp video kế tiếp với ngưỡng tương đối của chính kênh, cho kênh 10k–100k.

**Lợi ích nếu lấp khoảng trống.** Creator kênh 10k–100k và các công cụ phân tích cho creator biết có nên tin dự đoán của một mô hình huấn luyện trên kênh khác trước khi đăng video, hay chỉ cần nhìn lịch sử của chính kênh. Nếu mô hình không hơn luật đơn giản, đó cũng là bằng chứng rằng các con số R² và accuracy cao trong tài liệu khó dùng được cho kênh mới.

**Đóng góp dự kiến.** (1) Bằng chứng thực nghiệm ghép cặp: mô hình chung so với luật lịch sử kênh, trên kênh đã thấy và chưa thấy, báo cả khi không bác bỏ H0. (2) Danh sách kênh, script tạo nhãn và đặc trưng công khai để chạy lại. Nhãn tính mới: **extension** của Tyulemissova et al. 2026.

## §3 Related Work

*Người phụ trách: Nguyễn Phan Huy Bách (RW).*

### 3.1. Dự đoán mức độ phổ biến của video YouTube

[Shaikh et al. (2022)](https://doi.org/10.1007/s11192-022-04574-5) phân loại video khoa học theo việc lượt xem có vượt trung vị của tập B hay không (Table 2). ContentPilot hỏi liệu video kế tiếp có vượt mức thường lệ của chính kênh, nên ngưỡng so sánh thay đổi theo kênh và thời điểm.

### 3.2. Dự đoán trước đăng và dự báo từ quan sát sớm

[Le et al. (2025)](https://doi.org/10.1016/j.entcom.2025.100934) xây dựng EnTube từ 23.738 video của 72 kênh YouTube Việt Nam. Mô hình kết hợp tiêu đề, âm thanh, ảnh thu nhỏ, nội dung video và thẻ để dự đoán ba mức tương tác trước khi đăng. Khi mới chọn chủ đề, độ dài và ngày đăng, người sáng tạo có thể chưa có bản dựng để phân tích.

[Hoiles et al. (2017)](https://doi.org/10.1109/TKDE.2017.2682858) so sánh cấu hình dùng lượt xem ngày đầu với cấu hình bỏ biến này để ước lượng trước đăng (Fig. 3). [Mishra et al. (2018)](https://doi.org/10.1609/icwsm.v12i1.15030) quan sát 90 ngày đầu của chính video rồi dự báo lượt xem ngày 91–120 với giả định biết hoạt động quảng bá trong kỳ dự báo (§5.2).

### 3.3. Lịch sử kênh và khả năng tổng quát hóa

[Huang et al. (2025)](https://doi.org/10.18178/joebm.2025.13.4.896) gần RQ về nhiệm vụ dự đoán trước đăng. Họ dùng lượt xem trung bình của ba video trước làm đầu vào và chia lượt xem đích thành ba lớp có tần suất tương đương. Với tập huấn luyện tháng 1–11 và tập kiểm tra tháng 12, Table 2 báo độ chính xác 65,77%. Phép so sánh ở Table 3 ghi 65,48% khi dùng đủ đặc trưng và 57,14% khi bỏ đặc trưng video đích.

[Wu et al. (2018)](https://doi.org/10.1609/icwsm.v12i1.15031) so sánh mô hình chung với mô hình riêng từng kênh, dùng dữ liệu của 30 ngày đầu của video. Mức tương tác tương đối được hiệu chỉnh theo độ dài video. Trung vị tương tác lịch sử là một đặc trưng (Table 3), còn trong §4 trung vị lượt xem gần đây xác định nhãn. Khi chia theo ngày đăng, 66% kênh kiểm tra đã có trong tập huấn luyện (§4.1). Để đánh giá riêng trên kênh mới, [Muttakee (2026)](https://doi.org/10.65136/ejbm.v11i4.296) lần lượt giữ lại từng kênh khi phân loại tương tác của video dạy tiếng Anh (Table 7).

### 3.4. Đánh giá theo thời gian và rủi ro rò rỉ dữ liệu

[Tyulemissova et al. (2026)](https://doi.org/10.3390/make8090272) cũng dùng YouNiverse nhưng hồi quy log₁₀ của mức tăng lượt xem tuần lớn nhất **ở cấp kênh**. Trên tập kiểm tra chia ngẫu nhiên 80/20, LightGBM đạt R² = 0,776 và đối chứng tuyến tính chỉ dùng log₁₀ số người đăng ký đạt 0,548 (Table 9). Khi huấn luyện trên các kênh đạt đỉnh trước năm 2018 và kiểm tra từ năm 2018, R² của Random Forest, LightGBM và đối chứng lần lượt là 0,703, 0,683 và 0,482 (Table 13). Đây là đánh giá hồi cứu vì đặc trưng gồm cả mức suy giảm sau đỉnh và số người đăng ký đo tháng 10/2019 (Table 3, §3.6).

Theo [Kapoor & Narayanan (2023)](https://doi.org/10.1016/j.patter.2023.100804), dùng đầu vào chưa thể biết lúc dự đoán hoặc đánh giá sai trật tự thời gian có thể làm kết quả quá lạc quan. Lượt xem video cũ đo tại ảnh chụp tháng 11/2019 có thể gồm cả lượt phát sinh sau thời điểm dự đoán video đích. Kết quả của video đích được quan sát sau đăng, nhưng từng đầu vào phải được đo và sẵn có trước quyết định. Chỉ sắp xếp theo ngày đăng, dùng `shift(1)` hoặc tách kênh bằng `GroupKFold` đều chưa đủ để bảo đảm điều này.

### 3.5. So sánh các nghiên cứu gần RQ

| Nghiên cứu | Đơn vị và đích | Mốc dự đoán | Lịch sử kênh | Cách đánh giá và điểm khác RQ |
|---|---|---|---|---|
| Huang (2025) | Video, lớp lượt xem | Trước đăng | Ba video trước | Theo tháng, ngưỡng theo phân bố mẫu |
| EnTube (2025) | Video, lớp tương tác | Trước đăng | Chưa rõ | Chưa xác minh cách chia trong bài |
| Wu (2018) | Video, tỷ lệ xem | Khi chưa có phản hồi | Thống kê kênh | Theo ngày đăng, lẫn kênh cũ và mới |
| Tyulemissova (2026) | Kênh, đỉnh tăng trưởng | Hồi cứu | Chuỗi tuần | Ngẫu nhiên và theo đỉnh, mỗi kênh một hàng |
| Mishra (2018) | Video, lượt xem | Sau 90 ngày | Chưa rõ | Chia trong chuỗi video, giả định biết quảng bá |
| Muttakee (2026) | Video, tương tác | Tại lúc thu thập | Chưa rõ | Giữ lại từng kênh, dữ liệu cắt ngang |
| **ContentPilot (đề xuất)** | Video kế tiếp, vượt trung vị | Trước đăng, cần kiểm chứng | Video gần nhất | Theo thời gian trên kênh cũ và tách riêng kênh mới |

### 3.6. Khoảng trống nghiên cứu và hướng mở rộng

Trong [bản thảo của Sargsyan et al. (2025)](https://arxiv.org/abs/2507.21187), §6.1 dùng tập A để phân loại video tin tức đạt một nửa tổng lượt xem 24 giờ sớm hay muộn, với đối chứng là thời gian trung bình của kênh. Tập B dùng để phân tích các kênh Đức và Mỹ. Đích ở đây là thời gian đạt mốc, khác với số lượt xem ở một tuổi video cố định.

Trong phạm vi các bài đã đối chiếu, hướng mở rộng của ContentPilot là kiểm chứng liệu mô hình học chung có dự đoán video kế tiếp vượt trung vị gần đây của kênh tốt hơn các luật lịch sử đủ mạnh hay không. Cần so sánh trên cùng video, cùng thông tin sẵn có lúc quyết định và báo cáo riêng cho kênh đã thấy và chưa thấy. Khả năng tái dựng lịch sử hợp lệ và đo lượt xem ở cùng tuổi video vẫn cần xác minh.

## §4 Research Questions

*Người phụ trách: Lê Tuấn Kiệt (PL)*

**RQ1 (giữ nguyên của GVHD):** For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

**H0 (kênh chưa thấy):** Accuracy theo kênh của mô hình ML **không khác** luật heuristic. **H1:** có khác. Kiểm định: Wilcoxon signed-rank ghép cặp theo kênh, hai phía, α = 0,05; lặp lại cho kênh đã thấy, hiệu chỉnh Holm cho 2 phép thử.

**Ngưỡng chấp nhận thực tiễn:** δ = 0,05 cho trung vị chênh lệch accuracy ghép cặp (ML trừ H-maj). Mức tăng 5 điểm phần trăm tương ứng thêm một dự đoán đúng trên 20 video ở kênh điển hình. Đây là tiêu chí thiết kế trước thực nghiệm chính, chưa được khảo sát với người dùng.

**Mục tiêu:** đo mức chênh lệch dự đoán giữa mô hình chung và luật đơn giản, tách theo kênh đã thấy / chưa thấy.
**Phạm vi:** kênh tiếng Anh 10k–100k subscriber trong YouNiverse, video 2017–2019; **không** gồm thumbnail, nội dung video, likes/comments, YouTube Shorts.

**Đối chứng chính:** H-maj, chốt trước khi chạy thực nghiệm chính vì dùng cùng độ dài lịch sử với nhãn (xem §6). H-last và H-0 chỉ báo cáo mô tả, không dùng để chọn kết quả có lợi.

**Kết quả mini-pilot ảnh hưởng đến RQ (29/12).** Trên 10 kênh, LightGBM tối giản đạt accuracy 54,3% (đã thấy) và 41,5% (chưa thấy), thấp hơn H-last (60,1% và 55,2%). Mẫu quá nhỏ để kiểm định: với 5 cặp, Wilcoxon hai phía không thể đạt p < 0,05. Nhóm giữ nguyên RQ và H0/H1. Mini-pilot dùng để kiểm tra quy trình và làm cơ sở chốt δ = 0,05 và N = 200 kênh mỗi chế độ (power ≈ 88,8% theo mô phỏng ở §6), không dùng để kết luận.

**Giới hạn diễn giải:** lượt xem trong YouNiverse là ảnh chụp lúc crawl (10–11/2019), không phải lượt xem tại thời điểm dự đoán. Kết quả là **đánh giá hồi cứu**, chưa phải bằng chứng cho dự báo trước khi đăng trong thực tế.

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
| 2 | rq-check từng người, rq-validation, tải YouNiverse, mini-pilot 10 kênh | Cả nhóm; Đơn tải dữ liệu và chạy mini-pilot | Xong 29/12/2026 |
| 3 | Chốt δ = 0,05, N = 200 kênh/chế độ, H-0 luôn đoán 0 (xong 29/12); proposal.md v1.0; proposal_en.docx (≤ 10 trang, template GVHD); 6 slide; trang cam kết AI; tag `proposal-v1` | PL ghép và nộp; MS chốt δ, N; RW + PL làm slide | 30/12/2026 (nội bộ) · *[hạn GVHD]* |
| 4 | Dựng tập dữ liệu đầy đủ, đặc trưng trước khi đăng, chạy LightGBM/RF/LR và 3 luật trên kênh đã thấy và chưa thấy | DG (dữ liệu), LR (mô hình) | *[mốc GVHD]* |
| 5 | Thống kê (Wilcoxon, Holm, r), phân tích độ nhạy k = 5, 20 | MS | *[mốc GVHD]* |
| 6 | Viết báo cáo, slide bảo vệ cuối | RW, PL | *[mốc GVHD]* |

**Phân công theo vai:** PL Lê Tuấn Kiệt (điều phối, §1, §4, §8, ghép bản); DG Đặng Hồng Phước (dữ liệu, §5.3); LR Cao Trần Anh Khoa (mô hình, §5, §7); MS Vũ Tiến Đơn (thống kê, §6); RW Nguyễn Phan Huy Bách (§2–§3, viết báo cáo). Việc chia lại khi vắng mặt ghi ở `notes.md`.

**Chi phí:** 0 USD API. Tài nguyên: tải ≈ 3,4 GB YouNiverse (13,6 GB thêm nếu dùng đặc trưng văn bản), máy cá nhân/Colab.
**Dự phòng:** không tải được đủ dữ liệu → lấy mẫu phân tầng số kênh (qua amendment); dataset dự phòng: tự thu bằng YouTube Data API v3 (chỉ đổi qua amendment).
