# Phiếu đọc V1 · VTD-OA-S01

Bách đọc abstract gốc trong [02](../02_after_screening_v1.csv) và ghi screen_v1, reason_v1 theo [IC/EC](../../../team-synthesis/ie_criteria.md). Các câu hỏi dưới đây hỗ trợ đọc, không thêm tiêu chí loại. IC-I cho phép nhiều video từ một kênh. Khi thiếu abstract hoặc phương pháp chưa rõ, protocol quy định Unsure. Kiểm tra IC-E ở V2. Không dùng bản tóm tắt làm số liệu Evidence Table.

## Cách đọc 7 đợt

Đợt 1–4 và 6 bài đầu đợt 5 dựa trên 66 abstract trong CSV. Các bài còn lại ghi nguồn riêng. Trích đoạn công khai chỉ là đầu mối, cần mở bài gốc để xác minh. Các trường dataset, mô hình và metric chưa nêu trong phiếu cần đối chiếu thêm. Chưa có quyết định screening.

- Đọc sớm thêm 0078, 0081, 0085 về dự báo độ phổ biến và 0044 về phân loại từ metadata.
- Trong nhóm thiếu abstract, tra trước 0022, 0032, 0036, 0039, 0043, 0055, 0061 và 0076.
- Sáu bài chỉ có tiêu đề để diễn giải gồm 0013, 0039, 0061, 0086, 0088 và 0093.

## Đợt 1 · Dự báo lượt xem và các bài cần phân biệt biến đích

### VTD-OA-0040 · 2025 · [Analysis of Influential Factors for the Prediction of YouTube Views Using Tree-based Machine Learning](https://doi.org/10.9728/dcs.2025.26.1.175)

Dự báo views video mới từ metadata nhiều danh mục bằng 5 mô hình cây. Dùng SHAP để phân tích đặc trưng.

**Đối chiếu** — Thời điểm đo lượt thích và cách chia tập theo kênh.

### VTD-OA-0006 · 2025 · [Predicting YouTube Video Popularity Using Machine Learning: A Comprehensive Analysis of Engagement Metrics](https://doi.org/10.1109/gem66882.2025.11155646)

34.129 video sau làm sạch, nguồn ban đầu gồm 370 kênh. So sánh 7 mô hình phân loại độ phổ biến, có XGBoost.

**Đối chiếu** — Ngưỡng nhãn và thời điểm đo views trung bình.

### VTD-OA-0005 · 2022 · [Prediction of YouTube View Count using Supervised and Ensemble Machine Learning Techniques](https://doi.org/10.1109/icacrs55517.2022.10029277)

Kaggle, 5 quốc gia. So sánh 5 mô hình hồi quy views, gồm Random Forest và XGBoost.

**Đối chiếu** — Có lặp video giữa các tập theo ngày hoặc quốc gia không?

### VTD-OA-0009 · 2026 · [A Comparative Study of Machine Learning and Ensemble Methods for YouTube Video Popularity Prediction](https://doi.org/10.1109/aide69088.2026.11544851)

Khoảng 15.000 video phổ biến nhiều nước. So sánh hồi quy và stacking, báo MSE và R², có kết quả trên tập test.

**Đối chiếu** — Cách định nghĩa độ phổ biến và cách chọn mẫu.

### VTD-OA-0002 · 2021 · [Optimizing Prediction of YouTube Video Popularity Using XGBoost](https://doi.org/10.3390/electronics10232962)

XGBoost phân loại độ phổ biến, tinh chỉnh tham số và kiểm định chéo. Có accuracy và precision.

**Đối chiếu** — Nhãn theo kênh hay toàn bộ mẫu? Có đánh giá tách khỏi bước chọn tham số?

### VTD-OA-0023 · 2026 · [Machine Learning-Based Prediction of Video Views and Engagement Analysis on YouTube Channels](https://doi.org/10.1109/icera72709.2026.11666734)

Random Forest dự đoán views trên kênh Pepep Andromeda. Chia 80/20, báo MAE, MSE, RMSE và R².

**Đối chiếu** — Số video độc lập và mốc đo CTR, watch time.

### VTD-OA-0037 · 2026 · [View accumulation for Chinese short-form dramas on YouTube: channel scale, format, and timing in a cross-border platform context](https://doi.org/10.3389/fhumd.2026.1814966)

895 video phim ngắn Trung Quốc trên YouTube. Hồi quy tuyến tính, MLP và Random Forest dự báo views tích lũy, có R² trên tập test.

**Đối chiếu** — Thời gian tích lũy và sự giao nhau giữa kênh train/test.

### VTD-OA-0021 · 2025 · [Quantifying the Dominant Role of Channel Audience in Predicting YouTube Success with Machine Learning](https://doi.org/10.63913/jds.v1i4.10)

100 video âm nhạc hàng đầu năm 2025. Hồi quy tuyến tính và Random Forest dự báo views. Báo R², RMSE và OOB.

**Đối chiếu** — Cách kiểm tra ngoài mẫu và thời điểm đo lượng người theo dõi.

### VTD-OA-0003 · 2026 · [YouTube Video Performance Prediction System Using Machine Learning and YouTube Data API](https://doi.org/10.32628/ijsrst26133226)

YouTube Data API và lịch sử video để dự báo KPI 7 ngày đầu bằng Random Forest và XGBoost. Nêu MAE, RMSE, MAPE và R².

**Đối chiếu** — Phân biệt kế hoạch đánh giá với kết quả thực nghiệm riêng cho views.

### VTD-OA-0019 · 2023 · [Honey Badger Algorithm with Voting Ensemble Based Computational Linguistics Enabled YouTube Video Popularity Prediction](https://doi.org/10.1109/iiceta57613.2023.10351441)

Bỏ phiếu giữa logistic regression, Naive Bayes và SVM để phân loại độ phổ biến. Honey Badger tối ưu tham số.

**Đối chiếu** — Cỡ mẫu, nhãn, metric và tập kiểm tra độc lập.

### VTD-OA-0025 · 2024 · [Popularity Prediction of Sinhala YouTube Videos](https://doi.org/10.1109/icitr64794.2024.10857802)

Nêu mục tiêu dự báo độ phổ biến video tiếng Sinhala và tổng quan các yếu tố thời gian, tương tác.

**Đối chiếu** — Chưa rõ mô hình, dữ liệu và kết quả riêng của nghiên cứu.

### VTD-OA-0034 · 2026 · [Predictive Analysis and Optimization of YouTube Channel Growth Using Supervised Machine Learning Techniques](https://doi.org/10.56975/ijnrd.v11i7.327322)

YouTube API, cây quyết định, Random Forest và KNN dự báo tăng trưởng kênh, gồm subscriber và hiệu quả lượt xem.

**Đối chiếu** — Có đánh giá dự báo views riêng trên tập giữ lại không?

### VTD-OA-0008 · 2021 · [Data-Driven Intelligent Application for Youtube Video Popularity Analysis using Machine Learning and Statistics](https://doi.org/10.5121/csit.2021.110807)

Ứng dụng dùng YouTube Trending và SVM gợi ý chủ đề cho người sáng tạo. Nhắc đến accuracy.

**Đối chiếu** — Nhãn dự đoán là chủ đề trending hay độ phổ biến từng video?

### VTD-OA-0010 · 2026 · [Predicting YouTube Advertisement Views Through Machine Learning](https://doi.org/10.1201/9781003743767-39)

Dự báo lượt xem quảng cáo trên 15.000 video bằng 5 mô hình gồm ANN, dùng metadata, tương tác và cảm xúc bình luận.

**Đối chiếu** — Đối chiếu định nghĩa ad views và views của video với IC-P.

### VTD-OA-0011 · 2024 · [A tale of machine learning based YouTube ad view prediction: analysis and interpretation](https://doi.org/10.1049/icp.2024.0947)

Khoảng 15.000 video Kaggle. So sánh 5 mô hình dự báo ad views, dùng views làm đầu vào. Nhắc accuracy và MAE.

**Đối chiếu** — Phân biệt biến đầu vào và nhãn lượt xem quảng cáo.

## Đợt 2

### VTD-OA-0001 · 2026 · [Statistical Analysis on the Correlation between YouTube Video Title Length and Viewership](https://doi.org/10.5281/zenodo.18454192)

Video trending toàn cầu. Kiểm định Kruskal–Wallis, TabPFN và CatBoost phân tích vai trò độ dài tiêu đề đối với lượt xem.

**Đối chiếu** — Có đo dự báo ngoài mẫu hay chỉ xếp tầm quan trọng biến?

### VTD-OA-0004 · 2023 · [YOUTUBE COMMENT ANALYSIS USING MACHINE LEARNING](https://doi.org/10.36713/epra14774)

Phân tích bình luận tích cực, tiêu cực và trung tính. Có nhắc BERT.

**Đối chiếu** — Xác định đơn vị dự đoán là bình luận hay video.

### VTD-OA-0012 · 2026 · [YouTube Video Metadata](https://doi.org/10.17632/4gf2nhbr9d)

Bộ metadata YouTube công khai dạng CSV đã xử lý thiếu và trùng.

**Đối chiếu** — Tìm nghiên cứu đi kèm có đánh giá mô hình và nơi công bố.

### VTD-OA-0014 · 2021 · [Classifying YouTube Comments Based on Sentiment and Type of Sentence](https://doi.org/10.48550/arxiv.2111.01908)

Phân loại cảm xúc và loại câu của bình luận bằng ML. Dùng kiểm định chéo và F1.

**Đối chiếu** — F1 đo nhãn nào? Có dự báo cấp video không?

### VTD-OA-0016 · 2025 · [YouTube Text Sentiment Analysis](https://doi.org/10.22214/ijraset.2025.71730)

Phân loại cảm xúc bằng NLP, kết hợp transcript và thống kê tương tác. Báo accuracy phân loại cảm xúc.

**Đối chiếu** — Views dùng để mô tả hay làm biến đích?

### VTD-OA-0017 · 2025 · [Promoting Health Literacy With Human-in-the-Loop Video Understandability Classification of YouTube Videos: Development and Evaluation Study](https://doi.org/10.2196/56080)

Phân loại mức dễ hiểu của video sức khỏe. Chuyên gia so sánh kết quả xếp hạng với YouTube.

**Đối chiếu** — Đối chiếu nhãn dễ hiểu và mục tiêu xếp hạng với IC-P, EC-O(1).

### VTD-OA-0018 · 2024 · [An Assessment of YouTube Educational Video Quality Through Machine Learning](https://doi.org/10.47611/jsrhs.v13i1.6107)

Đánh giá video giáo dục bằng ML theo RACED gồm độ phù hợp, chính xác, rõ ràng, tương tác và chiều sâu.

**Đối chiếu** — Tương tác là thành phần điểm chất lượng hay đích dự báo riêng?

### VTD-OA-0024 · 2025 · [Harnessing Machine Learning to Decode YouTube Subscriber Dynamics: Regression Predictive Models and Correlations](https://doi.org/10.57152/malcom.v5i3.2084)

Hồi quy tuyến tính, mạng nơ-ron và quá trình Gaussian dự báo số người đăng ký. Có phân tích tương quan theo chủ đề.

**Đối chiếu** — Có dự báo riêng về lượt xem video không?

### VTD-OA-0027 · 2023 · [Classifying YouTube Videos Based on Their Quality: A Comparative Study of Seven Machine Learning Algorithms](https://doi.org/10.1109/iciis58898.2023.10253580)

So sánh 7 thuật toán phân loại chất lượng video với metadata, views và tương tác. Có accuracy trên tập test.

**Đối chiếu** — Kiểm tra định nghĩa chất lượng và vai trò của views.

### VTD-OA-0028 · 2025 · [Sentimental Analysis on YouTube Video Platform](https://doi.org/10.5220/0013874400004919)

Dùng dữ liệu lượt xem, thích, bình luận và thời gian xem để mô hình hóa thành công và tương tác bằng hồi quy, phân loại.

**Đối chiếu** — Xác minh nhãn, cỡ mẫu và metric trên test.

### VTD-OA-0029 · 2026 · [A Systematic Literature Review of Machine Learning Methods for Youtube Popularity Prediction](https://doi.org/10.1109/icetes68504.2026.11518668)

Tổng quan hệ thống về ML dự đoán popularity YouTube, nêu thiên lệch dữ liệu và sự thay đổi phân phối theo thời gian.

**Đối chiếu** — Phân biệt thử nghiệm của tác giả và kết quả trích từ bài khác.

### VTD-OA-0030 · 2018 · [YouTube science channel video presenters and comments: female friendly or vestiges of sexism?](https://doi.org/10.1108/ajim-09-2017-0204)

Phân tích người dẫn video khoa học và bình luận theo giới, lưu ý thiên lệch mẫu người bình luận.

**Đối chiếu** — Kiểm tra có mô hình dự đoán lượt xem riêng không.

### VTD-OA-0033 · 2026 · [Learning the Algorithm: YouTube Creator Discourse Dataset](https://doi.org/10.5281/zenodo.20482139)

Corpus transcript về diễn ngôn của nhà sáng tạo. Dùng tương đồng ngữ nghĩa với câu mẫu để phân loại.

**Đối chiếu** — Xác định loại ấn phẩm và nhãn được đánh giá.

### VTD-OA-0038 · 2024 · [An automated approach to health misinformation monitoring on YouTube](https://doi.org/10.1093/eurpub/ckae144.551)

Quy trình theo dõi thông tin sai lệch sức khỏe trên YouTube. Phân loại tự động được nêu là hướng tiếp theo.

**Đối chiếu** — Tách phần thực nghiệm đã làm khỏi đề xuất, đối chiếu EC-O(2).

### VTD-OA-0041 · 2026 · [Engagement Trends in Online Vaccine Content: Longitudinal YouTube Study](https://doi.org/10.2196/88519)

Theo dõi video vaccine theo thời gian, so sánh tương tác và cấu trúc thảo luận giữa nhóm quan điểm.

**Đối chiếu** — Có đánh giá khả năng dự đoán tương lai hay chỉ so sánh nhóm?

## Đợt 3

### VTD-OA-0044 · 2021 · [Assessing the popularity of youtube videos using publicly available metadata.](https://openalex.org/W7248123451)

Dữ liệu YouTube API. Phân cụm k-means, mạng tự tổ chức và phân loại popularity bằng SVM, Random Forest, hồi quy logistic đa lớp.

**Đối chiếu** — Xác minh loại ấn phẩm theo IC-T và cách tách tập kiểm tra.

### VTD-OA-0045 · 2019 · [Analysis of the dentistry-related contents uploaded on YouTube Korea](https://doi.org/10.22974/jkda.2019.57.12.001)

Phân nhóm video nha khoa Hàn Quốc theo nội dung, tài khoản và đối tượng, so sánh views.

**Đối chiếu** — Phân biệt so sánh nhóm với dự báo ngoài mẫu.

### VTD-OA-0046 · 2020 · [Quality of information on YouTube about artificial intelligence in dental radiology](https://doi.org/10.1002/jdd.12362)

Đánh giá thông tin về AI trong X-quang nha khoa bằng DISCERN, có ICC giữa người chấm.

**Đối chiếu** — AI là chủ đề hay mô hình dự báo? ICC đo độ nhất quán người chấm.

### VTD-OA-0048 · 2024 · [Analysis of YouTube-Based Therapeutic Content for Children with Cerebral Palsy](https://doi.org/10.3390/children11070814)

Đánh giá video trị liệu bại não và tương quan giữa độ phổ biến với chất lượng.

**Đối chiếu** — Có dự báo popularity bằng dữ liệu chưa dùng khi huấn luyện không?

### VTD-OA-0049 · 2022 · [Exercise interventions in migraine patients: a YouTube content analysis study based on grades of recommendation](https://doi.org/10.7717/peerj.14150)

90 video bài tập migraine. Phân tích tương quan lượt xem với mức khuyến nghị lâm sàng.

**Đối chiếu** — Kiểm tra hướng quan hệ và biến đích.

### VTD-OA-0050 · 2021 · [The Reliability and Quality of YouTube Videos as a Source of Public Health Information Regarding COVID-19 Vaccination: Cross-sectional Study](https://doi.org/10.2196/29942)

Đánh giá chất lượng và độ tin cậy thông tin tiêm chủng COVID-19 trên YouTube.

**Đối chiếu** — Xác định thang chấm và vai trò của views.

### VTD-OA-0051 · 2021 · [Quality Analysis of YouTube Videos Presenting Pelvic Floor Exercises after Prostatectomy Surgery](https://doi.org/10.3390/jpm11090920)

Video bài tập sàn chậu sau phẫu thuật. DISCERN, GQS và ICC đánh giá chất lượng và độ đồng thuận.

**Đối chiếu** — Tách chỉ số chất lượng khỏi metric thử nghiệm dự báo.

### VTD-OA-0054 · 2018 · [A Descriptive Analysis of the Most Viewed YouTube Videos Related to Depression](https://doi.org/10.7916/d86m4k9p)

Phân tích mô tả nội dung 394 video trầm cảm được xem nhiều, tổng hợp lượt xem và chủ đề.

**Đối chiếu** — Views là điều kiện lấy mẫu hay nhãn dự báo?

### VTD-OA-0056 · 2024 · [Assessing inclusion and representativeness on digital platforms for health education: Evidence from YouTube](https://doi.org/10.1016/j.jbi.2024.104669)

Phân tích tính đại diện trong giáo dục sức khỏe qua nhận dạng giọng nói và khuôn mặt. Báo accuracy và AUC.

**Đối chiếu** — Xác định nhãn nhân khẩu học và vai trò của xếp hạng.

### VTD-OA-0058 · 2024 · [Decoding YouTube Video Reviews: Uncovering The Factors That Determine Video Review Helpfulness](https://doi.org/10.28945/5266)

Khảo sát trực tuyến 361 người dùng về tính hữu ích của video review. ML được đề xuất cho nghiên cứu sau.

**Đối chiếu** — Đơn vị quan sát và biến đích thực nghiệm là gì?

### VTD-OA-0059 · 2026 · [YOUTUBE CHANNEL CONTENT PERFORMANCE ANALYTICS AND AUDIENCE ENGAGEMENT FACTOR ANALYSIS USING PYTHON](https://openalex.org/W7217976161)

Phân tích lịch sử kênh bằng Python với lượt xem, tương tác và tỷ lệ chuyển đổi subscriber.

**Đối chiếu** — Xác minh có dự báo views, mô hình cụ thể và metric test.

### VTD-OA-0063 · 2026 · [Computational analysis of the Pusa Samachar YouTube channel using audience engagement and sentiment analysis](https://doi.org/10.1038/s41598-026-68069-6)

Phân tích tương tác, sắc thái và chủ đề trên kênh nông nghiệp Pusa Samachar.

**Đối chiếu** — Có dự báo video mới hay phân loại phản hồi?

### VTD-OA-0064 · 2022 · [The usefulness, reliability, and quality of YouTube video clips on congenital muscular torticollis: A STROBE compliant study](https://doi.org/10.1097/md.0000000000030502)

Hai bác sĩ đánh giá 47 video về vẹo cổ cơ bẩm sinh, phân biệt hữu ích và gây hiểu nhầm.

**Đối chiếu** — Kiểm tra nhãn và vai trò lượt xem.

### VTD-OA-0065 · 2026 · [YTClickbait21K: Human-Annotated Multimodal Dataset for YouTube Clickbait Detection Across Diverse Channels and Content Categories](https://doi.org/10.6084/m9.figshare.31891576)

YTClickbait21K chứa metadata đa phương thức với nhãn clickbait thủ công.

**Đối chiếu** — Kiểm tra bài công bố đi kèm và mục tiêu phân loại.

### VTD-OA-0066 · 2025 · [Assessment of the Educational Value and Technical Competence of Surgical Incision Repair Videos Shared on YouTube](https://doi.org/10.4274/eajem.galenos.2025.02222)

Đánh giá kỹ thuật khâu vết mổ qua DISCERN, OSATS và JAMA, có phân tích tương quan.

**Đối chiếu** — Các điểm này đo kỹ năng hay kết quả dự báo lượt xem?

## Đợt 4

### VTD-OA-0067 · 2026 · [Neonatal Fever as a Digital Emergency: A Clinical Safety Audit of Turkish-Language YouTube Health Information](https://doi.org/10.20515/otd.1971695)

Kiểm định video tiếng Thổ Nhĩ Kỳ về sốt sơ sinh bằng CRAAP và NFSQS, phân tích tương quan.

**Đối chiếu** — Kiểm tra biến đích và bằng chứng đánh giá ngoài mẫu.

### VTD-OA-0068 · 2026 · [Systematic analysis of the scientific quality, reliability, and educational value of Vaginal Natural Orifice Transluminal Endoscopic Surgery videos on YouTube](https://doi.org/10.1590/1806-9282.20260628)

Video phẫu thuật vNOTES. So sánh nhóm, tương quan Spearman, hồi quy tuyến tính đa biến và ICC.

**Đối chiếu** — Biến phụ thuộc là chất lượng hay popularity?

### VTD-OA-0069 · 2022 · [The Accessibility of YouTube Fitness Videos for Individuals Who Are Disabled Before and During the COVID-19 Pandemic: Preliminary Application of a Text Analytics Approach](https://doi.org/10.2196/34176)

Phân tích văn bản về khả năng tiếp cận video thể dục cho người khuyết tật, so sánh 2019 và 2020.

**Đối chiếu** — Kiểm tra liệu có đánh giá dự báo views theo thời gian.

### VTD-OA-0070 · 2024 · [Medical Misinformation and Quality of Public Video Content on Cannabis for Chronic Pain Management: A Cross-Sectional Analysis of the YouTube Platform](https://doi.org/10.2147/jpr.s479200)

Phân loại thông tin về cần sa điều trị đau mạn tính theo tính hữu ích và sai lệch.

**Đối chiếu** — Xem cách gắn nhãn nội dung và đối chiếu EC-O(2).

### VTD-OA-0071 · 2026 · [Quality, reliability, and educational value of youtube videos on pediatric anesthesia: a cross-sectional study using quantile regression forest analysis](https://doi.org/10.1186/s12871-026-04428-0)

Video gây mê nhi khoa. Phân tích chất lượng, độ tin cậy và popularity, có rừng hồi quy phân vị và GQS.

**Đối chiếu** — Kiểm tra chiều dự báo của mô hình và cách đánh giá.

### VTD-OA-0073 · 2024 · [The use of recommendation algorithms in the youtube application in deep learning-based analysis of relevant content searches](https://openalex.org/W7220745707)

Thảo luận thuật toán đề xuất YouTube, hành vi người dùng và tìm nội dung liên quan bằng học sâu.

**Đối chiếu** — Xác định bài toán xếp hạng theo EC-O(1) và thực nghiệm cụ thể.

### VTD-OA-0074 · 2020 · [An Analysis of Scientific Production in Big Data Knowledge Domain on Google Books, YouTube and IEEE Explore® Digital Library](https://doi.org/10.1145/3416921.3416936)

Phân tích sản lượng sách, video và bài báo Big Data trên Google Books, YouTube và IEEE Xplore.

**Đối chiếu** — Đơn vị phân tích là số ấn phẩm hay lượt xem video?

### VTD-OA-0075 · 2025 · [Evaluation of YouTube Videos via DISCERN, GQS, JAMA, and VIQI Tools: Traditional Complementary Feeding (TFC) vs Baby-Led Weaning (BLW) in Infants](https://doi.org/10.21763/tjfmpc.1587866)

Chấm chất lượng video hai phương pháp ăn dặm theo DISCERN, GQS, JAMA và VIQI.

**Đối chiếu** — Xác định mục tiêu phân tích và vai trò của lượt xem.

### VTD-OA-0078 · 2024 · [Maximizing video popularity prediction: A holistic approach utilizing metadata and thumbnail analysis](https://doi.org/10.1063/5.0209439)

Kết hợp metadata và thumbnail để dự đoán độ phổ biến. So sánh accuracy của Gradient Boosting và Random Forest theo nhóm đặc trưng.

**Đối chiếu** — Kiểm tra ngưỡng nhãn và chia tập theo kênh.

### VTD-OA-0079 · 2025 · [Predictive Modeling of Social Media Data Using Machine Learning Techniques](https://doi.org/10.1109/icmlas64557.2025.10968630)

Dùng tiêu đề, mô tả, thẻ và tương tác YouTube để dự báo xu hướng và engagement. Có chia train/test.

**Đối chiếu** — Cần xác định nhãn và metric riêng cho views.

### VTD-OA-0080 · 2026 · [Predicting Video Comment Counts Using a Hybrid Statistical and Machine-Learning Framework](https://doi.org/10.5281/zenodo.22749707)

Hồi quy nhị thức âm kết hợp ML dạng cây để dự đoán số bình luận. Views là biến giải thích mạnh.

**Đối chiếu** — Xem có mô hình đảo chiều dự đoán views không.

### VTD-OA-0081 · 2025 · [Predicting the Next Trending Hussaini Poems: A Machine Learning Approach Based on Textual and Engagement Features](https://doi.org/10.70645/3078-3437.1049)

270 video thơ Hussaini. Mã hóa tiêu đề bằng TF-IDF, kết hợp tương tác, so sánh accuracy các mô hình gồm Random Forest.

**Đối chiếu** — Kiểm tra định nghĩa trending và thời điểm ghi nhận views.

### VTD-OA-0082 · 2022 · [Machine learning assisted DASH video QoE inference through network QoS features in 4G and 5G scenarios](https://doi.org/10.47749/t/unicamp.2022.1258611)

Dùng chỉ số mạng 4G/5G để dự đoán gián đoạn phát video YouTube và QoE.

**Đối chiếu** — Đối chiếu mục tiêu tối ưu truyền phát với EC-O(3).

### VTD-OA-0083 · 2025 · [Did the Covid-19 Pandemic Affect the Viewer Profile for TV Dental News?](https://doi.org/10.5539/jel.v15n1p332)

Nghiên cứu cắt ngang so sánh lượt xem TV Dental News trong ba giai đoạn dịch COVID-19.

**Đối chiếu** — Phân biệt mô tả lịch sử với dự báo.

### VTD-OA-0084 · 2026 · [Characterizing language accessibility and audience engagement in patient education videos on CT-guided biopsy: An API-driven cross-sectional analysis](https://doi.org/10.1016/j.rcro.2026.100623)

225 video sinh thiết dưới CT, 180 có phụ đề. Phân tích tương quan độ khó đọc và lượt xem.

**Đối chiếu** — Kiểm tra mô hình dự báo và tập kiểm tra độc lập.

## Đợt 5

### VTD-OA-0085 · 2025 · [A Framework to Predict the Quality of a Video for Popularity on Social Media](https://doi.org/10.1002/eng2.70250)

PAK VIDEOS 2021–2023 ghép metadata và cảm xúc bình luận. So sánh accuracy của RF, SGDC, Gradient Boosting và XGBoost.

**Đối chiếu** — Kiểm tra nhãn popularity, mốc thu bình luận và cách tách tập.

### VTD-OA-0087 · 2026 · [Dataset](https://doi.org/10.5281/zenodo.20833108)

Metadata kênh TRT Haber và Halk TV năm 2025 gồm thời điểm đăng, định dạng, tương tác và phân loại khủng hoảng.

**Đối chiếu** — Xác minh bài công bố và thử nghiệm ML đi kèm.

### VTD-OA-0089 · 2025 · [Digital echoes : Transnational relations in the public eye,decoded through online comments](https://openalex.org/W7131198810)

Phân tích bình luận quan hệ Mỹ và Saudi Arabia bằng transformer.

**Đối chiếu** — Xác định đơn vị dự báo và độ dài bản công bố.

### VTD-OA-0090 · 2017 · [Detection, estimation and control in online social media](https://doi.org/10.14288/1.0361160)

Luận văn về mạng xã hội có phần phân tích độ nhạy, ML và popularity kênh YouTube. Một phần khác dùng Periscope.

**Đối chiếu** — Tìm bản hội nghị hoặc tạp chí tương ứng và tách kết quả từng nền tảng.

### VTD-OA-0091 · 2026 · [The Quality of Evidence of and Engagement With Video Medical Claims](https://doi.org/10.1001/jamanetworkopen.2025.52106)

309 video ung thư và tiểu đường. Phân hạng bằng chứng y khoa và tương quan với views.

**Đối chiếu** — Biến đích là chất lượng bằng chứng hay lượt xem?

### VTD-OA-0092 · 2020 · [A CASE – BASED LEARNING APPROACH IN BIG DATA KNOWLEDGE DOMAIN. EXPERIMENTAL LABORATORY SESSION IN DATA ANALYSIS AND APPLICATION PROGRAMMING INTERFACE](https://doi.org/10.21125/edulearn.2020.1817)

Nghiên cứu tình huống dùng API để thu thập và phân tích sản lượng khoa học trong lĩnh vực Big Data.

**Đối chiếu** — Kiểm tra thực nghiệm dự báo cấp video và phân biệt với 0074.

### VTD-OA-0007 · 2023 · [Ensemble Learning based Efficient Spam Detection of YouTube Comments](https://doi.org/10.1109/icast59062.2023.10454921)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://www.researchgate.net/publication/378842159_Ensemble_Learning_based_Efficient_Spam_Detection_of_YouTube_Comments) — Phát hiện spam bình luận YouTube bằng ensemble.

**Đối chiếu** — Kiểm tra nhãn ở cấp bình luận và dữ liệu test.

### VTD-OA-0013 · 2025 · [Enhanced YouTube channels interaction based latent Dirichlet allocation on YouTube feedback](https://doi.org/10.1063/5.0260312)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Mô hình LDA và phản hồi trên kênh YouTube.

**Đối chiếu** — Kiểm tra đầu ra là chủ đề hay dự báo views.

### VTD-OA-0015 · 2021 · [Youtube Trending Videos: Boosting Machine Learning Results Using Exploratory Data Analysis](https://doi.org/10.1093/comjnl/bxab142)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://oup.silverchair-cdn.com/article-minimal/6404045) — Phân tích chuỗi thời gian video trending và sự chú ý của khán giả.

**Đối chiếu** — Xác minh nhãn và cách chia theo thời gian. Phân biệt năm online 2021 và số báo 2023.

### VTD-OA-0020 · 2023 · [YouTube Comment Analysis Using Lexicon Based Techniques](https://doi.org/10.1007/978-3-031-28975-0_7)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://eudl.eu/doi/10.1007/978-3-031-28975-0_7) — Dùng từ điển phân loại bình luận và hiển thị sắc thái phản hồi cho nhà sáng tạo.

**Đối chiếu** — Xem có dự đoán hiệu quả video độc lập không.

### VTD-OA-0022 · 2020 · [Early viewers or followers: a mathematical model for YouTube viewers’ categorization](https://doi.org/10.1108/k-03-2020-0128)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://www.sciencedirect.com/org/science/article/pii/S0368492X20000997) — Mô hình toán học dự báo độ phổ biến tương lai từ lượt xem video YouTube.

**Đối chiếu** — Kiểm tra có huấn luyện có giám sát trên nhiều video và test ngoài mẫu không.

### VTD-OA-0026 · 2026 · [AI in Media Advertising: Systemic Effects on Production, Innovation, Competition, Distribution, Technology, ROI, and Audience Viewership](https://doi.org/10.1007/978-3-032-28082-4_14)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://ideas.repec.org/h/spr/sprchp/978-3-032-28082-4_14.html) — Chương sách thảo luận AI trong hệ thống quảng cáo truyền thông.

**Đối chiếu** — Xác minh loại ấn phẩm và thực nghiệm riêng trên YouTube.

### VTD-OA-0031 · 2025 · [An Exploratory Study on Pool Extraction of Calligraphy Social Media Content Feature Classification Criteria: Delphi Analysis Focused on YouTube Videos](https://doi.org/10.21740/jas.2025.11.30.2.65)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://scholarworks.gnu.ac.kr/item/a4a6b0ce-e2b4-4612-8f8f-c9abaeea4a07) — Ba vòng Delphi với người sáng tạo và chuyên gia dữ liệu để xây dựng tiêu chí nội dung thư pháp.

**Đối chiếu** — Kiểm tra loại mô hình và đầu ra.

### VTD-OA-0032 · 2023 · [Trending or not? Predictive analysis for youtube videos](https://doi.org/10.1007/s13198-023-02034-8)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://ideas.repec.org/a/spr/ijsaem/v15y2024i4d10.1007_s13198-023-02034-8.html) — Dự đoán video có lên trending bằng SVM, hồi quy logistic và cây quyết định. So sánh accuracy và precision.

**Đối chiếu** — Đối chiếu nhãn trending với IC-P và cách chia mẫu.

### VTD-OA-0035 · 2020 · [Analysis of the quality, reliability, and popularity of information on strabismus on YouTube](https://doi.org/10.1080/09273972.2020.1836002)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://pubmed.ncbi.nlm.nih.gov/33074741/) — Đánh giá chất lượng thông tin về lác mắt qua DISCERN, JAMA và GQS.

**Đối chiếu** — Kiểm tra vai trò của độ phổ biến trong mô hình.

## Đợt 6

### VTD-OA-0036 · 2022 · [Visual Attributes of Thumbnails in Predicting Top YouTube Brand Channels: A Machine Learning Approach](https://doi.org/10.1109/bigdata55660.2022.10020875)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://www.researchgate.net/publication/367454921_Visual_Attributes_of_Thumbnails_in_Predicting_Top_YouTube_Brand_Channels_A_Machine_Learning_Approach) — Mô hình dự báo lượt xem kênh thương hiệu từ thumbnail, thông tin thương hiệu và quy mô kênh.

**Đối chiếu** — Xác minh cấp dự đoán, thuật toán và dữ liệu test.

### VTD-OA-0039 · 2022 · [Predicting Popularity of YouTube videos using Viewer Engagement Features](https://doi.org/10.1109/confluence52989.2022.9734220)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Dự báo độ phổ biến video YouTube từ đặc trưng tương tác.

**Đối chiếu** — Ưu tiên tìm bản đầy đủ để kiểm tra thời điểm đo tương tác, nhãn và đánh giá.

### VTD-OA-0042 · 2025 · [Evaluating the accuracy and quality of YouTube videos on corneal cross-linking](https://doi.org/10.1080/08164622.2025.2486701)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://pubmed.ncbi.nlm.nih.gov/40258779/) — Đánh giá chất lượng và độ tin cậy của video điều trị giác mạc bằng cross-linking.

**Đối chiếu** — Xác định lượt xem có phải nhãn dự báo.

### VTD-OA-0043 · 2024 · [Predicting the Popularity of YouTube Videos: A Data-Driven Approach](https://doi.org/10.1007/978-3-031-47508-5_48)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://research.manchester.ac.uk/en/publications/predicting-the-popularity-of-youtube-videos-a-data-driven-approac/) — Dự báo độ phổ biến video YouTube, có đề cập hồi quy, tương tác và chuỗi thời gian.

**Đối chiếu** — Kiểm tra mốc dự báo, tập test và baseline.

### VTD-OA-0047 · 2025 · [The Quality and Reliability Analysis of YouTube Videos About Insulin Administration](https://doi.org/10.1111/ijn.70015)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://onlinelibrary.wiley.com/doi/10.1111/ijn.70015) — Đánh giá video tiếng Thổ Nhĩ Kỳ về sử dụng insulin.

**Đối chiếu** — Xem ngôn ngữ bài viết riêng với ngôn ngữ video và kiểm tra biến đích.

### VTD-OA-0052 · 2026 · [Quantum-Enhanced Emotion Aware YouTube Recommender System for Child Safety](https://doi.org/10.1007/978-3-032-30957-0_27)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://backend.eurekamag.com/research/111/740/111740073.php) — Phân loại cảm xúc bằng mô hình lai lượng tử và cổ điển để đề xuất nội dung an toàn cho trẻ.

**Đối chiếu** — Đối chiếu bài toán đề xuất với EC-O(1).

### VTD-OA-0053 · 2025 · [Evaluating YouTube videos on oral potentially malignant disorders and oral cancer](https://doi.org/10.1016/j.oooo.2025.10.017)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://www.oooojournal.net/article/S2212-4403%2825%2901277-5/abstract) — Đánh giá chất lượng thông tin về ung thư miệng và tổn thương có nguy cơ ác tính.

**Đối chiếu** — Kiểm tra biến đích và cách đánh giá.

### VTD-OA-0055 · 2025 · [Instant versus Sustained Diffusion of YouTube Videos: A Multimodal Analysis of Content Characteristics](https://doi.org/10.2139/ssrn.5492026)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5492026) — Mô hình Bass trên một triệu video, dùng k-means phân nhóm lan truyền nhanh và kéo dài.

**Đối chiếu** — Tìm bản xuất bản chính thức của bản SSRN và xác minh mô hình giám sát riêng.

### VTD-OA-0057 · 2025 · [Bridging Attention Spans: The Role of YouTube Shorts in Driving Engagement for Long-Form Educational Content](https://doi.org/10.1109/mipro65660.2025.11131936)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://ieeexplore.ieee.org/abstract/document/11131936/authors) — Nghiên cứu một kênh giáo dục dùng Shorts để thu hút người xem bài giảng dài.

**Đối chiếu** — Kiểm tra có dự báo ngoài mẫu hay chỉ so sánh tương tác.

### VTD-OA-0060 · 2026 · [Digital health misinformation in low back pain youtube content: a cross-sectional analysis using the digital harm score](https://doi.org/10.1007/s00586-026-10533-y)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://pubmed.ncbi.nlm.nih.gov/43130821/) — Dùng Digital Harm Score đối chiếu video đau lưng với hướng dẫn lâm sàng.

**Đối chiếu** — Kiểm tra nhãn sai lệch thông tin theo EC-O(2).

### VTD-OA-0061 · 2026 · [A High-Frequency Snapshot Dataset and Benchmark for Early Prediction of YouTube Shorts Virality](https://doi.org/10.1007/978-981-92-8104-6_43)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Bộ dữ liệu nhiều thời điểm và benchmark dự đoán sớm độ lan truyền Shorts.

**Đối chiếu** — Ưu tiên xác minh cửa sổ quan sát, nhãn virality và chia tập theo kênh.

### VTD-OA-0062 · 2026 · [Quantifying digital health misinformation in knee osteoarthritis: A cross-sectional analysis of YouTube content](https://doi.org/10.1016/j.jcot.2026.103447)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://www.sciencedirect.com/science/article/pii/S0976566226001141) — Nghiên cứu cắt ngang xây dựng Digital Harm Score 0–10 cho nội dung thoái hóa khớp gối.

**Đối chiếu** — Kiểm tra mục tiêu đo rủi ro và EC-O(2).

### VTD-OA-0072 · 2026 · [Choosing the Song Still Matters: Human Song Selection and Video Engagement in an AI-Saturated Music Ecosystem on YouTube](https://doi.org/10.2139/ssrn.7365626)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7365626) — YouTube API, 755 video âm nhạc. Xem quan hệ giữa lựa chọn bài hát và tương tác.

**Đối chiếu** — Xác minh bản công bố ngoài SSRN và phân biệt tương quan với dự báo.

### VTD-OA-0076 · 2020 · [View Count of Online Videos Prediction Using Clustering View Count Patterns with Multivariate Linear Model](https://doi.org/10.1145/3411174.3411186)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://studio.eurekamag.com/research/101/127/101127189.php) — Phân cụm quỹ đạo lượt xem và dùng mô hình tuyến tính đa biến để dự báo views YouTube.

**Đối chiếu** — Xác định phần dữ liệu dùng khi dự báo và phép kiểm tra ngoài mẫu.

### VTD-OA-0077 · 2018 · [Empirical Analysis of Supervised Machine Learning Techniques for Cyberbullying Detection](https://doi.org/10.1007/978-981-13-2354-6_24)

**Thiếu abstract trong CSV** · [Trích đoạn công khai](https://scispace.com/papers/empirical-analysis-of-supervised-machine-learning-techniques-2wje5zor9x) — Phát hiện bắt nạt trực tuyến bằng ML có giám sát. Nguồn thứ cấp nhắc Random Forest và k-NN.

**Đối chiếu** — Xác minh nền tảng dữ liệu và nhãn gốc trước khi áp dụng IC/EC.

## Đợt 7

### VTD-OA-0086 · 2020 · [CHARACTERIZATION OF UNPLANNED HOSPITAL VISITS AFTER EGD AND COLONOSCOPY IN MARYLAND](https://doi.org/10.1016/s0016-5085(20)33762-8)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Tiêu đề đề cập lượt đến viện ngoài kế hoạch sau nội soi tại Maryland.

**Đối chiếu** — Đối chiếu DOI và metadata gốc vì chưa rõ quan hệ với truy vấn YouTube.

### VTD-OA-0088 · 2022 · [A Survey of Metadata Retrieval through Sentiment Analysis](https://doi.org/10.1109/spices52834.2022.9774234)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Khảo sát truy xuất metadata qua phân tích cảm xúc.

**Đối chiếu** — Kiểm tra có thí nghiệm gốc và đích dự đoán video hay không.

### VTD-OA-0093 · 2025 · [Queer TV Asia: emerging studies of queer TV in a globalising Asia Introduction](https://doi.org/10.1093/screen/hjaf005)

**Chỉ dựa trên tiêu đề · thiếu abstract.** Bài giới thiệu về nghiên cứu truyền hình queer ở châu Á.

**Đối chiếu** — Kiểm tra loại bài, dữ liệu và quan hệ với truy vấn YouTube.
