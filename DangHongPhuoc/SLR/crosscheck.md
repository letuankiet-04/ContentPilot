# Kiểm chéo SLR · Đặng Hồng Phước

24/12/2026 · Cao Trần Anh Khoa sàng vòng 1 · Vũ Tiến Đơn rà soát và quyết định

## Kết quả vòng 1

| Seed | Trùng nhãn | Khác nhãn | Khác quyết định chuyển vòng | Cohen’s κ |
|---|---:|---:|---:|---:|
| 20261222-R2 | 11/12 (91,67%) | 1 | 0 | 0,874 |
| 20261224 | 9/12 (75%) | 3 | 2 | 0,571 |

Đơn đọc và chốt nhãn sau khi xem kết quả của Khoa ở mẫu 20261222-R2 và trước khi xem ở mẫu 20261224. Các chỉ số được tính riêng cho từng mẫu.

### Xử lý bất đồng

Giữ nguyên quyết định của Khoa. Cả bốn bài đều chuyển sang đọc toàn văn.

| Bài | Điểm cần kiểm tra ở vòng 2 |
|---|---|
| IEEE-0013 | Xác định nhãn chất lượng video có đo độ phổ biến theo IC-P hay không. |
| IEEE-SB-0003 | Tóm tắt nêu iQIYI. Kiểm tra có dữ liệu YouTube hay không trước khi áp dụng EC-O(4). |
| IEEE-0024, IEEE-0011 | Chỉ khác mức chắc chắn. Kiểm tra mô hình học có giám sát và cách đánh giá ngoài mẫu theo IC-I. |

IEEE-0032 và IEEE-SB-0006 cùng được loại ở cả hai đánh giá dù cách ghi mã khác nhau.

## Evidence Table · 3/13 bài (23,08%)

Các đề nghị dưới đây chưa được áp dụng vào [bảng gốc](evidence-table.md). Trang tính từ đầu PDF.

| Bài | Cột kiểm | Khớp nguồn? | Bằng chứng và đề nghị |
|---|---|---|---|
| [IEEE-0004 · Chang](papers/Chang_2025_EngagementMetrics.pdf#page=3) | Kết quả | Có | Trang 3, Table V. Accuracy của XGBoost là 0,99238, làm tròn thành 99,24%. Giữ số liệu. |
| [IEEE-0012 · Batta](papers/Batta_2022_ViewerEngagement.pdf#page=4) | Metric, kết quả | Sai cột | Trang 4, Table I. Với Random Forest, 91,12% là Cross Validation Accuracy. Sửa ROC AUC Accuracy thành 89,69%. Accuracy là 87,3%. |
| [IEEE-0015 · Sarkar](papers/Sarkar_2023_ViViD.pdf#page=7) | Đối chứng, kết quả | Đúng số, cần sửa đơn vị | Trang 7, Table II. ViViD đạt 56,71% so với 41,38% và 50,24%. Ghi chênh lệch tuyệt đối là 15,33 và 6,47 điểm phần trăm. |

Trước khi gộp, cần kiểm tra căn cứ gắn P cho cả ba bài (giới hạn cỡ kênh hoặc dùng YouNiverse) và chấm độ tin cậy theo bốn tiêu chí ở mục 9. Với IEEE-0012, thay “Thấp–trung bình” bằng một mức theo điểm thực tế.

## Cách lấy mẫu và chi tiết từng bài

Nguồn tại commit `241d1c3`, thư mục `DangHongPhuoc/SLR/`. Mỗi mẫu gồm 12/57 bản ghi V1 (21,05%), gồm cả bài nhận và loại. Xếp tăng theo SHA-256 của chuỗi UTF-8 `seed|record_id` rồi lấy 12 dòng đầu.

- **20261222-R2** dùng 45 bản ghi còn lại sau khi bỏ 12 ID đã xem ở lượt đầu.
- **20261224** dùng 28 bản ghi còn lại sau khi bỏ 29 ID duy nhất đã xuất hiện trong ba phiếu trước (9, 12 và 12 dòng).

### Mẫu 20261222-R2

| record_id | Khoa | Đơn | Trùng nhãn | Căn cứ |
|---|---|---|---|---|
| IEEE-0004 | INCLUDE | INCLUDE | Có | Nghiên cứu dùng nhiều mô hình học máy để dự đoán độ phổ biến của video trên 370 kênh YouTube. Cần kiểm tra cách chia tập và thời điểm đo lượt xem ở vòng 2. |
| IEEE-0030 | INCLUDE | INCLUDE | Có | Random Forest dự đoán lượt xem video YouTube từ tiêu đề, lượt thích và lượt không thích. Cần xác minh thời điểm thu thập các đặc trưng và cách kiểm thử. |
| IEEE-0019 | EXCLUDE | EXCLUDE | Có | Hệ thống xếp hạng và đề xuất từ khóa cho tiêu đề và thẻ. Tác giả đánh giá mức cải thiện độ phổ biến nhưng không mô tả dự báo lượt xem. |
| IEEE-0024 | INCLUDE | Unsure | Không | Tác giả xây dựng mô hình dự đoán lượt xem dựa trên ảnh thu nhỏ của video từ 137 kênh thương hiệu. Tóm tắt chưa nêu thuật toán hoặc cách kiểm thử trên dữ liệu mới. |
| IEEE-0020 | EXCLUDE | EXCLUDE | Có | Mô hình ước tính độ phổ biến để quyết định vị trí và dung lượng bộ nhớ đệm trong mạng di động. Mục tiêu là giảm lưu lượng và cải thiện chất lượng dịch vụ. |
| IEEE-0033 | INCLUDE | INCLUDE | Có | Nghiên cứu dùng hồi quy vectơ hỗ trợ để dự đoán lượt xem trên dữ liệu YouTube và Facebook. Cần kiểm tra khả năng tách kết quả của YouTube ở vòng 2. |
| IEEE-0029 | Unsure | Unsure | Có | Tác giả đề cập dự đoán độ phổ biến từ cảm xúc trong bình luận. Chưa rõ mô hình nào dự đoán độ phổ biến và mô hình nào chỉ phân tích cảm xúc. |
| IEEE-0032 | EXCLUDE | EXCLUDE | Có | Hệ thống dùng lượt xem và các thuộc tính khác để xếp hạng kết quả tìm kiếm video gốc. Tóm tắt không mô tả dự báo lượt xem. |
| IEEE-SB-0006 | EXCLUDE | EXCLUDE | Có | Nghiên cứu dự đoán lượt xem ảnh trên bộ dữ liệu SMP-T1. Đối tượng nghiên cứu nằm ngoài phạm vi video YouTube. |
| IEEE-SB-0008 | Unsure | Unsure | Có | Thiếu tóm tắt. Tiêu đề đề cập dự đoán độ phổ biến của video nhưng chưa xác định nền tảng và cách đánh giá mô hình. |
| IEEE-0040 | Unsure | Unsure | Có | Tác giả dùng đánh giá của người xem trên YouTube để đo độ phổ biến của bài nói TED. Cần kiểm tra cách xây dựng nhãn và dữ liệu đầu vào để xác định mức phù hợp với IC-P. |
| IEEE-0028 | EXCLUDE | EXCLUDE | Có | Mô hình phân cụm xu hướng và tạo hashtag. Tác giả dùng lượt xem, lượt thích và bình luận để đánh giá hiệu quả của hashtag. |

### Mẫu 20261224

| record_id | Khoa | Đơn | Trùng nhãn | Căn cứ |
|---|---|---|---|---|
| IEEE-0013 | Unsure | EXCLUDE | Không | Chất lượng video có đo độ phổ biến không? |
| IEEE-0005 | INCLUDE | INCLUDE | Có | Hồi quy và XGBoost dự đoán lượt xem. |
| IEEE-0011 | INCLUDE | Unsure | Không | Chưa rõ thuật toán học có giám sát. Cùng chuyển vòng 2. |
| IEEE-0042 | EXCLUDE | EXCLUDE | Có | Tối ưu mạng. |
| IEEE-SB-0011 | EXCLUDE | EXCLUDE | Có | Quảng cáo ảnh và văn bản. |
| IEEE-SB-0010 | EXCLUDE | EXCLUDE | Có | Video Bilibili. |
| IEEE-SB-0007 | EXCLUDE | EXCLUDE | Có | Globoplay và tối ưu hạ tầng. |
| IEEE-0037 | EXCLUDE | EXCLUDE | Có | Tóm tắt video. |
| IEEE-0026 | INCLUDE | INCLUDE | Có | Dự đoán lượt xem YouTube bằng attention. |
| IEEE-0007 | Unsure | Unsure | Có | Chưa rõ mô hình và kết quả. |
| IEEE-0036 | EXCLUDE | EXCLUDE | Có | Dự đoán hoạt động Twitter. |
| IEEE-SB-0003 | Unsure | EXCLUDE | Không | Tóm tắt nêu iQIYI, trái với ghi chú V1. Rà lại EC-O(4). |
