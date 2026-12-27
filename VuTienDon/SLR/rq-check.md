# rq-check.md — Vũ Tiến Đơn

**Người phụ trách:** Vũ Tiến Đơn (MS) — duyệt bảng P/I/C/O, viết câu khoảng trống ban đầu và kết luận bằng lời của mình, điền loại T/M/D/C.  
**Trạng thái:** nháp 27/12/2026, chờ Vũ Tiến Đơn duyệt.

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 27/12/2026

> Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

## 2. Bảng đối chiếu P/I/C/O (11 bài INCLUDE, nguồn OpenAlex)

Cách chấm chung (chặt): **P** ✔ = giới hạn cỡ kênh hoặc dùng YouNiverse; **I** ✔ = một mô hình ML chung nhiều kênh, chỉ đặc trưng có trước khi đăng (+ lịch sử kênh), đánh giá trên dữ liệu không huấn luyện; **C** ✔ = có so với luật/baseline đơn giản; **O** ✔ = nhãn tương đối theo kênh **và** đánh giá trên kênh chưa thấy. ✔ khớp · ◐ một phần · ✘ không. "Khớp /4" chỉ đếm ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| VTD-OA-0002 | Nisa et al., Electronics 2021 | ◐ | ✘ nhãn từ likes/comments, views làm đầu vào | ✘ | ◐ | 0 | Hai cách chia không khớp |
| VTD-OA-0003 | Nagale et al., IJSRST 2026 | ◐ | ◐ | ✘ | ◐ | 0 | Chưa rõ quy mô, tách kênh |
| VTD-OA-0005 | Manikandan et al., ICACRS 2022 | ◐ trending | ◐ likes/comments | ✘ | ◐ | 0 | Chưa rõ tỷ lệ chia |
| VTD-OA-0006 | Chang & Chien, GEM 2025 | ◐ 370 kênh | ◐ avg_day_views (rò rỉ) | ✘ | ◐ | 0 | Random 80/20 |
| VTD-OA-0037 | Phim ngắn Trung Quốc, Front. Hum. Dyn. 2026 | ◐ 895 phim ngắn | ◐ | ✘ | ◐ | 0 | Chia ngẫu nhiên 80/20 |
| VTD-OA-0039 | Batta et al., Confluence 2022 | ◐ 1 thể loại | ◐ likes/views tạo nhãn | ✘ | ◐ 3 lớp toàn cục | 0 | Rò rỉ nhãn |
| VTD-OA-0076 | Wongsuparatkul (F7NML), ICCCM 2020 | ◐ | ◐ lượt xem 7 ngày đầu | ✔ luật UL (log-tuyến tính) | ◐ | 1 | Cần dữ liệu sau đăng |
| VTD-OA-0085 | Javed et al., Eng. Reports 2025 | ◐ Pakistan trending | ◐ nhãn tạo từ views/likes/comments | ✘ | ◐ | 0 | Chia phân tầng 70/30 |
| VTD-SB-0008 | Trzciński & Rokita, TMM 2017 | ◐ | ◐ lượt xem sớm | ✔ Szabo-Huberman | ◐ | 1 | 10-fold, chưa tách kênh |
| VTD-SB-0012 | Ma et al. (LARM), CIKM 2017 | ◐ | ◐ lượt xem sớm | ✘ | ◐ | 0 | 3-fold ngẫu nhiên |
| VTD-SB-0020 | Sargsyan et al., LOD 2025 | ◐ 71 kênh tin tức | ✔ đặc trưng video + kênh | ✔ half-life trung bình kênh | ✘ target độ trễ half-life | 2 | Split 80/20 ngẫu nhiên |

**Kết luận (1 trong 4 theo RBL-2 — ghi đúng tên kết luận):** trong nguồn OpenAlex, **chưa có paper làm đúng RQ**; cao nhất 2/4. Không bài nào đạt P (cỡ kênh/YouNiverse) hay O (ngưỡng theo kênh, kênh chưa thấy). Bài gần nhất của cả nhóm là Tyulemissova et al. 2026 (nguồn Consensus, CS-0001).

## 3. Khoảng trống sau khi đếm (11 bài)

| Hạn chế | Số paper mắc | Đã có paper giải quyết? | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy | 11/11 | Chưa | [điền theo RBL-0] | Mạnh |
| Không giới hạn cỡ kênh, không dùng YouNiverse | 11/11 | Chưa | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 8/11 | Một phần (3 bài có luật, cần dữ liệu sau đăng hoặc target khác) | [điền] | Mạnh |
| Dùng dữ liệu sau khi đăng (likes, comments, lượt xem sớm) hoặc nhãn tạo từ chính các đặc trưng đó | phần lớn (xem cột I) | Chưa | [điền] | Mạnh |

## 4. Khả thi

Dùng chung đánh giá khả thi của nhóm ở `team-synthesis/rq-validation.md` mục 4 (dữ liệu YouNiverse công khai ✅, đối chứng tự viết ✅, metric tự động ✅, threshold Case 3 cần mini-pilot ❌ chưa chạy, dung lượng file metadata video ⚠️).
