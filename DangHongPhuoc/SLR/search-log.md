# Search log: DangHongPhuoc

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

### Lượt 1 · IEEE Xplore · String B′ (chính thức)

- Ngày: 2026-12-18
- Nguồn: IEEE Xplore
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```
  ("YouTube" OR "YouNiverse") AND ("machine learning" OR "deep learning" OR "neural network" OR "gradient boosting" OR "regression model") AND ("view count" OR "video views" OR "video popularity" OR "popularity prediction" OR "video performance")
  ```
- Bộ lọc: Year 2017–2026 (IC-Y). Trường tìm: All Metadata (lệch protocol Title/Abstract/Keyword, xem lý do). Không lọc loại ấn phẩm.
- Số khối: 3 (P AND I AND O; không có khối C)
- Số kết quả: 42 (Conferences 32, Journals 9, Magazines 1)
- Cách xuất: Export → Citations → BibTeX, "Citation and Abstract", chọn cả 42 kết quả trên một trang (rowsPerPage=50). Tab Results (CSV) yêu cầu đăng nhập IEEE nên không dùng. File gốc: SLR/ieee_export_2026-12-18.bib (42 entry: 32 @INPROCEEDINGS, 10 @ARTICLE).
- Chuyển vào 01_all_records.csv: 42 dòng, IEEE-0001 đến IEEE-0042 theo thứ tự xuất (Relevance); url = https://ieeexplore.ieee.org/document/<số bài>; source = search; notes = IEEE Xplore.
- Kiểm ô trống (2026-12-18): doi 0/42, abstract 0/42, year 0/42
- Bỏ trùng trong nguồn (EC-D, bước 4, 2026-12-18): tool Zotero desktop; import SLR/ieee_export_2026-12-18.bib vào collection ieee_export_2026-12-18, mục Duplicate Items (dò theo DOI, tên, tác giả, năm): 0 mục. Trước 42, sau 42, loại 0. Không có cặp bản hội nghị / bản tạp chí mở rộng của cùng nghiên cứu. Bỏ trùng giữa các nguồn do PL làm khi gộp.
- Paper dẫn chứng trên thẻ RQ: chưa thêm (chờ danh sách).
- Người thực hiện: Đặng Hồng Phước
- Lý do quyết định: chạy String B′ đã chốt ở review-protocol.md mục 3, giữ nguyên từ khóa. All Metadata bao trùm Title/Abstract/Keyword nên không mất bài, chỉ thêm record nhiễu để loại ở vòng 1; 42 record đủ nhỏ để sàng; giới hạn từng trường bằng tiền tố "Document Title"/"Abstract"/"Author Keywords" làm chuỗi quá dài so với giới hạn từ khóa của IEEE. Cần báo PL về việc lệch trường tìm. Toàn bộ 42 record export CSV vào 01_all_records.csv (IEEE-0001 đến IEEE-0042).

### Chạy thử trên IEEE Xplore (không dùng, không export)

| Ngày | Chuỗi | Số kết quả | Lý do không dùng |
|---|---|---|---|
| 2026-12-18 | String A (review-protocol.md mục 3): `("recommender system" OR "recommendation algorithm" OR personalization) AND (TikTok OR YouTube) AND (audit OR "sock puppet" OR "algorithmic auditing")` | 3 | Chuỗi gốc từ thẻ RQ cũ, về audit hệ gợi ý; không khớp P/I/O của RQ hiện tại, và bài hệ gợi ý thuộc EC-O(1). |
| 2026-12-18 | String B (review-protocol.md mục 3): `("YouTube" OR "YouNiverse") AND ("view count" OR "video views" OR popularity OR "video performance") AND ("machine learning" OR prediction) AND (heuristic OR baseline)` | 25 | Có khối C `(heuristic OR baseline)`, trái RBL-1 bước 2; team đã thay bằng String B′. |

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
| 2026-12-18 | Claude Code (Claude Opus 5.5) | "từ pico này làm string A gồm P I O"; "string B thì ra 25 bài nên lấy string A hay B"; "export về hộ tôi"; "ghi log vào search-log.md giúp tôi" | 0 | 0. Không dùng để tìm paper. Chỉ hỗ trợ: đối chiếu chuỗi với protocol (chọn String B′), thao tác Export BibTeX trên IEEE, chuyển BibTeX → 01_all_records.csv bằng script (kiểm 42 dòng, 0 ô trống doi/abstract/year), kiểm trùng sơ bộ trước khi kiểm bằng Zotero, soạn nội dung log. Mọi record đến từ export IEEE; quyết định nhận/loại chưa làm và do người sàng quyết. |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
