# Đối chiếu nguồn bằng Consensus (21/12/2026)

Người chạy: Lê Tuấn Kiệt, dùng Claude + connector Consensus (gói Free). Ghi dòng này vào phần AI-use của search-log.

## Cách làm
- 3 truy vấn Consensus (không đặt bộ lọc):
  1. "machine learning prediction of YouTube video view count popularity" (100 kết quả)
  2. "predicting video popularity for unseen YouTube channels using channel history features" (100)
  3. "YouNiverse large-scale YouTube channel and video metadata dataset" (50)
- So tiêu đề (khớp mờ ≥ 0,85) với 396 bản ghi 01_all_records.csv của 5 thành viên (main + nhánh Khoa, Đơn).
- Gói Free không trả full text/DOI nên KHÔNG đối chiếu được số liệu trong evidence table; việc đó vẫn làm bằng PDF.

## Kết quả 1: độ phủ của tập 25 bài INCLUDE
- 21/25 bài INCLUDE xuất hiện trong kết quả Consensus → bài có thật, tiêu đề khớp.
- 4 bài không xuất hiện (do truy vấn, không phải do sai): ACM-0001 LARM, OA-0044 Mishra, IEEE-0022 Anitha, IEEE-0026 Nguyen. Đã có DOI kiểm tra trước đó.

## Kết quả 2: bài Consensus tìm thấy mà nhóm CHƯA có (≥ 2017, liên quan nhất)
Cần đưa vào snowball/bổ sung có ghi nguồn "Consensus", rồi sàng vòng 1 như bình thường.

| Ưu tiên | Bài | Vì sao liên quan |
|---|---|---|
| Rất cao | Tyulemissova et al. 2026, "Algorithmic Diffusion on YouTube: A Machine Learning Analysis of Channel-Level Information Spread…", Machine Learning and Knowledge Extraction | Dùng chính YouNiverse (133.364 kênh, theo tuần 2015–2019); LR/RF/LightGBM; có baseline naive (chỉ subscriber count); có chia theo thời gian; nêu rõ rò rỉ do subscriber đo lúc crawl. Mục tiêu ở cấp kênh, không phải video kế tiếp |
| Cao | Chen et al. 2019, "Early prediction of the future popularity of uploaded videos", Expert Systems with Applications | Dự đoán ngay lúc đăng, không dùng dữ liệu sau đăng |
| Cao | Huang et al. 2025, "Performance Prediction and Analysis of YouTube Influencer Marketing Based on Machine Learning", J. Economics Business and Management | Chỉ đặc trưng trước khi đăng, phân lớp views cao/trung bình/thấp |
| Trung bình | Lau Tian Rui et al. 2019, "A regression approach for prediction of Youtube views", BEEI | Hồi quy views YouTube (OLS vs online GD) |
| Trung bình | Tan et al. 2018, "Predicting the Top-N Popular Videos via a Cross-Domain Hybrid Model", IEEE TMM | Video mới đăng; cần kiểm tra có phải YouTube |
| Trung bình | Darma et al. 2026, "Modeling YouTube Channel Success Using Multidimensional Metrics…", Bull. Intelligent Machines and Algorithms | Cấp kênh, thiết kế không rò rỉ |
| Trung bình | "Using video titles to predict YouTube audience behavior based on machine learning", JATIT 2025 | Chỉ dùng tiêu đề (trước khi đăng) |
| Tham khảo (EC-O(4), khác nền tảng) | "Stage-Aware Multimodal Popularity Prediction for TikTok Short Videos: Leakage-Safe Features…", 2026 | Bàn đúng vấn đề rò rỉ và chia ngẫu nhiên |
| Dataset, không phải bài ML | Horta Ribeiro & West 2021, YouNiverse (ICWSM) | Trích dẫn bắt buộc cho phần dữ liệu của proposal |

Bỏ qua: bài trước 2017 (IC-Y), luận văn/preprint không bình duyệt (IC-P), bài TikTok/Instagram/Bilibili (EC-O(4)), bài không dự đoán views.

## Hệ quả cho tổng quan
- Câu "không bài nào dùng YouNiverse" phải sửa: Tyulemissova 2026 dùng YouNiverse nhưng ở cấp kênh. Khoảng trống còn lại: chưa có bài dự đoán ở cấp VIDEO trên YouNiverse, chưa giới hạn kênh 10k–100k, chưa so mô hình chung với heuristic theo lịch sử kênh trên kênh chưa thấy.
- String B′ bỏ sót bài này vì bài dùng "view growth"/"diffusion" chứ không dùng "view count"/"popularity". Ghi vào search-log như một hạn chế của chuỗi tìm.
