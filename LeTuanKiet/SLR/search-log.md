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

### Lượt 2026-12-18 ~20:05 (ACM Digital Library, String B′) — lượt thử, chưa đúng trường

- Ngày: 2026-12-18 (sau commit protocol 5e58fb3 lúc 19:58)
- Nguồn: ACM Digital Library, Full-Text Collection (870.582 record), ô tìm kiếm nhanh (AllField)
- Chuỗi đã chạy (nguyên văn):
  ```
  ("YouTube" OR "YouNiverse") AND ("machine learning" OR "deep learning" OR "neural network" OR "gradient boosting" OR "regression model") AND ("view count" OR "video views" OR "video popularity" OR "popularity prediction" OR "video performance")
  ```
- Bộ lọc: không lọc trường (All fields), không lọc năm
- Số kết quả: 513
- Người thực hiện: Lê Tuấn Kiệt
- Lý do quyết định: lệch protocol (trường Title/Abstract/Keyword, năm từ 2017). Trước đó đã thử dán chuỗi cú pháp `[Title: ...]` vào Advanced Search, ACM tự bọc `[All: ]` và trả 0 kết quả. Chạy lại theo Title/Abstract + năm 2017–2026; nếu ACM không cho, dùng lượt này kèm lọc năm và ghi điều chỉnh.

### Lượt 2026-12-18 20:13 (ACM Digital Library, String B′) — LƯỢT CHÍNH THỨC

- Ngày: 2026-12-18, 20:13 (+07), sau commit protocol 5e58fb3 (19:58)
- Nguồn: ACM Digital Library, Full-Text Collection (870.582 record). Bản Basic không cho mở rộng sang ACM Guide (tính năng trả phí).
- Chuỗi đã chạy (nguyên văn như ACM hiển thị):
  ```
  [[[Title: "youtube"] OR [Title: "youniverse"]] AND [[Title: "machine learning"] OR [Title: "deep learning"] OR [Title: "neural network"] OR [Title: "gradient boosting"] OR [Title: "regression model"]] AND [[Title: "view count"] OR [Title: "video views"] OR [Title: "video popularity"] OR [Title: "popularity prediction"] OR [Title: "video performance"]]] OR [[[Abstract: "youtube"] OR [Abstract: "youniverse"]] AND [[Abstract: "machine learning"] OR [Abstract: "deep learning"] OR [Abstract: "neural network"] OR [Abstract: "gradient boosting"] OR [Abstract: "regression model"]] AND [[Abstract: "view count"] OR [Abstract: "video views"] OR [Abstract: "video popularity"] OR [Abstract: "popularity prediction"] OR [Abstract: "video performance"]]] AND [E-Publication Date: (01/01/2017 TO 31/12/2026)]
  ```
- Cách chạy: link doSearch với `AllField=Title:(B′) OR Abstract:(B′)`, `AfterYear=2017`, `BeforeYear=2026`. Ba khối P, I, O phải cùng nằm trong tiêu đề hoặc cùng nằm trong tóm tắt.
- Bộ lọc: Title/Abstract (ACM không có trường Keyword trong cú pháp này), năm 2017–2026
- Số kết quả: 5. Đã đưa đủ 5 record vào 01_all_records.csv (ACM-0001 đến ACM-0005), lấy metadata từ trang kết quả.
- Người thực hiện: Lê Tuấn Kiệt (dùng Claude in Chrome)
- Lý do quyết định: lượt chính thức theo protocol. Số kết quả nhỏ; báo PL/nhóm khi gộp nếu tổng dưới 12 paper.

### Lượt 2026-12-18 20:17 (OpenAlex, String B′) — LƯỢT CHÍNH THỨC, nguồn bổ sung

- Ngày: 2026-12-18, 20:17 (+07), sau commit protocol 5e58fb3; trước khi hết ngày dừng tìm
- Nguồn: OpenAlex API (không dùng API key), gọi qua Chrome của Kiệt
- Chuỗi đã chạy (nguyên văn):
  ```
  filter=title_and_abstract.search:("YouTube" OR "YouNiverse") AND ("machine learning" OR "deep learning" OR "neural network" OR "gradient boosting" OR "regression model") AND ("view count" OR "video views" OR "video popularity" OR "popularity prediction" OR "video performance"),publication_year:2017-2026
  ```
- Cách OpenAlex hiểu chuỗi: tìm theo gốc từ (stemmed) trong tiêu đề hoặc tóm tắt, năm 2017–2026.
- Bộ lọc: Title/Abstract, năm 2017–2026
- Số kết quả: 105 (lấy đủ trong 1 trang, per-page 200). File export gốc: `raw_openalex_stringB_2026-12-18.csv`.
- Đưa vào 01_all_records.csv: OA-0001 đến OA-0105 (105 dòng). 5 record trùng DOI với ACM-0001..0005, đã ghi chú ở cột notes để bỏ trùng ở bước 4. 9 record không có DOI (dùng link OpenAlex ở cột url).
- Loại bản ghi theo OpenAlex: article 53, conference-paper 36, dissertation 5, preprint 4, dataset 3, book-chapter 2, review 1, software 1 (thesis, preprint, dataset, software sẽ xét theo IC-T ở vòng 1).
- Người thực hiện: Lê Tuấn Kiệt (dùng Claude in Chrome)
- Lý do quyết định: ACM chỉ cho 5 kết quả trong Full-Text Collection (bản Basic không mở rộng được sang ACM Guide); thêm OpenAlex (cơ sở dữ liệu chính theo RBL-0: chạy được chuỗi Boolean, xuất được toàn bộ) để tăng độ phủ.

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- Seed đã chọn: ACM-0001 LARM (Ma, Yan, Chen, CIKM'17, 10.1145/3132847.3132997; OpenAlex W2768073091; 37 citation, 28 reference)
- Lý do chọn: không bài INCLUDE vòng 2 nào đạt cả hai điều kiện. OA-0089 khớp 3/4 (I C O) nhưng có 215 citation (> 200). Theo luật hòa, chọn bài khớp cả I và O, có citation trong 10–200 và đọc được full text: LARM (near_rq "I O"). Ghi rõ đây là ngoại lệ so với điều kiện ≥ 3/4.
- Cách lấy: OpenAlex API qua Chrome của Kiệt, ngày 2026-12-19. Lùi: `filter=cited_by:W2768073091`; tiến: `filter=cites:W2768073091`. File gốc: snowball_LARM_openalex.json (64 dòng).

| Hướng | Seed | Số record mới | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---|---|---|---|
| Lùi (references) | 10.1145/3132847.3132997 (ACM-0001) | 28 | 28 | 0 | Đều trước 2017 trừ 1 bài 2017 (IC-P), nên loại IC-Y |
| Tiến (citing) | 10.1145/3132847.3132997 (ACM-0001) | 36 | 31 | 3 (+ 8 Unsure) | 5 bài trùng record search (EC-D). Vòng 2: 3 INCLUDE (SB-0037, SB-0040, SB-0049), 8 chờ full text |

## Dùng tool AI

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-18 | Lê Tuấn Kiệt | Claude (Claude in Chrome) | "Bạn giúp tôi tìm kiếm": chạy String B′ trên ACM và ghi record | 0 | Không quyết định nhận/loại; chỉ chạy chuỗi đã khóa và chép metadata 5 kết quả |
| 2026-12-18 | Lê Tuấn Kiệt | Claude (Claude in Chrome) | "Chạy trên OpenAlex thêm giúp tôi": chạy String B′ trên OpenAlex API, xuất CSV | 0 | Không quyết định nhận/loại; tạo CSV từ đúng kết quả API (105 dòng) |
| 2026-12-19 | Lê Tuấn Kiệt | Claude (Claude in Chrome, WebFetch) | "Bạn hãy thay tôi làm hoàn chỉnh trừ commit và push": đọc full text vòng 2, đề xuất v2_decision/near_rq, lập evidence table, chạy snowball | 20 (17 bài search, 3 bài snowball; PDF gốc: LARM, F7NML; còn lại qua trang mở, arXiv, PMC) | Đề xuất 11 INCLUDE, 13 EXCLUDE vòng 2; 37 chờ full text. Kiệt duyệt lại trước khi nộp. Số liệu đọc qua công cụ tóm tắt cần đối chiếu PDF |
| 2026-12-19 | Lê Tuấn Kiệt | Claude | Thử lấy full text các bài bị khoá | 0 | OpenAlex: 24 bài closed; Semantic Scholar API: 429; IEEE Xplore qua Chrome: không có quyền tổ chức; ScienceDirect, Wiley: CAPTCHA (không vượt). Chưa thử thư viện trường, email tác giả |
| 2026-12-19 | Lê Tuấn Kiệt | Claude (arXiv API, Claude in Chrome) | "Tải PDF các bài bị khoá giúp tôi": tìm bản preprint trên arXiv cho 37 bài chờ full text; tải PDF bài mở | 1 (OA-0003, MJCS, PDF mở) | arXiv: 0/37 bài có bản preprint. Tải được OA-0003 → INCLUDE. OA-0013 (IJSRST) và ACM-0002 (ACM, mở) Chrome không lưu được file, Kiệt cần tải tay |
| 2026-12-21 | Lê Tuấn Kiệt | Consensus (connector, gói Free) + Claude | 3 truy vấn: "machine learning prediction of YouTube video view count popularity"; "predicting video popularity for unseen YouTube channels using channel history features"; "YouNiverse large-scale YouTube channel and video metadata dataset" (250 kết quả) | 0 | Đối chiếu tiêu đề với 396 bản ghi nhóm: 21/25 bài INCLUDE có mặt; đề xuất ~7 bài chưa có. Thêm 5 bài (CS-0001..0005) vào 01 ngày 25/12. Chi tiết: team-synthesis/consensus-crosscheck-2026-12-21.md |
| 2026-12-21 | Lê Tuấn Kiệt | Claude (OpenAlex qua Chrome, dữ liệu Unpaywall) | Tra bản mở cho 37 bài chờ full text | 0 | 8 bài trùng PDF Phước đã tải → chép sang papers/ (8 file, không phải 10 như commit message 58a57ac); 7 bài có bản mở; 22 bài closed |
| 2026-12-25 | Lê Tuấn Kiệt | Claude (Claude in Chrome, WebFetch, pdftotext) | "làm giúp tôi vòng 2 cho 36 bài Unsure": tải PDF bản mở, đọc full text, đề xuất v2_decision/near_rq, cập nhật evidence/PRISMA | 13 (PDF: OA-0005, OA-0030, SB-0035 (arXiv), 6 bài trùng Phước; trang mở: CS-0001 MDPI, CS-0003 JOEBM PDF, CS-0004 BEEI PDF; SB-0046 theo full text Phước) | Đề xuất 9 INCLUDE, 4 EXCLUDE ở vòng 2; 28 còn Unsure. Tải được SB-0035 (arXiv); OA-0042 tải bản arXiv bị Chrome chặn tải nhiều file; ACM-0002 bị Cloudflare chặn (không vượt); Wiley, T&F, IJSRST, SMU INK không đọc được qua công cụ. Kiệt duyệt lại; số liệu đọc qua công cụ tóm tắt cần đối chiếu PDF |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
| 2026-12-18 | Mọi nguồn | String B (có khối C `(heuristic OR baseline)`), trường All fields | String B′ (P AND I AND O), trường Title/Abstract/Keyword, từ 2017 | RBL-1 bước 2: C không đưa vào search string; All fields cho 4.960 kết quả, quá rộng để sàng | Lê Tuấn Kiệt (team chốt) |
| 2026-12-18 | Nguồn của Kiệt | ACM Digital Library | ACM Digital Library + OpenAlex (bổ sung) | ACM bản Basic chỉ tìm trong Full-Text Collection, ra 5 kết quả; OpenAlex chạy cùng String B′, Title/Abstract, 2017–2026 | Lê Tuấn Kiệt |

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp rq-check.md từ evidence-table của Kiệt: bảng P/I/C/O, câu khoảng trống ban đầu, kết luận. Kiệt duyệt, sửa bằng lời của mình và ghi ngày duyệt: ……

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp team-synthesis/rq-validation.md, proposal.md v0.5, scripts/labels_and_heuristics.py, scripts/compute_metric.py, data/raw/README.md; tra dung lượng file YouNiverse trên Zenodo. Người phụ trách từng phần ghi ở đầu file; mỗi người duyệt phần của mình.

Người chạy: Lê Tuấn Kiệt (PL), 28/12/2026, dùng Claude soạn nháp proposal §2 (câu lợi ích) và §3 (tổng hợp 4 hướng từ evidence-table-merged.md) thay Bách. Kiệt đối chiếu số liệu với evidence table trước khi gửi GVHD.

Người chạy: Lê Tuấn Kiệt (PL), 29/12/2026, dùng Claude soạn nháp proposal §1 (tóm tắt), bổ sung §4 (đối chứng chính, kết quả mini-pilot, giới hạn hồi cứu), §8 (timeline, phân công) và team-synthesis/ai-commitment.md. Số liệu mini-pilot lấy từ team-synthesis/mini-pilot.md của Đơn. Kiệt đọc và duyệt trước khi nộp.

Người chạy: Lê Tuấn Kiệt (PL), 29/12/2026, dùng Claude dịch team-synthesis/proposal.md v0.6 sang tiếng Anh (team-synthesis/proposal_en.md) và xuất PDF/DOCX gửi GVHD. Nội dung giữ nguyên bản tiếng Việt; bỏ các dòng người phụ trách nội bộ và ghi chú việc còn làm ở §3. Kiệt đọc lại trước khi gửi.

Người chạy: Lê Tuấn Kiệt (PL), 01/01/2027, dùng Claude soạn nháp team-synthesis/feature-dictionary.md (G1) thay Phước, dựa trên data/raw/README.md, bản đăng ký v2 và review GVHD 30/12. Các ô [kiểm] chưa xác minh trên dữ liệu thật.

Người chạy: Lê Tuấn Kiệt (PL), 01/01/2027, dùng Consensus + Claude (WebSearch, WebFetch) tìm phản chứng bổ sung cho G4 (7 truy vấn, xem team-synthesis/counter-search.md), kiểm DOI qua Crossref. 9 ứng viên; 4 bài đọc toàn văn qua công cụ tóm tắt (cần đối chiếu số liệu với PDF). Chưa sàng theo ie_criteria; Bách sàng và đưa vào PRISMA.
