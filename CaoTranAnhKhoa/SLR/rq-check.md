# rq-check.md — Cao Trần Anh Khoa

**Người phụ trách:** Cao Trần Anh Khoa (LR) — duyệt bảng P/I/C/O, viết câu khoảng trống ban đầu và kết luận bằng lời của mình, điền loại T/M/D/C.  
**Trạng thái:** nháp 27/12/2026, chờ Cao Trần Anh Khoa duyệt.

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 27/12/2026

> Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

## 2. Bảng đối chiếu P/I/C/O (16 bài INCLUDE, nguồn Semantic Scholar)

Cách chấm chung (chặt): **P** ✔ = giới hạn cỡ kênh hoặc dùng YouNiverse; **I** ✔ = một mô hình ML chung nhiều kênh, chỉ đặc trưng có trước khi đăng (+ lịch sử kênh), đánh giá trên dữ liệu không huấn luyện; **C** ✔ = có so với luật/baseline đơn giản; **O** ✔ = nhãn tương đối theo kênh **và** đánh giá trên kênh chưa thấy. ✔ khớp · ◐ một phần · ✘ không. "Khớp /4" chỉ đếm ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| CTAK-S2-0002 | Prachi et al., I2CT 2024 | ◐ | ◐ dùng likes/comments | ✘ | ◐ | 0 | Random 80/20; likes/comments sau đăng |
| CTAK-S2-0007 | Nguyen et al., HPCC 2019 | ◐ video top | ◐ chuỗi lượt xem | ✘ | ◐ | 0 | Chỉ video top; dự báo ngắn hạn |
| CTAK-S2-0012 | Nagale et al., IJSRST 2026 | ◐ | ◐ likes/comments hiện tại | ✘ | ◐ | 0 | Không báo cỡ dữ liệu, cách chia |
| CTAK-S2-0014 | Sangwan & Bhatnagar, Sci Rep 2025 | ◐ 1,26 triệu kênh | ◐ chuỗi lượt xem | ✘ | ◐ | 0 | Random 80/20, không tách kênh |
| CTAK-S2-0016 | Ma et al. (LARM), CIKM 2017 | ◐ | ◐ lượt xem sớm | ✘ | ◐ | 0 | 3-fold ngẫu nhiên |
| CTAK-S2-0017 | Mishra et al., ICWSM 2018 | ◐ | ◐ cần 90 ngày + tweet | ✘ | ◐ | 0 | Không dự báo trước khi đăng |
| CTAK-S2-0033 | Sangwan & Bhatnagar, MJCS 2021 | ◐ | ◐ chuỗi lượt xem | ✘ | ◐ | 0 | Không tách kênh; trùng dữ liệu S2-0014 |
| CTAK-S2-0038 | Anitha et al., 2025 | ◐ | ◐ | ✘ | ◐ | 0 | Không mô tả dataset, target, cách chia |
| CTAK-S2-0042 | Javed et al., Eng. Reports 2025 | ◐ Pakistan trending | ◐ nhãn tạo từ views/likes/comments | ✘ | ◐ 4 lớp toàn cục | 0 | Nguy cơ rò rỉ nhãn; không tách kênh |
| CTAK-S2-0046 | Manikandan et al., ICACRS 2022 | ◐ trending | ◐ likes/comments | ✘ | ◐ | 0 | Chỉ trending; chia ngẫu nhiên |
| CTAK-S2-0049 | Chang & Chien, GEM 2025 | ◐ 370 kênh | ◐ avg_day_views (rò rỉ) | ✘ | ◐ | 0 | Random 80/20 |
| CTAK-S2-0057 | Huynh et al., ICCAI 2026 | ◐ trending | ◐ đặc trưng ngày đầu | ✘ | ◐ temporal holdout | 0 | Target là lifespan trending |
| CTAK-S2-0058 | Endait et al., ICSIT 2025 | ◐ trending | ◐ trước đăng chỉ R² 0,04 | ✘ | ◐ | 0 | Kết quả cao nhờ likes/comments |
| CTAK-S2-0065 | Shaikh et al., Scientometrics 2022 | ✘ video khoa học | ◐ | ✘ | ◐ median toàn tập, không theo kênh | 0 | 20-fold ngẫu nhiên |
| CTAK-SB-0026 | Rizoiu et al., WWW 2017 | ◐ | ◐ cần 90 ngày + shares | ✘ | ◐ | 0 | Tham số riêng từng video |
| CTAK-SB-0030 | Rizoiu & Xie, ICWSM 2017 | ◐ | ◐ cần 90 ngày + promotion | ✔ heuristic giữ bách phân vị ngày 90 | ◐ | 1 | Không đánh giá kênh chưa thấy |

**Kết luận (1 trong 4 theo RBL-2 — ghi đúng tên kết luận):** trong nguồn Semantic Scholar, **chưa có paper làm đúng RQ**; cao nhất 1/4. Không bài nào đạt P (cỡ kênh/YouNiverse) hay O (ngưỡng theo kênh, kênh chưa thấy). Bài gần nhất của cả nhóm là Tyulemissova et al. 2026 (nguồn Consensus, CS-0001).

## 3. Khoảng trống sau khi đếm (16 bài)

| Hạn chế | Số paper mắc | Đã có paper giải quyết? | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy | 16/16 | Chưa | [điền theo RBL-0] | Mạnh |
| Không giới hạn cỡ kênh, không dùng YouNiverse | 16/16 | Chưa | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 15/16 | Một phần (1 bài có luật, cần dữ liệu sau đăng hoặc target khác) | [điền] | Mạnh |
| Dùng dữ liệu sau khi đăng (likes, comments, lượt xem sớm) hoặc nhãn tạo từ chính các đặc trưng đó | phần lớn (xem cột I) | Chưa | [điền] | Mạnh |

## 4. Khả thi

Dùng chung đánh giá khả thi của nhóm ở `team-synthesis/rq-validation.md` mục 4 (dữ liệu YouNiverse công khai ✅, đối chứng tự viết ✅, metric tự động ✅, threshold Case 3 cần mini-pilot ❌ chưa chạy, dung lượng file metadata video ⚠️).
