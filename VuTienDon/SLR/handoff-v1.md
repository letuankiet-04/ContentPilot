# Bàn giao Screening V1 · VTD-OA-S01 · 19/12/2026

**Sàng đủ 93 record trong [01_all_records.csv](01_all_records.csv).** Ghi quyết định và lý do trên 01. Trước khi sàng, [02_after_screening_v1.csv](02_after_screening_v1.csv) chỉ có dòng tiêu đề 19 cột.

Theo phân công mới nhất của PL, Nguyễn Phan Huy Bách phụ trách sàng V1 cho 93 record của Vũ Tiến Đơn. Lê Tuấn Kiệt kiểm chéo độc lập.

Trong 93 record của 01, 66 bài có abstract và 27 bài thiếu abstract. Đếm record bằng trình đọc CSV vì query chứa xuống dòng.

## Cách ghi V1

1. Đọc title và abstract theo [IC/EC](../../team-synthesis/ie_criteria.md) và [protocol mục 5](../../team-synthesis/review-protocol.md). Ghi vào hai cột screen_v1 và reason_v1 theo mẫu nhóm. Giữ nguyên record_id, metadata và thứ tự dòng. Để trống các cột V2 và near_rq.
2. Ghi INCLUDE hoặc EXCLUDE kèm mã tiêu chí và lý do ngắn. Khi thiếu abstract hoặc chưa rõ phương pháp, ghi Unsure và nêu điểm cần kiểm tra. Thiếu DOI hay PDF riêng lẻ chưa đủ căn cứ loại.
3. Kiểm tra đủ 93 quyết định và lý do trong 01, giữ cả các dòng EXCLUDE. Sao chép sang 02 chỉ các dòng INCLUDE và Unsure, giữ nguyên 19 cột và record_id. Đơn dùng 02 để tìm toàn văn ở bước 5.

## Phạm vi và kiểm chéo

- OpenAlex Web, Title/Abstract, 2017–2026. PL duyệt thay WoS. Xem [nhật ký](search-log.md) và [mapping theo ID](staging/mapping.csv) để tra nguồn, PDF URL và Open access URL.
- Sàng đủ 93 dòng, kể cả 40 ID trong [overlap](staging/overlap.csv). 50 cặp đối chiếu với Kiệt (8bdfb1c), Phước (9e2534c) và Bách (263f8d7) chưa bao gồm dữ liệu Khoa. PL gộp liên nguồn ở bước 11 theo RBL-1 của GVHD.
- Khi chốt V1, lấy mẫu ngẫu nhiên khoảng 20% gồm cả nhận và loại, ghi seed. Kiệt nhận bản chỉ có metadata của các ID được chọn, tự đánh giá trước khi đối chiếu với quyết định trong 01. Ghi seed, số kiểm, bất đồng và tỷ lệ đồng thuận vào [nhật ký](search-log.md) và [crosscheck](crosscheck.md). Kiểm chéo Evidence Table thực hiện riêng sau trích xuất.

## Đường dẫn hỗ trợ tra cứu

Kết quả tra cứu công khai ngày 19/12/2026. Đối chiếu bản gốc trước khi dùng. Chưa thay metadata trong CSV.

| VTD-OA | Cần kiểm tra | Nguồn đối chiếu |
|---|---|---|
| 0008 | Thiếu venue | [Kỷ yếu Computer Science & Information Technology, DOI 10.5121/csit.2021.110807](https://aircconline.com/csit/csit1108.pdf#page=84) |
| 0044 | Thiếu DOI | [Vilnius University](https://epublications.vu.lt/object/elaba%3A107250928/MAIN#page=1) |
| 0059 | Thiếu DOI | [Bản trên trang tạp chí](https://ijdim.com/journal/index.php/ijdim/article/download/952/907/1960#page=1) |
| 0073 | Thiếu DOI | [URL trong raw](https://ijecom.org/IJECOM/article/view/78), chưa xác minh |
| 0082 | Thiếu venue | [DOI trong raw](https://doi.org/10.47749/t/unicamp.2022.1258611), raw liệt kê UNICAMP Digital Library là nơi lưu, chưa xác minh venue |
| 0089 | Thiếu DOI | [DiVA, 4th International Symposium on Digital Transformation](https://diva-portal.org/smash/get/diva2%3A2040593/FULLTEXT01.pdf#page=1) |

## Dữ liệu cần lưu ý

- 66 dòng có abstract, 27 còn trống. Thiếu 4 DOI và 2 venue. Tiêu đề, tác giả, năm và URL có đủ. Trong raw có 62 dòng thiếu PDF URL. URL trong 01 dẫn đến DOI hoặc Work ID, không đảm bảo có PDF.
- Mapping phản ánh 52 abstract gốc. 14 dòng dưới đây nhận thêm văn bản nguyên gốc từ file của Kiệt, không thêm record. Đã khớp Work ID, DOI, tiêu đề, tác giả, năm và venue. Nguồn `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` trên nhánh `origin/rbl1/le-tuan-kiet`.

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
