# Search log: LeTuanKiet

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

## Mẫu

- Ngày:
- Nguồn:
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```

  ```
- Bộ lọc:
- Số kết quả:
- Người thực hiện:
- Lý do quyết định:

## Lượt tìm

### Lượt chạy thử trước khi khóa protocol (không dùng làm dữ liệu)

Các lượt dưới đây chạy ở repo cũ khi RQ và search string chưa chốt. Chỉ dùng để thử chuỗi; record của chúng không đưa vào 01_all_records.csv và PRISMA. Lượt chính thức chạy lại sau khi commit protocol trong repo này.

| Ngày | Nguồn | Chuỗi | Trường | Số kết quả | Vì sao không dùng |
|---|---|---|---|---|---|
| 2026-11-10 | Google Scholar | ("YouNiverse" OR "YouTube") AND ("predicting views" OR "video performance") AND ("cross-channel" OR "machine learning") AND ("heuristics" OR "baseline") | Mặc định | 313 dòng export | Chạy trước commit protocol; Google Scholar không phải cơ sở dữ liệu chính |
| 2026-12-13 | ACM Digital Library | String A (RQ audit cũ) | All fields, Full-Text Collection | 1.730 | Thuộc RQ cũ |
| 2026-12-13 | ACM Digital Library | String B (có khối C) | All fields, Full-Text Collection | 4.960 | Quá rộng; chuỗi chứa khối C; chưa export đủ |

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- Seed đã chọn:
- Lý do chọn:

| Hướng | Seed | Số record mới | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---|---|---|---|
| Lùi (references) | | | | | |
| Tiến (citing) | | | | | |

## Dùng tool AI

| Ngày | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
| 2026-12-18 | Mọi nguồn | String B (có khối C `(heuristic OR baseline)`), trường All fields | String B′ (P AND I AND O), trường Title/Abstract/Keyword, từ 2017 | RBL-1 bước 2: C không đưa vào search string; All fields cho 4.960 kết quả, quá rộng để sàng | Lê Tuấn Kiệt (team chốt) |
