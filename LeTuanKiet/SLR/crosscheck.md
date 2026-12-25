# Kiểm chéo SLR · Lê Tuấn Kiệt

- **Người kiểm:** Cao Trần Anh Khoa (kiểm chéo độc lập phần vòng 1 do Đặng Hồng Phước sàng và ≥ 20% Evidence Table của Lê Tuấn Kiệt)
- **Ngày:** 2026-12-25
- **Phạm vi vòng 1:** 105 bản ghi phễu chính (`ACM-0001..0005` + 100 bản ghi `OA-*` sau khi trừ 5 bản ghi trùng nội bộ `EC-D` giữa ACM và OpenAlex) trong `LeTuanKiet/SLR/01_all_records.csv`.

## Mẫu ngẫu nhiên 20% record vòng 1 (cả nhận lẫn loại)

- **Seed bốc mẫu:** `20261225` (Python `random.seed(20261225); random.sample(pool_105, 21)`, sắp xếp theo `record_id`).
- **Số record vòng 1:** 105 · **Số record trong mẫu:** 21 (**20,00%**).
- **Quy trình:** Đọc độc lập tiêu đề, năm, venue và tóm tắt (ẩn hoàn toàn cột `screen_v1`, `reason_v1` của Phước), chốt nhãn theo `team-synthesis/ie_criteria.md` rồi mới mở đối chiếu.

| record_id | Quyết định gốc (Phước) | Quyết định người kiểm (Khoa) | Đồng ý? | Ghi chú |
|---|---|---|---|---|
| ACM-0001 | INCLUDE | INCLUDE | Có | LARM hồi quy dự báo popularity video YouTube (CIKM'17). |
| OA-0007 | INCLUDE | INCLUDE | Có | Học máy có giám sát & ensemble dự báo view count YouTube 5 nước. |
| OA-0008 | INCLUDE | INCLUDE | Có | Dự báo popularity video YouTube kết hợp metadata và thumbnail. |
| OA-0019 | Unsure (`IC-T`) | Unsure (`IC-T; IC-P`) | Có | Chương sách CRC Press eBooks, mục tiêu là ad views; cùng chuyển V2 kiểm tra. |
| OA-0030 | Unsure | Unsure (`IC-P`) | Có | Phân lớp chất lượng video YouTube dùng views/likes làm đặc trưng; cần toàn văn kiểm `IC-P`. |
| OA-0031 | EXCLUDE (`IC-P`) | EXCLUDE (`EC-O(1)`) | Có (khác mã) | Hệ thống gợi ý tag để tăng độ phổ biến; cùng loại (mã `EC-O(1)` sát hơn). |
| OA-0032 | EXCLUDE (`EC-O(1)`) | EXCLUDE (`EC-O(1)`) | Có | Nghiên cứu thuật toán đề xuất và tìm kiếm nội dung trên YouTube. |
| OA-0038 | EXCLUDE (`EC-O(2)`) | EXCLUDE (`EC-O(2)`) | Có | Kiểm toán/phát hiện kích thích dopamine trong video trẻ em YouTube. |
| OA-0043 | Unsure | Unsure | Có | Thiếu abstract; tiêu đề trực tiếp về dự báo trending YouTube. |
| OA-0049 | Unsure | Unsure | Có | Thiếu abstract; tiêu đề về hồi quy dự báo popularity mạng xã hội, chưa rõ YouTube. |
| OA-0051 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Đánh giá công bằng/đại diện nhân khẩu học người thuyết trình video tiểu đường. |
| OA-0052 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Phân tích cảm xúc bình luận YouTube (NLP sentiment classification). |
| OA-0056 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Đánh giá chất lượng thông tin y khoa (nha khoa) trên 60 video YouTube. |
| OA-0075 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Đánh giá nội dung giáo dục hóa sinh lâm sàng trên YouTube. |
| OA-0076 | EXCLUDE (`IC-I`) | EXCLUDE (`IC-L; IC-I`) | Có (khác mã) | Bài tiếng Indonesia dùng phân tích đường dẫn (Path Analysis); cùng loại. |
| OA-0081 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Phân loại mức độ dễ hiểu của video y tế (health literacy). |
| OA-0082 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Phân tích cắt ngang chất lượng nội dung nha khoa trên 60 video YouTube. |
| OA-0091 | INCLUDE | INCLUDE | Có | Phân lớp bài hát YouTube hit/không hit theo view count bằng âm thanh + hình ảnh. |
| OA-0096 | INCLUDE | Unsure (`IC-P`) | Không (cùng qua V2) | Abstract ghi "viewers' ratings from YouTube" chưa rõ là views hay like/view. Cùng chuyển vòng 2 (thực tế V2 đã loại `IC-P` do nhãn là tỉ lệ like/view). |
| OA-0098 | EXCLUDE (`IC-T`) | EXCLUDE (`IC-T`) | Có | Luận án tại UBC (`cIRcle`), nội dung lý thuyết kiểm soát/phát hiện thay đổi. |
| OA-0102 | EXCLUDE (`IC-P`) | EXCLUDE (`IC-P`) | Có | Nhận diện biểu cảm khuôn mặt đa phương thức (RMLSTM), ngoài phạm vi. |

## ≥ 20% Evidence Table (5/21 bài = 23,81%)

Đối chiếu trực tiếp số liệu trong `LeTuanKiet/SLR/evidence-table.md` với PDF gốc trong `LeTuanKiet/SLR/papers/` (chọn 5 bài độc lập không trùng bộ PDF của Khoa):

| Paper | Cột kiểm | Khớp nguồn? | Ghi chú |
|---|---|---|---|
| `OA-0024` (J. Digital Society 2025) | Dataset, Metric, Đối chứng, Kết quả, Tin cậy | Có | Khớp PDF gốc: 100 MV top 2025 (Kaggle), RF R² = 0,7157, RMSE = 0,5660 (OOB = 0,7051) vs MLR R² = -0,0680, RMSE = 1,0970; importance subscribers > 80%. Đúng mức `Tin cậy: Thấp` do cỡ mẫu quá nhỏ. |
| `OA-0035` (IJNRD 2026) | Dataset, Metric, Kết quả, Hạn chế, Tin cậy | Có | Khớp PDF gốc (Fig. 2): RF ~92,6%, KNN 88,2%, DT 85,4%; bài không báo cỡ mẫu và cách chia train/test rõ ràng. Đúng mức `Tin cậy: Thấp`. |
| `OA-0091` (Eng. Proc. 2025) | Dataset, Metric, Kết quả, Tin cậy | Có (góp ý nhỏ) | Khớp Table 3 của PDF gốc: 1.000 bài hát YouTube, RF Accuracy 81,98% (audio+visual) vs 73,87% (audio-only), kèm F1 = 81,85%. Đề nghị chuẩn hóa cột `Tin cậy` về 1 mức duy nhất theo thang mục 9 thay vì ghi "Thấp–trung bình". |
| `SB-0035` (LOD 2025 / arXiv:2507.21187) | Dataset, Đối chứng, Kết quả, Code, Gắn RQ | Có | Khớp PDF arXiv: Dataset B gồm 10.591 video từ 71 kênh; Table 4 XGBoost Acc 82,51%, F1 82,42% vs baseline lịch sử half-life kênh 71,35% / 71,06%; link code `http://bit.ly/3ILvTLU` đúng nguyên văn. |
| `SB-0037` (Electronics 2021) | Dataset, Đối chứng, Kết quả, Hạn chế, Tin cậy | Có | Khớp Table 9 của PDF gốc: Tuned XGBoost Acc 88%, Precision 84%, Recall 63%, F1 72% vs Decision Tree (Acc 80%, Precision 64%, Recall 63%, F1 63%); nhận xét số liệu giữa văn bản mục 5.3 và bảng chưa nhất quán là chính xác. |

## Kết quả

- **Tỉ lệ đồng thuận vòng 1 (3 lớp INCLUDE / Unsure / EXCLUDE):** **20/21 = 95,24%** (cùng quyết định chuyển vòng 2 vs loại vòng 1: **21/21 = 100,00%**).
- **Số bất đồng thật (nhận nhầm / loại nhầm giữa INCLUDE ↔ EXCLUDE):** **0**.
- **Cohen's κ (tham khảo):** **κ = 0,918** ($p_o = 0{,}9524$, $p_e = 0{,}4172$ trên 3 lớp; κ nhị phân qua vòng 2 vs loại = **1,000**).
- **Chỗ không đồng ý và cách xử lý:**
  - `OA-0096`: Phước chọn `INCLUDE`, Khoa chọn `Unsure` do abstract chưa rõ nhãn popularity là views hay like/view. Cả hai đều dẫn đến đọc toàn văn ở vòng 2 và vòng 2 đã thống nhất loại `IC-P`, không ảnh hưởng kết quả cuối.
  - `OA-0031` và `OA-0076`: Khác mã lý do loại (`IC-P` vs `EC-O(1)`; `IC-I` vs `IC-L; IC-I`) nhưng cùng thống nhất `EXCLUDE`, giữ nguyên nhãn trong CSV gốc.
  - Evidence Table: 5/5 bài khớp số liệu PDF gốc; chỉ đề nghị chuẩn hóa cột `Tin cậy` của `OA-0091` về một mức cụ thể khi gộp nhóm.
