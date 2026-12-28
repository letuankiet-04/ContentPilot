# Search log: VuTienDon

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B′) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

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

### 19/12/2026 · VTD-OA-S01 · Official Search · PL đã xác nhận

- Người thực hiện Vũ Tiến Đơn. Nguồn OpenAlex Web, trường Title/Abstract. Tài khoản cá nhân không có subscription cho Document Search trên Web of Science. Researcher Search chỉ hỗ trợ đối chiếu từng bài.
- **Lý do đổi nguồn WoS → OpenAlex.** OpenAlex Web cho phép tìm theo tiêu đề và tóm tắt bằng chuỗi cá nhân, lọc năm và xuất metadata để tái lập lượt tìm. Theo xác nhận của Vũ Tiến Đơn, PL đã duyệt nguồn và substring cá nhân cho lượt chính thức này. Ngày chạy thực tế 19/12 khác mốc 18/12 trong protocol 5e58fb3. Không thay đổi protocol chung.
- Cấu trúc P AND I AND O theo mục 3. Giữ YouTube/YouNiverse, chọn nhóm I về học có giám sát, chuyển giao, xuyên kênh, phân lớp, mô hình dự đoán và ensemble. Nhóm O dùng các cách diễn đạt về popularity, dự đoán views, viewership và hiệu suất video. Không bắt buộc khối C. Đây là biến thể từ khóa cá nhân, khác String B′ và không bao gồm trường Keyword.
- Chuỗi thực tế do người tìm cung cấp

```text
get works with (
  ("YouTube" OR "YouNiverse")
  AND
  ("machine learning" OR "supervised learning"
   OR "transfer learning" OR "cross-channel"
   OR "classification" OR "predictive model"
   OR "ensemble learning")
  AND
  ("video popularity" OR "view prediction"
   OR "view count" OR "viewership"
   OR "popularity forecasting"
   OR "video performance")
) in the title or abstract
```

- Trước lọc năm có 100 kết quả theo người tìm. Sau lọc 2017–2026 có 93 kết quả, đối chiếu đủ 93 dòng dữ liệu × 120 cột. Các bộ lọc khác chưa được báo cáo.
- Raw [CSV OpenAlex](raw/raw_openalex_vutienDon_string01_2026-12-19.csv). SHA-256 `9759dbf11b0f083c699a17decc24b82dcad3e9d286368f99d86a98504501152c`.
- Trong raw có 52 abstract có văn bản, 41 ô trống gồm 28 dòng gắn Has abstract và 13 dòng No abstract. Thiếu 4 DOI, 2 Source, 62 PDF URL và 38 Open access URL.
- Không trùng nội bộ theo Work ID, DOI hay tiêu đề + tác giả + năm chuẩn hóa. Đối chiếu 105 dòng OpenAlex của Kiệt ở `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` cho 38 Work ID chung, đều khớp tiêu đề + tác giả + năm, trong đó 35 khớp DOI và 3 thiếu DOI. Có 55 Work ID bổ sung so với riêng tập này. Chưa loại dòng nào.
- Dùng ID VTD-OA-xxxx theo thứ tự raw. URL ưu tiên DOI, sau đó dùng Work ID. [Đối chiếu từng dòng](staging/mapping.csv). Mapping mô tả raw trước bổ sung. [01 chính thức](01_all_records.csv) giữ đủ 93 dòng, gồm cả 38 dòng chung với Kiệt. Chưa sàng lọc hoặc cập nhật PRISMA.
- Bổ sung nguyên văn 14 abstract từ `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` khi khớp Work ID, DOI, tiêu đề, tác giả, năm và venue. Ghi ID nguồn trong notes và [báo cáo bàn giao V1](handoff-v1.md). Sau bổ sung có 66 abstract, còn thiếu 27.

### Rà soát trước V1 · 19/12/2026

- Sau lọc năm có 93 dòng. Trước và sau kiểm trùng nội bộ đều có 93 dòng, 93 Work ID và 93 record_id riêng biệt. Hash raw khớp giá trị trên. Đã đối chiếu từng dòng theo mapping, tiêu đề, tác giả, năm và DOI nếu có.
- Không phát hiện trùng DOI khác rỗng hay tiêu đề chuẩn hóa. Rà các cặp chung tên tác giả 0017/0056, 0022/0032, 0060/0062 và 0074/0092 theo tiêu đề và danh sách tác giả. Chủ đề hoặc mục tiêu khác nhau, chưa đủ căn cứ gộp bản hội nghị và tạp chí. Giữ cả 93 cho V1.
- Trong 01 thiếu 0 năm, 4 DOI, 27 abstract, 2 venue. Mapping có 55 dòng có PDF URL hoặc Open access URL, chưa xác nhận khả năng tải. Không dùng độ đầy đủ metadata để tự động loại.
- Ghi quyết định V1 trên [01](01_all_records.csv). [02](02_after_screening_v1.csv) chỉ chứa các bài INCLUDE và Unsure sau khi sàng. 40 ID giao với các tập đã đối chiếu vẫn nằm trong V1. PL xử lý trùng liên nguồn ở bước 11. Chưa tính PRISMA.

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

**Seed ngày 25/12/2026** — [VTD-OA-0076](https://doi.org/10.1145/3411174.3411186), INCLUDE V2, near_rq I O. Đây là ngoại lệ của mục 6 vì chỉ khớp 2/4 yếu tố và có 8 trích dẫn OpenAlex, 7 trên Semantic Scholar. Không bài INCLUDE nào đạt cả hai ngưỡng.

Chọn bài này vì mô hình F7NML dùng lượt xem bảy ngày đầu để dự báo lượt xem ngày 8–30 và so sánh trực tiếp với nhiều mô hình trên cùng đích dự báo (Table 3). Bài cho phép lần theo các nghiên cứu về dự báo lượt xem từ chuỗi thời gian, sát biến đích hơn điểm phổ biến dựa trên likes/dislikes của 0002. Giới hạn là cần dữ liệu sau đăng, chưa kiểm tra vượt median trên kênh chưa thấy và chưa xác minh đối chứng heuristic. Giữ nguyên near_rq và số trích dẫn.

| Hướng | Seed | Số liên kết thu được | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---|---|---|---|
| Lùi (references) | 10.1145/3411174.3411186 | 19 | 19 | 2 | VTD-SB-0001–0019 theo thứ tự tài liệu tham khảo |
| Tiến (citing) | 10.1145/3411174.3411186 | 7 | 6 | 0 | VTD-SB-0020–0025. Trùng VTD-OA-0039 (EC-D) |

Một lượt mỗi chiều, không lặp. Theo phân công 26/12, Đơn phụ trách cả hai vòng snowball trên dữ liệu mình thu. Đây là ngoại lệ về phân vai. Đối chiếu DOI và tiêu đề chuẩn hóa trong tập cá nhân. Giữ trùng liên thành viên cho bước gộp.

- Lùi. [Semantic Scholar](https://www.semanticscholar.org/paper/8361bbd30968fc5b14dc762c7eaf9826cf046075) báo 19 references nhưng API trả data=null. Đọc danh mục [1]–[19] ở trang in 129 của PDF seed. [OpenAlex](raw/VTD-OA-0076-back-openalex-20261225.json) với filter=cited_by:W3082237945 cung cấp 18 mục, gồm 17 DOI khớp và [11] khớp tiêu đề, tác giả. Mục [7] lấy từ PDF, để trống metadata chưa xác minh.
- Tiến. [Semantic Scholar](raw/VTD-OA-0076-fwd-s2-20261225.json) qua endpoint /paper/8361bbd30968fc5b14dc762c7eaf9826cf046075/citations, limit=100. [OpenAlex](raw/VTD-OA-0076-fwd-openalex-20261225.json) với filter=cites:W3082237945 chỉ dùng đối chiếu metadata, không cộng thêm kết quả. VTD-SB-0020 dùng bản công bố thay arXiv cùng tiêu đề và nhóm tác giả.

## Hỗ trợ bằng AI

Ngày 19/12/2026, Vũ Tiến Đơn dùng AI để đối chiếu metadata, tra cứu nguồn công khai và chuẩn bị tóm tắt cho 93 record OpenAlex. Không bổ sung record mới từ AI.

Ngày 21–22/12/2026, AI đề xuất nhãn và lý do V1 cho 68 record Semantic Scholar của Khoa dựa trên 68 tiêu đề và 67 abstract. Đơn đã xem xét, duyệt và chịu trách nhiệm về kết quả gồm 4 INCLUDE, 32 Unsure và 32 EXCLUDE. Không dùng toàn văn ở vòng này.

## Chuẩn bị dữ liệu V1 · 19/12/2026

Phân công ban đầu ngày 19/12 giao Bách sàng 93 bài và Kiệt kiểm chéo. PL đã [chia lại ngày 25/12](../../notes.md). Xem [bàn giao V1](handoff-v1.md) để biết số bài từng người đã sàng.

Đồng bộ 01, 02 và 03 theo 19 cột của mẫu PL tại 4e9ffc3. Với VTD-OA-S01, database là OpenAlex, query giữ chuỗi nguyên văn ở trên và retrieved_date là 2026-12-19. Bộ lọc năm thực hiện riêng trên giao diện.

## Kiểm chứng WoS bổ sung · 19/12/2026

Trong 93 record OpenAlex đã kiểm tra metadata, Vũ Tiến Đơn chọn có chủ đích 10 bài gần RQ dựa trên tiêu đề hoặc abstract, có tác giả và DOI để tra thủ công qua Researchers. Đây là phạm vi đối chiếu ban đầu khi thiếu quyền Document Search. Không suy rộng kết quả cho 83 record ngoài lượt tra hoặc dùng để quyết định IC/EC. Đã nhận hai URL Full Record do Đơn cung cấp cho VTD-OA-0002 [WOS:000734565400001](https://www.webofscience.com/wos/woscc/full-record/WOS:000734565400001) và VTD-OA-0032 [WOS:001044871400001](https://www.webofscience.com/wos/woscc/full-record/WOS:001044871400001). Chưa đối chiếu độc lập DOI trên WoS. Tám bài còn lại chưa tìm thấy qua cách tra này. Crossref khớp tiêu đề của cả 10 DOI. [Chi tiết từng bài](verification/wos/wos-verification.md). Không thêm record hay số PRISMA.

Lần tra công khai trước đó. Đối chiếu 0002 và năm record 0005, 0015, 0032, 0039, 0043 từ VTD-OA-S01 qua DOI, publisher và nguồn công khai. Không mở được hồ sơ WoS trực tiếp trong phiên. Hai SECONDARY_VERIFIED (OUCI), một JOURNAL_ONLY và ba UNVERIFIED. Lúc đó chưa có UT. [Chi tiết và hướng dẫn kiểm tra thủ công](verification/wos/wos-verification.md). Đây là kiểm chứng metadata sau thu thập. Nguồn chính thức vẫn là OpenAlex, không tính thêm lượt tìm hoặc số PRISMA.

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
| 19/12/2026 | OpenAlex Web | WoS, String B′ theo phân công | VTD-OA-S01, Title/Abstract, 2017–2026 | Thiếu quyền Documents trên WoS, PL đã duyệt OpenAlex và substring cá nhân làm Official Search | Vũ Tiến Đơn |

## 25/12/2026 · V1 và sàng lọc V2

VTD-OA-S01 · [01](01_all_records.csv) và [02](02_after_screening_v1.csv) tại `103921d`. Bách sàng 45 bài, chuyển 19. Kiệt sàng 48 bài, chuyển 14. Tổng 93 bài, loại 60, còn 33 cần đọc toàn văn. Giữ nguyên quyết định V1. Không phát sinh lượt tìm chính thức.

### Truy xuất toàn văn

Các số dưới đây dùng tiền tố VTD-OA-. PDF lưu cục bộ theo record_id trong papers/. Đã kiểm tra tên hoặc DOI và SHA-256 của 18 tệp.

| Nguồn | Record | Kết quả |
|---|---|---|
| Kho cá nhân trước đồng bộ | 0001, 0002, 0005, 0006, 0008, 0019, 0021, 0028, 0034, 0037, 0040, 0041, 0059 | 13 PDF khớp hash đã lưu |
| Kho nhóm tại 103921d | 0039 (Phước, IEEE-0012), 0076 (Kiệt, SB-0049), 0079 (Kiệt, OA-0057) | 3 bản sao khớp từng byte, không thêm bản ghi |
| Link nhà xuất bản | 0056, 0081 | HTTP 403 |
| [Zenodo](https://zenodo.org/records/21512880) | 0003 | 8 trang. Giữ DOI [226](https://doi.org/10.32628/ijsrst26133226) theo tiêu đề, tác giả và trang 954–961. DOI in đuôi 218 thuộc bài khác. |
| [Manchester Metropolitan](https://repository.mmu.ac.uk/articles/journal_contribution/32549736) | 0085 | 13 trang. Tên và DOI khớp. |
| Trang tạp chí | 0024, 0071 | 0024 bị ngắt kết nối. Springer/BMC trả 503 cho 0071, chưa tìm được mã PMC |
| SSRN | 0055, 0072 | Hết thời gian kết nối, cần kiểm tra bản bình duyệt |
| Tra DOI và liên kết mở | 0009, 0015, 0023, 0025, 0032, 0036, 0043, 0061, 0078 | Chưa lấy được PDF |

Kiểm tra lại [0024 tại IRPI](https://www.journal.irpi.or.id/index.php/malcom/article/download/2084/1023) bị ngắt kết nối, [0071 tại Springer](https://link.springer.com/content/pdf/10.1186/s12871-026-04428-0.pdf) trả 503 và liên kết PDF của [0081 tại AUIQ](https://ates.alayen.edu.iq/home/vol2/iss3/8/) trả 403.

15 bài tạm ghi Unsure do thiếu toàn văn, còn tìm qua thư viện hoặc tác giả. Chưa áp dụng EC-A.

### Kết quả V2 đã rà soát

Vũ Tiến Đơn duyệt 8 INCLUDE, 7 EXCLUDE và 18 Unsure. Trong đó 15 bài còn tìm toàn văn, 3 bài cần phân xử gồm 0021 (IC-E), 0034 (IC-P) và 0079 (IC-I). Xem [03](03_final_included.csv) và [PRISMA](prisma-flow.md).

### Kiểm tra điều kiện seed

Tra số trích dẫn OpenAlex theo 33 Work ID ngày 25/12. Có ba bài trong khoảng 10–200 gồm [0002](https://openalex.org/W3214920926) (52), [0032](https://openalex.org/W4385705357) (13), [0056](https://openalex.org/W4399705945) (10). 0002 chưa có bằng chứng khớp ≥3/4 PICO. 0032 và 0056 còn thiếu toàn văn. Chưa có seed đủ điều kiện INCLUDE V2 và ≥3/4 PICO.

Đối chiếu 8 bài [INCLUDE V2](03_final_included.csv) với [mục 6](../../team-synthesis/review-protocol.md) ngày 25/12/2026. Liên kết ở ID dẫn tới Semantic Scholar, truy theo DOI. Hai cột trích dẫn đếm riêng theo nguồn. References là số tài liệu tham khảo mà Semantic Scholar ghi nhận, chưa qua truy xuất và khử trùng.

| ID | near_rq | Trích dẫn OpenAlex | Trích dẫn Semantic Scholar | References |
|---|---|---:|---:|---:|
| [0002](https://www.semanticscholar.org/paper/4862e335ade9548c65709578b08bad92798a86c3) | I | [52](https://openalex.org/W3214920926) | 41 | 42 |
| [0003](https://www.semanticscholar.org/paper/37c761febd9ce9d0a64506f355b4eef26028bf3a) | O | [0](https://openalex.org/W7165381601) | 0 | 0 |
| [0005](https://www.semanticscholar.org/paper/d16c60971dc5ab5a825296bff61f1316e5ba60ff) | I O | [6](https://openalex.org/W4319431216) | 4 | 21 |
| [0006](https://www.semanticscholar.org/paper/d6292c21b70a8301ff20a1267fea68dc7c3df0fb) | I O | [1](https://openalex.org/W4414231480) | 1 | 9 |
| [0037](https://www.semanticscholar.org/paper/05c83afb5661e0cbe69459412146bb97fd555a81) | I O | [1](https://openalex.org/W7162146667) | 1 | 35 |
| [0039](https://www.semanticscholar.org/paper/d223cf16740100b7982ff968a8c0af315a74a42a) | I | [9](https://openalex.org/W4220766987) | 6 | 4 |
| [0076](https://www.semanticscholar.org/paper/8361bbd30968fc5b14dc762c7eaf9826cf046075) | I O | [8](https://openalex.org/W3082237945) | 7 | 19 |
| [0085](https://www.semanticscholar.org/paper/c5f7406508d62e92db864a421455632739038c73) | I | [5](https://openalex.org/W4411633223) | 3 | 11 |

Không bài nào đạt đồng thời ≥3/4 PICO và 10–200 trích dẫn. 0002 đạt ngưỡng trích dẫn nhưng dự báo điểm phổ biến từ likes/dislikes (tr. 9), đối chứng là mô hình học máy (Table 9). 0076 dự báo lượt xem ngày 8–30. Giữ I O vì chưa xác minh luật heuristic đơn giản trong §5.1 và Table 3. Cùng DOI với SB-0049 của Kiệt, vốn là kết quả chiều tiến của LARM. Xem lý do áp dụng ngoại lệ ở mục Seed và snowballing.

### Hỗ trợ AI

Ngày 24–25/12/2026, Codex hỗ trợ kiểm tra metadata, truy xuất và tóm tắt 18 PDF, chỉ vị trí bảng/hình và đề xuất nhãn V2 cùng mức độ gần RQ để Đơn rà soát. Số liệu Evidence Table còn chờ đối chiếu trực tiếp.

## 26/12/2026 · Truy xuất lại 18 bài Unsure

Ba bài 0021, 0034 và 0079 đã có PDF đọc được, còn vướng tiêu chí. Với 15 bài thiếu toàn văn, tra tiêu đề trên arXiv và locations theo DOI trên OpenAlex. Không tìm được bản arXiv khớp. 12 DOI không trả URL PDF, 0024 ngắt kết nối, 0056 và 0081 trả 403. Cổng library.fpt.edu.vn trả 403 trước khi tìm từng bài. Unpaywall trả 422 khi thử DOI 0009 do yêu cầu email, chưa tra cứu được qua dịch vụ này. Chưa áp dụng EC-A.

Snowball V1 có 2 INCLUDE, 5 Unsure và 18 EXCLUDE. V2 có 3 INCLUDE, 2 EXCLUDE, 2 Unsure. Đọc bản trong LeTuanKiet/SLR/papers tại 693d14f (0008 từ OA-0089, 0012 từ ACM-0001, 0020 từ SB-0035), arXiv 1711.10718 và 2111.03819. 0013 và 0021 chưa lấy được PDF. AI hỗ trợ đối chiếu và đề xuất nhãn.

Đơn kiểm tra trực tiếp hai liên kết ngày 26/12. [VTD-SB-0013](https://doi.org/10.1016/j.eswa.2019.05.015) yêu cầu trả phí. [VTD-SB-0021](https://doi.org/10.1007/s13278-022-00969-7) tạm thời không truy cập được. Chưa tìm được bản mở qua arXiv, OpenAlex hoặc tìm theo tiêu đề. Chưa áp dụng EC-A.

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

| Ngày | Người chạy | Công cụ | Phạm vi |
|---|---|---|---|
| 27/12/2026 | Lê Tuấn Kiệt | Claude | Soạn bản đầu đối chiếu P/I/C/O và khoảng trống từ Evidence Table của Đơn. |
| 28/12/2026 | Vũ Tiến Đơn | Codex | Hỗ trợ đối chiếu 11 toàn văn, rà P/I/C/O và phân loại gap theo RBL-0. Không thêm bản ghi SLR. |

Ngày duyệt kết luận cá nhân 28/12/2026. Vũ Tiến Đơn xác nhận kết luận trong phạm vi 11 bài và năm hạn chế tại [rq-check.md](rq-check.md).
