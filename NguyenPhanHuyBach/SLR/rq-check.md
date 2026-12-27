# rq-check.md — Nguyễn Phan Huy Bách

**Người phụ trách:** Nguyễn Phan Huy Bách (RW) — duyệt bảng P/I/C/O, viết câu khoảng trống ban đầu và kết luận bằng lời của mình, điền loại T/M/D/C.  
**Trạng thái:** nháp 27/12/2026, chờ Nguyễn Phan Huy Bách duyệt.

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi: 27/12/2026

> Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

## 2. Bảng đối chiếu P/I/C/O (2 bài INCLUDE, nguồn arXiv)

Cách chấm chung (chặt): **P** ✔ = giới hạn cỡ kênh hoặc dùng YouNiverse; **I** ✔ = một mô hình ML chung nhiều kênh, chỉ đặc trưng có trước khi đăng (+ lịch sử kênh), đánh giá trên dữ liệu không huấn luyện; **C** ✔ = có so với luật/baseline đơn giản; **O** ✔ = nhãn tương đối theo kênh **và** đánh giá trên kênh chưa thấy. ✔ khớp · ◐ một phần · ✘ không. "Khớp /4" chỉ đếm ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| ARX-0002 | Mishra et al., ICWSM 2018 | ◐ | ◐ cần 90 ngày + tweet | ✘ | ◐ | 0 | Khớp riêng từng chuỗi |
| ARX-0004 | Shaikh et al., Scientometrics 2022 | ✘ video khoa học | ◐ | ✘ | ◐ median toàn tập, không theo kênh | 0 | 20-fold ngẫu nhiên |

**Kết luận (1 trong 4 theo RBL-2 — ghi đúng tên kết luận):** trong nguồn arXiv, **chưa có paper làm đúng RQ**; cao nhất 0/4. Không bài nào đạt P (cỡ kênh/YouNiverse) hay O (ngưỡng theo kênh, kênh chưa thấy). Bài gần nhất của cả nhóm là Tyulemissova et al. 2026 (nguồn Consensus, CS-0001).

## 3. Khoảng trống sau khi đếm (2 bài)

| Hạn chế | Số paper mắc | Đã có paper giải quyết? | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---|---|---|---|
| Không đánh giá trên kênh chưa thấy | 2/2 | Chưa | [điền theo RBL-0] | Mạnh |
| Không giới hạn cỡ kênh, không dùng YouNiverse | 2/2 | Chưa | [điền] | Mạnh |
| Không so với luật/baseline đơn giản | 2/2 | Một phần (0 bài có luật, cần dữ liệu sau đăng hoặc target khác) | [điền] | Yếu |
| Dùng dữ liệu sau khi đăng (likes, comments, lượt xem sớm) hoặc nhãn tạo từ chính các đặc trưng đó | phần lớn (xem cột I) | Chưa | [điền] | Yếu |

## 4. Khả thi

Dùng chung đánh giá khả thi của nhóm ở `team-synthesis/rq-validation.md` mục 4 (dữ liệu YouNiverse công khai ✅, đối chứng tự viết ✅, metric tự động ✅, threshold Case 3 cần mini-pilot ❌ chưa chạy, dung lượng file metadata video ⚠️).
