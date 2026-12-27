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

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-18 | Lê Tuấn Kiệt (chạy thay Bách) | Claude (Anthropic) | Chạy String B′ trên arXiv API, giới hạn ti/abs, 2017–2026-12-18 | 4 (metadata + abstract) | 4, đưa hết vào 01_all_records.csv; sàng vòng 1 do Kiệt làm |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|


## Cập nhật arXiv ngày 24/12/2026 (+07)

- Giữ nguyên lượt tìm chính thức ngày 18/12/2026 với 4 record. Theo nhật ký khám phá ngày 21/12/2026, tập riêng có 24 ứng viên (12 HIGH, 9 MEDIUM, 3 LOW). Có 21 HIGH/MEDIUM chờ nhóm duyệt và sàng vòng 1. Không tính các ứng viên hoặc truy vết khám phá vào PRISMA.
- ARXIV 04 (24/12/2026). Codex hỗ trợ truy xuất và đối chiếu metadata, kiểm tra PDF của 3 bài chính thức và 21 ứng viên, tóm tắt 3 bài chính thức và kiểm tra cách chia fold của ARX-CAND-0019. Không đưa thêm bài vào tập chính thức.
- ARXIV 05 (24/12/2026). Nguyễn Phan Huy Bách xác nhận loại ARX-0001 (IC-P, likes/views), giữ ARX-0002 (O, dự đoán lượt xem) và ARX-0004 (I O, phân loại vượt median). Codex mở lại 2 PDF INCLUDE để định vị bằng chứng, đối chiếu phương pháp, chuẩn bị bảng mô tả, kiểm tra CSV và tính PRISMA. Số liệu và mức tin cậy chờ reviewer kiểm tra. ARX-0002 ghi O vì học chung tham số khởi tạo rồi khớp từng chuỗi, khác I O ở OA-0044, chờ nhóm thống nhất.
- Chưa chọn được seed đủ điều kiện từ tập INCLUDE chính thức hiện tại do không bài nào đạt từ 3/4 yếu tố near_rq. Chưa kiểm tra số trích dẫn cho bước chọn seed. Chưa thực hiện snowball chính thức.
- Khai báo AI bổ sung cho Bách sàng V1 của Đơn ngày 24/12/2026. Codex chuyển 45 quyết định, ghi 5 quyết định do Bách xác nhận và hỗ trợ dịch, tóm tắt, đối chiếu 10 abstract (bài 46–55). Đây là công việc riêng, không tính vào PRISMA arXiv.
- Cần Bách bổ sung nội dung tự kiểm tra thực tế và đối chiếu nhật ký AI các phiên trước. Các mô tả trên tóm tắt vai trò công cụ, không thay cho nguyên văn câu hỏi.

### 24/12/2026 · ARXIV 06 · Xác nhận Evidence Table và chất lượng

Nguyễn Phan Huy Bách xác nhận các quyết định V2 đã ghi ngày 24/12, số liệu Fig. 2(b) và Fig. 11 cùng điểm theo mục 9 của protocol. ARX-0002 giữ O, Trung bình (3/4). ARX-0004 giữ I O, Trung bình (2/4). ARX-0001 loại theo IC-P. Chưa có seed đủ 3/4, chưa thực hiện snowball chính thức.

Codex cập nhật 2 dòng từ số liệu Bách xác nhận, kiểm tra liên kết mã nguồn ARX-0002, đối chiếu CSV, PDF và PRISMA, kiểm tra bảng Markdown và chuẩn bị Git. Không tìm thêm bài, không thay đổi tập nghiên cứu. Tập supplementary tiếp tục nằm ngoài PRISMA. Việc xác nhận số liệu từng hình không xác nhận đã đọc trọn PDF. Kiểm chéo độc lập vẫn chờ Phước.

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp rq-check.md từ evidence-table của Bách: bảng P/I/C/O, câu khoảng trống ban đầu, kết luận. Bách duyệt, sửa bằng lời của mình và ghi ngày duyệt: ……
