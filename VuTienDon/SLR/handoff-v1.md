# Bàn giao Screening V1 · VTD-OA-S01 · 19/12/2026

Nguyễn Phan Huy Bách nhận dữ liệu từ Vũ Tiến Đơn trên nhánh `rbl1/vu-tien-don`. [01_all_records.csv](01_all_records.csv) chứa đủ 93 record tìm trên OpenAlex Web, Title/Abstract, 2017–2026. PL đã duyệt lượt tìm thay WoS theo xác nhận của Đơn. Xem [nhật ký](search-log.md) để tra chuỗi và phạm vi tìm.

## Bước 4 · Bảng làm việc cho Bách

- [Danh sách đọc trước](staging/v1-prep/reading-list.csv) có 53 ID chưa thấy trùng, gồm 30 có abstract và 23 thiếu. Dùng để đọc, giữ ID gốc khi ghi kết quả vào 02. Không coi đây là số chốt sau dedup.
- [Bảng đối chiếu cho PL](staging/v1-prep/overlap.csv) có 40 ID của Đơn, tương ứng 50 cặp khớp DOI hoặc tiêu đề + tác giả + năm. Chờ phân công bản giữ và người sàng. Chỉ trùng với Kiệt 29 ID, chỉ với Phước 2 ID (VTD-OA-0039, VTD-OA-0088), trùng cả hai 9 ID. VTD-OA-0074 khớp hai dòng của Kiệt. Không trừ 50 khỏi 93.
- Đã so 01 của Kiệt (8bdfb1c, 110 dòng), Phước (9e2534c, 42 dòng), Bách (263f8d7, 4 dòng). Chưa có tập Scopus của Khoa để so. Kiểm tra lại nếu nhánh thay đổi và rà các phiên bản hội nghị/tạp chí. Các file staging chưa ghi quyết định screening.

Sau khi Bách hoàn tất 02, Lê Tuấn Kiệt kiểm chéo độc lập khoảng 20% record V1 của Đơn, gồm cả nhận và loại. Ghi seed, tỷ lệ đồng thuận và bất đồng trong [crosscheck.md](crosscheck.md).

## Trước khi sàng

1. Dùng 01 làm bản gốc của bước thu thập. Đối chiếu [mapping](staging/openalex-string01/mapping.csv) theo record_id. Không có trùng nội bộ theo Work ID, DOI hoặc tiêu đề + tác giả + năm chuẩn hóa. Có 38 ID chung với Kiệt (35 khớp DOI, 3 thiếu DOI) và 55 ID ngoài tập OpenAlex của Kiệt. Thống nhất với PL bản giữ và người xử lý trước V1, kể cả trường hợp conference/journal mở rộng. Giữ dấu vết EC-D. Chưa chốt số dòng vào V1.
2. Đọc title và abstract theo [IC/EC](../../team-synthesis/ie_criteria.md) và [protocol mục 5](../../team-synthesis/review-protocol.md). Ghi screen_v1 và reason_v1 trong [02_after_screening_v1.csv](02_after_screening_v1.csv), giữ nguyên record_id. Thiếu abstract hoặc phương pháp không rõ thì ghi Unsure theo quy định. Thiếu DOI/PDF chưa đủ căn cứ loại.
3. Bàn giao quyết định và lý do cho nhóm để kiểm chéo độc lập khoảng 20% cả nhận và loại. Ghi seed và bất đồng vào [crosscheck.md](crosscheck.md). Chưa có quyết định V1, V2 hoặc điểm near_rq trong 01.

## Dữ liệu cần lưu ý

- 66 dòng có abstract, 27 còn trống. Thiếu 4 DOI và 2 venue. Tiêu đề, tác giả, năm và URL có đủ. Trong raw có 62 dòng thiếu PDF URL. URL trong 01 dẫn đến DOI hoặc Work ID, không đảm bảo có PDF.
- Bản trung gian cục bộ và mapping phản ánh 52 abstract gốc. 14 dòng dưới đây nhận thêm văn bản nguyên gốc từ file của Kiệt, không thêm record. Đã khớp Work ID, DOI, tiêu đề, tác giả, năm và venue. Nguồn `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` trên nhánh `origin/rbl1/le-tuan-kiet`.

| ID của Đơn | Work ID | ID của Kiệt |
|---|---|---|
| VTD-OA-0005 | W4319431216 | OA-0007 |
| VTD-OA-0006 | W4414231480 | OA-0006 |
| VTD-OA-0009 | W7163655195 | OA-0001 |
| VTD-OA-0010 | W7165549350 | OA-0019 |
| VTD-OA-0011 | W4394803602 | OA-0026 |
| VTD-OA-0019 | W4390045428 | OA-0005 |
| VTD-OA-0023 | W7204766497 | OA-0010 |
| VTD-OA-0025 | W4407129240 | OA-0009 |
| VTD-OA-0027 | W4386883444 | OA-0030 |
| VTD-OA-0029 | W7161807038 | OA-0004 |
| VTD-OA-0074 | W3088313203 | OA-0071 |
| VTD-OA-0078 | W4396712724 | OA-0008 |
| VTD-OA-0079 | W4409796139 | OA-0057 |
| VTD-OA-0092 | W3046827248 | OA-0103 |
