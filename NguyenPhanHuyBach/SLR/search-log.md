# Search log: NguyenPhanHuyBach

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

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
- Người thực hiện: Lê Tuấn Kiệt (PL) chạy thay Nguyễn Phan Huy Bách, bằng Claude. Chưa xác minh phạm vi Bách tự kiểm lượt tìm này.
- Lý do quyết định: theo protocol (String B′, từ 2017, Title/Abstract/Keyword). Cả 4 bài đã có bản xuất bản trong tập OpenAlex của Kiệt (OA-0042, OA-0044, OA-0093, OA-0096); trùng giữa thành viên xử lý ở bước gộp team, trong file này 0 trùng.
- Google Scholar (bổ sung): chưa chạy. Không có API, chặn truy cập tự động; Bách chạy tay nếu nhóm cần.

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- Seed đã chọn: chưa có (24/12/2026).
- Lý do chọn: ARX-0002 (O) và ARX-0004 (I O) đều dưới 3/4 near_rq V2. Chưa kiểm citation.

| Hướng | Seed | Số record mới | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---|---|---|---|
| Lùi (references) | — | — | — | — | Chưa chạy |
| Tiến (citing) | — | — | — | — | Chưa chạy |

## Dùng tool AI

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-18 | Lê Tuấn Kiệt (chạy thay Bách) | Claude (Anthropic) | Chạy String B′ trên arXiv API, giới hạn ti/abs, 2017–2026-12-18 | 4 (metadata + abstract) | 4, đưa hết vào 01_all_records.csv; sàng vòng 1 do Kiệt làm |

## Cập nhật arXiv ngày 24/12/2026 (+07)

- Giữ nguyên lượt tìm chính thức ngày 18/12/2026 với 4 record. Theo nhật ký khám phá ngày 21/12/2026, tập riêng có 24 ứng viên (12 HIGH, 9 MEDIUM, 3 LOW). Có 21 HIGH/MEDIUM chờ nhóm duyệt và sàng vòng 1. Không tính các ứng viên hoặc truy vết khám phá vào PRISMA.
- ARXIV 04 (24/12/2026). Codex hỗ trợ truy xuất và đối chiếu metadata, kiểm tra PDF của 3 bài chính thức và 21 ứng viên, tóm tắt 3 bài chính thức và kiểm tra cách chia fold của ARX-CAND-0019. Không đưa thêm bài vào tập chính thức.
- ARXIV 05 (24/12/2026). Nguyễn Phan Huy Bách xác nhận loại ARX-0001 (IC-P, likes/views), giữ ARX-0002 (O, dự đoán lượt xem) và ARX-0004 (I O, phân loại vượt median). Codex mở lại 2 PDF INCLUDE để định vị bằng chứng, đối chiếu phương pháp, chuẩn bị bảng mô tả, kiểm tra CSV và tính PRISMA. Số liệu và mức tin cậy chờ reviewer kiểm tra. ARX-0002 ghi O vì học chung tham số khởi tạo rồi khớp từng chuỗi, khác I O ở OA-0044, chờ nhóm thống nhất.
- Chưa chọn được seed đủ điều kiện từ tập INCLUDE chính thức hiện tại do không bài nào đạt từ 3/4 yếu tố near_rq. Chưa kiểm tra số trích dẫn cho bước chọn seed. Chưa thực hiện snowball chính thức.
- Khai báo AI bổ sung cho Bách sàng V1 của Đơn ngày 24/12/2026. Codex chuyển 45 quyết định, ghi 5 quyết định do Bách xác nhận và hỗ trợ dịch, tóm tắt, đối chiếu 10 abstract (bài 46–55). Đây là công việc riêng, không tính vào PRISMA arXiv.

### 24/12/2026 · ARXIV 06 · Xác nhận Evidence Table và chất lượng

Nguyễn Phan Huy Bách xác nhận các quyết định V2 đã ghi ngày 24/12, số liệu Fig. 2(b) và Fig. 11 cùng điểm theo mục 9 của protocol. ARX-0002 giữ O, Trung bình (3/4). ARX-0004 giữ I O, Trung bình (2/4). ARX-0001 loại theo IC-P. Chưa có seed đủ 3/4, chưa thực hiện snowball chính thức.

Codex cập nhật 2 dòng từ số liệu Bách xác nhận, kiểm tra liên kết mã nguồn ARX-0002, đối chiếu CSV, PDF và PRISMA, kiểm tra bảng Markdown và chuẩn bị Git. Không tìm thêm bài, không thay đổi tập nghiên cứu. Tập supplementary tiếp tục nằm ngoài PRISMA. Việc xác nhận số liệu từng hình không xác nhận đã đọc trọn PDF. Kiểm chéo độc lập vẫn chờ Phước.

## 26/12/2026 · Đối chiếu trạng thái kiểm chéo

Mốc chờ Phước ở trên thuộc ngày 24/12. Theo [crosscheck.md](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/NguyenPhanHuyBach/SLR/crosscheck.md), Đơn thay Phước. Hai đề xuất có AI hỗ trợ trùng nhãn gốc 2/2, chưa được tính là kiểm độc lập. Bảng kiểm Evidence Table chưa ghi kết quả.

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp rq-check.md từ evidence-table của Bách: bảng P/I/C/O, câu khoảng trống ban đầu, kết luận.

Ngày 29/12/2026, Nguyễn Phan Huy Bách xác nhận bảng P/I/C/O, phân loại khoảng trống và kết luận RQ sau khi rà soát bản thảo.

## 28/12/2026 · Kiểm kê và đối chiếu kỹ thuật

- SPRINT 01 · Codex theo yêu cầu của Bách kiểm kê Git, đọc hai PDF ARX-0002 và ARX-0004, đối chiếu hồ sơ. Không tìm hay tuyển thêm bài.
- SPRINT 02 v2 · Codex theo yêu cầu của Bách mở lại cùng hai PDF, đối chiếu PICO, số đếm và tài liệu nhóm, chuẩn bị sửa nháp. Không sàng lại, không thêm bài. Quyết định học thuật và duyệt thuộc Bách.
- Hai phiên dùng lại cùng 2 công trình.

### SPRINT 03 · 28/12/2026

Bách yêu cầu Codex rà tài liệu, đối chiếu bằng chứng đã trích và soạn bản đề xuất PICO, khoảng trống, kết luận và khả thi theo phương án Bách cung cấp. Phiên này dùng lại hồ sơ hai bài, không mở thêm PDF, không tìm hay tuyển bài. Tại thời điểm SPRINT 03, Bách chưa xác nhận học thuật bản đề xuất. Các xác nhận ngày 24/12 chỉ áp dụng cho nội dung đã ghi tại thời điểm đó.

### Đối chiếu khai báo AI theo mục 14

| Phiên | Công cụ và vai trò có căn cứ | Thông tin còn thiếu |
|---|---|---|
| 18/12 và 27/12 | Kiệt chạy Claude tìm arXiv và soạn nháp ở hai ngày riêng | Kiểm nguyên văn lệnh 18/12, xin prompt và số bài mở/giữ cùng lý do ngày 27/12 |
| ARXIV 04 | Codex kiểm metadata, PDF và tóm tắt | Người chạy, prompt gốc và phần tự kiểm |
| ARXIV 05 | Codex định vị bằng chứng trong 2 PDF, kiểm CSV và PRISMA. Bách quyết định V2 | Người chạy, prompt gốc và phần tự kiểm ngoài xác nhận đã ghi |
| ARXIV 06 | Codex cập nhật 2 dòng theo số liệu Bách xác nhận | Người chạy, prompt gốc, số PDF thực mở. Hai dòng không cho biết số PDF mở |
| V1 của Đơn | Codex hỗ trợ chuyển quyết định và đối chiếu abstract | Tách ngày, người chạy, prompt, số mở/giữ và lý do theo từng phiên |
| SPRINT 01, 02 v2, 03 | Bách yêu cầu Codex thực hiện ba phiên riêng như trên | Đối chiếu nguyên văn yêu cầu trong lịch sử riêng, phần tự kiểm và việc mở DOI của Bách |
| ChatGPT | Bách dùng ChatGPT hỗ trợ phân tích, tổng hợp và chuẩn bị prompt | Thiếu ngày, prompt, số bài mở/giữ và lý do theo từng phiên nếu có |

### SPRINT 04 · 28/12/2026

Nguyễn Phan Huy Bách yêu cầu Codex rà soát kỹ thuật, kiểm tra tính nhất quán và định dạng Markdown, hỗ trợ quản lý phiên bản Git. Phiên này chỉ đối chiếu hồ sơ hiện có, không mở thêm bài, không tìm kiếm mới, không tuyển thêm bản ghi. Nội dung trên tóm tắt yêu cầu. Bản gốc có đường dẫn cá nhân được giữ ngoài kho mã.

## 28/12/2026 · SPRINT 05

Nguyễn Phan Huy Bách yêu cầu Codex đối chiếu bản thảo với hồ sơ nghiên cứu, rà nhật ký AI, chuẩn bị phiếu xác nhận và kiểm tra Git. Không mở thêm bài, không có lượt tìm hay quyết định tuyển mới. Đây là tóm tắt yêu cầu. Bản gốc chứa đường dẫn cá nhân được giữ ngoài kho mã.

### Đối chiếu lịch sử

- ARXIV 04–06 ngày 24/12. Danh mục PDF chính thức ghi ba tệp 0001, 0002 và 0004. Phiếu ARXIV 05 ghi Bách xác nhận V2 và near_rq. Báo cáo ARXIV 06 ghi Bách xác nhận số liệu tại hai hình và điểm chất lượng 3/4, 2/4 tương ứng cho ARX-0002, ARX-0004. Các xác nhận này không chứng minh đã đọc trọn PDF hoặc mở DOI.
- V1 của Đơn. Báo cáo tiến độ ngày 20/12 ghi 45/93. Nhật ký bàn giao ghi mốc cục bộ 75/93 ngày 24/12 và 85/93 ngày 25/12. Nhóm ghi nhận Bách phụ trách 45 bài, Kiệt nhận 48 bài còn lại. Số quyết định cục bộ không cho biết số bài AI đã mở và không làm thay đổi PRISMA arXiv.

## 29/12/2026 · SPRINT 05 · Cập nhật bản thảo

Nguyễn Phan Huy Bách yêu cầu giữ phương án PICO, năm hạn chế và kết luận để xuất bản bản thảo. Codex hỗ trợ xử lý dữ liệu và rà soát tài liệu, đối chiếu nội dung, kiểm tra Markdown và quản lý phiên bản Git. Không mở thêm bài, không tìm kiếm hoặc tuyển thêm bản ghi. Ở SPRINT 05, Bách chỉ đồng ý xuất bản bản thảo.

Chưa xác minh việc Bách trực tiếp mở DOI của Mishra hoặc Shaikh, phạm vi đọc toàn văn và số PDF thực mở trong ARXIV 06. Các xác nhận V2, Fig. 2(b) và Fig. 11 giữ nguyên theo nhật ký ngày 24/12. Chưa khôi phục đầy đủ prompt nguyên văn và lịch sử từng phiên AI. Các mô tả hoạt động trên là bản tóm tắt.

## 29/12/2026 · SPRINT 06 · Xác nhận nội dung RBL-2

- Người yêu cầu: Nguyễn Phan Huy Bách. ChatGPT hỗ trợ phân tích và tổng hợp. Codex đối chiếu dữ liệu, cập nhật tài liệu, kiểm tra định dạng và quản lý phiên bản Git.
- Tóm tắt yêu cầu: rà soát P/I/C/O, năm hạn chế và kết luận RQ theo phản hồi của Bách. Bách xác nhận giữ nguyên nội dung SPRINT 05 cho hai bài arXiv, gồm điểm 0/4 mỗi bài, năm mã M–D–C–T–M (mỗi hạn chế 2/2, mức Yếu) và kết luận RQ.
- Chỉ sử dụng hồ sơ hiện có. Không mở thêm bài, không tìm kiếm mới, không thêm bản ghi hoặc thay đổi quyết định V2. Những hoạt động tự kiểm chưa có bằng chứng vẫn chưa được xác minh.

<a id="g4-log"></a>

## 01/01/2027 · G4 · Sàng sau bàn giao và tìm phản chứng

**Giờ địa phương UTC+07.** Phiên Codex (OpenAI) theo yêu cầu của Nguyễn Phan Huy Bách. Mốc kiểm repo `0061177`, nhánh `rbl1/nguyen-phan-huy-bach`. Chưa thấy lượt chạy mới trong repo ngoài [bàn giao Q1–Q7](../../team-synthesis/counter-search.md). Chưa có văn bản review gốc để kiểm thêm cụm. Bổ sung nhằm thử bác bỏ tổ hợp bốn điều kiện, không mở lại String B′, không đổi cutoff 18/12/2026. [Protocol](../../team-synthesis/review-protocol.md) dòng 3–5, §3, §5 và §14–15, [IC/EC](../../team-synthesis/ie_criteria.md#L5) dòng 5–34 và [README](../../README.md#L64) dòng 64–66 áp dụng như cũ.

- [Sổ G4](counter-screening.csv) giữ một dòng một ID, cũng là log loại. [Ma trận](counter-evidence.md) dẫn đến đoạn đã đọc. [PRISMA nguồn khác](../../team-synthesis/prisma-team.md#g4-flow) chờ duyệt. Đề xuất trong sổ không thay nhãn người. Chưa có người thứ hai xác nhận. Không thêm thủ công vào CSV chính, không thay đổi phần arXiv.
- `reason_v1` và `reason_v2` ghi mã chính hoặc tiêu chí cần xét khi Unsure, chi tiết ở `reason_detail_*`. Ô quyết định V2 trắng nghĩa là chưa chuyển vòng. Không ghi mã vi phạm khi INCLUDE hoặc chờ truy xuất. Mã IC đối chiếu khi INCLUDE nằm trong chi tiết. `near_rq` chỉ ghi ở V2 khi có căn cứ, theo cách dùng rộng trong 02. I là ML nhiều video, O có thể chỉ khớp một phần về dự báo hoặc kiểm kênh mới. Không quy đổi thành bằng chứng đủ PICO. Để trống abstract gốc, ghi diễn giải và vị trí. Trường `fulltext_url` chỉ điểm đọc, mức thực đọc xem `retrieval_state`. Trường `query` lưu câu đầu dẫn đến ID, `query_ref` lưu cả các hạng lặp, `reading_stage` phân biệt V2 và đọc riêng cho G4.
- Đối chiếu DOI bỏ tiền tố và khác biệt hoa/thường, arXiv bỏ hậu tố vN, tựa bỏ dấu câu và khoảng trắng, xem thêm tác giả, năm, mẫu, bản mở rộng. So cả 5 bộ 01/02/03, [dedup](../../team-synthesis/dedup-log.csv), [34 bài](../../team-synthesis/evidence-table-merged.md), [Consensus 21/12](../../team-synthesis/consensus-crosscheck-2026-12-21.md) và trích dẫn §3. Không có trùng xác nhận giữa các dòng sổ hoặc với tập chính. `duplicate_of` trống cho bản giữ. Lượt lặp chỉ ghi tại bảng hạng bên dưới. Danh mục 24 đầu mối supplementary ở dòng 42–45 không có đủ định danh. Hosain giống một tựa rút gọn của lượt 21/12 dòng 29, chưa xác nhận. Không suy số trùng từ 100 lượt xem, 15 lượt giữ của Q1–Q7.

### Truy xuất định danh và phiên bản

Những lần mở theo định danh dưới đây là tra cứu đích danh, không cộng vào lượt khám phá. Kiểm bản công bố theo Crossref và nguồn gốc, tách bằng chứng có tại cutoff với thông tin cập nhật. Mở DOI khi có và arXiv khi không có DOI công bố.

- **15:45–15:48 · CE-01…09.** 7 DOI, 2 arXiv gốc. PDF Hosain ban đầu trả 406 rồi mở được. Springer chuyển trang, Preprints.org trả 403 khi tải, đã đọc cả hai qua HTML nhà xuất bản. MDPI có PDF. DOI AAAI của Wu và Shulman lỗi chứng chỉ qua truy xuất trực tiếp, dùng [1709.02541](https://arxiv.org/abs/1709.02541) và [1603.09436](https://arxiv.org/abs/1603.09436). [Kỷ yếu Shulman](https://ojs.aaai.org/index.php/ICWSM/article/download/14748/14597/18266#page=1) và Comments xác nhận ICWSM 2016. IEEE trả rỗng cho SMTPD, dùng bản CVF. Đọc PDF tác giả Liu và Tariq. Thời gian ghi sổ PL9 và PRISMA lần đầu 15:52:25.
- **15:46:33–37 · web kiểm bản công bố.** `"Socially: An Integrated AI Framework" Malegaonkar journal conference DOI publication preprints 202612.1090`, `"DIRECT: Decomposing Audience Preference and Creative Effect" Liu Padmanabhan journal conference DOI`, `"Skill, Luck, or Imitation?" "Samiha Tariq" journal DOI conference 2026`. **15:48:07–18** Crossref `query.title` dùng nguyên tựa CE-03/08/09 trong sổ, tối đa 5 mục đầu mỗi tựa, không lọc năm để bắt bản sau cutoff. CE-09 gặp 429 rồi lấy được. S2 theo DOI CE-03 trả 404, theo arXiv CE-08/09 trả 429. Không xác minh được bản bình duyệt tại 18/12 hay đến 01/01, có thể kiểm lại. DOI đăng bản thảo không đủ IC-T.
- **15:53:05–16:00 · SEC3.** Truy theo DOI trong [proposal](../../team-synthesis/proposal.md) dòng 46, 54, 60. Không lập dòng thứ hai cho Wu dòng 54. DOI mở qua web có lỗi, truy xuất trực tiếp cho trang EJBM và hai chuyển hướng Elsevier. Đã đọc PDF SEC-02. SEC-03 dùng [bản tạp chí XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10499856/fullTextXML) và [bản tác giả](https://arxiv.org/abs/2207.07048) khi PDF Cell và Europe PMC trả 403.
- **SEC-01.** Xem [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S187595212500014X) và [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4868570). Trực tiếp ScienceDirect/PDF trả 403, SSRN Delivery trả 403 hoặc lỗi TLS. OpenAlex lần đầu 429, sau đó và S2 cùng trỏ DOI SSRN 10.2139/ssrn.4868570. Tra tựa, tên tác giả và PDF không xác minh thêm bản mở. Không dùng bài giới thiệu dataset thay bài tạp chí. Chưa thử đủ thư viện trường, Unpaywall và liên hệ tác giả. Chưa kết luận EC-A.
- **15:54–15:58 · NEW.** Kiểm DOI, Crossref, PDF tác giả hoặc proceedings theo link sổ. NEW-01 cùng arXiv 2510.25348, [v3](https://arxiv.org/abs/2510.25348v3) có trước cutoff, [v4](https://arxiv.org/abs/2510.25348v4) đổi tựa và bổ sung giao thức sau cutoff. NEW-02 DOI trả 403, dùng VLDB. NEW-04 và NEW-05 IEEE trả trang rỗng. NEW-04 có abstract S2. NEW-05 tìm `"Linking Across Data Granularity" Pio Calderon thesis multivariate Hawkes YouTube` lúc 15:56:06 và đối chiếu [arXiv Comments](https://arxiv.org/abs/2111.02062) với Crossref. Dùng năm tập 12 số 1, không lấy năm trên mẫu PDF. NEW-06 trường abstract là đoạn mở đầu, đối chiếu HTML tạp chí. GitHub và API lịch sử lỗi TLS trực tiếp, đọc WEB-01 qua web. Không xác nhận phiên bản 18/12. Không tải dataset.

### Giới hạn công bố trước khi rà

Tối đa 10 kết quả đầu mỗi truy vấn trực tiếp và 5 kết quả đầu mỗi câu web thay thế. Rà tựa và abstract có sẵn của toàn bộ kết quả trực tiếp trong giới hạn, giữ cả bản ghi không khớp để ghi lý do V1. Trên web đọc tựa và mô tả theo hạng, chọn bài có liên hệ trực tiếp với dự báo video hoặc phương pháp kiểm thời gian, chuẩn hoá, suy rộng. Ghi riêng tài liệu kỹ thuật có định nghĩa đích trùng sát C2. Không dùng mô tả web để INCLUDE.

- Q8/Q9 thử `consensus.app/search/?q=…`, không bộ lọc, cả hai về trang chủ. Connector chưa cài, host trình duyệt không khả dụng, công cụ không được quyền điều khiển Chrome. Không ghi đây là hai lượt tìm thành công hay bằng chứng 0 bài. W8/W9 dùng nguyên văn qua web.
- S = Semantic Scholar Graph API. SG/ST/SA và hậu tố 2 dùng `paper/search`, year 2017–2026, mặc định relevance, offset 0, limit 10. Sau lỗi hoặc kết quả rỗng, giảm số từ bắt buộc rồi dùng `paper/search/bulk` (hậu tố 3, title/abstract, `publicationDateOrYear=2017-01-01:2026-12-18`). Bulk trả toàn bộ 2/5/2 mục ở trang đầu, theo thứ tự API mặc định, không ép relevance. Không lấy trang tiếp. Không nhận là đã tìm trường keyword riêng.
- O = OpenAlex Works API, `title_and_abstract.search`, `from_publication_date:2017-01-01,to_publication_date:2026-12-18`, `sort=relevance_score:desc`, trang 1, `per_page=10`. Hậu tố 2 thử lại, 3 rút gọn cụm, 4 thử lại. Kết quả 1/5/2 đã hết trang. G = thực thể, T = thời gian, A = cùng tuổi. Cú pháp và đồng nghĩa đổi để kiểm độ phủ, ngoài chuỗi tìm chính thức.
- W = tìm kiếm web bằng OpenAI Web Search, không lọc miền/năm, thứ tự công cụ trả về, xem hạng 1–5 rồi dừng. Kiểm năm khi chọn. Phần lỗi ghi số thực xem bằng 0, không ước số hit hay số trùng khi không có danh sách.

| Giờ | Mã | Chuỗi thực chạy | Xem | Giữ mới | Lặp | Dừng |
|---|---|---|---:|---:|---:|---|
| 15:52:45 | Q8 | `temporal data leakage evaluation social media popularity prediction time-aware split` | 0 | 0 | — | về trang chủ |
| 15:52:47 | Q9 | `relative popularity prediction normalized by channel or user history YouTube videos before upload` | 0 | 0 | — | về trang chủ |
| 15:52:49 | SG | `YouTube video popularity prediction unseen channels creator-disjoint leave-one-channel-out` | 0 | 0 | — | HTTP 429 |
| 15:52:51 | ST | `video popularity prediction chronological temporal split pre-upload leakage` | 0 | 0 | 0 | rỗng |
| 15:52:52 | SA | `YouTube video view prediction fixed horizon same age 7 days 30 days` | 0 | 0 | — | HTTP 429 |
| 15:52:54 | OG | `YouTube AND ("video popularity" OR "view count") AND (prediction OR regression) AND ("unseen channels" OR "unseen users" OR "unseen creators" OR "held-out channels" OR "cold start")` | 0 | 0 | — | HTTP 429 |
| 15:52:56 | OT | `YouTube AND ("video popularity" OR "view count" OR "video views") AND prediction AND (chronological OR "temporal split" OR "pre-upload" OR leakage OR "time-aware")` | 0 | 0 | — | HTTP 429 |
| 15:52:57 | OA | `YouTube AND ("video popularity" OR "view count" OR "video views") AND prediction AND ("fixed horizon" OR "same age" OR "7 days" OR "30 days" OR "first week" OR "first month")` | 0 | 0 | — | HTTP 429 |
| 15:53:22 | SG2 | `YouTube popularity prediction cold start` | 0 | 0 | — | HTTP 429 |
| 15:53:24 | ST2 | `YouTube video popularity prediction temporal` | 0 | 0 | — | HTTP 429 |
| 15:53:26 | SA2 | `YouTube video views prediction days` | 0 | 0 | — | HTTP 429 |
| 15:53:27 | OG2 | `YouTube AND ("video popularity" OR "view count") AND (prediction OR regression) AND ("unseen channels" OR "unseen users" OR "unseen creators" OR "held-out channels" OR "cold start")` | 0 | 0 | — | HTTP 429 |
| 15:53:29 | OT2 | `YouTube AND ("video popularity" OR "view count" OR "video views") AND prediction AND (chronological OR "temporal split" OR "pre-upload" OR leakage OR "time-aware")` | 0 | 0 | — | HTTP 429 |
| 15:53:30 | OA2 | `YouTube AND ("video popularity" OR "view count" OR "video views") AND prediction AND ("fixed horizon" OR "same age" OR "7 days" OR "30 days" OR "first week" OR "first month")` | 0 | 0 | — | HTTP 429 |
| 15:53:58 | W8 | `temporal data leakage evaluation social media popularity prediction time-aware split` | 5 | 2 | 1 | đủ 5 |
| 15:54:01 | W9 | `relative popularity prediction normalized by channel or user history YouTube videos before upload` | 5 | 1 | 3 | đủ 5 |
| 15:54:04 | WG | `"YouTube" "unseen channels" OR "held-out channels" OR "unseen creators" video popularity prediction machine learning` | 5 | 0 | 2 | đủ 5 |
| 15:54:08 | WT | `YouTube video popularity prediction "temporal split" OR "chronological split" leakage pre-upload` | 5 | 0 | 3 | đủ 5 |
| 15:54:11 | WA | `YouTube video view count prediction "7 days" OR "30 days" fixed horizon machine learning` | 5 | 0 | 0 | đủ 5 |
| 15:54:25 | OG3 | `YouTube AND prediction AND ("unseen channels" OR "held-out channels" OR "unseen creators" OR "leave-one-channel-out")` | 1 | 0 | 1 | hết kết quả |
| 15:54:33 | OT3 | `YouTube AND "popularity prediction" AND (temporal OR chronological OR leakage)` | 0 | 0 | — | HTTP 429 |
| 15:54:34 | OA3 | `YouTube AND prediction AND (views OR popularity) AND ("seven days" OR "30 days" OR "first week")` | 0 | 0 | — | HTTP 429 |
| 15:55:17 | SG3 | `YouTube + (popularity \| views) + prediction + ("unseen channels" \| "unseen users" \| "leave-one-channel-out" \| "cold start")` | 2 | 2 | 0 | hết kết quả |
| 15:55:22 | ST3 | `YouTube + "popularity prediction" + (temporal \| chronological \| leakage)` | 5 | 1 | 4 | hết kết quả |
| 15:55:25 | SA3 | `YouTube + prediction + (views \| popularity) + ("seven days" \| "30 days" \| "first week")` | 2 | 1 | 1 | hết kết quả |
| 15:55:29 | OT4 | `YouTube AND "popularity prediction" AND (temporal OR chronological OR leakage)` | 5 | 0 | 5 | hết kết quả |
| 15:55:34 | OA4 | `YouTube AND prediction AND (views OR popularity) AND ("seven days" OR "30 days" OR "first week")` | 2 | 0 | 2 | hết kết quả |

### Đối chiếu theo hạng hiển thị

Dấu `+` tạo ID, `=` đã có đích, `–` ngoài danh sách chọn web. Chỉ ghi một ID đại diện khi nhiều thành viên có cùng DOI. Các lượt lặp không phải quyết định EXCLUDE lần nữa. Đếm theo thứ tự thời gian, ưu tiên hồ sơ cũ, PL9, SEC3 rồi ID mới đầu tiên.

| Mã | #1 | #2 | #3 | #4 | #5 |
|---|---|---|---|---|---|
| W8 | – wiki Cho | +NEW-01 | – [recommender](https://arxiv.org/abs/2010.11060) | =NEW-01 | +NEW-02 |
| W9 | – [bài trước 2017](https://www.sciencedirect.com/science/article/pii/S016653161100099X) | =CS-0002 | =CE-05 | =OA-0016 | +WEB-01 |
| WG | – blog OverseerOS | =SEC-02 | – video parody | =CE-02 | – giáo trình gợi ý |
| WT | =CS-0001 | =NEW-01 | =WEB-01 | – tổng quan Data-Centric RS | – GitHub modeling docs |
| WA | – blog OverseerOS | – dự án Luke Jang | – Substack | – GitHub ajs787 | – GitHub 200-shetty |
| OG3 | =CE-03 | | | | |
| SG3 | +NEW-03 | +NEW-04 | | | |
| ST3 | =CE-07 | +NEW-05 | =OA-0003 | =IEEE-0007 | =IEEE-0042 |
| SA3 | =CTAK-S2-0012 | +NEW-06 | | | |
| OT4 | =IEEE-0007 | =OA-0003 | =CE-07 | =IEEE-0042 | =OA-0100 |
| OA4 | =CTAK-S2-0012 | =NEW-06 | | | |

- Trực tiếp 9 S2 + 8 OpenAlex = 17 lượt = 4 mới + 13 lặp. Web 25 = 2 học thuật mới + 1 tài liệu kỹ thuật + 9 lặp + 13 không chọn (gợi ý, ngoài năm, blog, video, hướng dẫn hoặc dự án không có thiết kế gần RQ như WEB-01). Tổng 42 = 6 + 1 + 22 + 13. Cột giữ mới là chuyển vào sổ, không phải INCLUDE. Số lặp chỉ trong phạm vi đã đối chiếu được.
- Khoá lặp tập chính theo [01 Kiệt](../../LeTuanKiet/SLR/01_all_records.csv) gồm CS-0001 (10.3390/make8090272), CS-0002 (10.1016/j.eswa.2019.05.015), OA-0016 (10.1038/s41598-025-86785-3), OA-0003 (10.22452/mjcs.vol34no3.2), OA-0100 (10.2139/ssrn.6502085). [01 Phước](../../DangHongPhuoc/SLR/01_all_records.csv) gồm IEEE-0007 (10.1109/ICITR64794.2024.10857802) và IEEE-0042 (10.1109/SmartWorld-UIC-ATC-SCALCOM-IOP-SCI.2019.00160). [01 Khoa](../../CaoTranAnhKhoa/SLR/01_all_records.csv) có CTAK-S2-0012 (10.32628/ijsrst26133226).
- Kiểm thêm ba đối chiếu cũ trong ma trận bằng bản MDPI, PDF tại chỗ của CTAK-S2-0012 và SB-0035. Không cộng lại vào số mới. Kiểm tra trợ giúp cho phiên bản và truy xuất đích danh không phải snowballing.

### AI-use và chờ kiểm người

Codex đọc hồ sơ cục bộ, gọi web và API công khai, trích PDF/HTML/XML, gợi ý nhãn và đối chiếu bằng trình đọc CSV. Câu lệnh nghiên cứu trích nguyên văn từ “CONTENTPILOT G4 | PROMPT 02 | Sàng 9 bài, cập nhật PRISMA và tìm phản chứng” dưới đây, chuỗi truy vấn ở trên. Đây là trích đoạn, không phải toàn bộ yêu cầu vận hành.

> Sàng đúng 9 ứng viên gốc trước
>
> Sàng V1 theo title/abstract, V2 theo toàn văn và đúng IC/EC hiện hành.
>
> Chạy lại hai câu sau trên Consensus nếu truy cập được.
>
> Thử cả Semantic Scholar và OpenAlex cho từng cụm dưới đây.
>
> Sàng, loại trùng và cập nhật cùng hồ sơ cho ứng viên bổ sung. Xem riêng EnTube, Muttakee và Kapoor & Narayanan ở §3 nếu chưa có hồ sơ. Không thay nhóm 9 và không cộng trùng Wu.

Đã mở nguồn cho 18 hồ sơ học thuật (9 PL9, 3 SEC3, 6 NEW) và tài liệu WEB-01. Đọc các mục liên quan từ toàn văn của 14, gồm 4 phục vụ V2 và 10 phục vụ đối chiếu G4. Bốn hồ sơ còn lại dừng ở abstract, mở đầu hoặc preview. Đề xuất 1 INCLUDE sau V2, cần kiểm đường nhập, IC/EC và số liệu gốc. Không có dòng sổ nào đã xác minh khớp từ 3 yếu tố PICO. Với preprint và tài liệu ngoài sổ chính, vẫn giữ tiền lệ phương pháp trong ma trận. Hai bài chờ đủ bằng chứng hoặc phân xử. Người sàng độc lập cần kiểm lại cả nhãn loại và giới hạn suy luận. Chưa có xác nhận của Bách, Kiệt hoặc reviewer cho lượt này.

## 01/01/2027 · G4 · Rà §2–§3 và nhánh C

**Mốc và phạm vi.** UTC+07. Phiên mở đầu lúc 16:34 kiểm repo và tài liệu. Khi tiếp tục lúc 23:07, hai bản yêu cầu mang tiêu đề Prompt 03 giống hệt nhau, 7 tệp đã lưu mốc đối chiếu đều chưa đổi. HEAD `0061177`, nhánh `rbl1/nguyen-phan-huy-bach`. Có sẵn ba diff từ Prompt 02 ở search-log, counter-search và prisma-team, thêm counter-screening và counter-evidence chưa stage. Không nhập tệp lạ vào hồ sơ. Phiên này sửa [§2–§3 bản Việt](../../team-synthesis/proposal.md#L22), lập [đề xuất tiếng Anh](proposal-en-sections-2-3.md) riêng vì [nhật ký Kiệt dòng 116](../../LeTuanKiet/SLR/search-log.md#L116) ghi Kiệt tích hợp bản dịch, đính chính [ma trận](counter-evidence.md#L91) và lập [hồ sơ nhánh C](branch-c-feasibility.md).

**Căn cứ.** [Giao việc ngày 01/01](../../notes.md#L12), [scope hàng 1–13](../../team-synthesis/scope-traceability.md#L10), [G1 §§2–5](../../team-synthesis/feature-dictionary.md#L21), [dữ liệu gốc](../../data/raw/README.md#L7) và dự thảo G3 trong §6 bản Việt. Đã rà proposal v0.6, protocol SLR v1 với lịch sử §15 và mốc tìm chính 18/12/2026. Chưa thấy protocol thực nghiệm v0.7 ở working tree. Hướng về k = 20, P1/P2 và R1/R2, macro ROC-AUC, mức chênh lệch 0,03 và điều kiện CI ở §6.2 là đề xuất, chưa có bằng chứng phê duyệt của GVHD. Không giữ H-maj làm đối chứng chính theo bản cũ. Chưa khóa cỡ mẫu, cách chia theo lịch, ngưỡng ≥100 video hoặc việc triển khai C.

### AI-use và kiểm chứng nguồn

Codex (OpenAI) hỗ trợ đọc hồ sơ, đối chiếu bài, kiểm tra metadata và hàng mẫu công khai, soạn song ngữ, rà số đếm và liên kết. [Protocol §14](../../team-synthesis/review-protocol.md#L131) dành quyết định sàng, kết luận khoảng trống, kiểm chéo và số liệu evidence table cho nhóm. Tất cả nhận định mới, số liệu trích và nhãn đề xuất chờ người phụ trách kiểm. Không ký xác nhận thay thành viên. Nguyên văn hai yêu cầu ở cuối mục, bao gồm phần trước đây chỉ có trích đoạn tại dòng 194–204. Bản gửi lại trùng nội dung được lưu một lần.

- **Số nguồn đã đối chiếu.** 11 bài làm căn cứ cho §§2–3, gồm CS-0001, CS-0003, SB-0035, CE-01, CE-03, CE-04, CE-05, CE-07, SEC-01, SEC-02 và SEC-03. Đã kiểm các mục liên quan bằng PDF, trang tác giả, nhà xuất bản hoặc XML, riêng SEC-01 chỉ có abstract và preview. Kiểm thêm 6 bài cho phân xử, định danh và dữ liệu gồm CE-02, CE-08, CE-09, SB-0037, IEEE-SB-0009 và CTAK-SB-0026. Có mở thêm trang đầu arXiv 1703.01012 để đối chiếu tựa, không dùng làm nguồn ACTIVE. Tổng 18 đầu mối học thuật được mở lại ở các mức này, 0 hồ sơ sàng mới và 0 INCLUDE chính thức mới. Dùng lại bài đã lưu tạm và truy theo DOI hoặc arXiv của sổ. Khi DOI lỗi 403, TLS hay trả trống, đối chiếu đường toàn văn ghi trong sổ. Không tải lại bộ dữ liệu hay thực thi mã ngoài repo.
- **23:08–23:14 · kiểm tài liệu và dữ liệu.** Mở DOI, PDF, thẻ, README, mã đọc và các mẫu nêu trong [hồ sơ C](branch-c-feasibility.md). Đọc phụ lục CVPR, 4 phần đầu CSV TikTok ở commit ad9029a và metadata Track 1 công khai. GitHub API có lỗi chứng chỉ, dùng trang công khai, danh mục jsDelivr và raw.githubusercontent.com. API Dataverse trả 429, dùng metadata DataCite và mô tả của tác giả. Không vượt cảnh báo tệp Drive. Tìm lại EnTube qua web với câu `"EnTube: Exploring key video features" 72 23,738 engagement Q-score ScienceDirect YouTube` để kiểm đúng định danh, không tính là lượt tuyển mới.
- **Tách đơn vị đếm.** 34 công trình trong bảng gộp, 18 hồ sơ học thuật bổ sung riêng (13 loại V1, 2 loại V2, 2 Unsure V2, 1 đề xuất INCLUDE) và WEB-01 ngoài học thuật. Không đổi [nhánh PRISMA](../../team-synthesis/prisma-team.md#g4-flow) hay quyết định của [sổ sàng](counter-screening.csv). 42 là lượt xem kết quả tìm kiếm trước đây. Không chạy lại Q1–Q7. Q8/Q9 chưa có kết quả trực tiếp từ Consensus, đã có W8/W9 thay thế. Ba cụm được rà trực tiếp qua Semantic Scholar và OpenAlex. Chưa có bản review gốc để xác minh phạm vi ngoài các mục được cung cấp.

### Các điểm cần nhóm duyệt

- **IC-P.** [SB-0037 Nisa, trang 8–9, bảng 5](../../LeTuanKiet/SLR/papers/SB-0037.pdf#page=9) đã có trong [bảng gộp dòng 33](../../team-synthesis/evidence-table-merged.md#L33). Bài gọi điểm từ tín hiệu thích, không thích và bình luận là popularity. Công thức (2) và bảng 5 không đủ rõ để tái tạo trọng số từng thành phần. SEC-02 dự đoán hai đích, tổng tương tác và tỷ lệ trên lượt xem. Nên xét riêng tổng theo tiền lệ Nisa và tỷ lệ theo OA-0028. CE-05 dự báo tỷ lệ thời lượng được xem và mức tương tác chỉnh theo độ dài, khác số lượt xem. Đề nghị ghi rõ ranh giới trước khi duyệt. Giữ đề xuất loại CE-05, SEC-02 chờ IC-P, SEC-01 chờ toàn văn, CE-07 đề xuất INCLUDE. Không đổi quyết định chính thức.
- **So sánh.** [Huang bảng 2–3](https://www.joebm.com/vol13/JOEBM-V13N4-896.pdf#page=4) ghi 65,77% và 65,48% ở hai bảng, còn 57,14% khi bỏ nhóm đặc trưng video. Không gộp hai giá trị hoặc coi đây là luật lịch sử. [Sargsyan bảng 1, §6.1, bảng 4](../../LeTuanKiet/SLR/papers/SB-0035.pdf#page=10) dùng tập A cho phân lớp. Tập B có 5.568 + 5.023 video. Trích bản tác giả đăng 27/07/2025 theo PDF đã đọc, [bản chương sách](https://doi.org/10.1007/978-3-032-21477-5_8) ghi năm 2026 theo Crossref. Cần sửa ánh xạ trong bảng gộp dòng 32 và rq-validation dòng 28. [FUSEPOP](https://doi.org/10.3390/app16094160) là Şencan et al. 2026 (IEEE-SB-0009), không gắn với Bielski 2018 ở rq-evidence-map dòng 23. Không dùng 29/34 để suy số nghiên cứu thiếu đối chứng lịch sử.
- **Trước mốc rà 04/01.** Kiệt kiểm lại bản Anh, §1, §4–5, §7–8 bản Việt, điều kiện phê duyệt và [dòng 68 của bảng gộp](../../team-synthesis/evidence-table-merged.md#L68) về 58 thiếu toàn văn và 3 có PDF. Rà [khai báo AI](../../team-synthesis/ai-commitment.md) nếu cần. Phước kiểm schema và điều kiện dùng dữ liệu. Đơn đối chiếu G3 khi có bản mới. Chưa ghi nhận các bước duyệt này đã diễn ra.

<details>
<summary>Nguyên văn Prompt 02 · sàng và tìm phản chứng</summary>

```text
CONTENTPILOT G4 | PROMPT 02 | Sàng 9 bài, cập nhật PRISMA và tìm phản chứng

Bạn đang làm việc cùng Nguyễn Phan Huy Bách, G4. Hãy thực hiện công việc, sửa trực tiếp các tệp trong phạm vi dưới đây và trả report bằng tiếng Việt. Tôi cần kết quả có thể kiểm tra từng bài và từng số đếm. Đừng dừng ở kế hoạch hoặc lặp lại toàn bộ audit.

Repository dự kiến trên Windows
C:\Users\Admin\Documents\GitHub\ContentPilot
Branch rbl1/nguyen-phan-huy-bach

Ưu tiên ngày 02/01/2027 là sàng 9 ứng viên và ghi luồng PRISMA bổ sung. Sau đó tiếp tục ngay trong cùng phiên với phần truy vấn dự kiến cho 03/01. Dùng thời điểm thực tế cho mọi nhật ký. Không ghi trước ngày, không lùi ngày tìm kiếm.

1. Xác định đúng phiên bản và phạm vi

- Chạy git rev-parse --show-toplevel, git branch --show-current, git status -sb, git log -1 --oneline và git diff --stat. Tại audit trước, HEAD là 0061177, trùng origin/main và ahead 7 so với remote cá nhân. Không ép quay lại commit này. Nếu sai repo hoặc sai branch, chỉ đọc và nêu điểm cần xử lý. Không đụng đến tệp untracked "tatus -sb" hay ghi đè chỉnh sửa có sẵn.
- Đọc quy tắc repo và các tệp liên quan. Trong prompt này T là team-synthesis/, B là NguyenPhanHuyBach/SLR/. Dùng đường dẫn thật trong repo.
- Đọc README.md, notes.md, T/scope-traceability.md, T/counter-search.md, T/review-protocol.md (đặc biệt §14), T/ie_criteria.md, T/prisma-team.md, T/dedup-log.csv, T/evidence-table-merged.md, T/rq-evidence-map.md, T/ai-commitment.md, B/search-log.md, B/prisma-flow.md và ba CSV sàng lọc của mỗi thành viên để kiểm trùng. Nếu có quy định mới, dẫn tên tệp, mục và dòng đã dùng.
- Chỉ chỉnh T/counter-search.md, T/prisma-team.md, B/search-log.md và hồ sơ G4 bổ sung trong B. Ưu tiên file hiện có. Nếu chưa có nơi ghi, tạo B/counter-screening.csv làm sổ sàng và log loại chung, B/counter-evidence.md làm ma trận bằng chứng. Dùng ID ổn định để liên kết các file. Không sao chép một quyết định ra nhiều sổ dễ lệch. Khi chạy lại, cập nhật theo ID và phiên bản, không thêm dòng trùng.
- Tạm giữ nguyên CSV chính 01/02/03, protocol, bảng INCLUDE đã gộp, dedup chính, tài liệu thành viên khác và proposal cả hai ngôn ngữ. Không sửa §2–§3 trong phiên này. Không tải dataset, chạy thực nghiệm, cài dependency, stage, commit, push, reset, clean, merge hay rebase.

2. Sàng đúng 9 ứng viên gốc trước

Đọc danh mục hiện tại trong T/counter-search.md. Đây là 9 mốc nhận diện từ audit. CE-01…09 chỉ là alias đối chiếu. Giữ record_id chính thức nếu có. Nếu nội dung thay đổi, ghi rõ khác biệt. Bài tìm thêm đưa vào nhóm khác.

CE-01 Hosain 2026 | https://doi.org/10.51542/ijscia.v7i6.12
CE-02 Wu 2026, TimePop | https://doi.org/10.1007/s44163-026-02322-9
CE-03 Malegaonkar 2026, Socially | https://doi.org/10.20944/preprints202612.1090.v1
CE-04 Ebbing 2026 | https://doi.org/10.3390/info17090907
CE-05 Wu 2018, Beyond Views | https://doi.org/10.1609/icwsm.v12i1.15031
CE-06 Shulman 2016 | https://doi.org/10.1609/icwsm.v10i1.14748
CE-07 Xu 2025, SMTPD | https://doi.org/10.1109/CVPR52734.2025.01756
CE-08 Liu, Padmanabhan và Viswanathan | https://arxiv.org/abs/2608.26584
CE-09 Tariq | https://arxiv.org/abs/2609.32925

Dùng web và nguồn học thuật công khai. Ưu tiên trang nhà xuất bản, proceedings, bản tác giả và PDF trong repo. Có thể đọc bản toàn văn truy cập hợp pháp ở thư mục tạm ngoài repo. Các đầu mối sau cần tự mở và kiểm tra đúng phiên bản.

- Hosain, §8.7 và §10
  https://www.ijscia.com/wp-content/uploads/2026/11/Volume7-Issue6-Nov-Dec-No.1121-983-999.pdf
- Wu 2018, bản tác giả https://arxiv.org/abs/1709.02541
- Shulman, bản tác giả https://arxiv.org/abs/1603.09436
- SMTPD, bản CVPR
  https://openaccess.thecvf.com/content/CVPR2025/papers/Xu_SMTPD_A_New_Benchmark_for_Temporal_Prediction_of_Social_Media_CVPR_2025_paper.pdf

Quy trình cho từng ứng viên

a) Xác minh tiêu đề, tác giả, năm, venue, DOI/arXiv, trạng thái công bố, URL, ngày truy cập. Tìm bản hội nghị/tạp chí của CE-03/08/09. Không xem DOI preprint là chứng minh đã bình duyệt. Đối chiếu cả điều kiện tại ngày cutoff với thông tin có sau đó.

b) Kiểm trùng theo DOI đã chuẩn hóa, arXiv, tiêu đề, tác giả, năm, phiên bản và mẫu nghiên cứu. Kiểm cả record đã bị loại, 34 bài đã gộp, lượt Consensus 21/12 và hồ sơ supplementary nếu có. Một bài đã được trích trong proposal chưa chắc đã có trong CSV. Wu 2018 khác Wu 2026. Ghi duplicate_of và bằng chứng, không suy đoán trùng khi thiếu danh sách.

c) Sàng V1 theo title/abstract, V2 theo toàn văn và đúng IC/EC hiện hành. Với mỗi vòng ghi nhãn theo từ vựng repo, mã tiêu chí, lý do cụ thể và vị trí chứng cứ. Phân biệt vòng chưa đến, chưa rõ, chưa lấy được PDF, đã đọc và còn chờ phân xử. Chỉ dùng EC-A sau khi đủ các bước truy xuất quy định. Không gán INCLUDE cuối chỉ dựa vào abstract, snippet hoặc tóm tắt AI. Ghi nơi đã thử nếu bị chặn. Không ghi số bảng, trang hoặc kết quả chưa đọc.

d) Ghi hai đánh giá riêng cho mỗi bài. Đầu tiên là đủ điều kiện vào SLR hay không. Tiếp theo là vai trò với lập luận G4, gồm phản chứng trực tiếp, một phần, nền phương pháp hoặc không liên quan, kèm lý do. Bài khác nền tảng hoặc trước mốc năm vẫn có thể cung cấp tiền lệ phương pháp. Không thay đổi tiêu chí để giữ hoặc loại bài theo kết quả mong muốn.

e) Kiểm riêng Hosain và TimePop về nền tảng và cách chia creator. Với Hosain phân biệt creator-disjoint CV với phân tích seen/unseen trong chính tập kiểm tra theo thời gian. Với Ebbing phân biệt phân tích thời điểm đăng với dự đoán hiệu suất video. Với Wu 2018 phân biệt relative engagement với lượt xem vượt median lịch sử. Với Shulman kiểm IC-Y. Với SMTPD tách popularity score, raw views, early prediction và pre-upload. Kiểm lại phương pháp của Liu và Tariq. Không suy ra đủ điều kiện chỉ từ chủ đề.

f) Tối thiểu lưu ID, nhóm nguồn, truy vấn hoặc “chưa truy vết”, dữ liệu thư mục, link, duplicate_of, V1/V2, reason_code và reason_detail từng vòng, trạng thái truy xuất, vị trí bằng chứng, vai trò G4, ngày, nguồn đề xuất quyết định và trạng thái kiểm người. Tôn trọng quy tắc near_rq của repo. Mọi EXCLUDE có lý do chính ở đúng một vòng. Tách các nhãn sàng do AI đề xuất với quyết định người đã xác nhận. Không tự ký thay Bách, không nhận đã có reviewer độc lập.

3. Cập nhật PRISMA và log loại ngay khi xử lý xong nhóm 9

- Kiểm tra amendment sau mốc tìm chính thức 18/12/2026. Kiệt giao ghi nhánh “nguồn khác”. Trong T/prisma-team.md thêm hoặc cập nhật một mục riêng có đường dẫn tương đối tới sổ G4, ngày, provenance, lý do tìm bổ sung và tình trạng phê duyệt. Khi chưa có quy ước hợp nhất được ghi nhận, đánh dấu “bổ sung sau review, chờ xác nhận cách gộp”. Không tự duyệt amendment hoặc nối vào CSV arXiv của Bách. Nếu đã có quy định mới, dẫn chứng và làm theo trong phạm vi trên.
- Tách 9 ứng viên Kiệt bàn giao khỏi ứng viên mới do truy vấn bổ sung, đồng thời đối chiếu trùng giữa hai nhóm và tập cũ. Ghi các số quan sát được về tiếp nhận, trùng, V1, truy xuất, toàn văn thực đọc, V2, chờ xác minh và đề xuất INCLUDE. Đếm đúng đơn vị record, report và study. Phân biệt các tổng theo giai đoạn với trạng thái cuối loại trừ nhau. Không cộng 9 vào 34, 319 hay 484. Không suy ra 6 trùng từ 15 lượt giữ và 9 ứng viên. Nếu thiếu log, dùng “chưa xác định”.
- Kiểm lại 61 Unsure trên dữ liệu gốc. Audit gợi ý 58 quyết định thiếu toàn văn và 3 đã có PDF chờ phân xử (VTD-OA-0021, VTD-OA-0034, VTD-OA-0079). Nếu khớp, sửa cách diễn đạt sai tại T/prisma-team.md, dẫn nguồn và báo mục còn lệch ngoài phạm vi. Không suy từ đó ra tổng reports not retrieved. Không coi tất cả V2 EXCLUDE là đã đọc toàn văn.
- Ghi mốc tiến độ nhóm 9 trong report, sau đó tiếp tục phần 4 mà không cần đợi phản hồi.

4. Hoàn tất tìm phản chứng

Trước hết kiểm tra lượt chạy mới để tránh lặp. Giữ nguyên lịch sử Q1–Q7. Chạy lại hai câu sau trên Consensus nếu truy cập được.

Q8  temporal data leakage evaluation social media popularity prediction time-aware split
Q9  relative popularity prediction normalized by channel or user history YouTube videos before upload

Thử cả Semantic Scholar và OpenAlex cho từng cụm dưới đây. Dùng cú pháp phù hợp từng nguồn, mở rộng từ đồng nghĩa nếu cần. Đây là câu gợi ý, chỉ ghi vào nhật ký sau khi thực chạy.

- Group/entity held-out — YouTube video popularity prediction unseen channels creator-disjoint leave-one-channel-out
- Time-aware evaluation — video popularity prediction chronological temporal split pre-upload leakage
- Same-age views — YouTube video view prediction fixed horizon same age 7 days 30 days

Kiểm các cụm bổ sung trong bản review gốc nếu tìm thấy. Phân biệt yêu cầu có văn bản với chủ đề suy ra từ Q1–Q7. Nếu không có bản gốc, chỉ kết luận mức phủ trên danh sách có thể đối chiếu.

Với mỗi nguồn và truy vấn ghi thời điểm, chuỗi đã chạy, bộ lọc, thứ tự, phạm vi trang hoặc giới hạn, số thực xem, ứng viên giữ, ánh xạ ID, trùng, lý do dừng hoặc lỗi. Tuân thủ phạm vi protocol. Nếu chưa có giới hạn, công bố phạm vi đã chọn trước khi rà. Không dùng số kết quả ước tính làm số đã sàng. Nếu bị giới hạn, dùng nguồn thay thế hợp pháp, ghi đúng tên nguồn và giữ trạng thái truy vấn gốc. Tìm qua web không được ghi thành lượt truy vấn trực tiếp database. Không có kết nối vẫn hoàn thiện phần có thể kiểm từ repo, ghi rõ phần chờ.

Sàng, loại trùng và cập nhật cùng hồ sơ cho ứng viên bổ sung. Xem riêng EnTube, Muttakee và Kapoor & Narayanan ở §3 nếu chưa có hồ sơ. Không thay nhóm 9 và không cộng trùng Wu. Cập nhật lại nhánh PRISMA và liên kết T/counter-search.md sau khi xong.

5. Tạo ma trận cho Prompt 03 và kiểm tra cuối

- Mỗi nghiên cứu có nguồn, vị trí chứng cứ, platform/population, nhãn, thời điểm dự đoán, tuổi outcome, lịch sử kênh, baseline, temporal split, entity holdout, leakage và giới hạn. Dùng Có / Một phần / Không / Chưa rõ cho 4 điều kiện dưới đây, kèm căn cứ. Không đồng nhất “không báo cáo” với “không thực hiện”.
  (1) Kênh YouTube 10k–100k subscriber.
  (2) Nhãn video kế tiếp so với lịch sử của chính kênh.
  (3) So sánh trực tiếp với luật dựa trên lịch sử kênh đủ mạnh.
  (4) Tách seen và held-out channels trong đánh giá tiến về tương lai.
- Nêu rõ nếu có nghiên cứu thỏa đồng thời cả bốn. Không ghép các thí nghiệm độc lập thành một thiết kế. Không mặc định research gap tồn tại. Ghi phát hiện cho Kiệt về H-last và cho Khoa về mô hình pooled nếu có chứng cứ. Không sửa phần của họ.
- Cập nhật B/search-log.md về nguồn, truy vấn, quyết định đề xuất, AI sử dụng, phần người cần kiểm và tham chiếu các tệp. Không tạo xác nhận giả hoặc tự nhận kiểm chéo độc lập.
- Dùng trình đọc CSV kiểm tra ID, số dòng đúng nghĩa, mã lý do, duplicate_of, liên kết, tính nhất quán giữa sổ G4 và PRISMA. Xác minh 9/9 ứng viên có trạng thái, dù có thể còn chờ. Đối chiếu baseline audit 484 record, 184 chuyển V2, 65 lượt INCLUDE cá nhân, 34 công trình duy nhất. Nếu repo mới khác, giải thích theo bằng chứng. Kiểm git diff --check, git diff --stat, git status -sb và đọc riêng mọi file mới vì git diff không bao gồm untracked.

REPORT TRẢ TRONG CHAT, TIẾNG VIỆT

1. Kết luận ngắn và bảng đúng 9 dòng gồm ID, bài, nguồn, V1/V2 đề xuất, retrieval, mã/lý do, vai trò phản chứng, phần cần người kiểm.
2. Các truy vấn, kết quả bổ sung, mức phủ từng cụm và mọi lỗi truy cập.
3. PRISMA trước/sau, bảng riêng cho G4, công thức kiểm đếm, phần chưa gộp và tình trạng log loại.
4. Bài thách thức mạnh nhất từng điều kiện và tổ hợp 4 điều kiện. Dẫn link bài gốc và trang/mục/bảng thực đọc. Nêu điều chưa kết luận được.
5. Tệp đã sửa/tạo kèm dòng, kiểm tra đã chạy, git status và danh sách chính xác file dự kiến stage sau review. Không stage.
6. Tối đa 3 quyết định cần Kiệt hoặc reviewer xác nhận. Chốt bằng bản tin tiến độ ngắn để Bách tự gửi Kiệt. Không gửi ra ngoài.

Dừng sau report. Để nguyên thay đổi cho Bách review. Không tự chuyển sang Prompt 03.
```

</details>

<details>
<summary>Nguyên văn yêu cầu viết lại và bàn giao · tiêu đề gốc Prompt 03</summary>

```text
CONTENTPILOT G4 | PROMPT 03 | Viết lại §2–§3, kiểm tra nhánh C, rà soát và bàn giao

Tôi là Nguyễn Phan Huy Bách, G4. Hãy đọc kết quả thực tế của Prompt 02 trong repo và các góp ý tiếp theo tôi cung cấp. Thực hiện chỉnh sửa trong phạm vi G4, kiểm chứng bằng chứng, rồi báo cáo bằng tiếng Việt. Không yêu cầu tôi chạy lại quy trình đã làm hoặc sao chép lại thông tin đã có trong repo.

Repository dự kiến
C:\Users\Admin\Documents\GitHub\ContentPilot
Branch rbl1/nguyen-phan-huy-bach
T = team-synthesis/
B = NguyenPhanHuyBach/SLR/

1. Chốt đầu vào

Kiểm tra git rev-parse --show-toplevel, git branch --show-current, git status -sb, git log -3 --oneline và git diff --stat. Đọc cả file mới chưa stage. Nếu sai repo hoặc branch, chỉ đọc và chỉ rõ sai lệch. Giữ nguyên thay đổi của người khác và file "tatus -sb". Không merge, rebase, reset, clean, stage, commit hoặc push.

Đọc hướng dẫn repo, scope-traceability, counter-search, hồ sơ sàng G4 và ma trận của Prompt 02, search-log, PRISMA, review-protocol, ie_criteria, evidence-table-merged, rq-evidence-map, rq-validation, feature-dictionary, data/raw/README.md, proposal.md và proposal_en.md. Tìm protocol v0.7 nếu đã có. Nêu phiên bản dùng, phân biệt chỉ đạo mới của Kiệt, quyết định đã chốt, giả định và điểm chờ GVHD. Không đổi nhãn v0.6 thành v0.7.

Hãy sử dụng các bài và kết luận đã có nguồn xác minh. Kiểm lại những bài quyết định lập luận qua PDF trong repo hoặc nguồn gốc truy cập hợp pháp. Trạng thái chờ kiểm không được viết thành INCLUDE chính thức. Nếu thiếu phần của Prompt 02, hoàn thành các phần độc lập và nêu đúng đoạn còn chờ. Không tự dựng kết quả tìm kiếm.

Phạm vi chỉnh sửa
- §2 và §3 trong T/proposal.md, thêm hoặc sửa đúng các mục tài liệu tham khảo cần thiết nếu repo dùng danh mục riêng. Không đổi số trích dẫn khác ngoài phạm vi.
- Đồng bộ §2–§3 trong T/proposal_en.md nếu quy tắc nhóm cho phép. Nếu đã giao riêng bản Anh cho Kiệt, lưu bản tiếng Anh đề xuất trong B để Kiệt tích hợp, nêu vị trí. Không viết đè nội dung người khác đang sửa.
- Cập nhật đúng hồ sơ feasibility G4 hiện có hoặc tạo B/branch-c-feasibility.md nếu chưa có. Cập nhật B/search-log.md cho lần này. Chỉ chỉnh hồ sơ bổ sung của Prompt 02 khi có bằng chứng cần đính chính và đối soát lại mọi số liên quan.
- Không sửa protocol, code, dữ liệu thô, phần phương pháp/thực nghiệm hoặc tài liệu cá nhân của thành viên khác. Không chạy main experiment, train, simulation hay tải bộ dữ liệu lớn.

1A. Xử lý các điểm phát hiện khi review bản Prompt 02 trước khi viết

- Ưu tiên đọc B/counter-evidence.md, B/counter-screening.csv, B/search-log.md, T/prisma-team.md và T/counter-search.md từ working tree kể cả hai file G4 mới. Không reset hoặc phải commit trước khi làm. Ghi lại tên và phần thay đổi lúc bắt đầu để tách các chỉnh sửa của phiên này.
- Sửa ngay nhận định “H-maj mới là đối chứng chính” trong B/counter-evidence.md, mục Đối chiếu cho Kiệt (dòng 91 ở bản đã rà). Câu đó phản ánh §4–5 của v0.6. Đọc T/scope-traceability.md hàng 6, 8, 9 và T/proposal.md §6.1–6.2. Theo hướng đang đề xuất, validation chọn một P từ P1/P2 và một R từ R1/R2. H-maj, H-last, H-0 và tỷ lệ nhãn lịch sử là đối chứng bổ sung. Metric chính đề xuất là macro ROC-AUC theo kênh. Phân biệt chỉ đạo triển khai của Kiệt với phê duyệt của GVHD. Nếu có quyết định mới rõ ràng, dẫn đúng phiên bản và áp dụng. Giữ diễn giải đúng về H-last lặp nhãn liền trước. Không biến kết quả mini-pilot thành bằng chứng nhân quả.
- Không chuyển nhầm khái niệm giữa các mục. Nêu rõ P1/P2 và R1/R2 nhằm chấm điểm phương án topic, nhóm độ dài và ngày đăng. Nhãn vượt median 20 video trước là đích quan sát trên video đã đăng. Không tuyên bố đã biết hiệu quả của phương án chưa đăng hay chứng minh thay topic sẽ làm tăng views.
- Mốc kiểm tra trước khi chỉnh là 34 công trình chính, 18 hồ sơ học thuật bổ sung (13 loại V1, 2 loại V2, 2 Unsure, 1 đề xuất INCLUDE) và một tài liệu phần mềm WEB-01. Giữ 42 lượt xem kết quả tìm kiếm riêng với số nghiên cứu. Nếu dữ liệu đã thay đổi, đối chiếu nguyên nhân thay vì ép về số cũ. Không ghi Consensus Q8/Q9 đã thành công. Hai câu có lượt web thay thế. Ba cụm được rà trên Semantic Scholar/OpenAlex. Không khẳng định đã bao phủ hết góp ý GVHD khi chưa có bản review gốc.
- Giữ SMTPD CE-07 ở mức đề xuất INCLUDE cho SLR. Đánh giá riêng khả năng dùng dữ liệu nhánh C. EnTube SEC-01 vẫn thiếu toàn văn, Muttakee SEC-02 chờ phân xử IC-P. Wu 2018 CE-05 đang được đề xuất loại nhưng cũng cần xác nhận IC-P. Đối chiếu cách nhóm đã xử lý nhãn tương tác của SB-0037 (Nisa) trong T/evidence-table-merged.md trước khi báo Kiệt điểm cần thống nhất. Phân biệt popularity, mức xem hết video và tỷ lệ tương tác. Không tự đổi quyết định chính thức, ghi đề xuất và lý do riêng. Không đưa WEB-01 vào SLR. Nếu nhắc đến, mô tả là phần mềm dùng trung bình 5 video trước, khác median của 20 video.
- Không trộn đánh giá LOCO cắt ngang với đánh giá tiến về tương lai. Với Hosain, 112 là số bài đăng của creator mới trong test theo thời gian, tách khỏi creator-disjoint CV. Với Socially, phân biệt tên kênh với ID ổn định. Với SMTPD, kiểm đúng bảng 4 ở D30, phân biệt điểm biến đổi có/không có lượt xem ngày đầu với lượt xem thô hoặc dự báo trước khi đăng.
- Thực hiện đúng §14 review-protocol.md khi ghi AI-use. B/search-log.md dòng 194–204 chỉ giữ trích đoạn Prompt 02. Ghi nguyên văn yêu cầu nghiên cứu người dùng đã gửi cho hai phiên trong phần có thể thu gọn của search-log, hoặc dẫn tới bản lưu theo quy ước repo, nếu có nguyên văn trong hội thoại hoặc tệp người dùng đã cấp. Không đoán lại câu chữ bị thiếu, không ghi lệnh hệ thống hay thông tin cá nhân ngoài phạm vi. Thiếu bản gốc thì ghi phần còn thiếu và tiếp tục. Đánh dấu nhãn sàng, gap và số liệu là đề xuất chờ người phụ trách duyệt. Báo Kiệt rà T/evidence-table-merged.md mục 61 Unsure còn sai nghĩa và cập nhật khai báo AI nếu cần, không sửa thay các tài liệu ngoài phạm vi.
- Báo kết quả kiểm những điểm trên trong report cuối. Tiếp tục các mục 2–5 trong cùng phiên, không chờ chốt amendment để soạn nháp có giới hạn.

2. Kiểm chứng research gap trước khi viết

Dùng từng bài trong ma trận G4 để xác định có nghiên cứu nào đã kết hợp đồng thời các điều kiện sau trên cùng thiết kế và cùng nhiệm vụ hay chưa.

A. Kênh YouTube 10k–100k subscriber.
B. Hiệu suất video kế tiếp so với lịch sử kênh đó.
C. Đối chiếu trực tiếp với luật dựa trên lịch sử kênh đủ mạnh.
D. Báo cáo riêng kênh đã thấy và kênh giữ ngoài tập huấn luyện trong đánh giá tiến về tương lai.

Nếu đã có nghiên cứu đáp ứng đủ, dẫn bài và chuyển đóng góp dự kiến sang kiểm chứng lặp lại, mở rộng hoặc câu hỏi thực nghiệm còn lại mà bằng chứng thực sự hỗ trợ. Nếu chưa xác định được, giới hạn phát biểu ở phạm vi nguồn và ngày rà soát. Nếu còn thiếu toàn văn, nêu mức độ chưa chắc chắn. Không biến “chưa báo cáo” thành “không làm”. Tách số liệu tập SLR đã duyệt khỏi tài liệu phản chứng ngoài SLR.

Rà các điểm dễ sai trong phiên bản thực tế
- Không lặp “29/34 không so sánh với luật lịch sử kênh” trừ khi đã phân loại lại từng bài và kiểm đúng định nghĩa. Đọc rõ simple baseline, subscriber-only, early views, channel average và heuristic lịch sử.
- Đối chiếu Sargsyan, LeTuanKiet/SLR/papers/SB-0035.pdf, Table 1, §6.1 và Table 4 trước khi gắn Dataset A/B với thử nghiệm dự đoán. Kiểm Huang Table 2/3, số liệu Wu 2018, Tyulemissova, EnTube, Muttakee và ánh xạ FUSEPOP nếu dùng. Bỏ số không xác minh được hoặc đưa ra danh sách chờ kiểm, không bịa trang.
- Kiểm Hosain §8.7 cho phân biệt creator-disjoint CV và nhóm creator chưa thấy trong chronological test. Đừng suy rộng từ TikTok sang YouTube. Kiểm mục tiêu của Ebbing, TimePop, Liu và Tariq. Chỉ gắn kết quả cho H-last hay pooled model khi có bằng chứng trực tiếp. Nếu chỉ là giả thuyết diễn giải, ghi đúng như vậy.

3. Chỉnh nội dung thật của §2 và §3

§2 cần trả lời ai cần quyết định gì, mô hình học chung có đem lại lợi ích gì so với luật lịch sử, đâu là bằng chứng hiện có và còn thiếu khi áp dụng đồng thời bốn điều kiện. Giải thích ý nghĩa của kết quả dương lẫn âm trong phạm vi thiết kế. Không khẳng định mọi công cụ hiện tại chỉ xem được quá khứ. Không hứa dự đoán trước đăng hoặc khả năng triển khai thực tế từ kết quả snapshot.

§3 cần tổng hợp theo câu hỏi thay vì liệt kê từng bài. Phân biệt dự đoán trước đăng, dự đoán có lượt xem sớm, hồi cứu snapshot, đo tại tuổi cố định, dự đoán hiệu suất tương đối, kiểm tra theo thời gian và giữ kênh ngoài train. Phân biệt lịch sử kênh dùng làm feature, target hay baseline. Không đặt R², accuracy và ROC-AUC khác nhiệm vụ lên cùng một thang. Nêu nghiên cứu gần dự án theo từng tiêu chí, bằng chứng phản bác và giới hạn. Giữ văn phong học thuật dễ đọc và định dạng trích dẫn hiện có.

Đồng bộ chính xác giữa hai ngôn ngữ về điều kiện, số liệu, thời điểm, mức chắc chắn và trích dẫn. Không diễn đạt các quyết định chưa duyệt như kết quả đã chạy. Với các điểm thay đổi quanh k=10/20, R1/R2 so với H-maj, macro ROC-AUC, AUC margin 0,03, population, cỡ mẫu và split, kiểm tra tài liệu mới nhất, chỉ đề cập khi cần cho §2–§3. Không suy diễn GroupKFold tự bảo đảm time-forward.

Nêu ranh giới ba nhánh theo tài liệu hiện hành. Theo audit cũ, A là phân tích snapshot hồi cứu. B giới hạn thời điểm quan sát đầu vào nhưng nhãn vẫn có thể là snapshot. C kiểm tra độ tuổi cố định nếu dữ liệu cho phép. Nếu đã có quyết định mới, ưu tiên bằng chứng mới và chỉ rõ thay đổi trong report.

4. Đánh giá khả thi nhánh C để cùng Phước kiểm tra

Ưu tiên Hosain và SMTPD. So sánh ngắn với Wu 2018, yt-bench và ACTIVE. Có thể dùng web, bài gốc, supplementary, data card, README, schema, code đọc file và mẫu dữ liệu công khai nhỏ khi quyền truy cập cho phép. Chỉ đọc mã nguồn, không chạy mã bên ngoài. Không tải video, ảnh hay toàn bộ dataset. Không gửi yêu cầu truy cập hoặc liên hệ tác giả. Nếu không xem được dữ liệu, ghi rõ bằng chứng ở mức tài liệu và điều cần kiểm thêm.

Đầu mối phải mở và đối chiếu

- Hosain 2026, §8.7, §10 và tài liệu [17]
  https://doi.org/10.51542/ijscia.v7i6.12
  https://www.ijscia.com/wp-content/uploads/2026/11/Volume7-Issue6-Nov-Dec-No.1121-983-999.pdf
  https://huggingface.co/datasets/lingbow/tiktok-video-engagement-200k
  https://github.com/Abr036/TikTok_Video_Engagement_Prediction
  Phân biệt bản gốc, subset phân phối lại và mẫu phân tích của bài. Kiểm ngày 0–5, D7, D30 theo từng phiên bản. Không suy diễn có D7 từ nhãn D30. Xác minh follower as-of, độ lệch giờ crawl và giấy phép đúng phiên bản. Phân biệt kiểm chứng phương pháp TikTok với khả năng tái hiện population YouTube.

- SMTPD, Xu 2025, CVPR §3, phụ lục, file basic_view_pn.csv và mã đọc dữ liệu trong repo
  https://openaccess.thecvf.com/content/CVPR2025/papers/Xu_SMTPD_A_New_Benchmark_for_Temporal_Prediction_of_Social_Media_CVPR_2025_paper.pdf
  https://openaccess.thecvf.com/content/CVPR2025/supplemental/Xu_SMTPD_A_New_CVPR_2025_supplemental.pdf
  https://github.com/zhuwei321/SMTPD
  Kiểm raw cumulative views so với điểm popularity đã biến đổi, ngày phát hành so với timestamp, nickname so với ID kênh ổn định, follower tại thời điểm nào, 30 ngày quan sát và cơ chế lọc bài bị xóa. Không gán giấy phép mã nguồn cho tập dữ liệu khi chưa có căn cứ.

- Wu 2018 https://doi.org/10.7910/DVN/L3UWZT
- yt-bench https://github.com/HitfactorApp/yt-bench
- ACTIVE https://github.com/andrei-rizoiu/hip-popularity
  Con số 78 video từ 19 kênh có D7 là báo cáo trước đây của Bách. Chỉ gọi là đã tái kiểm khi có thể đối chiếu từ nguồn. Kiểm thiên lệch chọn mẫu khi dữ liệu chỉ có video đạt ngưỡng tương tác sau đăng.

Tạo bảng tóm tắt 5 nguồn và bằng chứng chi tiết cho hai nguồn ưu tiên. Mỗi kết luận phải có URL, vị trí, tên field hoặc ghi “chưa xác minh”. Phân biệt bằng chứng từ paper, tài liệu bộ dữ liệu, schema và dòng dữ liệu thực xem.

Kiểm từng tiêu chí
- Nền tảng, quyền truy cập, phiên bản, giấy phép sử dụng dữ liệu, độ phủ, cách lọc mẫu.
- ID kênh và video ổn định, thứ tự đăng, timestamp đăng, timestamp đo, timezone và độ phân giải.
- Lượt xem tích lũy ở 24h, V7 và V30 riêng biệt. Chỉ gọi đúng tuổi khi có bằng chứng thời điểm đo phù hợp. Không tự nội suy, không gọi ngày lịch D7 là 168 giờ chính xác. Ghi rõ nếu chỉ hỗ trợ xấp xỉ.
- k video ngay trước video đích có thực sự liên tiếp hay chỉ là k dòng tồn tại trong dữ liệu. Kiểm k=20 theo chỉ đạo mới và k=10 để đối chiếu báo cáo cũ. Đánh giá thêm mức khác nếu protocol yêu cầu. Nếu một baseline cần lịch sử sâu hơn, nêu đúng điều kiện riêng.
- Với mỗi video lịch sử j và horizon h, thời điểm đăng u_j + h phải không sau thời điểm dự đoán t. Phép đo cũng phải thực sự có sẵn tại t. Không tự thay video chưa đủ tuổi bằng video cũ hơn. Phân biệt nhãn tương lai của video đích với thông tin đầu vào, ngưỡng và lịch sử phải biết tại t.
- Subscriber 10k–100k theo mốc có thể quan sát tại t, không dùng snapshot tương lai. Tách yêu cầu chính với kiểm chứng phụ. Rà nguy cơ leakage, dữ liệu bị mất, chọn mẫu theo kết quả và ảnh hưởng đến kết luận.

Dùng phân loại trong repo nếu có. Nếu không, ghi riêng “phù hợp để tái hiện thiết kế chính”, “chỉ đối chiếu phương pháp”, “chưa đủ bằng chứng” hoặc “không phù hợp” kèm lý do. Không công bố READY khi chưa kiểm được điều kiện bắt buộc. Nêu đầu việc thực tế để Phước kiểm tiếp. Không ghi Phước đã xác nhận nếu chưa có bằng chứng.

5. Rà cuối và bàn giao

- Kiểm từng số và kết luận mới với nguồn gốc, trích dẫn hai chiều, liên kết, trạng thái preprint, thuật ngữ Việt–Anh. Tìm cả câu tương đương “chưa ai làm”, “no previous study”, “first”, “none”, “avoids leakage” và “29/34”. Sửa phát biểu vượt chứng cứ trong phạm vi, báo Kiệt các lỗi còn lại có đường dẫn và dòng.
- Đối chiếu lại trạng thái của 9 ứng viên, luồng bổ sung PRISMA, mã loại và tổng chính thức. Nếu không có amendment thì giữ cách đếm riêng. Không biến đề xuất AI thành quyết định của người hoặc kiểm chéo độc lập.
- Nếu v0.7 đã có, rà những phần bị ảnh hưởng và lập danh sách góp ý cụ thể. Nếu chưa có, ghi phiên bản thật sự được rà và những mục còn chờ cho 04/01. Không báo đã review v0.7 khi chưa đọc.
- Chạy git diff --check, git diff --stat, git status -sb, đọc diff theo file, kiểm cả file untracked mới. Phân biệt thay đổi Prompt 02 còn tồn tại với phần vừa thực hiện. Đảm bảo không chỉnh ngoài phạm vi.

REPORT TRẢ TRONG CHAT, BẰNG TIẾNG VIỆT

1. Kết luận và đoạn research gap đã viết, phản chứng mạnh nhất, giới hạn còn lại.
2. Tóm tắt trước/sau §2–§3, mức đồng bộ hai ngôn ngữ, trích dẫn quan trọng và bằng chứng gốc.
3. Bảng 5 dataset, nhận định ưu tiên cho Hosain và SMTPD, chỗ cần Phước kiểm tra.
4. Checklist G4 so với giao việc của Kiệt và scope-traceability, trạng thái hoàn thành, còn chờ, lý do. Ghi rõ phiên bản protocol đã đọc.
5. Tệp đã sửa và dòng, lỗi ngoài phạm vi kèm người phụ trách, kết quả kiểm tra, git status, danh sách tệp nên stage sau review và một commit message theo quy ước nhóm. Không tự stage hoặc push.
6. Soạn tin nhắn ngắn để Bách tự gửi Kiệt, xưng t/m, nêu số bài thực tế, điều đã xác minh, kết luận nhánh C và quyết định cần chốt. Soạn thêm tin ngắn riêng cho Phước nếu có phần cần phối hợp. Không gửi tin nhắn.

Dừng sau report. Giữ nguyên thay đổi cho Bách review.
```

</details>
