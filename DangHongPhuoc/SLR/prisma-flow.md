# PRISMA flow (cá nhân)

Số phải khớp số dòng trong 01_all_records.csv, 02_after_screening_v1.csv, 03_final_included.csv.

| Bước | Số |
|---|---|
| Record tìm được (theo nguồn, kể cả snowball) | 42 (IEEE Xplore: 42); snowball 15, tách riêng ở bảng dưới |
| Trùng lặp bị loại | 0 |
| Sàng vòng 1 (title/abstract) | 42 |
| Loại vòng 1 | 17 |
| Đọc full text (INCLUDE + Unsure) | 25 (16 INCLUDE + 9 Unsure; IEEE-0015 giữ Unsure theo quyết định vòng 1 của Khoa) |
| Loại vòng 2 | 12 (EC-A 4, IC-P 3, IC-I 2, EC-D 1, EC-O(1) 1, IC-E 1) |
| INCLUDE cuối (03_final_included.csv) | 13 |

## Nhánh snowball (seed IEEE-0015, một lượt, 2026-12-20)

Tách khỏi phễu chính ở trên; các số của phễu chính không đổi. 01_all_records.csv có 57 dòng = 42 phễu chính + 15 snowball.

| Bước | Lùi | Tiến | Tổng |
|---|---|---|---|
| Số đã lướt (tiêu đề) | 31 | 12 | 43 |
| Có vẻ liên quan | 7 | 10 | 17 |
| Trùng lặp bị loại (EC-D) | 1 | 1 | 2 |
| Số thêm vào 01 | 6 | 9 | SS = 15 |
| Loại vòng 1 | chờ sàng | chờ sàng | chờ sàng |
| Đọc full text (INCLUDE + Unsure) | chờ sàng | chờ sàng | chờ sàng |
| Loại vòng 2 | chờ sàng | chờ sàng | chờ sàng |
| Số include cuối | chờ sàng | chờ sàng | KK = chờ sàng |

Final tổng = Final phễu chính + KK = 13 + KK. Điền KK sau khi 15 dòng snowball qua đủ 2 vòng sàng.
