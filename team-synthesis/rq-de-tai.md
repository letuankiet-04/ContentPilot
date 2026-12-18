# Câu hỏi nghiên cứu (RQ) theo yêu cầu của GVHD

Trạng thái: BẢN NHÁP, theo RQ GVHD gửi. Các ô [chờ team] phải được nhóm điền và ghi nguồn trước khi commit. Không điền thay nhóm.

## RQ chính (theo PICO của GVHD)

For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

Bản tiếng Việt để nhóm đối chiếu (không thay thế bản gốc của GVHD):

Với các kênh YouTube có từ 10.000 đến 100.000 người đăng ký trong dataset YouNiverse (P), mô hình học máy xuyên kênh có khả năng tổng quát (I) có dự đoán tốt hơn các luật heuristic đơn giản (C) hay không, trong việc dự đoán video kế tiếp của kênh có vượt median lượt xem gần đây hay không, trên cả kênh đã thấy và kênh chưa thấy trong lúc huấn luyện (O)?

## Bảng 7 mục của thẻ RQ

| Mục | Nội dung |
|---|---|
| 1. Đối tượng (artifact) | Video kế tiếp của kênh YouTube có 10k–100k người đăng ký, dataset YouNiverse (tiếng Anh) |
| 2. Can thiệp (I) | Mô hình học máy xuyên kênh có khả năng tổng quát |
| 3. Baseline (C) | Luật heuristic đơn giản (cần nêu cụ thể các luật) |
| 4. Chỉ số | [chờ team] (cần một chỉ số duy nhất cho bài toán phân lớp "vượt median", ví dụ F1, AUC, accuracy) |
| 5. Dữ liệu (phiên bản, kích thước) | YouNiverse [chờ team: phiên bản, file dùng, số kênh và số video sau lọc] |
| 6. Ngưỡng cần đạt | [chờ team] |
| 7. Nguồn của ngưỡng | [chờ team] (bài báo hoặc quyết định của GVHD) |

## Các định nghĩa cần chốt trước khi chạy

- **"Median lượt xem gần đây"**: [chờ team] (số video trước đó dùng để tính median, ví dụ k video gần nhất).
- **Tách kênh đã thấy và chưa thấy**: [chờ team] (tỷ lệ tách, cách chia theo kênh để tránh rò rỉ dữ liệu).
- **Luật heuristic (C)**: [chờ team] (liệt kê các luật cụ thể).
- **Khoảng thời gian dữ liệu**: [chờ team].

## Lịch sử thay đổi

| Ngày | Thay đổi | Người thực hiện |
|---|---|---|
| (điền) | Thay RQ audit TikTok/YouTube bằng RQ ML trên YouNiverse theo yêu cầu GVHD | (điền) |
