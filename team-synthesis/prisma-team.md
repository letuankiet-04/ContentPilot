# PRISMA (nhóm)

Mỗi ô là phép đếm trên CSV (26/12/2026; Đơn lấy từ nhánh `rbl1/vu-tien-don` 86795eb), không phải ước lượng. Nhánh snowballing vẽ riêng.
Final included = Final phễu chính + Included từ snowballing = số dòng INCLUDE trong các 03_final_included.csv.

## Phễu chính (theo nguồn)

| Nguồn | Người | Tìm được | Sau bỏ trùng | Loại vòng 1 | Chuyển V2 | Loại vòng 2 (gồm EC-A) | Unsure V2 | Final (n) |
|---|---|---|---|---|---|---|---|---|
| ACM Digital Library + OpenAlex (+5 bài bổ sung qua Consensus) | Lê Tuấn Kiệt | 115 | 110 | 55 | 55 | 16 (EC-A 0) | 21 | 18 |
| IEEE Xplore | Đặng Hồng Phước | 42 | 42 | 17 | 25 | 12 (EC-A 4) | 0 | 13 |
| Semantic Scholar (thay Scopus) | Cao Trần Anh Khoa | 68 | 67 | 31 | 36 | 13 (EC-A 0) | 9 | 14 |
| OpenAlex (thay Web of Science) | Vũ Tiến Đơn | 93 | 93 | 60 | 33 | 7 (EC-A 0) | 18 | 8 |
| arXiv | Nguyễn Phan Huy Bách | 4 | 4 | 1 | 3 | 1 (EC-A 0) | 0 | 2 |
| **Tổng** | | **322** | **316** | **164** | **152** | **49** (EC-A 4) | **48** | **55** |

Ghi chú nguồn: Scopus và Web of Science không truy cập được, thay bằng Semantic Scholar (Khoa) và OpenAlex (Đơn), cùng String B′, đã ghi trong search-log của từng người. 5 bài của Kiệt tìm qua công cụ Consensus (21/12) được thêm vào 01 với `database = Consensus`.

## Nhánh snowballing

| Người | Seed (record_id) | snowball-back | snowball-fwd | Sau bỏ trùng | INCLUDE |
|---|---|---|---|---|---|
| Lê Tuấn Kiệt | ACM-0001 LARM (10.1145/3132847.3132997) | 28 | 36 | 59 | 4 |
| Đặng Hồng Phước | IEEE-0015 ViViD (10.1109/TBC.2022.3231100) | 6 | 9 | 15 | 1 |
| Cao Trần Anh Khoa | CTAK-S2-0017 RNN-MAS (10.1609/icwsm.v12i1.15030) | 33 | 25 | 57 | 2 |
| Vũ Tiến Đơn | VTD-OA-0076 F7NML (10.1145/3411174.3411186) | 19 | 6 | 25 | 3 |
| Nguyễn Phan Huy Bách | — (4 bản ghi, không đủ seed đạt điều kiện) | 0 | 0 | 0 | 0 |
| **Tổng** | | **86** | **76** | **156** | **n5 = 10** |

## Gộp nhóm

| Bước | Số |
|---|---|
| Tổng final các nguồn + snowballing | 55 + 10 = **65** |
| Trùng giữa các thành viên (EC-D, theo DOI hoặc tiêu đề) | 31 |
| **Final included nhóm** (evidence-table-merged.md, cần ≥ 12) | **34** |

Toàn bộ bản ghi: 472 (sau bỏ trùng nội bộ) → 153 trùng liên thành viên → 319 bản ghi duy nhất (`dedup-log.csv`).

## Hạn chế của review này

- **Độ phủ nguồn:** không truy cập được Scopus và Web of Science (thay bằng Semantic Scholar và OpenAlex); IEEE Xplore và ACM chỉ có quyền đọc bản mở. String B′ bỏ sót bài dùng thuật ngữ khác ("view growth", "diffusion"), ví dụ Tyulemissova 2026 chỉ tìm thấy qua Consensus.
- **Ngôn ngữ:** chỉ bài tiếng Anh (IC-L).
- **Thiên lệch công bố:** chỉ bài đã đăng hội nghị/tạp chí (IC-T); nhiều bài hội nghị nhỏ báo kết quả rất cao, có dấu hiệu rò rỉ đặc trưng sau khi đăng.
- **Unsure V2** gồm 61 quyết định cá nhân (48 search, 13 snowball), trong đó 58 thiếu toàn văn (Kiệt 27, Khoa 11, Phước 3, Đơn 17) và 3 đã có PDF của Đơn chờ phân xử (VTD-OA-0021 IC-E, VTD-OA-0034 IC-P, VTD-OA-0079 IC-I). Xem [luồng Đơn](../VuTienDon/SLR/prisma-flow.md#L14) và [nhật ký](../VuTienDon/SLR/search-log.md#L124). Cả ba có bản INCLUDE ở người khác ([dedup](dedup-log.csv#L43), dòng 43, 58, 86). Không suy số báo cáo không lấy được từ số lượt Unsure.
- **Chủ quan khi lọc (kết quả kiểm chéo vòng 1):** Khoa kiểm phần Phước sàng cho Kiệt 95,24% (κ 0,92); Đơn kiểm phần Khoa sàng cho Phước 91,67% (κ 0,87) và 75% (κ 0,57); Kiệt kiểm phần Bách sàng cho Đơn 77,8% (κ 0,62); Kiệt kiểm phần Đơn sàng cho Khoa 57,1% 3 lớp / 85,7% chuyển vòng (κ 0,36 / 0,72); lượt đối chiếu có AI hỗ trợ cho Bách khớp 2/2, chưa tính là kiểm độc lập. Xem [Khoa kiểm phần Kiệt cho Đơn](../VuTienDon/SLR/crosscheck.md#L36) và [giới hạn của lượt 2/2 có AI hỗ trợ](../NguyenPhanHuyBach/SLR/crosscheck.md#L12).
- **Dùng AI:** một phần sàng lọc và trích xuất có AI hỗ trợ (Claude, Consensus), đã khai báo trong mục AI-use của từng search-log và người thực hiện duyệt lại.

## Kiểm lại phễu chính và snowballing ngày 01/01/2027

Đếm theo 5 bộ CSV 01/02/03 tại `0061177`. 322 + 162 = 484 record. Bỏ 12 EC-D nội bộ còn 316 + 156 = 472. Trừ 153 cặp trùng liên thành viên còn 319 record riêng biệt. Theo luồng sàng cá nhân, 472 − 288 loại V1 = 152 + 32 = 184 chuyển V2 = 58 EXCLUDE + 61 Unsure + 65 INCLUDE. Sau gộp 65 − 31 = 34 công trình. Hai phép khử trùng liên thành viên áp trên hai tập khác nhau.

Chuyển V2 không bảo đảm đã đọc toàn văn. Trong 58 EXCLUDE có 4 EC-A, có quyết định từ abstract (IEEE-SB-0003/0008, [Phước](../DangHongPhuoc/SLR/prisma-flow.md#L28)) và trường hợp chưa lấy được bài (OA-0050/0083/0085, [Kiệt](../LeTuanKiet/SLR/02_after_screening_v1.csv#L36), dòng 36, 43–44). Cần gộp theo báo cáo và kiểm từng lần lấy để đếm reports not retrieved. [Bảng gộp dòng 68](evidence-table-merged.md#L68) còn dùng diễn giải cũ.

<a id="g4-flow"></a>

## G4 · Nguồn khác ngày 01/01/2027

Trạng thái **bổ sung sau review, chờ xác nhận cách gộp**. PL Kiệt giao rà phản chứng sau góp ý 30/12. Mốc chính 18/12/2026 theo [protocol §14–15](review-protocol.md#L131). Chưa thấy amendment cho phép nhập tay. Đây là đối soát riêng ngoài phễu, không cộng vào 484, 319 hay 34. [Sổ sàng và log loại duy nhất](../NguyenPhanHuyBach/SLR/counter-screening.csv) · [nguồn](counter-search.md) · [nhật ký](../NguyenPhanHuyBach/SLR/search-log.md).

**Mốc PL9** · Kiệt bàn giao CE-01…09. Q1–Q7 ghi 100 lượt xem, 15 lượt giữ. Không có ánh xạ từng lượt nên số trùng trong 15 chưa xác định. 9 record nhận, 0 trùng xác nhận với nhau hoặc tập chính, 9 sàng V1 = 7 loại + 2 Unsure chuyển V2. Đã lấy và đọc các mục liên quan của 9 báo cáo (7 PDF, 2 HTML), gồm 7 đọc riêng cho G4 ngoài V2 và 2 đọc để sàng V2. V2 = 1 loại + 0 Unsure + 1 đề xuất INCLUDE. Không EC-A. Tạm phân biệt 9 nghiên cứu, chưa phê duyệt nghiên cứu mới nào. Cả 9 chờ kiểm người, không cộng lượt chờ vào tổng quyết định.

### Đối soát cuối lượt G4 ngày 01/01/2027

[Nhật ký theo hạng](../NguyenPhanHuyBach/SLR/search-log.md#g4-log) · [Ma trận](../NguyenPhanHuyBach/SLR/counter-evidence.md). Mỗi ID học thuật đại diện một record sau đối chiếu. Dùng một báo cáo tham chiếu mỗi công trình, ưu tiên bản công bố và dùng bản tác giả để kiểm nội dung khi cần. Không tính PDF, HTML hay các phiên bản của cùng bài thành nghiên cứu riêng. Chưa đủ dữ liệu đếm mọi báo cáo khác nhau của mỗi nghiên cứu.

| Nguồn | Lượt đầu vào | Ngoài sổ học thuật | Lặp đã ánh xạ | ID riêng | Loại V1 | Chuyển V2 | Lấy và đọc cho V2 | Loại V2 | Unsure V2 | Đề xuất INCLUDE | Đọc toàn văn chỉ cho G4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PL9, bàn giao | 9 | 0 | 0 | 9 | 7 | 2 | 2 | 1 | 0 | 1 | 7 |
| SEC3, §3 ngoài Wu | 3 | 0 | 0 | 3 | 1 | 2 | 1 | 0 | 2 | 0 | 1 |
| NEW, tìm bổ sung | 42 | 14 | 22 | 6 | 5 | 1 | 1 | 1 | 0 | 0 | 2 |
| **Học thuật** | **54** | **14** | **22** | **18** | **13** | **5** | **4** | **2** | **2** | **1** | **10** |

- **Mẫu số.** 54 gồm 12 đầu mối định danh và 42 lượt hiển thị, không phải 54 record PRISMA. Cột ngoài sổ học thuật gồm 13 kết quả web không chọn và 1 tài liệu phần mềm riêng WEB-01. 22 lượt lặp gồm 12 vào tập cũ, 5 vào PL9, 1 vào SEC3, 3 lặp NEW và 1 lặp WEB-01. Ánh xạ một lần theo hạng, không tạo thêm dòng EC-D. Chưa xác định trùng với phần danh mục supplementary không có ID.
- **Giai đoạn.** 18 sàng V1 = 13 loại + 5 Unsure chuyển V2. Tìm toàn văn cho 5, đọc 4, còn 1 chưa lấy được. Đọc thêm các mục toàn văn của 10 bài dừng từ V1 để đối chiếu G4. Tổng 14 báo cáo tham chiếu đã đọc các phần liên quan, không kể chỉ đọc abstract hoặc mở đầu. Không dùng EC-A. Hai Unsure V2 gồm 1 thiếu toàn văn và 1 đã đọc chờ phân xử IC-P.
- **Trạng thái loại trừ nhau.** 18 = 13 loại V1 + 2 loại V2 + 2 Unsure V2 + 1 đề xuất INCLUDE. Tạm nhận diện 18 nghiên cứu riêng. Cả 18 và WEB-01 đều là đề xuất AI chờ kiểm người, 0 nghiên cứu được thêm chính thức. [Quy định sàng](review-protocol.md#L67) yêu cầu người sàng V1 khác người tìm. Chưa ghi nhận kiểm độc lập hoặc duyệt amendment.
