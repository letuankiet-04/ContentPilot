# Research Proposal — BẢN NHÁP v0.6

> Bản nháp v0.6 (29/12/2026), cập nhật sau mini-pilot 10 kênh. Các ô *[chờ …]* do nhóm/GVHD chốt. Người phụ trách từng mục ghi ở đầu mục; PL ghép và nộp.

**Tên đề tài (dự kiến):** Mô hình học máy xuyên kênh có dự đoán tốt hơn luật đơn giản hay không? Dự đoán video vượt mức xem thông thường của kênh YouTube cỡ vừa trên kênh chưa thấy
**Nhóm:** *[Tên nhóm]* — NCKH FALL 2026 · **Topic code:** *[RT-…]*
**Thành viên:** Lê Tuấn Kiệt (PL), Đặng Hồng Phước (DG), Cao Trần Anh Khoa (LR), Vũ Tiến Đơn (MS), Nguyễn Phan Huy Bách (RW)
**GVHD:** L.T.Q.Chi · **Version:** 0.6 · **Xung đột lợi ích:** Không có

## §1 Giới thiệu sơ lược (viết sau cùng, ≤ 250 từ)

*Người phụ trách: Lê Tuấn Kiệt (PL)*

Creator kênh YouTube cỡ vừa cần biết trước khi đăng liệu một video có làm tốt hơn mức thường lệ của kênh hay không. Nhiều nghiên cứu dự đoán lượt xem bằng học máy báo kết quả cao, nhưng chủ yếu nhờ dữ liệu sau khi đăng (likes, comments, lượt xem sớm), chia dữ liệu ngẫu nhiên theo video, và hầu như không so với luật đơn giản theo lịch sử kênh. Trong 34 bài nhóm tổng hợp, không bài nào đánh giá trên kênh chưa có trong tập huấn luyện.

Đề tài trả lời câu hỏi: với các kênh có 10.000–100.000 subscriber trong YouNiverse, một mô hình học máy chung cho nhiều kênh có dự đoán tốt hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem của 10 video gần nhất cùng kênh hay không, trên cả kênh đã thấy và kênh chưa thấy khi huấn luyện.

Nhóm so LightGBM với ba luật (H-maj, H-last, H-0) trên cùng tập video, chỉ dùng thông tin có trước khi đăng. Kênh đã thấy được chia theo thời gian, kênh chưa thấy được tách bằng GroupKFold. Metric chính là accuracy theo kênh, so bằng Wilcoxon signed-rank ghép cặp và hiệu chỉnh Holm. Mini-pilot 10 kênh cho thấy quy trình chạy được; luật H-last đạt accuracy cao nhất trong mẫu nhỏ này. Vì lượt xem là ảnh chụp lúc crawl, kết quả được diễn giải là đánh giá hồi cứu. Kết quả cho biết mô hình chung có đáng dùng cho kênh mới hay không, kể cả khi câu trả lời là không.

**Từ khoá:** YouTube, dự đoán lượt xem, đánh giá kênh chưa thấy, baseline heuristic, YouNiverse, LightGBM

## §2 Problem Statement

*Người phụ trách: Nguyễn Phan Huy Bách (RW), Lê Tuấn Kiệt (PL). Từ 28/12 Kiệt viết thay phần của Bách theo quy tắc 48 giờ (notes.md).*

**Bối cảnh.** Creator kênh nhỏ và vừa cần biết trước khi đăng một video có khả năng làm tốt hơn mức thường lệ của kênh hay không. Các công cụ phân tích hiện chỉ báo số liệu quá khứ.

**Nghiên cứu đã làm.** Nhiều paper đạt kết quả cao khi dự đoán lượt xem YouTube bằng học máy, ví dụ Endait et al. 2025 (XGBoost R² 0,96), Chang & Chien 2025 (accuracy 99,24%), Sangwan & Bhatnagar 2025 (R² 0,986). Gần đề tài nhất là Tyulemissova et al. 2026, dùng YouNiverse và so LightGBM với baseline chỉ dùng số subscriber (R² 0,776 vs 0,548), nhưng ở cấp kênh.

**Khoảng trống.** (1) Các kết quả cao phụ thuộc dữ liệu sau khi đăng: Endait 2025 chỉ còn R² 0,04 khi chỉ dùng đặc trưng trước khi đăng. (2) Không paper nào trong 34 bài đánh giá trên kênh chưa thấy. (3) 29/34 bài không so với luật đơn giản theo lịch sử kênh. (4) Chưa bài nào làm ở cấp video kế tiếp với ngưỡng tương đối của chính kênh, cho kênh 10k–100k.

**Lợi ích nếu lấp khoảng trống.** Creator kênh 10k–100k và các công cụ phân tích cho creator biết có nên tin dự đoán của một mô hình huấn luyện trên kênh khác trước khi đăng video, hay chỉ cần nhìn lịch sử của chính kênh. Nếu mô hình không hơn luật đơn giản, đó cũng là bằng chứng rằng các con số R² và accuracy cao trong tài liệu khó dùng được cho kênh mới.

**Đóng góp dự kiến.** (1) Bằng chứng thực nghiệm ghép cặp: mô hình chung so với luật lịch sử kênh, trên kênh đã thấy và chưa thấy, báo cả khi không bác bỏ H0. (2) Danh sách kênh, script tạo nhãn và đặc trưng công khai để chạy lại. Nhãn tính mới: **extension** của Tyulemissova et al. 2026.

## §3 Related Work

*Người phụ trách: Nguyễn Phan Huy Bách (RW). Từ 28/12 Lê Tuấn Kiệt viết thay theo quy tắc 48 giờ (notes.md); Bách duyệt lại khi quay lại.*

Nhóm chia 34 bài trong `evidence-table-merged.md` thành 4 hướng. Không hướng nào đánh giá trên kênh chưa có trong tập huấn luyện.

**(a) Dự báo từ lượt xem sớm sau khi đăng.** LARM (Ma et al. 2017), Trzciński & Rokita 2017, F7NML 2020, RNN-MAS (Mishra et al. 2018) và HIP (Rizoiu et al. 2017; Rizoiu & Xie 2017) dự báo lượt xem tương lai từ chuỗi lượt xem của chính video trong vài giờ hoặc vài ngày đầu. Hướng này có so với luật đơn giản: luật log-tuyến tính Szabo–Huberman (Trzciński 2017, F7NML 2020) hoặc baseline heuristic giữ nguyên phân vị (Rizoiu & Xie 2017). Nhưng cả mô hình lẫn luật đều cần dữ liệu sau khi đăng, nên không dùng được lúc creator đang chuẩn bị đăng video.

**(b) Học máy dạng bảng trên metadata và tương tác.** Manikandan et al. 2022 (RFR R² 94,6%), Prachi et al. 2024 (RF R² 0,91), Endait et al. 2025 (XGBoost R² 0,96), Chang & Chien 2025 (accuracy 99,24%) và Sangwan & Bhatnagar 2021, 2025 (R² 0,97–0,986) đạt số rất cao. Các bài này dùng likes, comments hoặc lượt xem trung bình ngày làm đầu vào, và chia ngẫu nhiên theo video. Endait et al. 2025 cho thấy khi chỉ dùng đặc trưng có trước khi đăng, R² còn 0,036. Đối chứng thường chỉ là mô hình khác (Linear Regression, Decision Tree), không phải luật theo lịch sử kênh.

**(c) Nội dung, thumbnail và văn bản.** ViViD (Sarkar et al. 2023, accuracy 56,71%), Jang et al. 2024 (thumbnail, 137 kênh thương hiệu), Kesharwani et al. 2025 (BERT + metadata), FUSEPOP (Şencan et al. 2026, YouTube Shorts Hàn Quốc) và Huang et al. 2025 (72 YouTuber Đài Loan, accuracy 65,77%) dùng đặc trưng có trước khi đăng. Kết quả thấp hơn hẳn hướng (b), và không bài nào so với luật lịch sử kênh hay tách kênh khi đánh giá.

**(d) Nhiều kênh, có đặc trưng kênh.** Hoiles et al. 2017 dùng khoảng 6 triệu video từ 25 nghìn kênh (R² 0,80). Sargsyan et al. 2025 so mô hình với half-life trung bình của kênh trên 71 kênh tin tức, nhưng biến đích là độ trễ đạt nửa lượt xem, không phải video có vượt mức thường lệ hay không. Tyulemissova et al. 2026 dùng YouNiverse và so LightGBM với baseline chỉ dùng subscriber, nhưng dự đoán ở cấp kênh và chia ngẫu nhiên.

**Nhận xét chung.** Hướng (a) có đối chứng đơn giản nhưng cần dữ liệu sau khi đăng. Hướng (b) có số cao nhờ dữ liệu sau khi đăng và chia ngẫu nhiên. Hướng (c) dùng được trước khi đăng nhưng không có đối chứng theo kênh. Hướng (d) gần nhất nhưng chưa ai hỏi mô hình có dùng được cho kênh mới hay không. Đề tài nằm ở giao của (c) và (d): chỉ dùng thông tin trước khi đăng, so với luật lịch sử kênh, đánh giá riêng kênh chưa thấy.

**Bảng khác biệt với công trình gần nhất**

| Yếu tố | Tyulemissova et al. 2026 | Nhóm | Khác ở đâu |
|---|---|---|---|
| Dữ liệu | YouNiverse, 131.105 kênh > 10k subscriber | YouNiverse, kênh 10k–100k tại tuần đăng | Giới hạn cỡ kênh; subscriber lấy theo tuần, không theo lúc crawl |
| Đơn vị dự đoán | Kênh (peak weekly view growth; viral top 10%) | Video kế tiếp của kênh | Cấp video |
| Nhãn | Toàn cục theo category | Vượt median k video trước của chính kênh | Ngưỡng tương đối theo kênh |
| Đặc trưng | Thống kê chuỗi theo tuần (gồm time-to-peak, decay) | Chỉ thông tin có trước khi đăng + lịch sử kênh | Tránh rò rỉ |
| Đối chứng | Baseline tuyến tính chỉ subscriber | Luật heuristic theo lịch sử kênh | Đối chứng gần thực tế creator |
| Đánh giá | Ngẫu nhiên 80/20 + 5-fold; temporal split theo thời điểm peak | Theo thời gian (kênh đã thấy) và theo kênh — GroupKFold (kênh chưa thấy) | Có kênh chưa thấy |

*Còn làm trước khi chốt §3: tìm thêm theo tên chuẩn của hiện tượng (cold-start, data leakage, group/entity split) để kiểm tra lĩnh vực khác đã xử lý vấn đề tách theo thực thể chưa. Người làm: Kiệt (thay Bách).*

## §4 Research Questions

*Người phụ trách: Lê Tuấn Kiệt (PL)*

**RQ1 (giữ nguyên của GVHD):** For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

**H0 (kênh chưa thấy):** Accuracy theo kênh của mô hình ML **không khác** luật heuristic. **H1:** có khác. Kiểm định: Wilcoxon signed-rank ghép cặp theo kênh, hai phía, α = 0,05; lặp lại cho kênh đã thấy, hiệu chỉnh Holm cho 2 phép thử.

**Ngưỡng chấp nhận thực tiễn:** [Mini-pilot Case 3](mini-pilot.md) đã chạy, nhóm cần chốt chênh lệch median accuracy tối thiểu δ.

**Mục tiêu:** đo mức chênh lệch dự đoán giữa mô hình chung và luật đơn giản, tách theo kênh đã thấy / chưa thấy.
**Phạm vi:** kênh tiếng Anh 10k–100k subscriber trong YouNiverse, video 2017–2019; **không** gồm thumbnail, nội dung video, likes/comments, YouTube Shorts.

**Đối chứng chính:** H-maj, chốt trước khi chạy thực nghiệm chính vì dùng cùng độ dài lịch sử với nhãn (xem §6). H-last và H-0 chỉ báo cáo mô tả, không dùng để chọn kết quả có lợi.

**Kết quả mini-pilot ảnh hưởng đến RQ (29/12).** Trên 10 kênh, LightGBM tối giản đạt accuracy 54,3% (đã thấy) và 41,5% (chưa thấy), thấp hơn H-last (60,1% và 55,2%). Mẫu quá nhỏ để kiểm định: với 5 cặp, Wilcoxon hai phía không thể đạt p < 0,05. Nhóm giữ nguyên RQ và H0/H1; mini-pilot chỉ dùng để chốt δ, N và kiểm tra quy trình.

**Giới hạn diễn giải:** lượt xem trong YouNiverse là ảnh chụp lúc crawl (10–11/2019), không phải lượt xem tại thời điểm dự đoán. Kết quả là **đánh giá hồi cứu**, chưa phải bằng chứng cho dự báo trước khi đăng trong thực tế.

## §5 Experiment Protocol

*Người phụ trách: Cao Trần Anh Khoa (LR) — 5.1, 5.5–5.10; Đặng Hồng Phước (DG) — 5.3*

- **5.1 Công cụ:** Python *[version]*, LightGBM *[version]* (mô hình chính), Random Forest, Logistic Regression (scikit-learn *[version]*); seed cố định. Không dùng LLM. Script nháp: `scripts/labels_and_heuristics.py` (nhãn + luật), `scripts/compute_metric.py` (metric theo kênh, Wilcoxon, r, Holm) — đã kiểm bằng 3 ca tính tay và dữ liệu giả.
- **5.2 Prompt:** Không áp dụng.
- **5.3 Dữ liệu và pipeline:** YouNiverse (Horta Ribeiro & West, ICWSM 2021; Zenodo 4650046; version 1.1, license CC BY 4.0). File dùng: `df_channels_en.tsv.gz` (6,0 MB), `df_timeseries_en.tsv.gz` (571,1 MB), `yt_metadata_helper.feather` (2.831 MB) — tổng ≈ 3,4 GB, không cần file comments (> 77 GB) hay file văn bản 13,6 GB trừ khi dùng đặc trưng tiêu đề/tag (xem `data/raw/README.md`). Chọn kênh: tất cả kênh có 10k–100k subscriber tại tuần đăng video *[hoặc lấy mẫu phân tầng theo category nếu quá lớn]*. Video: đăng 01/2017 – 07/2019 *[chờ chốt]* để lượt xem lúc crawl gần bão hoà. Nhãn: 1 nếu views > median views của **k = [10]** video liền trước cùng kênh. Đặc trưng: thời lượng, category, ngày/giờ đăng, độ dài tiêu đề/mô tả, số tag; lịch sử kênh (median/mean log-views k video trước, tỷ lệ vượt median gần đây, khoảng cách giữa hai lần đăng, subscriber tuần đăng, tuổi kênh).
- **5.4 Gán nhãn:** Không cần gán nhãn tay; nhãn tính tự động.
- **5.5 Số lần chạy:** K = 5 seed; báo median.
- **5.6 Thứ tự chạy:** mọi điều kiện chạy trên cùng các fold, ghi log.
- **5.7 Đạo đức:** Không có người tham gia; dữ liệu công khai.
- **5.8 Đối chứng công bằng:** luật heuristic và ML dùng cùng tập kênh/video/fold. Luật đề xuất *[chờ chốt]*: **H-maj** đoán "vượt" nếu ≥ 50% trong k video gần nhất đã vượt median trước đó của chúng; **H-last** lặp lại nhãn video liền trước; **H-0** luôn đoán lớp đa số.
- **5.9 Metric không tự xác nhận:** accuracy/F1 tính trên nhãn từ lượt xem thật, không dùng đặc trưng sau khi đăng.
- **5.10 Phân loại thất bại:** ghi `fail_type` (parse, thiếu dữ liệu, timeout…).
- **Quy tắc dừng:** chạy đủ N kênh × K seed đã chốt, không dừng sớm.

## §6 Evaluation Plan

*Người phụ trách: Vũ Tiến Đơn (MS)*

### 6.1. Đơn vị so sánh và tập kiểm tra

Mỗi video có một dự đoán ngoài mẫu cho từng phương pháp trong từng chế độ. Với kênh đã thấy, chỉ kiểm tra trên phần thời gian sau tập huấn luyện của chính kênh. Với kênh chưa thấy, ghép các dự đoán ngoài fold từ GroupKFold theo kênh. Không dùng video của kênh kiểm tra để khớp mô hình, tiền xử lý hay chọn siêu tham số. Lịch sử kênh mới chỉ dùng làm đầu vào khi thật sự quan sát được tại thời điểm dự đoán.

Giữ cùng tập video cho LightGBM, H-maj, H-last và H-0. Script dùng H-0 luôn đoán 0 theo báo cáo 28/12. Cần thống nhất với §5.8 vì lớp đa số có thể là 1. Phân tích chính dùng k = 10. Cần đủ k nhãn quá khứ để tính H-maj, mỗi nhãn lại cần k video trước đó. Nếu lịch sử đầy đủ, video sớm nhất đủ điều kiện là video thứ 21. Loại các hàng chưa đủ lịch sử trước khi tính điểm và báo số video, số kênh bị loại. Kiểm tra thời điểm khả dụng của từng đặc trưng và nhãn quá khứ. Lượt xem tại ngày crawl có thể chứa thông tin sau ngày đăng video đích. Khi thiếu mốc quan sát lịch sử, ghi rõ đây là đánh giá hồi cứu và không suy ra hiệu quả triển khai trước đăng.

### 6.2. Metric và đối chứng

Accuracy của mỗi kênh bằng số dự đoán đúng chia số video kiểm tra của kênh đó. Mỗi kênh đóng góp một cặp điểm, bất kể số video. Báo số kênh, số video, trung bình và trung vị accuracy theo kênh của từng phương pháp. Báo F1 lớp 1 theo kênh (N/A nếu 2TP + FP + FN = 0). AUC của ML dùng điểm liên tục trên kênh có cả hai lớp. Báo số kênh tính được mỗi metric phụ, không thay N/A bằng 0.

Để giữ hai phép thử ở §3, đề xuất chốt H-maj làm đối chứng chính trước khi xem kết quả vì luật dùng cùng độ dài lịch sử với nhãn. H-last, H-0 và các mô hình phụ dùng để mô tả, không chọn đối chứng theo p-value. Nếu nhóm muốn kiểm định khẳng định cả ba luật, phải sửa §3 và script trước khi phân tích, áp dụng Holm cho sáu phép so sánh.

### 6.3. Kiểm định và ý nghĩa thực tiễn

Trong mỗi chế độ, đặt dᵢ = accuracy ML − accuracy H-maj trên cùng kênh i. Kiểm tra tính độc lập giữa các kênh và độ đối xứng của chênh lệch. Dưới giả định đối xứng, H0 là phân phối chênh lệch có tâm 0, H1 là tâm khác 0. Dùng Wilcoxon signed-rank hai phía. Nếu chênh lệch bất đối xứng rõ, báo giới hạn diễn giải và đối chiếu bằng kiểm định dấu. Các kênh dùng chung mô hình theo fold nên kết quả suy luận có điều kiện trên cách chia và huấn luyện.

Báo trung vị d trên toàn bộ kênh, số cặp khác 0, W, p gốc, p hiệu chỉnh Holm và r rank-biserial ghép cặp = (T⁺ − T⁻)/(T⁺ + T⁻). Bỏ d = 0 khi xếp hạng, dùng hạng trung bình khi hòa. Khi tất cả bằng 0, ghi W = 0, p = 1 theo quy ước và r không xác định. Dùng hoán đổi dấu đầy đủ đến 16 cặp khác 0, sau đó xấp xỉ chuẩn có điều chỉnh hạng hòa. Báo rõ xấp xỉ khi mẫu nhỏ.

Bác bỏ H0 khi p Holm < 0,05. Chỉ kết luận ML cải thiện có ý nghĩa thực tiễn trong chế độ tương ứng khi hiệu ứng cùng chiều dương và trung vị d đạt ngưỡng δ > 0 đã chốt trước. Nếu không bác bỏ H0, báo chưa đủ bằng chứng về khác biệt. Kết luận tương đương cần biên và phép kiểm định riêng.

### 6.4. Cỡ mẫu và độ nhạy

Kiểm tra dữ liệu ngày 28/12 cho 110.999 kênh có ít nhất một video thỏa điều kiện tuần và 73.041 kênh có từ 21 dòng như vậy ([cách đếm](../data/raw/README.md)). Hai số này là giới hạn sơ bộ theo quy ước lọc trong kỳ, chưa phải số cặp kiểm định. Mini-pilot 5–10 kênh để kiểm tra quy trình, tỷ lệ hòa, phân bố số video và độ biến thiên. Nhóm chốt δ theo mức cải thiện có ích với người dùng, tính theo chênh lệch accuracy tuyệt đối. Trước thực nghiệm chính, mô phỏng nhiều cỡ mẫu kênh với các giả định về độ phân tán, tỷ lệ hòa và mức cải thiện δ. Dùng cùng quy tắc kiểm định và Holm, ước lượng tỷ lệ bác bỏ đúng cho mỗi chế độ, nhắm power ≥ 0,80. Dùng G*Power (Wilcoxon matched pairs) để tham chiếu N sau khi xác định δ và độ phân tán, rồi kiểm tra lại qua mô phỏng có hòa. So N yêu cầu với số kênh thực có theo từng chế độ sau lọc. Khi chưa tính được power hoặc không đủ kênh, báo nghiên cứu ở mức thăm dò.

Báo độ nhạy với k = 5, 10, 20 trên tập video chung đủ lịch sử và với hai ngưỡng δ − ε, δ + ε, trong đó ε = min(0,05, δ/2, (1 − δ)/2) với 0 < δ < 1. Nêu rõ nếu kết luận đảo chiều. Xác định trước nhóm con theo category_cc của kênh (thiếu giá trị xếp nhóm riêng), báo số kênh và trung vị chênh lệch theo từng nhóm. Mọi phân tích ngoài kế hoạch đều ghi nhãn thăm dò. Không dùng kết quả phụ để thay kết luận chính.

## §7 Threats to Validity

*Người phụ trách: Cao Trần Anh Khoa (LR), Đặng Hồng Phước (DG)*

| Loại | Threat | Mitigation |
|---|---|---|
| Construct | Lượt xem là ảnh chụp lúc crawl, video mới chưa bão hoà | Chỉ dùng video đăng trước 08/2019; so với video liền trước cùng kênh |
| Internal | Rò rỉ thông tin tương lai qua đặc trưng kênh | Chỉ tính đặc trưng từ video đăng trước video mục tiêu; subscriber theo tuần đăng |
| External | Chỉ kênh tiếng Anh, 2015–2019, lệch về kênh xếp hạng cao | Ghi rõ giới hạn suy rộng; báo theo category |
| Conclusion | Nhiều phép thử | Hiệu chỉnh Holm; định nghĩa nhóm con trước khi chạy |

## §8 Timeline, phân công, chi phí

*Người phụ trách: Lê Tuấn Kiệt (PL)*

| Giai đoạn | Việc | Người phụ trách | Mốc |
|---|---|---|---|
| 2 | rq-check từng người, rq-validation, tải YouNiverse, mini-pilot 10 kênh | Cả nhóm; Đơn tải dữ liệu và chạy mini-pilot | Xong 29/12/2026 |
| 3 | Chốt δ, N (power analysis) và H-0; proposal.md v1.0; proposal_en.docx (≤ 10 trang, template GVHD); 6 slide; trang cam kết AI; tag `proposal-v1` | PL ghép và nộp; MS chốt δ, N; RW + PL làm slide | 30/12/2026 (nội bộ) · *[hạn GVHD]* |
| 4 | Dựng tập dữ liệu đầy đủ, đặc trưng trước khi đăng, chạy LightGBM/RF/LR và 3 luật trên kênh đã thấy và chưa thấy | DG (dữ liệu), LR (mô hình) | *[mốc GVHD]* |
| 5 | Thống kê (Wilcoxon, Holm, r), phân tích độ nhạy k = 5, 20 | MS | *[mốc GVHD]* |
| 6 | Viết báo cáo, slide bảo vệ cuối | RW, PL | *[mốc GVHD]* |

**Phân công theo vai:** PL Lê Tuấn Kiệt (điều phối, §1, §4, §8, ghép bản); DG Đặng Hồng Phước (dữ liệu, §5.3); LR Cao Trần Anh Khoa (mô hình, §5, §7); MS Vũ Tiến Đơn (thống kê, §6); RW Nguyễn Phan Huy Bách (§2–§3, viết báo cáo). Việc chia lại khi vắng mặt ghi ở `notes.md`.

**Chi phí:** 0 USD API. Tài nguyên: tải ≈ 3,4 GB YouNiverse (13,6 GB thêm nếu dùng đặc trưng văn bản), máy cá nhân/Colab.
**Dự phòng:** không tải được đủ dữ liệu → lấy mẫu phân tầng số kênh (qua amendment); dataset dự phòng: tự thu bằng YouTube Data API v3 (chỉ đổi qua amendment).
