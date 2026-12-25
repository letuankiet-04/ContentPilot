# PRISMA flow (cá nhân)

Số liệu khớp tuyệt đối với số dòng trong `01_all_records.csv`, `02_after_screening_v1.csv`, `03_final_included.csv`. Cập nhật ngày 2026-12-25.

| Bước | Search (Semantic Scholar, String B′) | Snowball (chưa thực hiện) | Tổng |
|---|---:|---:|---:|
| Record tìm được | 68 | 0 | 68 (= số dòng `01_all_records.csv`) |
| Trùng lặp bị loại nội bộ (`EC-D`) | 1 (`CTAK-S2-0067`, bản preprint của `CTAK-S2-0034`) | 0 | 1 |
| Sàng vòng 1 (title/abstract, Vũ Tiến Đơn thực hiện) | 67 | 0 | 67 |
| Loại vòng 1 | 31 (`IC-P` 21, `EC-N` 2, `EC-O(2)` 2, `EC-O(3)` 2, `EC-O(4)` 2, `IC-T` 1, `EC-O(1)` 1) | 0 | 31 |
| Cần full text (`INCLUDE` + `Unsure` vòng 1) | 36 (4 `INCLUDE` + 32 `Unsure`) | 0 | 36 (= số dòng `02_after_screening_v1.csv`) |
| Chưa lấy được full text (`v2_decision = Unsure`) | 9 (7 paywall + `CTAK-S2-0041` + `CTAK-S2-0056`) | 0 | 9 |
| Đã đánh giá đủ điều kiện qua toàn văn (PDF gốc) | 27 | 0 | 27 |
| Loại vòng 2 | 13 (`IC-P` 3, `IC-I` 3, `IC-P; IC-I` 2, `EC-O(1)` 1, `EC-S; EC-N` 1, `IC-L` 1, `IC-T` 1, `IC-E` 1) | 0 | 13 |
| INCLUDE cuối (`03_final_included.csv`) | 14 | 0 | 14 (= số dòng `03_final_included.csv` = 14 PDF trong `papers/`) |

## Ghi chú

- Trùng lặp liên thành viên (`EC-D` khi gộp nguồn) do PL xử lý riêng ở `team-synthesis/dedup-log.csv`, không trừ vào PRISMA cá nhân.
- 9 bài chưa có full text (`CTAK-S2-0018`, `0024`, `0025`, `0027`, `0029`, `0041`, `0045`, `0056`, `0059`) tạm giữ `v2_decision = Unsure`, chưa ghi `EC-A` vì chưa thử thư viện trường và email tác giả (theo `team-synthesis/ie_criteria.md`).
- Trong 14 bài INCLUDE, có 3 bài (`CTAK-S2-0012`, `CTAK-S2-0042`, `CTAK-S2-0057`) đã tải được PDF gốc và trích xuất đầy đủ số liệu mới bổ sung cho nhóm.
