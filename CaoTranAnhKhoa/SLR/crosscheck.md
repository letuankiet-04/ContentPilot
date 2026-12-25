# Kiểm chéo

Người kiểm: Lê Tuấn Kiệt (làm thay Nguyễn Phan Huy Bách — PL chia lại ngày 25/12 vì Bách không cập nhật từ 24/12; soạn cùng Claude)
Kiểm cho: vòng 1 do Vũ Tiến Đơn sàng trên 68 bản ghi Semantic Scholar của Cao Trần Anh Khoa; evidence table của Khoa
Ngày: 2026-12-25

## Mẫu ngẫu nhiên ~20% record vòng 1 (cả nhận lẫn loại)

Seed bốc mẫu: 20261225 (Python `random.seed(20261225); random.sample(record_id, 14)` trên 68 record CTAK-S2-0001..0068, bản trên main)
Số record vòng 1: 68, số record trong mẫu: 14 (20,6%)

Người kiểm ghi quyết định từ title + abstract **trước** khi mở cột `screen_v1` của Đơn.

| record_id | Quyết định gốc (Đơn) | Quyết định người kiểm (Kiệt) | Đồng ý? | Ghi chú | Kết quả vòng 2 của Khoa (tham khảo) |
|---|---|---|---|---|---|
| CTAK-S2-0001 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | Self-Supervised Generation of Spatial Audio for 360 Video…; tách âm thanh không gian cho video 360° | — (loại vòng 1) |
| CTAK-S2-0006 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | Multimodal facial expression recognition using residual mogrifier long…; nhận diện biểu cảm khuôn mặt | — (loại vòng 1) |
| CTAK-S2-0011 | EXCLUDE (IC-P) | EXCLUDE (IC-I) | Có (khác mã) | Quality Analysis of YouTube Videos Presenting Pelvic Floor Exercises a…; đánh giá chất lượng video y khoa | — (loại vòng 1) |
| CTAK-S2-0012 | Unsure (IC-I) | INCLUDE | Không | YouTube Video Performance Prediction System Using Machine Learning and…; dự đoán hiệu quả video YouTube bằng ML + YouTube Data API | INCLUDE (I O) |
| CTAK-S2-0017 | Unsure (IC-I) | INCLUDE | Không | Modeling Popularity in Asynchronous Social Media Streams with Recurren…; RNN-MAS dự đoán độ phổ biến video YouTube | INCLUDE (I O) |
| CTAK-S2-0022 | EXCLUDE (IC-P) | EXCLUDE (IC-I) | Có (khác mã) | An Analysis of Scientific Production in Big Data Knowledge Domain on G…; phân tích sản lượng khoa học về Big Data | — (loại vòng 1) |
| CTAK-S2-0023 | EXCLUDE (EC-O(1)) | EXCLUDE (EC-O(1)) | Có | A Two-Phase Deep Learning Framework for Educational Video Ranking from…; xếp hạng/khuyến nghị video giáo dục | — (loại vòng 1) |
| CTAK-S2-0027 | Unsure (IC-I) | INCLUDE | Không | Popularity Prediction of Videos in YouTube as Case Study: A Regression…; hồi quy dự đoán độ phổ biến video YouTube | Unsure |
| CTAK-S2-0034 | Unsure (IC-I) | EXCLUDE (IC-I) | Không | Loss of Weight Gained During the COVID-19 Pandemic: Content Analysis o…; phân tích nội dung video giảm cân | EXCLUDE (IC-P; IC-I) |
| CTAK-S2-0038 | Unsure (IC-P; IC-I) | INCLUDE | Không | Predictive Modeling of Social Media Data Using Machine Learning Techni…; mô hình lai dự đoán tương tác YouTube | INCLUDE (I) |
| CTAK-S2-0040 | EXCLUDE (EC-O(2)) | EXCLUDE (IC-I) | Có (khác mã) | The impact of the COVID-19 pandemic on the quality and reliability of…; đánh giá chất lượng video cai thuốc | — (loại vòng 1) |
| CTAK-S2-0041 | Unsure (IC-P; IC-I) | Unsure (IC-T) | Có (khác mã) | Give a Gist: The Impact of Thumbnails on the View-Through of Videos…; SSRN, tác động thumbnail tới view-through; chưa rõ có mô hình ML và đã bình duyệt chưa | Unsure |
| CTAK-S2-0051 | Unsure (IC-I) | EXCLUDE (IC-I) | Không | Assessing inclusion and representativeness on digital platforms for he…; đánh giá tính bao trùm nội dung y tế | EXCLUDE (IC-P; IC-I) |
| CTAK-S2-0062 | Unsure (IC-P) | Unsure (IC-P) | Có | Comparing Machine Learning Models for Predicting YouTube Video Like-to…; mục tiêu là tỉ lệ like/view, chưa chắc tính là độ phổ biến | EXCLUDE (IC-P) |

## Kết quả

- Đồng ý 3 lớp (INCLUDE / Unsure / EXCLUDE): **8/14 = 57,1%**; Cohen's κ = 0,36 (p_o = 0,571; p_e = 0,327).
- Đồng ý quyết định chuyển vòng 2 (INCLUDE hoặc Unsure) hay loại: **12/14 = 85,7%**; κ nhị phân = 0,72 (p_e = 0,490).
- **Bất đồng thật (loại nhầm): 0.** Không có bài nào Đơn loại mà người kiểm cho vào.
- 4/6 bất đồng là INCLUDE (Kiệt) vs Unsure (Đơn): Đơn áp IC-I chặt (abstract không nêu đánh giá trên dữ liệu ngoài tập huấn luyện → Unsure). Cách này đúng protocol và an toàn; vòng 2 của Khoa xác nhận 3 bài INCLUDE (0012, 0017, 0038), 1 bài còn Unsure (0027).
- 2/6 bất đồng là EXCLUDE (Kiệt) vs Unsure (Đơn): 0034, 0051. Vòng 2 của Khoa đều EXCLUDE → Đơn thận trọng hơn cần, nhưng không làm mất bài.
- Xử lý: giữ nguyên quyết định của người sàng (Đơn) theo quy tắc nhóm; mọi bất đồng đã được vòng 2 giải quyết. Đề xuất: ghi chú cho nhóm rằng κ 3 lớp thấp chủ yếu do khác cách hiểu IC-I ở vòng 1, không phải sai sót.

## ≥ 20% Evidence Table

Seed 20261225, 4/16 dòng (25%). Đối chiếu số trong evidence table với PDF trong `CaoTranAnhKhoa/SLR/papers/` (pdftotext).

| Paper | Cột kiểm | Khớp nguồn? | Ghi chú |
|---|---|---|---|
| CTAK-S2-0007 Nguyen et al. 2019 | Kết quả | Có | RMSE 3,59979 / MAE 2,80669 (ANRNN), DA-RNN 12,31086, FC-ANN 11,51251 khớp bảng test |
| CTAK-S2-0057 Huynh et al. 2026 | Dataset, Kết quả | Có | 27.628 mẫu; XGBoost MAE 2,485, R² 0,650, Spearman 0,790, Hit Acc 0,787; Ridge 3,423 / 0,388 khớp Table 3 |
| CTAK-S2-0058 Endait et al. 2025 | Kết quả | Có | XGBoost Test R² 0,9609, MAE 0,0366; LR 0,5697; chỉ đặc trưng trước đăng R² 0,0357, MAE 0,8849 khớp |
| CTAK-SB-0026 Rizoiu et al. 2017 | Dataset, Kết quả | Có | 13.738 video ACTIVE; HIP mean APE 4,96% (median 3%) vs MLR 6,94% (3,75%); cú sốc ngoại sinh 5,11% vs 9,24% khớp |

Kết quả evidence: 4/4 dòng khớp nguồn, không phát hiện số liệu sai.
