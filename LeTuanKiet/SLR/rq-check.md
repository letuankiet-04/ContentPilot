# rq-check.md — Lê Tuấn Kiệt

> **BẢN NHÁP (24/12/2026)**, soạn cùng Claude từ `evidence-table.md` của Kiệt; Kiệt phải tự đọc lại từng dòng trước khi nộp. Ghi vào mục AI-use của search-log.
> Phạm vi hiện tại: 12 bài INCLUDE vòng 2. Bổ sung khi xong vòng 2 cho 36 bài Unsure và lớp tìm bổ sung "cold-start".

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 24/12/2026 — *Kiệt xác nhận hoặc sửa câu này bằng lời của mình*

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

**Kết luận (chọn 1 trong 4 theo RBL-2 — Kiệt điền đúng tên kết luận):** không bài nào khớp ≥ 3/4; cao nhất 1/4 (OA-0089, SB-0049, đều chỉ khớp C). Trong nguồn của Kiệt, chưa có paper làm đúng RQ. Bài gần nhất biết được ngoài nguồn này: Tyulemissova et al. 2026 (YouNiverse, cấp kênh; tìm qua Consensus, chưa sàng).

## 3. Khoảng trống sau khi đếm (12 bài)

Gạch những hạn chế đã có paper khác giải quyết; khoảng trống **mạnh** khi ≥ 3 paper cùng nêu.

| Hạn chế | Paper nêu / mắc | Đã có paper giải quyết? | Số paper | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy (chia theo video hoặc không theo kênh) | Cả 12 | Chưa (Tyulemissova 2026 chia theo thời gian ở cấp kênh, không ở cấp video) | 12 | [điền theo RBL-0] | Mạnh |
| Phụ thuộc dữ liệu sau khi đăng (lượt xem sớm, tweet, likes) | ACM-0001, OA-0089, OA-0016, OA-0003, OA-0044, SB-0049, SB-0037 | Chưa trong nguồn này (Endait 2025 của Phước cho thấy R² giảm còn 0,04 khi bỏ) | 7 | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 10/12 (trừ OA-0089, SB-0049) | Một phần: OA-0089, SB-0049 có luật, nhưng luật cần lượt xem sớm | 10 | [điền] | Mạnh |
| Ngưỡng/nhãn không theo từng kênh | OA-0042 (median chung), OA-0091 (top/bottom chung) | Chưa | 2 | [điền] | Yếu (< 3) |
| Dữ liệu nhỏ hoặc một thể loại | OA-0024, OA-0091, OA-0042, OA-0035 | YouNiverse có thể giải quyết | 4 | [điền] | Mạnh |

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
