# rq-check.md — Lê Tuấn Kiệt

**Người phụ trách:** Lê Tuấn Kiệt (PL) — duyệt bảng P/I/C/O, viết câu khoảng trống ban đầu và kết luận bằng lời của mình, điền loại T/M/D/C.  
**Trạng thái:** nháp 27/12/2026, chờ Lê Tuấn Kiệt duyệt.

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 24/12/2026

> Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

## 2. Bảng đối chiếu P/I/C/O

Cách chấm dùng chung cả nhóm (xem tài liệu phân công):
- **P** = giới hạn theo cỡ kênh hoặc dùng YouNiverse (mọi bài YouTube khác: "một phần").
- **I** = một mô hình ML chung nhiều kênh, chỉ dùng đặc trưng có trước khi đăng.
- **C** = có so với luật/baseline đơn giản (so ML với ML không tính).
- **O** = dự đoán vượt ngưỡng tương đối của kênh **và** đánh giá trên kênh chưa thấy.

Ký hiệu: ✔ khớp · ◐ một phần · ✘ không. Cột "Khớp /4" chỉ đếm ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| ACM-0001 | LARM, CIKM 2017 | ◐ YouTube chung, có đặc trưng kênh | ◐ dùng lượt xem sớm sau khi đăng | ✘ so MRBF, VCDM, cây hồi quy | ◐ hồi quy views | 0 | 3-fold ngẫu nhiên theo video; không thử kênh chưa thấy; dữ liệu 2016–2017 |
| OA-0089 | Trzciński & Rokita, IEEE TMM 2017 | ◐ | ◐ lượt xem sớm | ✔ luật Szabo-Huberman | ◐ | 1 | 10-fold ngẫu nhiên; không theo kênh; đặc trưng hình ảnh yếu (ρ = 0,23) |
| OA-0016 | Sangwan & Bhatnagar, Sci Rep 2025 | ◐ 1,26 triệu kênh | ◐ chuỗi lượt xem | ✘ LR, SVR | ◐ | 0 | Random 80/20; nhiều kênh nhưng không thử kênh chưa thấy |
| OA-0003 | Sangwan & Bhatnagar, MJCS 2021 | ◐ | ◐ chuỗi lượt xem | ✘ LR, SVR | ◐ | 0 | Chia theo thời gian nhưng không theo kênh; cùng dữ liệu với OA-0016 |
| OA-0024 | J. Digital Society 2025 | ◐ | ◐ | ✘ hồi quy tuyến tính | ◐ | 0 | Chỉ 100 video; 80/20 |
| OA-0042 | Shaikh et al., Scientometrics 2022 | ✘ chỉ video khoa học | ◐ | ✘ so giữa các bộ phân lớp | ◐ ngưỡng median chung, không theo kênh | 0 | k-fold, không theo kênh; một thể loại |
| OA-0044 | Mishra et al., ICWSM 2018 | ◐ | ◐ cần tweet + lượt xem | ◐ HIP (mô hình điểm) | ◐ | 0 | Holdout theo thời gian trong từng video; cần dữ liệu Twitter |
| OA-0091 | Eng. Proc. 2025 | ✘ bài hát | ◐ | ✘ | ◐ top/bottom 500 | 0 | 5-fold; 1.000 bài |
| OA-0035 | IJNRD 2026 | ◐ | ◐ | ✘ | ◐ target không rõ | 0 | Không báo số video, cách chia, target |
| SB-0049 | F7NML, ICCCM 2020 | ◐ có đặc trưng kênh | ◐ lượt xem 7 ngày đầu | ✔ luật UL | ◐ | 1 | k-fold; một tuần dữ liệu; không theo kênh |
| SB-0040 | Gupta et al., AIP 2024 | ◐ trending | ◐ | ✘ | ◐ | 0 | "Accuracy" không định nghĩa; 70/30 |
| SB-0037 | Nisa et al., Electronics 2021 | ◐ | ✘ dùng views làm đầu vào | ✘ | ◐ | 0 | Nhãn từ likes/comments; số liệu không nhất quán |
| OA-0006 | Chang & Chien, IEEE GEM 2025 (trùng IEEE-0004) | ◐ 370 kênh | ◐ nhiều kênh nhưng có avg_day_views (rò rỉ) | ✘ | ◐ | 0 | Random 80/20; accuracy 99,24% nghi rò rỉ |
| OA-0007 | Manikandan et al., ICACRS 2022 (trùng IEEE-0001) | ◐ trending | ✘ dùng likes/comments | ✘ MLR | ◐ | 0 | Train/test ngẫu nhiên; chỉ video trending |
| OA-0021 | Prachi et al., I2CT 2024 (trùng IEEE-0016) | ◐ | ✘ dùng likes/comments | ✘ LR | ◐ | 0 | Random 80/20 |
| OA-0025 | Endait et al., ICSIT 2025 (trùng IEEE-0005) | ◐ trending | ◐ có thử riêng đặc trưng trước đăng (R² 0,04) | ✘ LR, Lasso | ◐ | 0 | Kết quả cao chỉ nhờ likes/comments |
| OA-0046 | Nguyen et al., HPCC 2019 (trùng IEEE-0026) | ◐ video top | ◐ chuỗi lượt xem | ✘ DA-RNN | ◐ | 0 | Dự báo ngắn hạn chuỗi thời gian |
| OA-0057 | Anitha et al., ICMLAS 2025 (trùng IEEE-0022) | ◐ | ◐ | ✘ | ◐ | 0 | Không mô tả dataset, target, cách chia |
| SB-0035 | Sargsyan et al., LOD 2025 (arXiv 2507.21187) | ◐ 71 kênh tin tức | ✔ đặc trưng video + kênh, nhiều kênh | ✔ luật theo half-life trung bình của kênh | ✘ target là độ trễ half-life | 2 | Split 80/20 ngẫu nhiên; chỉ kênh tin tức |
| CS-0001 | Tyulemissova et al., MAKE 2026 | ✔ YouNiverse, > 10k subscriber | ✔ LightGBM nhiều kênh | ✔ baseline chỉ subscriber | ✘ cấp kênh, không phải video kế tiếp; chia ngẫu nhiên | **3** | Subscriber đo lúc crawl (tác giả tự nêu); không thử kênh chưa thấy |
| CS-0003 | Huang et al., JOEBM 2025 | ◐ 72 YouTuber Đài Loan | ✔ đặc trưng trước khi đăng + views 3 video trước | ✘ không có baseline | ◐ 3 lớp chia đều, chia theo thời gian | 1 | Không thử kênh chưa thấy |
| ACM-0002 | Huynh et al., ICCAI 2026 (trùng CTAK-S2-0057) | ◐ trending nhiều nước | ◐ đặc trưng ngày đầu | ✘ Ridge, MLP, RF | ◐ temporal holdout, không trùng video_id | 0 | Target là lifespan trending |

**Kết luận (chọn 1 trong 4 theo RBL-2 — Kiệt điền đúng tên kết luận):** chưa có paper làm đúng RQ. Cao nhất là **CS-0001 Tyulemissova 2026: 3/4 (P I C)**. Bài này dùng chính YouNiverse và có baseline đơn giản, nhưng dự đoán ở cấp **kênh** chứ không phải video kế tiếp, và chia dữ liệu ngẫu nhiên nên không có đánh giá trên kênh chưa thấy. SB-0035 đạt 2/4 (I C). Nhãn tính mới dự kiến: **extension** của CS-0001.

## 3. Khoảng trống sau khi đếm (22 bài)

Gạch những hạn chế đã có paper khác giải quyết; khoảng trống **mạnh** khi ≥ 3 paper cùng nêu.

| Hạn chế | Paper nêu / mắc | Đã có paper giải quyết? | Số paper | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy | Cả 22 | Chưa (CS-0001 cấp kênh, chia ngẫu nhiên) | 22 | [điền theo RBL-0] | Mạnh |
| Phụ thuộc dữ liệu sau khi đăng (lượt xem sớm, likes/comments) | ACM-0001, OA-0089, OA-0016, OA-0003, OA-0044, SB-0049, SB-0037, OA-0006, OA-0007, OA-0021, OA-0025, OA-0046 | Một phần: CS-0003 chỉ dùng đặc trưng trước khi đăng; OA-0025 cho thấy R² chỉ 0,04 khi bỏ | 12 | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 18/22 (trừ OA-0089, SB-0049, SB-0035, CS-0001) | Một phần: 4 bài có luật nhưng 2 luật cần lượt xem sớm | 18 | [điền] | Mạnh |
| Ngưỡng/nhãn không theo từng kênh | OA-0042 (median chung), OA-0091, CS-0003 (chia đều toàn bộ) | Chưa | 3 | [điền] | Mạnh |
| Dữ liệu nhỏ, một thể loại hoặc chỉ trending | OA-0024, OA-0091, OA-0042, OA-0035, OA-0007, OA-0025, SB-0035 | Một phần: CS-0001 dùng YouNiverse 131 nghìn kênh | 7 | [điền] | Mạnh |
| Chưa có bài giới hạn kênh 10k–100k | Cả 22 | Chưa | 22 | [điền] | Mạnh |

## 4. Khả thi (giá trị cụ thể của nhóm)

| Tiêu chí | Giá trị | Đánh giá |
|---|---|---|
| Dữ liệu có sẵn | YouNiverse, Zenodo 4650046, công khai; chỉ cần metadata kênh, chuỗi theo tuần, metadata video | ✅ (chưa tải thử — làm ở mini-pilot) |
| Đối chứng có sẵn | Luật heuristic tự viết từ lịch sử kênh (vài dòng code) | ✅ |
| Metric tính tự động | Accuracy/F1 theo kênh, nhãn tự tính từ views | ✅ |
| Threshold có nguồn | Chưa có paper cùng metric cùng bài toán → Case 3, mini-pilot 5–10 kênh | ⚠️ cần làm mini-pilot trước proposal |
| Kiểm định | Wilcoxon ghép cặp theo kênh | ✅ |
| Thời gian ~2 tuần thực nghiệm | Lọc kênh + huấn luyện LightGBM trên máy cá nhân | ⚠️ phụ thuộc kích thước file video metadata |
| Chi phí | 0 USD API; dung lượng tải lớn nhất là file metadata video | ⚠️ cần đo khi tải thử |
| Giới hạn dữ liệu | Lượt xem là ảnh chụp lúc crawl (29/10–23/11/2019) | ⚠️ xử lý bằng loại video đăng sau 08/2019 |
