# Search log: NguyenPhanHuyBach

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

### Lượt 1 (chính thức): arXiv

- Ngày: 2026-12-18, 23:30 (+07)
- Nguồn: arXiv (API export.arxiv.org)
- Chuỗi gốc: String B′ (team-synthesis/review-protocol.md)
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```
  (ti:YouTube OR abs:YouTube OR ti:YouNiverse OR abs:YouNiverse) AND (ti:"machine learning" OR abs:"machine learning" OR ti:"deep learning" OR abs:"deep learning" OR ti:"neural network" OR abs:"neural network" OR ti:"gradient boosting" OR abs:"gradient boosting" OR ti:"regression model" OR abs:"regression model") AND (ti:"view count" OR abs:"view count" OR ti:"video views" OR abs:"video views" OR ti:"video popularity" OR abs:"video popularity" OR ti:"popularity prediction" OR abs:"popularity prediction" OR ti:"video performance" OR abs:"video performance") AND submittedDate:[201701010000 TO 202612182359]
  ```
- Bộ lọc: Title + Abstract (arXiv không có trường Keyword); ngày nộp 2017-01-01 đến 2026-12-18
- Số kết quả: 4 (ARX-0001..ARX-0004, đưa hết vào 01_all_records.csv)
- Người thực hiện: Lê Tuấn Kiệt (PL) chạy thay Nguyễn Phan Huy Bách, bằng Claude; Bách kiểm tra lại
- Lý do quyết định: theo protocol (String B′, từ 2017, Title/Abstract/Keyword). Cả 4 bài đã có bản xuất bản trong tập OpenAlex của Kiệt (OA-0042, OA-0044, OA-0093, OA-0096); trùng giữa thành viên xử lý ở bước gộp team, trong file này 0 trùng.
- Google Scholar (bổ sung): chưa chạy. Không có API, chặn truy cập tự động; Bách chạy tay nếu nhóm cần.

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
| 2026-12-18 | Claude (Anthropic) | Chạy String B′ trên arXiv API, giới hạn ti/abs, 2017–2026-12-18 | 4 (metadata + abstract) | 4, đưa hết vào 01_all_records.csv; sàng vòng 1 do Kiệt làm |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
