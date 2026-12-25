# PRISMA flow (cá nhân)

Số phải khớp số dòng trong 01_all_records.csv, 02_after_screening_v1.csv, 03_final_included.csv.

| Bước | Số |
|---|---|
| Record tìm được (theo nguồn, kể cả snowball) | 42 (IEEE Xplore: 42); snowball 15, tách riêng ở bảng dưới |
| Trùng lặp bị loại | 0 |
| Sàng vòng 1 (title/abstract) | 42 |
| Loại vòng 1 | 17 |
| Đọc full text (INCLUDE + Unsure) | 25 (16 INCLUDE + 9 Unsure; IEEE-0015 giữ Unsure theo quyết định vòng 1 của Khoa) |
| ↳ Đã đọc full text | 21 |
| ↳ Không lấy được full text (EC-A) | 4 |
| Loại vòng 2 | 12 (EC-A 4, IC-P 3, IC-I 2, EC-D 1, EC-O(1) 1, IC-E 1) |
| INCLUDE cuối (phễu chính, trong 03_final_included.csv) | 13 |

## Nhánh snowball (seed IEEE-0015, một lượt, 2026-12-20)

Tách khỏi phễu chính ở trên; các số của phễu chính không đổi. 01_all_records.csv có 57 dòng = 42 phễu chính + 15 snowball.

| Bước | Lùi | Tiến | Tổng |
|---|---|---|---|
| Số đã lướt (tiêu đề) | 31 | 12 | 43 |
| Có vẻ liên quan | 7 | 10 | 17 |
| Trùng lặp bị loại (EC-D) | 1 | 1 | 2 |
| Số thêm vào 01 | 6 | 9 | SS = 15 |
| Loại vòng 1 | 1 | 4 | 5 |
| Đọc full text (INCLUDE + Unsure) | 5 | 5 | 10 (2 INCLUDE + 8 Unsure) |
| ↳ Đã đọc full text | 4 | 1 | 5 |
| ↳ Không có full text, quyết theo abstract (IEEE-SB-0003, 0008) | 1 | 1 | 2 |
| ↳ Chờ full text (v2_decision = Unsure) | 0 | 3 | 3 |
| Loại vòng 2 | 5 (EC-O(4) 5) | 1 (EC-O(4) 1) | 6 |
| Số include cuối (tạm) | 0 | 1 | KK = 1 |

Final tổng = Final phễu chính + KK = 13 + 1 = 14, khớp 14 dòng trong 03_final_included.csv. Đếm lại từ ba file CSV ngày 2026-12-25: khớp. Vẫn là số tạm vì còn 3 bài chờ full text (IEEE-SB-0012, 0013, 0015), xem search-log.md.
02_after_screening_v1.csv có 35 dòng = 25 phễu chính + 10 snowball.
