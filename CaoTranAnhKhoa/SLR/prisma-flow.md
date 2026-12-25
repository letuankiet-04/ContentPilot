# PRISMA flow (cá nhân)

Số liệu khớp tuyệt đối với số dòng trong `01_all_records.csv`, `02_after_screening_v1.csv`, `03_final_included.csv`. Phễu chính giữ nguyên không đổi; nhánh snowballing tách cột riêng theo `team-synthesis/review-protocol.md` mục 6. Cập nhật ngày 2026-12-25.

| Bước | Search (Semantic Scholar, String B′) | Snowball (seed `CTAK-S2-0017`, lùi 33 + tiến 25) | Tổng |
|---|---:|---:|---:|
| Record tìm được | 68 | 58 | 126 (= số dòng `01_all_records.csv`) |
| Trùng lặp bị loại nội bộ (`EC-D`) | 1 (`CTAK-S2-0067`) | 1 (`CTAK-SB-0057`, trùng `CTAK-S2-0060`) | 2 |
| Sàng vòng 1 (title/abstract) | 67 (Vũ Tiến Đơn sàng) | 57 (Khoa sàng nháp, chờ Đơn xác nhận) | 124 |
| Loại vòng 1 | 31 (`IC-P` 21, `EC-N` 2, `EC-O(2)` 2, `EC-O(3)` 2, `EC-O(4)` 2, `IC-T` 1, `EC-O(1)` 1) | 53 (`IC-Y` 26, `EC-O(4)` 11, `IC-P` 7, `EC-N` 2, `EC-O(2)` 2, `EC-O(3)` 2, `IC-T` 2, `EC-O(1)` 1) | 84 |
| Cần full text (`INCLUDE` + `Unsure` vòng 1) | 36 (4 `INCLUDE` + 32 `Unsure`) | 4 (2 `INCLUDE` + 2 `Unsure`) | 40 (= số dòng `02_after_screening_v1.csv`) |
| Chưa lấy được full text (`v2_decision = Unsure`) | 9 (7 paywall + `CTAK-S2-0041` + `CTAK-S2-0056`) | 2 (`CTAK-SB-0049`, `CTAK-SB-0052`, Springer closed access) | 11 |
| Đã đánh giá đủ điều kiện qua toàn văn (PDF gốc) | 27 | 2 | 29 |
| Loại vòng 2 | 13 (`IC-P` 3, `IC-I` 3, `IC-P; IC-I` 2, `EC-O(1)` 1, `EC-S; EC-N` 1, `IC-L` 1, `IC-T` 1, `IC-E` 1) | 0 | 13 |
| INCLUDE cuối (`03_final_included.csv`) | 14 | 2 (`CTAK-SB-0026`, `CTAK-SB-0030`) | 16 (= số dòng `03_final_included.csv` = 16 PDF trong `papers/`) |

## Ghi chú

- Trùng lặp liên thành viên (`EC-D` khi gộp nguồn) do PL xử lý riêng ở `team-synthesis/dedup-log.csv`, không trừ vào PRISMA cá nhân.
- 11 bài chưa có full text (9 phễu chính + 2 snowball) tạm giữ `v2_decision = Unsure`, chưa ghi `EC-A` vì chưa thử thư viện trường và email tác giả (theo `team-synthesis/ie_criteria.md`).
- Trong 16 bài INCLUDE, có 3 bài phễu chính mới mở khóa PDF gốc (`CTAK-S2-0012`, `0042`, `0057`) và 2 bài snowball mới hoàn toàn chưa có trong dữ liệu nhóm (`CTAK-SB-0026` HIP WWW'17 và `CTAK-SB-0030` ICWSM'17 — khớp 3/4 yếu tố `I C O`).
