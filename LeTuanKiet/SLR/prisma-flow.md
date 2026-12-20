# PRISMA flow (cá nhân)

Số phải khớp số dòng trong 01_all_records.csv, 02_after_screening_v1.csv, 03_final_included.csv.

| Bước | Search (ACM + OpenAlex) | Snowball (seed ACM-0001) | Tổng |
|---|---|---|---|
| Record tìm được | 110 (ACM 5 + OpenAlex 105) | 64 (lùi 28 + tiến 36) | 174 (= số dòng 01_all_records.csv) |
| Trùng lặp bị loại (EC-D) | 5 (ACM trùng OpenAlex theo DOI) | 5 (trùng record search: OA-0003, OA-0009, OA-0016, OA-0042, OA-0048) | 10 |
| Sàng vòng 1 (title/abstract) | 105 | 59 | 164 |
| Loại vòng 1 | 55 | 48 (28 IC-Y ở nhánh lùi; 20 ở nhánh tiến) | 103 |
| Đọc full text (INCLUDE + Unsure) | 50 | 11 | 61 (= số dòng 02_after_screening_v1.csv) |
| Loại vòng 2 | 13 | 0 | 13 |
| Chưa có full text (v2_decision = Unsure, đang chờ PDF) | 28 | 8 | 36 |
| INCLUDE cuối (03_final_included.csv) | 9 | 3 | 12 (= số dòng 03_final_included.csv) |

Ghi chú (2026-12-19): 36 bài Unsure ở vòng 2 chưa đọc được full text; chưa ghi EC-A vì chưa thử thư viện trường và email tác giả. Khi có PDF sẽ cập nhật các dòng "Loại vòng 2", "Chưa có full text" và "INCLUDE cuối".
