# Kiểm chứng RQ (`rq-check.md`) — Cao Trần Anh Khoa (LR)

- **Người phụ trách:** Cao Trần Anh Khoa (LR)
- **Trạng thái:** Đã duyệt và hoàn thiện ngày **29/12/2026** (dựa trên 16 bài INCLUDE trong [03_final_included.csv](03_final_included.csv) và [evidence-table.md](evidence-table.md)).

## 1. Khoảng trống ban đầu (ghi trước khi đếm)

Ngày ghi gốc: 27/12/2026 · Diễn đạt lại bằng lời cá nhân khi duyệt ngày 29/12/2026:

> Trước khi bấm đăng một video mới, chủ kênh YouTube cỡ vừa (10.000–100.000 người đăng ký) chỉ có siêu dữ liệu chuẩn bị đăng và lịch sử các video trước đó của chính kênh, chưa có lượt thích, bình luận hay lượt xem sớm. Trong các nghiên cứu dự báo hiệu quả video YouTube hiện có, liệu đã có công trình nào kiểm chứng công bằng một mô hình học máy xuyên kênh có dự đoán chính xác hơn các luật heuristic đơn giản dựa trên lịch sử kênh hay không, cho bài toán nhị phân "video kế tiếp có vượt trung vị lượt xem gần đây của kênh không", đặc biệt khi áp dụng lên các **kênh chưa từng xuất hiện trong tập huấn luyện**?

## 2. Bảng đối chiếu P/I/C/O (16 bài INCLUDE: 14 Semantic Scholar + 2 Snowball)

Bảng chấm theo tiêu chí chặt thống nhất của RBL-2 (tách biệt với cột `near_rq` rộng của vòng sàng RBL-1):
- **P (`✔`):** giới hạn cỡ kênh 10.000–100.000 người đăng ký hoặc dùng bộ dữ liệu YouNiverse (bài dùng dữ liệu YouTube khác ghi `◐`; bài chỉ gồm một miền hẹp ngoài phổ chung như video khoa học ghi `✘`).
- **I (`✔`):** một mô hình học máy chung huấn luyện trên nhiều kênh, chỉ sử dụng đặc trưng quan sát được trước khi đăng (+ lịch sử kênh), có đánh giá ngoài mẫu.
- **C (`✔`):** có đối chứng với luật heuristic hoặc baseline đơn giản (chỉ so sánh giữa các mô hình ML hoặc hồi quy đa biến không tính).
- **O (`✔`):** nhãn tương đối theo lịch sử chính kênh (vượt trung vị gần đây) **và** đánh giá tách riêng trên kênh chưa thấy lúc huấn luyện.

Ký hiệu: `✔` khớp đủ · `◐` khớp một phần · `✘` không khớp. Cột `Khớp /4` chỉ cộng `✔`.

| record_id | Paper | P | I | C | O | Khớp /4 | Căn cứ từ PDF & Hạn chế chính |
|---|---|---|---|---|---|---:|---|
| CTAK-S2-0002 | Prachi et al., I2CT 2024 | ◐ 12.797 video Ấn Độ | ✘ dùng likes, comments, view-velocity sau đăng | ✘ chỉ so 10 mô hình hồi quy | ◐ hồi quy views tuyệt đối, random 80/20 | 0 | Table IV (RF R² = 0,91 vs LR 0,40); chia ngẫu nhiên, không tách kênh chưa thấy. |
| CTAK-S2-0007 | Nguyen et al., HPCC 2019 | ◐ > 2.500 video top 20 nước | ◐ dự báo chuỗi lượt xem theo giờ sau đăng | ✘ so DA-RNN, FC-ANN | ◐ chuỗi thời gian ngắn hạn, split 80/20 | 0 | Fig. 5 (ANRNN RMSE = 3,60 vs DA-RNN 12,31); chỉ video top cập nhật đều theo giờ, không tách kênh. |
| CTAK-S2-0012 | Nagale et al., IJSRST 2026 | ◐ không báo cỡ mẫu | ◐ dùng likes/comments hiện tại + 20 video gần nhất | ✘ so RF, XGBoost đơn lẻ | ◐ dự báo 7 ngày, split 80/20 | 0 | Table II (Hybrid R² = 0,962); thiếu cỡ dữ liệu và mô tả tách kênh; tài liệu tham khảo lỗi chủ đề. |
| CTAK-S2-0014 | Sangwan & Bhatnagar, Sci. Rep. 2025 | ◐ 5,33M video / 1,26M kênh | ◐ chuỗi lượt xem sau đăng | ✘ so LR, SVR, LSTM | ◐ dự báo chuỗi views, random 80/20 | 0 | Table 2 (MLEF-DL MAE = 0,0002, R² = 0,986); nhiều kênh nhưng chia ngẫu nhiên, không kiểm kênh chưa thấy. |
| CTAK-S2-0016 | Ma et al. (LARM), CIKM 2017 | ◐ 28.190 daily / 14.933 hourly | ◐ cần lượt xem/tương tác sớm ($t_r \ge 1$) | ✘ so MRBF, VCDM, Regression Tree | ◐ hồi quy views dài hạn, 3-fold CV | 0 | Table 5–6 (LARM-0.5 MAPE = 0,4462 daily); 3-fold ngẫu nhiên theo video, không tách kênh. |
| CTAK-S2-0017 | Mishra et al. (RNN-MAS), ICWSM 2018 | ◐ 13.738 video (ACTIVE) | ◐ cần 90 ngày views + luồng tweet/share | ✘ so HIP, VoRNNTS | ◐ dự báo ngày 91–120 cùng video | 0 | Fig. 2b (giảm 17% mean APE vs HIP); cần lịch sử sau đăng 90 ngày và dữ liệu Twitter. |
| CTAK-S2-0033 | Sangwan & Bhatnagar, MJCS 2021 | ◐ 5,33M video / 1,26M kênh | ◐ chuỗi lượt xem sau đăng ($t_r = 1$) | ✘ so LR, SVR, LSTM | ◐ dự báo ngày kế tiếp, split 80/20 | 0 | Table 2 (BiLSTM MAE = 0,00025, R² = 0,9732); trùng tác giả và dữ liệu với `S2-0014`, không tách kênh. |
| CTAK-S2-0038 | Anitha et al., IEEE ICDT 2025 | ◐ không nêu cỡ mẫu/nguồn | ◐ không rõ thời điểm đặc trưng và split | ✘ so DT, RF, NN | ◐ đích và đơn vị không rõ | 0 | Table 1 (Hybrid F1 = 0,95); thiếu mô tả dataset, biến đích cụ thể và cách chia tập. |
| CTAK-S2-0042 | Javed et al., Eng. Reports 2025 | ◐ 22.188 video Pakistan | ✘ nhãn Eq. 1 tạo trực tiếp từ views/likes/comments/sentiment | ✘ so RF, GBM, SGDC, CS229 | ◐ phân lớp 4 mức toàn cục, 70/30 | 0 | Table 2–3 (XGBoost Acc = 84,3%); nguy cơ rò rỉ nhãn từ đặc trưng sau đăng, không tách kênh. |
| CTAK-S2-0046 | Manikandan et al., ICACRS 2022 | ◐ Kaggle Trending 5 nước | ✘ dùng likes/comments sau đăng | ✘ so MLR, DTR, XGB | ◐ hồi quy views, random split | 0 | Table 1 (RFR R² = 94,6% vs MLR 71,3%); chỉ tập trending, phụ thuộc tương tác sau đăng. |
| CTAK-S2-0049 | Chang & Chien, IEEE GEM 2025 | ◐ 34.129 video / 370 kênh | ✘ dùng `avg_day_views` gần trực tiếp với nhãn | ✘ so 8 bộ phân lớp ML | ◐ phân lớp toàn cục, random 80/20 | 0 | Table V (XGBoost Acc = 99,24%); nghi rò rỉ nặng từ `avg_day_views`, không tách kênh. |
| CTAK-S2-0057 | Huynh et al., ACM ICCAI 2026 | ◐ 27.628 mẫu Trending (Kaggle) | ◐ cần Day-1 snapshot sau khi đã lên Trending | ✘ so Ridge, MLP, RF, LGBM, CatBoost | ◐ temporal holdout, đích là lifespan | 0 | Table 2–3 (XGBoost MAE = 2,485, R² = 0,650); thiết kế sạch nhưng chỉ trên video đã Trending, đích là số ngày trụ Trending và không tách kênh. |
| CTAK-S2-0058 | Endait et al., IEEE ICSIT 2025 | ◐ ~220k dòng Trending | ◐ mô hình chính dùng likes/comments; trước đăng chỉ R² = 0,0357 | ✘ so LR, Lasso, DT, GB | ◐ hồi quy `log1p(views)`, 5-fold CV | 0 | Table I (XGB R² = 0,9609); tự phơi bày độ khó thực sự khi chỉ dùng đặc trưng trước đăng (R² tụt còn 0,0357). |
| CTAK-S2-0065 | Shaikh et al., Scientometrics 2022 | ✘ 93.931 video khoa học trích dẫn bài báo | ◐ dùng Altmetric (Mendeley, Twitter, News) hồi cứu | ✘ so RF, KNN, DT, NB | ◐ nhị phân vượt median toàn tập (1.139), 20-fold CV | 0 | Fig. 11 (Model 3: RF Acc = 0,81, F1 = 0,80); median tính toàn tập không theo kênh, cold-start Altmetric, không tách kênh. |
| CTAK-SB-0026 | Rizoiu et al. (HIP), ACM WWW 2017 | ◐ 13.738 video (ACTIVE) | ◐ tham số riêng từng video từ 90 ngày đầu + shares/tweets | ✘ so MLR (#shares/#tweets) | ◐ dự báo APE ngày 91–120 cùng video | 0 | Fig. 5c (HIP APE 4,96% vs MLR 6,94%, giảm 28,6%); không phải mô hình xuyên kênh trước đăng. |
| CTAK-SB-0030 | Rizoiu & Xie, AAAI ICWSM 2017 | ◐ 13.738 video (ACTIVE) | ◐ mở rộng HIP, cần 90 ngày đầu + lịch promotion | ✔ đối chứng heuristic `B` giữ bách phân vị ngày 90 | ◐ dự báo ngày 91–120 & jump AUC = 0,91 | **1** | Table 1–2, Fig. 4b–5; có baseline heuristic `B` nhưng vẫn phụ thuộc 90 ngày sau đăng và không đánh giá kênh chưa thấy. |

**Kết luận cá nhân (theo 4 kết luận chuẩn RBL-2): RQ đứng vững — chưa có paper nào làm đúng RQ** trong phạm vi 16 bài INCLUDE của Khoa. Bài khớp cao nhất trong tập cá nhân là `CTAK-SB-0030` (Rizoiu & Xie, 2017) đạt **1/4** (chỉ đạt yếu tố C nhờ có đối chứng heuristic `B`, nhưng vẫn cần 90 ngày lượt xem/khuyến mãi sau đăng và ước lượng theo từng video). 15/16 bài còn lại đạt **0/4** theo tiêu chí chặt. Khi gộp ở cấp toàn nhóm (`team-synthesis/rq-validation.md`, N = 34), công trình gần nhất là Tyulemissova et al. 2026 (`CS-0001`, đạt 3/4 ở P/I/C nhưng dự báo cấp kênh và chia ngẫu nhiên), do đó định vị tính mới của đề tài là **Extension** của Tyulemissova et al. 2026.

## 3. Khoảng trống sau khi đếm (16 bài cá nhân)

Phân loại theo RBL-0: **T** (Kỹ thuật / phương pháp), **M** (Đo lường / thiết kế đánh giá), **D** (Miền / quy mô dữ liệu), **C** (Đối chứng / baseline). Khoảng trống **Mạnh** khi lặp lại ở ≥ 3 nghiên cứu độc lập.

| Hạn chế lặp lại trong 16 bài | Số paper mắc | Căn cứ & đã có bài giải quyết chưa? | Loại (T/M/D/C) | Mạnh/Yếu |
|---|---:|---|:---:|---|
| Không đánh giá tách riêng trên **kênh chưa thấy** trong lúc huấn luyện | 16/16 | **Chưa.** Các bài đa kênh lớn (`S2-0014`, `0033`, `0049`, `0057`, `0065`) đều chia ngẫu nhiên theo video hoặc chỉ tách thời gian theo `video_id`, chưa tách theo `channel_id` (GroupKFold). | **M** | Mạnh |
| Không dùng nhãn **vượt ngưỡng tương đối của chính kênh** (như median $k$ video gần nhất) | 16/16 | **Chưa.** Phần lớn hồi quy views tuyệt đối (`S2-0002`, `0014`, `0016`, `0046`, `0058`) hoặc phân lớp theo ngưỡng toàn cục (`S2-0042`, `0049`, `0065` dùng median toàn tập 1.139). | **M** | Mạnh |
| Không giới hạn **kênh cỡ vừa 10k–100k subscriber** và không dùng **YouNiverse** | 16/16 | **Chưa trong tập cá nhân** (nhiều bài chỉ lấy tập Trending như `S2-0046`, `0057`, `0058`, hoặc video khoa học `0065`). Ở cấp nhóm chỉ `CS-0001` dùng YouNiverse nhưng lấy mọi kênh > 10k và dự báo cấp kênh. | **D** | Mạnh |
| Không đối chứng với **luật heuristic đơn giản theo lịch sử kênh** (chạy được trước khi đăng) | 15/16 | **Chưa cho kịch bản trước đăng.** 15/16 bài chỉ so sánh các mô hình ML với nhau; duy nhất `SB-0030` có heuristic `B` nhưng luật này dựa trên 90 ngày lượt xem sau đăng. | **C** | Mạnh |
| Phụ thuộc dữ liệu **sau khi đăng** (likes, comments, lượt xem sớm) hoặc nguy cơ rò rỉ nhãn | 15/16 *(1 bài `0038` không nêu rõ)* | **Chưa giải quyết tốt.** `S2-0002`, `0042`, `0046`, `0049` dùng tương tác/chỉ số sau đăng; `S2-0016`, `0017`, `0057`, `SB-0026`, `SB-0030` cần lượt xem sớm/90 ngày; đáng chú ý `S2-0058` cho thấy bỏ đặc trưng sau đăng khiến $R^2$ giảm từ 0,9609 xuống 0,0357. | **T** | Mạnh |

## 4. Khả thi (cập nhật theo kết quả kiểm dữ liệu & mini-pilot 28–29/12/2026)

Đối chiếu chung với [team-synthesis/rq-validation.md](../../team-synthesis/rq-validation.md), [data/raw/README.md](../../data/raw/README.md) và [team-synthesis/mini-pilot.md](../../team-synthesis/mini-pilot.md):

- **Dữ liệu YouNiverse (✅ đã tải & xác thực SHA-256 ngày 28/12):** 3 file cốt lõi tổng ~3,4 GB (`df_channels_en.tsv.gz`, `df_timeseries_en.tsv.gz`, `yt_metadata_helper.feather`) đã kiểm tra đủ 136.470 kênh; trong kỳ 01/01/2017–31/07/2019 có **110.999 kênh** có ít nhất 1 video thuộc khoảng 10k–100k subscriber tại tuần đăng và **73.041 kênh** có ≥ 21 video như vậy (đủ dồi dào cho cả hai chế độ seen và unseen sau khi lọc lịch sử sạch).
- **Nhãn, đối chứng và kiểm định (✅ đã chạy tái lập qua mini-pilot 10 kênh ngày 28–29/12):** Đã kiểm chứng toàn bộ đường ống từ dữ liệu gốc đến `compute_metric.py` (5 kênh seen, 5 kênh unseen, 5 seed). Trên mô hình tối giản 3 đặc trưng (`duration`, `gap`, `day`), `H-last` đạt accuracy trung bình cao nhất (60,09% seen; 55,20% unseen), trong khi LightGBM tối giản đạt 54,30% (seen) và 41,49% (unseen) — xác nhận bài toán có độ khó thật và quy trình kiểm định hoạt động trơn tru.
- **Các điểm kỹ thuật cần chốt trước thực nghiệm chính (⚠️):**
  1. **Giới hạn đánh giá hồi cứu:** `view_count` trong YouNiverse là ảnh chụp lúc crawl cuối 2019 (không có lịch sử lượt xem của từng video tại đúng ngày đăng video kế tiếp), do đó nghiên cứu cần khai báo minh bạch đây là đánh giá hồi cứu (retrospective) và loại video đăng sau 31/07/2019 để giảm sai lệch chưa bão hòa.
  2. **Đồng bộ script nhãn, đường ống dữ liệu và lực mẫu:** `scripts/labels_and_heuristics.py` và `proposal.md` (§5.4, §5.8) đã được chuẩn hóa ngày 29/12/2026 để khớp §6.1 và `scripts/compute_metric.py` (yêu cầu đủ `k` nhãn lịch sử cho `H-maj`, tức video thứ ≥ 21 khi `k=10`; thống nhất `H-0` luôn đoán `0`; bổ sung `flag_same_day_uploads()` và 8 unit test). Hai điểm còn lại cần chốt chung trước thực nghiệm chính là hoàn thiện §5.3 (phần pipeline/đặc trưng của Đặng Hồng Phước) và khóa ngưỡng ý nghĩa thực tiễn $\delta$ cùng mô phỏng lực mẫu (power ≥ 0,80).
