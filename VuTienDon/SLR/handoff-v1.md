# Bàn giao V1 sang V2 · VTD-OA-S01 · 26/12/2026

[01](01_all_records.csv) giữ đủ 93 bản ghi search và bổ sung 25 bản ghi snowball. [02](02_after_screening_v1.csv) gồm 40 bài chuyển V2 (33 search và 7 snowball). [03](03_final_included.csv) gồm 11 bài INCLUDE (8 search và 3 snowball). Khi cập nhật V2, giữ nguyên các trường V1 và đồng bộ theo record_id giữa hai file.

Theo [phân công ngày 25/12](../../notes.md) và [nhật ký kiểm chéo](crosscheck.md), Bách sàng 45 bài, chuyển 19 bài cho Đơn đọc toàn văn. Kiệt sàng 48 bài, chuyển 14 bài. Kiệt kiểm chéo phần Bách, Khoa thay Phước phụ trách kiểm chéo phần Kiệt từ 26/12.

## Kết quả snowball

V1 loại 18/25 bài. V2 nhận 0008, 0012 và 0020, loại 0011 và 0024. VTD-SB-0013 và VTD-SB-0021 còn chờ toàn văn. Xem [nguồn và cách loại trùng](search-log.md).

## Phạm vi và kiểm chéo

- OpenAlex Web, Title/Abstract, 2017–2026. PL duyệt thay WoS. Xem [nhật ký](search-log.md) và [mapping theo ID](staging/mapping.csv) để tra nguồn, PDF URL và Open access URL.
- Sàng đủ 93 dòng, kể cả 40 ID trong [overlap](staging/overlap.csv). 50 cặp đối chiếu với Kiệt (8bdfb1c), Phước (9e2534c) và Bách (263f8d7) chưa bao gồm dữ liệu Khoa. PL gộp liên nguồn ở bước 11 theo RBL-1 của GVHD.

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
