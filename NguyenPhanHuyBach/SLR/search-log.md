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
