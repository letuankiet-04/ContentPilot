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

**Ngưỡng chấp nhận thực tiễn:** *[chờ mini-pilot — Case 3]* chênh lệch median accuracy tối thiểu δ.

**Mục tiêu:** đo mức chênh lệch dự đoán giữa mô hình chung và luật đơn giản, tách theo kênh đã thấy / chưa thấy.
**Phạm vi:** kênh tiếng Anh 10k–100k subscriber trong YouNiverse, video 2017–2019; **không** gồm thumbnail, nội dung video, likes/comments, YouTube Shorts.

## §5 Experiment Protocol

*Người phụ trách: Cao Trần Anh Khoa (LR) — 5.1, 5.5–5.10; Đặng Hồng Phước (DG) — 5.3*

- **5.1 Công cụ:** Python *[version]*, LightGBM *[version]* (mô hình chính), Random Forest, Logistic Regression (scikit-learn *[version]*); seed cố định. Không dùng LLM. Script nháp: `scripts/labels_and_heuristics.py` (nhãn + luật), `scripts/compute_metric.py` (metric theo kênh, Wilcoxon, r, Holm) — đã kiểm bằng 3 ca tính tay và dữ liệu giả.
- **5.2 Prompt:** Không áp dụng.
- **5.3 Dữ liệu và pipeline:** YouNiverse (Horta Ribeiro & West, ICWSM 2021; Zenodo 4650046; version 1.1, license CC BY 4.0). File dùng: `df_channels_en.tsv.gz` (6,0 MB), `df_timeseries_en.tsv.gz` (571,1 MB), `yt_metadata_helper.feather` (2.831 MB) — tổng ≈ 3,4 GB, không cần file comments (> 77 GB) hay file văn bản 13,6 GB trừ khi dùng đặc trưng tiêu đề/tag (xem `data/raw/README.md`). Chọn kênh: tất cả kênh có 10k–100k subscriber tại tuần đăng video *[hoặc lấy mẫu phân tầng theo category nếu quá lớn]*. Video: đăng 01/2017 – 07/2019 *[chờ chốt]* để lượt xem lúc crawl gần bão hoà. Nhãn: 1 nếu views > median views của **k = [10]** video liền trước cùng kênh. Đặc trưng: thời lượng, category, ngày/giờ đăng, độ dài tiêu đề/mô tả, số tag; lịch sử kênh (median/mean log-views k video trước, tỷ lệ vượt median gần đây, khoảng cách giữa hai lần đăng, subscriber tuần đăng, tuổi kênh).
- **5.4 Gán nhãn:** Không cần gán nhãn tay; nhãn tính tự động.
- **5.5 Số lần chạy:** K = 5 seed; báo median.
- **5.6 Thứ tự chạy:** mọi điều kiện chạy trên cùng các fold, ghi log.
- **5.7 Đạo đức:** Không có người tham gia; dữ liệu công khai.
- **5.8 Đối chứng công bằng:** luật heuristic và ML dùng cùng tập kênh/video/fold. Luật đề xuất *[chờ chốt]*: **H-maj** đoán "vượt" nếu ≥ 50% trong k video gần nhất đã vượt median trước đó của chúng; **H-last** lặp lại nhãn video liền trước; **H-0** luôn đoán lớp đa số.
- **5.9 Metric không tự xác nhận:** accuracy/F1 tính trên nhãn từ lượt xem thật, không dùng đặc trưng sau khi đăng.
- **5.10 Phân loại thất bại:** ghi `fail_type` (parse, thiếu dữ liệu, timeout…).
- **Quy tắc dừng:** chạy đủ N kênh × K seed đã chốt, không dừng sớm.

## §6 Evaluation Plan

*Người phụ trách: Vũ Tiến Đơn (MS)*

RQ1 → accuracy theo kênh → Wilcoxon ghép cặp → bác bỏ H0 nếu p < 0,05 (Holm) → chấp nhận thực tiễn nếu median chênh lệch ≥ δ. Không bác bỏ H0 → viết "chưa thấy khác biệt" (muốn kết luận tương đương cần chốt δ và dùng TOST). Dữ liệu cụm: gộp điểm theo kênh trước khi kiểm định. Nhóm con (định nghĩa trước): theo category kênh. Cỡ mẫu: *[tính bằng statsmodels sau mini-pilot; α 0,05, power 0,8]*. Độ nhạy: báo lại kết luận với k ∈ {5, 10, 20} và δ ± 0,05.

## §7 Threats to Validity

*Người phụ trách: Cao Trần Anh Khoa (LR), Đặng Hồng Phước (DG)*

| Loại | Threat | Mitigation |
|---|---|---|
| Construct | Lượt xem là ảnh chụp lúc crawl, video mới chưa bão hoà | Chỉ dùng video đăng trước 08/2019; so với video liền trước cùng kênh |
| Internal | Rò rỉ thông tin tương lai qua đặc trưng kênh | Chỉ tính đặc trưng từ video đăng trước video mục tiêu; subscriber theo tuần đăng |
| External | Chỉ kênh tiếng Anh, 2015–2019, lệch về kênh xếp hạng cao | Ghi rõ giới hạn suy rộng; báo theo category |
| Conclusion | Nhiều phép thử | Hiệu chỉnh Holm; định nghĩa nhóm con trước khi chạy |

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
