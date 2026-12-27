# Sàng vòng 1: bản ghi của Đặng Hồng Phước (IEEE Xplore, String B′)

- **Người sàng:** Cao Trần Anh Khoa · **Ngày:** 2026-12-19
- **File được sàng:** `DangHongPhuoc/SLR/01_all_records.csv` (42 record, IEEE-0001 đến IEEE-0042)
- **Trạng thái:** BẢN NHÁP do Cao Trần Anh Khoa soạn, dùng Claude hỗ trợ. Theo `review-protocol.md` mục 14, quyết định nhận/loại do người sàng chịu trách nhiệm: Khoa cần đọc lại từng dòng và sửa trong CSV nếu không đồng ý.

## 1. Kết quả

| Quyết định | Số record | Record |
|---|---|---|
| INCLUDE | 16 | 0001, 0002, 0004, 0005, 0006, 0009, 0011, 0012, 0016, 0022, 0024, 0026, 0030, 0033, 0035, 0039 |
| Unsure | 9 | 0007, 0010, 0013, 0014, 0015, 0029, 0034, 0038, 0040 |
| EXCLUDE | 17 | 0003, 0008, 0017, 0018, 0019, 0020, 0021, 0023, 0025, 0027, 0028, 0031, 0032, 0036, 0037, 0041, 0042 |
| **Tổng** | **42** | |

Số liệu vòng 1 cho nguồn IEEE Xplore (phần tìm và loại trùng là của Phước, Khoa chỉ cung cấp số vòng 1):

| Bước | Số |
|---|---|
| Record tìm được | 42 |
| Trùng lặp bị loại (theo log của Phước, Zotero) | 0 |
| Sàng vòng 1 (title/abstract) | 42 |
| Loại vòng 1 | 17 |
| Đọc full text (INCLUDE + Unsure) | 25 |

Mã lý do trong các dòng bị loại: EC-N × 2, EC-O(1) × 2, EC-O(2) × 2, EC-O(3) × 4, EC-O(4) × 4, IC-P × 5. (Một số dòng có 2 mã.)

## 2. Cách sàng

- Tiêu chí: IC/EC cố định và IC-Y, IC-P, IC-I, EC-O trong `ie_criteria.md`. Nguyên tắc vòng 1: **chỉ loại khi chắc chắn vi phạm**; thiếu thông tin hoặc abstract mập mờ về phương pháp thì ghi Unsure.
- Đọc **toàn bộ abstract**, từ khóa, số trang và loại ấn phẩm (trong `ieee_export_2026-12-18.bib`) của cả 42 record. Các con số và tên mô hình trong bảng mục 3 đã được đối chiếu lại với abstract gốc.
- **Kiểm chung cho cả 42 record** (không có ngoại lệ):
  - IC-L: viết bằng tiếng Anh.
  - IC-T: 32 bài hội nghị và 10 bài tạp chí, không có preprint.
  - IC-Y: năm từ 2017 đến 2026 (4 bài năm 2017: 0011, 0017, 0020, 0033).
  - EC-S: không bài nào dưới 4 trang (ngắn nhất đúng 4 trang: 0004, 0018, 0031).
  - EC-D: không phát hiện trùng. Phần abstract của 0010 và 0032 diễn đạt lại bài 0011 nhưng đó là các bài khác nhau (khác tiêu đề, venue và năm).
- **Kiểm riêng từng dòng:** IC-P (dự đoán lượt xem/hiệu quả video YouTube), IC-I (mô hình học máy có giám sát, đánh giá trên dữ liệu không dùng khi huấn luyện), EC-N, EC-O(1)–(4). Ký hiệu trong bảng: ✓ đạt, ✗ vi phạm, ? chưa rõ từ abstract.
- **Tra web bổ sung:** 0040 (bản arXiv 1707.06830: độ phổ biến là tỉ lệ like/view), 0015 (trang luận văn gốc ISI cũng không nêu nền tảng), và 0003, 0010, 0014, 0031 (không tìm thêm được thông tin nên giữ theo abstract). Không đọc full text bản IEEE của bài nào.
- IC-E (có số kết quả trong Table/Figure) và `near_rq` thuộc vòng 2, chưa đánh giá ở đây.

## 3. Quyết định từng record

| ID | Tên bài | Năm | Quyết định | reason_v1 | Độ chắc | IC-P / IC-I | Lý do | Việc kiểm ở vòng 2 |
|---|---|---|---|---|---|---|---|---|
| 0001 | Prediction of YouTube View Count using Supervised and Ensemble… | 2022 | **INCLUDE** | — | Cao | P ✓ · I ✓ | Dự đoán view count video YouTube bằng 5 mô hình hồi quy (MLR, RF, DT, XGB, GBR) trên dữ liệu Kaggle trending của 5 nước; so sánh mô hình, RF tốt nhất. | Mẫu chỉ gồm video trending (lệch mẫu); likes/dislikes là thông tin sau khi đăng (rò rỉ); cách chia train/test; có baseline không. |
| 0002 | A Comparative Study of Machine Learning and Ensemble Methods fo… | 2026 | **INCLUDE** | — | Cao | P ✓ · I ✓ | Hồi quy ML/ensemble ước lượng độ phổ biến video YouTube trên ~15.000 video phổ biến của nhiều nước; báo MSE và R² trên tập test (stacking R² 0,8305; XGBoost 0,8298). | Chỉ video phổ biến; đặc trưng engagement có thể rò rỉ; cách chia dữ liệu; baseline. |
| 0003 | Live Music popularity prediction using genre and clustering bas… | 2023 | **EXCLUDE** | EC-O(4); IC-P | Vừa | P ✗ | Dự đoán độ phổ biến bài hát trước khi phát hành (kết hợp genre và clustering, Extra Tree regressor). Abstract và từ khóa IEEE không nhắc YouTube hay video; chưa rõ vì sao bài lọt vào kết quả tìm (Phước tìm trên All Metadata). Tra web chưa tìm thêm được thông tin về dataset. | Nếu muốn chắc: mở full text xem có dùng dữ liệu YouTube không (chỉ khi còn nghi ngờ). |
| 0004 | Predicting YouTube Video Popularity Using Machine Learning: A C… | 2025 | **INCLUDE** | — | Cao | P ✓ · I ✓ | 52.867 video của 370 kênh (2024) → 34.129 sau làm sạch; 7 mô hình ML (AdaBoost, DT, KNN, MLP, QDA, RF, XGBoost); XGBoost đạt 99,24% accuracy. Nhiều kênh, cấp video → gần P nhất trong nhóm. | Nhãn 'popularity' định nghĩa thế nào; 99,24% rất cao, nghi rò rỉ vì đặc trưng gồm average view count/daily views; chia theo kênh hay theo video (liên quan 'kênh chưa thấy'). Bài đúng 4 trang. |
| 0005 | Youtube Trending Video Analysis Using Natural Language Processi… | 2025 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | Phân tích video trending bằng NLP + ML (TextBlob, LDA); Linear Regression và XGBoost mô hình hóa view count từ các chỉ số engagement. | Abstract nhấn mạnh 'giải thích phương sai' (explanatory): kiểm có đánh giá trên tập test không; chỉ video trending; đặc trưng sau khi đăng. |
| 0006 | Honey Badger Algorithm with Voting Ensemble Based Computational… | 2023 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | HBA-VEML: voting ensemble (LR, NB, SVM) + Honey Badger tối ưu tham số, dự đoán độ phổ biến video YouTube; so sánh với các phương pháp gần đây trên 'YouTube dataset'. | Abstract không nêu nguồn/kích thước dataset, nhãn, metric: kiểm; venue ít tên tuổi (cân nhắc khi chấm Tin cậy). |
| 0007 | Popularity Prediction of Sinhala YouTube Videos | 2024 | **Unsure** | Thiếu thông tin: abstract không nêu dataset/mô hình/metric | Vừa | P ✓ · I ? | Dự án xây mô hình ML dự đoán độ phổ biến video YouTube tiếng Sinhala, nhưng abstract (phần còn lại chỉ là bối cảnh) không nêu dataset, mô hình, metric hay kết quả. Nhiều khả năng sẽ nhận sau khi đọc full text. | Có thực nghiệm và số liệu (IC-E) không; dữ liệu chỉ một ngôn ngữ/cộng đồng; bài 5 trang. |
| 0008 | A Systematic Literature Review of Machine Learning Methods for… | 2026 | **EXCLUDE** | EC-N | Cao | — | Tổng quan có hệ thống (SLR theo PRISMA) về ML dự đoán popularity YouTube; không có thực nghiệm riêng. | Không vào vòng 2 và không làm seed. Có thể đọc để hiểu lĩnh vực; paper tìm được từ đó chỉ hợp lệ nếu đi qua search string hoặc snowball từ seed (protocol mục 14). |
| 0009 | Machine Learning-Based Prediction of Video Views and Engagement… | 2026 | **INCLUDE** | — | Vừa | P ✓ · I ✓ (một kênh) | Random Forest hồi quy dự đoán số lượt xem từ chỉ số YouTube Analytics của MỘT kênh (Pepep Andromeda), chia 80/20, R² 0,9214. | Dữ liệu một kênh nên không kiểm tra được tổng quát xuyên kênh (lệch P và O của RQ) → near_rq thấp; impressions/CTR/watch time là thông tin sau khi đăng. |
| 0010 | A Survey of Metadata Retrieval through Sentiment Analysis | 2022 | **Unsure** | EC-N?: tiêu đề ghi 'Survey' nhưng abstract nêu phân tích thực nghiệm; chưa rõ có thực nghiệm riêng | Thấp | P ? · I ? | Tiêu đề 'A Survey of Metadata Retrieval through Sentiment Analysis' (SPICES 2022). Abstract nói về metadata ảnh hưởng đến view count và dùng sentiment analysis để phân loại, nhưng không nêu mô hình dự đoán, dữ liệu riêng hay kết quả. Nội dung lặp lại bài 0011 (cùng danh sách đặc trưng metadata, cùng '25.000 kênh', 7 triệu thay vì 6 triệu video). Từ khóa IEEE có 'Popularity prediction' và 'Machine learning'. Nghiêng về bài tổng quan (EC-N) nhưng chưa đủ chắc để loại. | Đọc nhanh full text (5 trang): nếu là bài tổng quan hoặc không có thực nghiệm riêng thì loại EC-N; nếu có mô hình dự đoán lượt xem có đánh giá thì xét tiếp IC-E. |
| 0011 | Engagement and Popularity Dynamics of YouTube Videos and Sensit… | 2017 | **INCLUDE** | — | Cao | P ✓ · I ✓ (cần kiểm) | IEEE TKDE 2017; ~6 triệu video của 25.000 kênh; xác định đặc trưng metadata ảnh hưởng view count và dùng chúng để ước lượng popularity; phân tích nhân quả Granger giữa lượt xem kênh và số người đăng ký. Cấp kênh và nhiều kênh → gần P. | Có huấn luyện và đánh giá mô hình dự đoán trên tập test không, hay chỉ phân tích độ nhạy; metric, baseline; code. Từ khóa của bài có 'popularity prediction' và 'machine learning'. |
| 0012 | Predicting Popularity of YouTube videos using Viewer Engagement… | 2022 | **INCLUDE** | — | Cao | P ✓ · I ✓ | Phân loại độ phổ biến (cao/trung bình/thấp) video YouTube từ đặc trưng engagement (view, like, subscriber); Random Forest đạt 91,12% accuracy. | Nhãn popularity được tạo từ chính view/like/subscriber count, có vẻ trùng với đặc trưng đầu vào (nghi rò rỉ nặng); bài 5 trang. |
| 0013 | Classifying YouTube Videos Based on Their Quality: A Comparativ… | 2023 | **Unsure** | IC-P?: mục tiêu là 'chất lượng' video, chưa rõ có phải popularity | Vừa | P ? · I ✓ | 7 thuật toán phân loại (RF, LR, SVM, DT, MLP, NB, ensemble; WEKA, chia 60/40, ensemble 97,21%) nhưng mục tiêu là 'chất lượng/integrity' của video, xác định từ view, like, comment... → chưa rõ có tính là dự đoán hiệu quả (popularity). | Nhãn 'chất lượng' xác định thế nào: nếu suy từ số liệu tương tác thì giữ; nếu là nhãn chủ quan thì loại IC-P. |
| 0014 | Immersive Recommendations: Influencers Recommendations Using Ma… | 2025 | **Unsure** | IC-P?/EC-O(1)?: mục tiêu 'influencer effectiveness' chưa rõ, bài framing là gợi ý | Thấp | P ? · I ✓ | So sánh 20 mô hình ML (gồm DNN) trên dữ liệu kênh YouTube để dự đoán 'hiệu quả' của influencer, nhưng bài tự định vị là hệ thống gợi ý influencer cho thương hiệu. Tra web chưa tìm thêm được thông tin. | Biến mục tiêu 'effectiveness' là gì (view? engagement?); nếu thực chất là xếp hạng/gợi ý → loại EC-O(1); cấp kênh nên có thể gần P. |
| 0015 | ViViD: View Prediction of Online Video Through Deep Neural Netw… | 2023 | **Unsure** | IC-P?: abstract không nêu nền tảng (có dùng dữ liệu YouTube không) | Vừa | P ? · I ✓ | ViViD (IEEE Trans. Broadcasting 2023): DNN dự đoán view count bão hòa từ thumbnail, tiêu đề, audio, video; kết hợp phân loại và hồi quy; hơn phương pháp so sánh 6,47%. Abstract và trang luận văn gốc (ISI) chỉ nói 'online platform', không nêu YouTube. | Nền tảng và dataset là gì: nếu không dùng dữ liệu YouTube thì loại EC-O(4). Nếu giữ: đặc trưng nội dung trước khi đăng, hữu ích cho RQ. |
| 0016 | Exploring Regression Models for Youtube Views Prediction with I… | 2024 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | Các mô hình hồi quy dự đoán số lượt xem video YouTube (dữ liệu Kaggle; đặc trưng gồm likes, view-velocity, comments, subscribers, categories, tags) kèm giải thích (Explainable AI). | Abstract không nêu metric và kết quả → kiểm IC-E; view-velocity và likes là thông tin sau khi đăng (rò rỉ). |
| 0017 | Big Data Analytics for Program Popularity Prediction in Broadca… | 2017 | **EXCLUDE** | EC-O(4) | Cao | P ✗ | Dự đoán độ phổ biến chương trình truyền hình quảng bá (random forests + GBDT); thực nghiệm trên dữ liệu VOD của Jiangsu Broadcasting Corporation, không dùng dữ liệu YouTube (YouTube chỉ xuất hiện trong phần tổng quan). | — |
| 0018 | Social Media Content Recommendation System using Knn Algorithm | 2023 | **EXCLUDE** | EC-O(1) | Cao | P ✗ | Tiêu đề và nội dung là hệ thống gợi ý nội dung (KNN, collaborative filtering) cho YouTube Shorts; phần phân tích xu hướng chỉ làm đầu vào cho gợi ý. Bài 4 trang. | — |
| 0019 | An Intelligent Video Tag Recommendation Method for Improving Vi… | 2020 | **EXCLUDE** | IC-P | Cao | P ✗ | Đề xuất từ khóa/tag (TF-SIM, WordNet, nhận dạng nội dung) cho người đăng video để tăng độ phổ biến; không dự đoán số lượt xem. Thuộc nhóm gợi ý/tối ưu metadata, gần EC-O(1). | — |
| 0020 | Adaptive Scheme for Caching YouTube Content in a Cellular Netwo… | 2017 | **EXCLUDE** | EC-O(3) | Cao | P ✗ | ELM dự đoán độ phổ biến nội dung YouTube chỉ là một thành phần của lược đồ caching tại trạm gốc (MILP đặt cache, QoE) trong mạng di động. | — |
| 0021 | MIRA: Proactive Music Video Caching Using ConvNet-Based Classif… | 2018 | **EXCLUDE** | EC-O(3) | Cao | P ✗ | MIRA: caching chủ động video nhạc YouTube (ConvNet phân loại thể loại + dự đoán popularity) nhằm tăng cache hit rate của CDN. | — |
| 0022 | Predictive Modeling of Social Media Data Using Machine Learning… | 2025 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | Khung ML lai trên metadata video YouTube (mô tả, tiêu đề, tag, views, likes, comments) để dự báo 'video performance' và engagement; có tiền xử lý, chọn đặc trưng, chia train/test. | Abstract không nêu mô hình, metric, nguồn/kích thước dataset: kiểm; biến mục tiêu cụ thể là gì. |
| 0023 | Multi-Access Edge Computing Enhanced Video Streaming: Proof-of-… | 2019 | **EXCLUDE** | EC-O(3) | Cao | P ✗ | Proof-of-concept MEC cho streaming video di động (QoE, thích ứng chất lượng); mô hình ML dự đoán video phổ biến chỉ phục vụ caching tại MEC. | — |
| 0024 | Visual Attributes of Thumbnails in Predicting YouTube Brand Cha… | 2024 | **INCLUDE** | — | Cao | P ✓ · I ✓ | IEEE TCSS 2024; 16.278 thumbnail của video từ 137 kênh thương hiệu; mô hình dự đoán số lượt xem từ đặc trưng thumbnail, thương hiệu và quy mô kênh (subscribers, số video). Nhiều kênh, có đặc trưng cấp kênh → gần P. | Mẫu chỉ gồm video trên 100.000 lượt xem (lệch mẫu); mô hình ML cụ thể và metric; cách chia dữ liệu. |
| 0025 | A Two-Phase Deep Learning Framework for Educational Video Ranki… | 2026 | **EXCLUDE** | EC-O(1) | Vừa | P ✗ | Khung hai pha xếp hạng lại kết quả tìm kiếm video giáo dục (lấy top 10 từ YouTube Data API, xếp lại thành top 5 bằng DNN dựa trên views/likes/comments). Mục tiêu là xếp hạng/gợi ý nội dung học tập (EC-O(1)); abstract không nói rõ đầu ra của DNN (có báo MAE 14,79 và RMSE 22,71). | Nếu muốn chắc: mở full text xem DNN dự đoán đại lượng gì (nếu dự đoán lượt xem thì xét lại). |
| 0026 | Attention-Based Neural Network: A Novel Approach for Predicting… | 2019 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | Mạng attention (kết hợp DA-RNN và Transformer) dự báo chuỗi thời gian ngắn hạn; thử trên NASDAQ 100 và chuỗi view count của các video YouTube phổ biến nhất (RMSE 3,60 so với 12,31 của DA-RNN). | Mô hình chung cho chuỗi thời gian, YouTube chỉ là một trong hai dataset: kiểm số video/kênh, cách chia, baseline (DA-RNN, không phải heuristic); dự báo khi đã có lịch sử view (khác dự đoán video kế tiếp). |
| 0027 | “Video Unavailable”: Analysis and Prediction of Deleted and Mod… | 2020 | **EXCLUDE** | EC-O(2) | Cao | P ✗ | Phân tích và dự đoán video bị xóa hoặc bị kiểm duyệt (moderation) trên YouTube; không dự đoán lượt xem. | — |
| 0028 | Optimizing YouTube Video Discoverability Through Trend Analysis… | 2024 | **EXCLUDE** | IC-P | Cao | P ✗ | Tạo hashtag bằng BERT và phân tích xu hướng bằng K-Means để tăng khả năng khám phá video; không phải mô hình giám sát dự đoán lượt xem (view/like chỉ dùng để đánh giá). | — |
| 0029 | Popularity Inference Based on Semantic Sentiment Analysis of Yo… | 2023 | **Unsure** | IC-I?: chưa rõ có mô hình giám sát dự đoán hay chỉ tương quan sentiment | Vừa | P ✓ · I ? | Suy ra độ phổ biến video từ cảm xúc bình luận (VADER, TextBlob, BERT, RoBERTa); abstract nói cả 'khám phá tương quan' lẫn 'dự đoán độ phổ biến'. | Có huấn luyện mô hình giám sát dự đoán popularity hay chỉ đo tương quan; bình luận là thông tin sau khi đăng. |
| 0030 | An Artificial Intelligent System for Driving Content Engagement… | 2023 | **INCLUDE** | — | Cao | P ✓ · I ✓ | Mô hình dự đoán số lượt xem video YouTube từ tiêu đề, likes, dislikes; Random Forest cho sai số thấp nhất (2,765%) và được triển khai. | Sai số 2,765% theo metric nào; likes/dislikes là thông tin sau khi đăng; nguồn dataset; cách chia. |
| 0031 | Product Popularity Modeling Via Time Series Embedding | 2018 | **EXCLUDE** | EC-O(4) | Vừa | P ✗ | Chỉ số phổ biến sản phẩm trên Amazon (PPSRV, chuỗi thời gian review). Từ khóa IEEE có 'YouTube' nhưng abstract chỉ nói Amazon; tra web chưa thấy dataset YouTube. Bài 4 trang. | Nếu muốn chắc thì mở full text xem YouTube có phải dataset không. |
| 0032 | Detection and Prevention of Copywriting Multimedia Contents in… | 2018 | **EXCLUDE** | EC-O(2) | Cao | P ✗ | Phát hiện và ngăn chặn nội dung YouTube vi phạm bản quyền (tiêu đề ghi 'Copywriting'), bằng thuật toán xếp hạng nhiều từ khóa MKR và chữ ký số DSA, nhằm tìm đúng video gốc của kênh; view count và subscribers chỉ là thuộc tính để xếp hạng, không dự đoán lượt xem. Phần mở đầu abstract diễn đạt lại bài 0011. | — |
| 0033 | Predicting Popularity of Online Videos Using Support Vector Reg… | 2017 | **INCLUDE** | — | Cao | P ✓ · I ✓ | IEEE TMM 2017; SVR dự đoán lượt xem, thử trên ~24.000 video YouTube và Facebook; kết hợp mẫu phân phối sớm, đặc trưng xã hội và thị giác; so sánh với các phương pháp hiện đại. | Tách số liệu riêng cho YouTube; baseline (các phương pháp hiện đại); thời điểm dự đoán (trước/sau khi đăng); code/dataset. |
| 0034 | Decoding YouTube’s Trends: Unveiling Viral Content Secrets | 2024 | **Unsure** | IC-I?: chủ yếu phân tích khám phá, chưa rõ có mô hình dự đoán | Vừa | P ✓ · I ? | 100.000 video trending (2017–2022, YouTube API, 24 đặc trưng). Từ khóa có Linear Regression/Classification/Clustering/ML nhưng phần mô tả chủ yếu là phân tích khám phá (phân bố, tương quan). | Có mô hình dự đoán đánh giá trên tập test không; nếu chỉ EDA thì loại IC-I. |
| 0035 | A Quantitative Analysis of AI-Evaluated Educational Video Thumb… | 2025 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | 5.322 thumbnail video hướng dẫn Excel (2022–2023); dùng tương quan, hồi quy phân tầng và ML với log(view count); Gradient Boosting cho độ chính xác dự đoán cao nhất. | Phần lớn là phân tích giải thích: kiểm cách chia/đánh giá; phạm vi hẹp (một chủ đề). |
| 0036 | Simulating New and Old Twitter User Activity with XGBoost and P… | 2022 | **EXCLUDE** | EC-O(4) | Cao | P ✗ | Dự đoán hoạt động Twitter (retweet, người dùng mới/cũ) bằng XGBoost; đặc trưng YouTube/Reddit chỉ là biến đầu vào bổ sung, mục tiêu không phải video YouTube. | — |
| 0037 | Recent Challenges and Opportunities in Video Summarization With… | 2022 | **EXCLUDE** | IC-P; EC-N | Cao | P ✗ · EC-N | Bài khảo sát tóm tắt video (video summarization); không liên quan dự đoán lượt xem và không có thực nghiệm. | — |
| 0038 | Smart Virological Modelling of YouTube Videos | 2023 | **Unsure** | Thiếu thông tin: abstract không nêu dữ liệu/mô hình/metric/kết quả | Vừa | P ? · I ? | Mô tả một 'hệ thống tích hợp' hỗ trợ nội dung YouTube và các yếu tố ảnh hưởng view count, nhưng abstract không nêu dữ liệu, mô hình, metric hay kết quả. | Có thực nghiệm và mô hình dự đoán không; nếu chỉ mô tả hệ thống thì loại EC-N; bài 6 trang. |
| 0039 | Multimodal Temporal Modeling of YouTube Trends using Metadata a… | 2025 | **INCLUDE** | — | Vừa | P ✓ · I ✓ | Dự đoán video có lên trending trong khoảng thời gian sau khi đăng, kết hợp metadata và embedding BERT với LSTM/Temporal CNN; tốt hơn các baseline đơn phương thức. | Nhãn 'trending' khác nhãn 'vượt median lượt xem' của RQ; dataset, metric, cách chia; baseline là mô hình đơn phương thức, không phải heuristic. |
| 0040 | Multichannel Attention Network for Analyzing Visual Behavior in… | 2018 | **Unsure** | IC-P?: popularity là tỉ lệ like/view của TED talks, chưa rõ có tính là hiệu quả/lượt xem | Vừa | P ? · I ✓ | WACV 2018: CNN + LSTM có attention dự đoán độ phổ biến của hơn 1.800 video TED talk từ tín hiệu thị giác. Abstract IEEE chỉ ghi 'viewers' ratings from YouTube'; bản arXiv 1707.06830 cho thấy độ phổ biến là tỉ lệ like/view. Một kênh (TED), chỉ dùng đặc trưng thị giác. | Tỉ lệ like/view không phải lượt xem; một kênh nên không kiểm tra được tổng quát xuyên kênh → near_rq thấp nếu giữ. |
| 0041 | Unexpected Dynamic Obstacle Monocular Detection in the Driver V… | 2023 | **EXCLUDE** | IC-P | Cao | P ✗ | Phát hiện chướng ngại vật động cho xe tự lái (thị giác máy tính); YouTube chỉ là nguồn video tai nạn động vật để đánh giá. | — |
| 0042 | Content and Network Aware Replication and Scheduling Mechanism… | 2019 | **EXCLUDE** | EC-O(3) | Cao | P ✗ | Cơ chế nhân bản và định tuyến cho video UGC trong CDN (CNARS); mạng RNN dự đoán popularity chỉ phục vụ giảm tải máy chủ và tăng hit ratio tại edge. | — |

## 4. Các dòng Khoa nên xem kỹ nhất (sát ranh giới)

| ID | Vì sao |
|---|---|
| 0003 | Bị loại vì là bài về nhạc; abstract và từ khóa không nhắc YouTube. Chưa rõ vì sao bài lọt vào kết quả tìm. |
| 0031 | Bị loại vì abstract chỉ nói Amazon, nhưng từ khóa IEEE có 'YouTube'. |
| 0025 | Bị loại EC-O(1) vì là bài xếp hạng video giáo dục; abstract không nói rõ DNN dự đoán đại lượng gì. |
| 0010 | Unsure: tiêu đề ghi 'Survey' và nội dung lặp bài 0011, nghiêng về bài tổng quan nhưng chưa đủ chắc để loại. |
| 0014 | Bài tự định vị là gợi ý influencer (EC-O(1)) nhưng dùng dữ liệu kênh YouTube để dự đoán hiệu quả. |
| 0015 | Chưa biết có dùng dữ liệu YouTube không. |
| 0040 | Mục tiêu là tỉ lệ like/view của TED talks (một kênh), không phải lượt xem. |
| 0005, 0006, 0009, 0016, 0022, 0026, 0035, 0039 | INCLUDE ở mức độ chắc 'Vừa': abstract thiếu thông tin, hoặc mục tiêu/dữ liệu lệch RQ (video trending, một kênh, chuỗi thời gian chung, phân tích giải thích, nhãn trending). |

## 5. So với bản gợi ý sơ bộ lúc đầu

Bản sơ bộ (INCLUDE 9 / Unsure 15 / EXCLUDE 18) làm trước khi đọc toàn bộ abstract. Bản này: INCLUDE 16 / Unsure 9 / EXCLUDE 17. Khác chủ yếu vì nhiều dòng trước đó để Unsure đã đủ thông tin để quyết định sau khi đọc hết abstract; 0014 chuyển từ EXCLUDE sang Unsure vì mục tiêu 'influencer effectiveness' chưa đủ rõ để loại. Muốn đối chiếu từng dòng thì xem lại bản sơ bộ trong chat.

## 6. Nhận xét về tập 42 bài (để dùng ở vòng 2 và phần Hạn chế)

- Phước tìm bằng **All Metadata** nên có bài nhiễu (nhạc 0003, Amazon 0031, Twitter 0036, xe tự lái 0041). Cần báo Kiệt về việc lệch trường tìm so với protocol (Title/Abstract/Keyword), như log của Phước đã ghi.
- Nhiều bài INCLUDE dùng đặc trưng **sau khi video đã đăng** (likes, comments, view-velocity, impressions, CTR; ví dụ 0001, 0004, 0009, 0016, 0030) và 0012 nghi tạo nhãn từ chính các đặc trưng đầu vào. Đây là nguy cơ rò rỉ khi so với RQ (dự đoán video kế tiếp); ghi vào cột Hạn chế và Tin cậy ở evidence table.
- Không abstract nào nhắc **YouNiverse**, **median lượt xem**, **kênh chưa thấy** hay **luật heuristic** làm đối chứng. 'Baseline' trong abstract chỉ là mô hình khác (0026: DA-RNN; 0039: mô hình đơn phương thức).
- Gần P nhất (nhiều kênh): 0004 (370 kênh), 0011 (25.000 kênh, ~6 triệu video), 0024 (137 kênh thương hiệu).

## 7. Việc Khoa cần làm tiếp

1. Rà từng dòng ở mục 3, đặc biệt các dòng ở mục 4. Sửa `screen_v1`/`reason_v1` trực tiếp trong `DangHongPhuoc/SLR/01_all_records.csv` nếu không đồng ý (giữ đúng ba giá trị INCLUDE, EXCLUDE, Unsure).
2. Báo Phước trước (GIT_GUIDE, phần Ngoại lệ). Tin nhắn mẫu: "Phước ơi, mình sàng vòng 1 cho 42 record IEEE của bạn và điền screen_v1/reason_v1 vào DangHongPhuoc/SLR/01_all_records.csv trên nhánh rbl1/cao-tran-anh-khoa. Bạn đừng sửa file này cho đến khi Kiệt merge PR của mình nhé."
3. Trong thư mục repo `ContentPilot`, trên nhánh `rbl1/cao-tran-anh-khoa`:

```bash
git status --short
git restore --staged DangHongPhuoc/SLR            # bỏ staging các file của Phước (file vẫn còn trên đĩa)
git add DangHongPhuoc/SLR/01_all_records.csv      # chỉ add đúng file đã sàng
git status --short                                 # chỉ file CSV này được ở trạng thái staged (cột trái)
git commit -m "[RBL-1A] screen v1 DangHongPhuoc records - cao-tran-anh-khoa"
git push -u origin rbl1/cao-tran-anh-khoa
```

   (Lệnh `git checkout origin/rbl1/dang-hong-phuoc -- DangHongPhuoc/SLR` lúc nãy đã đưa cả thư mục của Phước vào staging; nếu không chạy `git restore --staged` thì commit sẽ kèm cả file `.bib` và `search-log.md` của Phước.)
4. Ghi lượt dùng AI vào bảng "Dùng tool AI" trong `CaoTranAnhKhoa/SLR/search-log.md` (dòng mẫu bên dưới).
5. Mở Pull request theo GIT_GUIDE, tiêu đề nêu đúng bước đã xong (ví dụ "RBL-1A: sàng vòng 1 bản ghi IEEE của Phước"). Nếu file ghi chú này cũng muốn nộp thì `git add CaoTranAnhKhoa/SLR/screen_v1_DangHongPhuoc_chi_tiet.md` và commit riêng.

Dòng mẫu cho bảng "Dùng tool AI":

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-19 | Cao Trần Anh Khoa | Claude (Sonnet 5.5) | "giúp tôi sàng vòng 1 cho phước, làm chi tiết nhất" | 0 bản full text. Đọc abstract 42 record trong CSV của Phước; tra web thêm cho 6 bài (0003, 0010, 0014, 0015, 0031, 0040) | Gợi ý đưa 25 record sang vòng 2 (16 INCLUDE + 9 Unsure), gợi ý loại 17. Quyết định cuối do Khoa; Khoa đã kiểm lại từng dòng (điền sau khi kiểm xong). |

