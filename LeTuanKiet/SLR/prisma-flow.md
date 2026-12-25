# PRISMA flow (cá nhân)

Số phải khớp số dòng trong 01_all_records.csv, 02_after_screening_v1.csv, 03_final_included.csv. Cập nhật 2026-12-25.

| Bước | Search (ACM + OpenAlex) | Snowball (seed ACM-0001) | Bổ sung qua Consensus | Tổng |
|---|---|---|---|---|
| Record tìm được | 110 (ACM 5 + OpenAlex 105) | 64 (lùi 28 + tiến 36) | 5 | 179 (= số dòng 01_all_records.csv) |
| Trùng lặp bị loại (EC-D) | 5 (ACM trùng OpenAlex theo DOI) | 5 (trùng record search: OA-0003, OA-0009, OA-0016, OA-0042, OA-0048) | 0 | 10 |
| Sàng vòng 1 (title/abstract) | 105 | 59 | 5 | 169 |
| Loại vòng 1 | 55 | 48 (28 IC-Y ở nhánh lùi; 20 ở nhánh tiến) | 0 | 103 |
| Cần full text (INCLUDE + Unsure vòng 1) | 50 | 11 | 5 | 66 (= số dòng 02_after_screening_v1.csv) |
| Chưa lấy được full text (v2_decision = Unsure) | 19 | 6 | 2 | 27 |
| Đã đánh giá full text | 31 | 5 | 3 | 39 |
| Loại vòng 2 | 15 (IC-P 7, IC-I 3, EC-O(1) 1, EC-O(2) 1, IC-L 1, IC-E 1, IC-T 1) | 1 (EC-O(4)) | 1 (IC-I) | 17 |
| INCLUDE cuối (03_final_included.csv) | 16 | 4 | 2 | 22 (= số dòng 03_final_included.csv) |

Ghi chú (2026-12-25): 27 bài chưa lấy được full text. Chưa ghi EC-A vì chưa thử thư viện trường và email tác giả (theo ie_criteria.md). Trong đó 3 bài có bản mở hợp pháp nhưng công cụ không tải tự động được (OA-0013, OA-0090, SB-0030); ACM-0002 đã có PDF từ Khoa (25/12) → Kiệt tải tay rồi cập nhật. Khi thử hết các cách mà vẫn không có, đổi sang EXCLUDE với mã EC-A và chuyển sang ô "Reports not retrieved" của PRISMA nhóm.
