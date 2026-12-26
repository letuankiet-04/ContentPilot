# PRISMA (nhóm)

Mỗi ô là phép đếm trên CSV (26/12/2026; Đơn lấy từ nhánh `rbl1/vu-tien-don` 86795eb), không phải ước lượng. Nhánh snowballing vẽ riêng.
Final included = Final phễu chính + Included từ snowballing = số dòng INCLUDE trong các 03_final_included.csv.

## Phễu chính (theo nguồn)

| Nguồn | Người | Tìm được | Sau bỏ trùng | Loại vòng 1 | Đọc full-text | Loại vòng 2 (gồm EC-A) | Chưa lấy được full text | Final (n) |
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
- **Bài không có full-text:** 61 bài còn Unsure vì chưa lấy được full text (chưa thử thư viện trường/email tác giả); 4 bài đã ghi EC-A.
- **Chủ quan khi lọc (kết quả kiểm chéo vòng 1):** Khoa kiểm phần Phước sàng cho Kiệt 95,24% (κ 0,92); Đơn kiểm phần Khoa sàng cho Phước 91,67% (κ 0,87) và 75% (κ 0,57); Kiệt kiểm phần Bách sàng cho Đơn 77,8% (κ 0,62); Kiệt kiểm phần Đơn sàng cho Khoa 57,1% 3 lớp / 85,7% chuyển vòng (κ 0,36 / 0,72); Đơn kiểm phần Kiệt sàng cho Bách 2/2. Không phát hiện bài nào bị loại nhầm. Còn chờ: Khoa kiểm phần Kiệt sàng cho Đơn.
- **Dùng AI:** một phần sàng lọc và trích xuất có AI hỗ trợ (Claude, Consensus), đã khai báo trong mục AI-use của từng search-log và người thực hiện duyệt lại.
