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

Phước bận 26–28/12 nên Khoa kiểm phần này (`notes.md` 25/12). Mẫu đã bốc sẵn: Python `random.seed(20261226); random.sample(...,10)` trên 48 record có `notes` chứa `"V1 (Kiệt"` (10/48 = 20,83%).

- **Người kiểm:** Cao Trần Anh Khoa (hỗ trợ trích xuất mù metadata bằng Gemini/Antigravity, tự duyệt quyết định)
- **Ngày quyết định độc lập và đối chiếu:** 2026-12-29
- **Quy trình:** Đọc mù tiêu đề, năm, venue, DOI và tóm tắt từ `VuTienDon/SLR/01_all_records.csv` (ẩn hoàn toàn cột `screen_v1`, `reason_v1` và `notes` của Kiệt), chốt nhãn cho cả 10 bài theo `team-synthesis/ie_criteria.md` trước rồi mới mở đối chiếu.

| record_id | Tiêu đề | Link | Quyết định Khoa (INCLUDE/Unsure/EXCLUDE + mã) | Quyết định gốc (Kiệt) | Đồng ý? | Ghi chú |
|---|---|---|---|---|---|---|
| VTD-OA-0022 | Early viewers or followers: a mathematical model for YouTube viewers’ categorization | https://doi.org/10.1108/k-03-2020-0128 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-I`) | Có (khác mã) | Thiếu abstract; tiêu đề rõ là mô hình toán phân loại người xem YouTube, không phải ML dự đoán lượt xem/độ phổ biến video. Cùng loại. |
| VTD-OA-0032 | Trending or not? Predictive analysis for youtube videos | https://doi.org/10.1007/s13198-023-02034-8 | Unsure | Unsure (`IC-I`) | Có | Thiếu abstract; tiêu đề trực tiếp về phân tích dự báo video trending YouTube, chuyển V2 kiểm toàn văn. |
| VTD-OA-0039 | Predicting Popularity of YouTube videos using Viewer Engagement Features | https://doi.org/10.1109/confluence52989.2022.9734220 | Unsure | INCLUDE | Không (cùng qua V2) | Thiếu abstract trong CSV nên Khoa ghi `Unsure` thận trọng theo protocol; cả hai đều chuyển vòng 2 (thực tế V2 đã chốt `INCLUDE`, trùng `IEEE-0012`). |
| VTD-OA-0047 | The Quality and Reliability Analysis of YouTube Videos About Insulin Administration | https://doi.org/10.1111/ijn.70015 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-I`) | Có (khác mã) | Đánh giá chất lượng và độ tin cậy video y khoa/điều dưỡng về tiêm insulin, ngoài phạm vi `IC-P`/`IC-I`. Cùng loại. |
| VTD-OA-0061 | A High-Frequency Snapshot Dataset and Benchmark for Early Prediction of YouTube Shorts Vir | https://doi.org/10.1007/978-981-92-8104-6_43 | Unsure | Unsure (`IC-I`) | Có | Thiếu abstract; tiêu đề liên quan trực tiếp đến benchmark dự báo sớm độ lan truyền YouTube Shorts, chuyển V2. |
| VTD-OA-0071 | Quality, reliability, and educational value of youtube videos on pediatric anesthesia: a c | https://doi.org/10.1186/s12871-026-04428-0 | EXCLUDE (`IC-P`) | Unsure (`IC-P`) | Không | Nghiên cứu cắt ngang chất lượng giáo dục 120 video y khoa (GQS/mDISCERN/JAMA); QRF chỉ báo permutation importance với VPI nội mẫu, không báo sai số dự báo ngoài mẫu. Theo quy tắc nhóm giữ `Unsure` của người sàng để xác định ở vòng 2. |
| VTD-OA-0073 | The use of recommendation algorithms in the youtube application in deep learning-based ana | https://openalex.org/W7220745707 | EXCLUDE (`EC-O(1)`) | EXCLUDE (`EC-O(1)`) | Có | Thuật toán đề xuất và tìm kiếm nội dung trên YouTube, vi phạm `EC-O(1)`. |
| VTD-OA-0079 | Predictive Modeling of Social Media Data Using Machine Learning Techniques | https://doi.org/10.1109/icmlas64557.2025.10968630 | INCLUDE | INCLUDE | Có | Abstract nêu rõ mô hình học máy lai dự báo hiệu quả video YouTube, có chia tập train/test (trùng `OA-0057` / `CTAK-S2-0038`). |
| VTD-OA-0087 | Dataset | https://doi.org/10.5281/zenodo.20833108 | EXCLUDE (`IC-T`) | EXCLUDE (`IC-T`) | Có | Bản ghi bộ dữ liệu thuần trên Zenodo, không phải bài báo hội nghị/tạp chí. |
| VTD-OA-0091 | The Quality of Evidence of and Engagement With Video Medical Claims | https://doi.org/10.1001/jamanetworkopen.2025.52106 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-I`) | Có (khác mã) | Nghiên cứu y khoa đánh giá mức độ bằng chứng E-GRADE của 309 video ung thư/tiểu đường và kiểm tương quan thống kê với lượt xem. Cùng loại. |

### Kết quả — phần Kiệt sàng (Khoa kiểm)

- **Số kiểm:** 10/48 (**20,83%**).
- **Đồng thuận 3 lớp (`INCLUDE` / `Unsure` / `EXCLUDE`):** **8/10 = 80,0%** (đồng thuận nhị phân chuyển vòng 2 vs loại vòng 1: **9/10 = 90,0%**).
- **Cohen's κ (tham khảo vì mẫu nhỏ n = 10):** $p_o = 0{,}800$, $p_e = (2\cdot 1 + 3\cdot 3 + 5\cdot 6)/100 = 0{,}410$ → **κ = 0,661** (κ nhị phân qua vòng 2 vs loại = **0,800**).
- **Bất đồng thật (nhận nhầm / loại nhầm giữa `INCLUDE` ↔ `EXCLUDE`):** **0**.
- **Cách xử lý:**
  - `VTD-OA-0039`: khác mức chắc chắn (`INCLUDE` vs `Unsure`), cùng chuyển vòng 2 và đã được xác nhận `INCLUDE` ở vòng 2 → giữ nguyên.
  - `VTD-OA-0071`: Khoa nghiêng loại `IC-P`, Kiệt thận trọng ghi `Unsure`. Theo quy tắc nhóm (chỉ loại khi chắc chắn, giữ quyết định thận trọng của người sàng sang vòng 2) → **giữ `Unsure`** để xác minh ở vòng 2.
  - `VTD-OA-0022`, `VTD-OA-0047`, `VTD-OA-0091`: cùng quyết định `EXCLUDE`, chỉ khác mã phụ (`IC-I` vs `IC-P`), không đổi quyết định trong CSV gốc.

## ≥ 20% Evidence Table

| Paper | Cột kiểm | Khớp nguồn? | Ghi chú |
|---|---|---|---|
| (chờ Đơn hoàn thành evidence-table.md) | | | |
