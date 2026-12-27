# Bản đồ RQ và bằng chứng

Trạng thái: ĐÃ ĐIỀN 26/12/2026 (người phụ trách: Lê Tuấn Kiệt, PL), từ `evidence-table-merged.md` (34 paper INCLUDE). RQ lấy từ rq-de-tai.md và review-protocol.md mục 1.

| Yếu tố | Nội dung (theo PICOC, review-protocol.md mục 2) | Paper làm nền | Ghi chú (yếu tố ít nền ghi "cần kiểm" hoặc "chưa có") |
|---|---|---|---|
| P (Population) | Kênh YouTube 10k–100k người đăng ký trong YouNiverse (tiếng Anh, 2015–2019) | CS-0001 Tyulemissova 2026 (YouNiverse, 131.105 kênh > 10k subscriber); bộ dữ liệu: Horta Ribeiro & West, ICWSM 2021 (Zenodo 4650046) | **Cần kiểm.** Chỉ 1 bài dùng YouNiverse (cấp kênh); **chưa có** bài nào giới hạn kênh 10k–100k. Các bài khác dùng video trending/top hoặc trộn mọi kênh |
| I (Intervention) | Một mô hình học máy chung cho nhiều kênh, đặc trưng có trước khi đăng + lịch sử kênh | IEEE-0011 Hoiles 2017 (~25 nghìn kênh); OA-0006 Chang & Chien 2025 (370 kênh); OA-0016/OA-0003 Sangwan 2025/2021 (1,26 triệu kênh); CS-0001 Tyulemissova 2026 (LightGBM); CS-0003 Huang 2025 (đặc trưng trước khi đăng + trung bình 3 video trước) | Đủ nền. Hạn chế lặp lại: nhiều bài dùng likes/comments sau khi đăng (rò rỉ); Endait 2025 chỉ còn R² 0,04 khi bỏ các đặc trưng này |
| C (Comparison) | Luật heuristic đơn giản dựa trên lịch sử kênh | OA-0089 Trzciński 2017 (luật Szabo-Huberman); SB-0049 F7NML 2020 (luật UL); SB-0035 Sargsyan 2025 (baseline theo half-life trung bình của kênh: 71,35% vs XGBoost 82,51%); CS-0001 (baseline chỉ log subscribers: R² 0,548 vs 0,776); CTAK-SB-0030 Rizoiu 2017 (MLR trên lịch sử views) | Có nền nhưng mỏng: 5/34 bài có luật đơn giản; phần lớn luật cần lượt xem sớm sau khi đăng, chưa có luật kiểu "k video gần nhất của kênh" cho video kế tiếp |
| O (Outcome) | Phân lớp video kế tiếp có vượt median lượt xem gần đây của chính kênh; đánh giá trên kênh đã thấy và kênh chưa thấy | OA-0042 Shaikh 2022 (views > median, nhưng median chung, F1 0,80); ACM-0002 Huynh 2026 (temporal holdout không trùng video_id, Wilcoxon + Holm); CS-0003 Huang 2025 (chia theo thời gian) | **Chưa có.** Không bài nào dùng ngưỡng tương đối theo từng kênh; không bài nào đánh giá trên kênh chưa thấy (chia theo kênh) ở cấp video |
| C (Context) | YouTube, tiếng Anh, dữ liệu metadata công khai | Toàn bộ 34 bài | — |

## Ứng viên phản chứng (RBL-2)

Paper giống RQ từ 3 yếu tố (cột near_rq). Giống 4/4: replication; 3/4: extension. Paper tool AI tìm ra mà cơ sở dữ liệu không có cũng ghi ở đây (nguồn = tên tool).

| Paper (DOI) | near_rq | Nguồn | Người kiểm | Kết luận |
|---|---|---|---|---|
| Tyulemissova et al. 2026, Algorithmic Diffusion on YouTube (10.3390/make8090272) | P I C O (O ở cấp kênh) | Consensus → CS-0001 (Kiệt) | Kiệt (đọc full text MDPI) | Theo cách chấm chặt: **P I C** (3/4) — O khác (cấp kênh, chia ngẫu nhiên, không có kênh chưa thấy). Ứng viên mạnh nhất → nhóm làm **extension** |
| Trzciński & Rokita 2017 (10.1109/tmm.2017.2695439) | I C O | ACM/OpenAlex → OA-0089 (Kiệt); trùng IEEE-0033 (Phước), VTD-SB-0008 (Đơn) | Kiệt, Phước | Chưa đạt: luật Szabo-Huberman cần lượt xem sớm; không theo kênh |
| Wongsuparatkul & Sinthupinyo 2020, F7NML (10.1145/3411174.3411186) | I C O | Snowball → SB-0049 (Kiệt); trùng VTD-OA-0076 (Đơn) | Kiệt | Chưa đạt: cần lượt xem 7 ngày đầu |
| Rizoiu et al. 2017 (10.1609/icwsm.v11i1.14865) | I C O | Snowball → CTAK-SB-0030 (Khoa) | Khoa | Chưa đạt: cần chuỗi views/shares sau khi đăng |
| Batta 2022; Sarkar 2023 (ViViD); Bielski 2018 (FUSEPOP) | P I O | IEEE (Phước) | Phước | P được chấm theo cách rộng (mọi bài YouTube); theo cách chặt chỉ còn I O → không phải ứng viên |

Kết luận sơ bộ cho RBL-2: chưa có paper nào làm đúng RQ; paper gần nhất là CS-0001 (cấp kênh). Nhãn tính mới dự kiến: **extension** (đưa bài toán xuống cấp video, ngưỡng tương đối theo kênh, đánh giá trên kênh chưa thấy, đối chứng heuristic theo lịch sử kênh).
