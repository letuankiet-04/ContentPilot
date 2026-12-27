# rq-check.md — Đặng Hồng Phước

**Người phụ trách:** Đặng Hồng Phước (DG) — duyệt bảng P/I/C/O, viết câu khoảng trống ban đầu và kết luận bằng lời của mình, điền loại T/M/D/C.  
**Trạng thái:** nháp 27/12/2026, chờ Đặng Hồng Phước duyệt.

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 27/12/2026

> Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

## 2. Bảng đối chiếu P/I/C/O (14 bài INCLUDE, nguồn IEEE Xplore)

Cách chấm chung (chặt): **P** ✔ = giới hạn cỡ kênh hoặc dùng YouNiverse; **I** ✔ = một mô hình ML chung nhiều kênh, chỉ đặc trưng có trước khi đăng (+ lịch sử kênh), đánh giá trên dữ liệu không huấn luyện; **C** ✔ = có so với luật/baseline đơn giản; **O** ✔ = nhãn tương đối theo kênh **và** đánh giá trên kênh chưa thấy. ✔ khớp · ◐ một phần · ✘ không. "Khớp /4" chỉ đếm ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| IEEE-0001 | Manikandan et al., ICACRS 2022 | ◐ trending | ◐ likes/comments | ✘ | ◐ | 0 | Chia ngẫu nhiên |
| IEEE-0004 | Chang & Chien, GEM 2025 | ◐ 370 kênh | ◐ avg_day_views (rò rỉ) | ✘ | ◐ | 0 | Random 80/20 |
| IEEE-0005 | Endait et al., ICSIT 2025 | ◐ trending | ◐ trước đăng chỉ R² 0,04 | ✘ | ◐ | 0 | Kết quả cao nhờ likes |
| IEEE-0011 | Hoiles et al., TKDE 2017 | ◐ ~25 nghìn kênh BBTV | ◐ | ✘ | ◐ | 0 | Không thử kênh chưa thấy; một MCN |
| IEEE-0012 | Batta et al., Confluence 2022 | ◐ 1 thể loại | ◐ likes/views tạo nhãn | ✘ | ◐ 3 lớp toàn cục | 0 | Dữ liệu nhỏ |
| IEEE-0015 | Sarkar et al. (ViViD), TBC 2023 | ◐ | ◐ đặc trưng video chủ quan | ✘ | ◐ | 0 | Test chỉ 252 video |
| IEEE-0016 | Prachi et al., I2CT 2024 | ◐ | ◐ likes/comments | ✘ | ◐ | 0 | Random 80/20 |
| IEEE-0022 | Anitha et al., ICMLAS 2025 | ◐ | ◐ | ✘ | ◐ | 0 | Không mô tả dataset |
| IEEE-0024 | Jang et al., TCSS 2024 | ◐ 137 kênh thương hiệu | ◐ thumbnail | ✘ | ◐ | 0 | Chia theo năm; chỉ kênh Hàn Quốc |
| IEEE-0026 | Nguyen et al., HPCC 2019 | ◐ video top | ◐ chuỗi lượt xem | ✘ | ◐ | 0 | Dự báo ngắn hạn |
| IEEE-0030 | Karim et al., STI 2023 | ◐ | ◐ tiêu đề | ✘ | ◐ | 0 | Mô tả dữ liệu ít |
| IEEE-0033 | Trzciński & Rokita, TMM 2017 | ◐ | ◐ lượt xem sớm | ✔ Szabo-Huberman | ◐ | 1 | 10-fold ngẫu nhiên |
| IEEE-0039 | Kesharwani et al., IC2SDT 2025 | ◐ trending | ◐ metadata + chuỗi | ✘ | ◐ | 0 | Chạy một lần, không kiểm định |
| IEEE-SB-0009 | Şencan et al. (FUSEPOP), Appl. Sci. 2026 | ◐ Shorts Hàn Quốc | ◐ thumbnail + tiêu đề | ✘ | ◐ lớp phổ biến toàn cục | 0 | Tốn tài nguyên |

**Kết luận (1 trong 4 theo RBL-2 — ghi đúng tên kết luận):** trong nguồn IEEE Xplore, **chưa có paper làm đúng RQ**; cao nhất 1/4. Không bài nào đạt P (cỡ kênh/YouNiverse) hay O (ngưỡng theo kênh, kênh chưa thấy). Bài gần nhất của cả nhóm là Tyulemissova et al. 2026 (nguồn Consensus, CS-0001).

## 3. Khoảng trống sau khi đếm (14 bài)

| Hạn chế | Số paper mắc | Đã có paper giải quyết? | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy | 14/14 | Chưa | [điền theo RBL-0] | Mạnh |
| Không giới hạn cỡ kênh, không dùng YouNiverse | 14/14 | Chưa | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 13/14 | Một phần (1 bài có luật, cần dữ liệu sau đăng hoặc target khác) | [điền] | Mạnh |
| Dùng dữ liệu sau khi đăng (likes, comments, lượt xem sớm) hoặc nhãn tạo từ chính các đặc trưng đó | phần lớn (xem cột I) | Chưa | [điền] | Mạnh |

## 4. Khả thi

Dùng chung đánh giá khả thi của nhóm ở `team-synthesis/rq-validation.md` mục 4 (dữ liệu YouNiverse công khai ✅, đối chứng tự viết ✅, metric tự động ✅, threshold Case 3 cần mini-pilot ❌ chưa chạy, dung lượng file metadata video ⚠️).
