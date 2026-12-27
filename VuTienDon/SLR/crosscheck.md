# Kiểm chéo

Người kiểm: Lê Tuấn Kiệt (kiểm chéo cho Vũ Tiến Đơn; người chạy: Lê Tuấn Kiệt, dùng Claude)
Ngày quyết định độc lập: 2026-12-19 · Ngày đối chiếu: 2026-12-25

## Thay đổi phạm vi (2026-12-25)

Vòng 1 của Đơn có hai người sàng: Nguyễn Phan Huy Bách 45 bài (21/12) và Lê Tuấn Kiệt 48 bài (25/12, PL chia lại vì Bách quá hạn; xem `notes.md`). Người kiểm không được kiểm phần do chính mình sàng, nên:

- **Phần Bách sàng (45 bài):** Kiệt kiểm, dùng các record của mẫu cũ rơi vào phần Bách (9 bài = 20% của 45).
- **Phần Kiệt sàng (48 bài):** Đặng Hồng Phước kiểm 20% (≈ 10 bài), bốc mẫu mới, ghi ở mục riêng bên dưới.

## Mẫu ngẫu nhiên — phần Bách sàng

Seed bốc mẫu gốc: 20261219 (Python `random.seed(20261219); random.sample(record_id, 19)` trên 93 record). 9/19 record của mẫu thuộc phần Bách sàng. Kiệt quyết định ngày 19/12, trước khi Bách sàng, nên hai quyết định độc lập.

| record_id | Quyết định gốc (Bách) | Quyết định người kiểm (Kiệt) | Đồng ý? | Ghi chú |
|---|---|---|---|---|
| VTD-OA-0021 | INCLUDE | INCLUDE | Có | |
| VTD-OA-0023 | INCLUDE | INCLUDE | Có | |
| VTD-OA-0027 | EXCLUDE (IC-P) | Unsure | Không | Target là chất lượng video. Bài trùng OA-0030 của Kiệt, đọc full text xác nhận target là chất lượng → **giữ EXCLUDE IC-P** |
| VTD-OA-0041 | Unsure (IC-I) | EXCLUDE (IC-I) | Không | Kiệt cho là phân tích mô tả. Theo quy tắc nhóm (chỉ loại khi chắc chắn, quyết định người sàng được giữ) → **giữ Unsure**, xác định ở vòng 2 |
| VTD-OA-0045 | EXCLUDE (IC-P) | EXCLUDE (IC-I) | Có (khác mã) | Đều loại; khác mã ghi chú, không đổi |
| VTD-OA-0048 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |
| VTD-OA-0059 | Unsure (IC-P; IC-I) | Unsure | Có | |
| VTD-OA-0064 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |
| VTD-OA-0066 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |

## Kết quả — phần Bách sàng

- Số kiểm: 9/45 (20%). Đồng ý về quyết định: 7/9 = **77,8%**.
- Cohen's κ (3 lớp INCLUDE/Unsure/EXCLUDE, tham khảo vì mẫu nhỏ): p_o = 0,778; p_e = (2·2 + 2·2 + 5·5)/81 = 0,407; **κ = 0,62**.
- Bất đồng thật (nhận nhầm / loại nhầm): 0. Hai bất đồng đều liên quan Unsure, không có bài INCLUDE bị loại hay bài EXCLUDE bị nhận.
- Xử lý: VTD-OA-0027 giữ EXCLUDE (có bằng chứng full text từ bài trùng); VTD-OA-0041 giữ Unsure.

## Mẫu ngẫu nhiên — phần Kiệt sàng (Khoa điền, thay Phước)

Phước bận 26–28/12 nên Khoa kiểm phần này (notes.md 25/12). Mẫu đã bốc sẵn: Python `random.seed(20261226); random.sample(...,10)` trên 48 record có `notes` chứa "V1 (Kiệt" (10/48 = 20,8%).

**Cách làm:** đọc title + abstract (mở 01_all_records.csv nhưng **che cột screen_v1/reason_v1**, hoặc mở link DOI), điền cột "Quyết định Khoa" cho cả 10 bài **trước**, rồi mới mở quyết định của Kiệt để điền 2 cột cuối.

| record_id | Tiêu đề | Link | Quyết định Khoa (INCLUDE/Unsure/EXCLUDE + mã) | Quyết định gốc (Kiệt) | Đồng ý? | Ghi chú |
|---|---|---|---|---|---|---|
| VTD-OA-0022 | Early viewers or followers: a mathematical model for YouTube viewers’ categorization | https://doi.org/10.1108/k-03-2020-0128 | | | | |
| VTD-OA-0032 | Trending or not? Predictive analysis for youtube videos | https://doi.org/10.1007/s13198-023-02034-8 | | | | |
| VTD-OA-0039 | Predicting Popularity of YouTube videos using Viewer Engagement Features | https://doi.org/10.1109/confluence52989.2022.9734220 | | | | |
| VTD-OA-0047 | The Quality and Reliability Analysis of YouTube Videos About Insulin Administration | https://doi.org/10.1111/ijn.70015 | | | | |
| VTD-OA-0061 | A High-Frequency Snapshot Dataset and Benchmark for Early Prediction of YouTube Shorts Vir | https://doi.org/10.1007/978-981-92-8104-6_43 | | | | |
| VTD-OA-0071 | Quality, reliability, and educational value of youtube videos on pediatric anesthesia: a c | https://doi.org/10.1186/s12871-026-04428-0 | | | | |
| VTD-OA-0073 | The use of recommendation algorithms in the youtube application in deep learning-based ana | https://openalex.org/W7220745707 | | | | |
| VTD-OA-0079 | Predictive Modeling of Social Media Data Using Machine Learning Techniques | https://doi.org/10.1109/icmlas64557.2025.10968630 | | | | |
| VTD-OA-0087 | Dataset | https://doi.org/10.5281/zenodo.20833108 | | | | |
| VTD-OA-0091 | The Quality of Evidence of and Engagement With Video Medical Claims | https://doi.org/10.1001/jamanetworkopen.2025.52106 | | | | |

Kết quả (Khoa điền): đồng ý ../10; κ = ..; bất đồng thật: ..; xử lý: ..

## ≥ 20% Evidence Table

| Paper | Cột kiểm | Khớp nguồn? | Ghi chú |
|---|---|---|---|
| (chờ Đơn hoàn thành evidence-table.md) | | | |
