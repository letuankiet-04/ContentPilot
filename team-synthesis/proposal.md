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

*Nguyễn Phan Huy Bách (RW) · Bản đề xuất theo [bảng đối chiếu phạm vi](scope-traceability.md) và dự thảo §6.1–6.3, chờ nhóm và GVHD thống nhất.*

Khi lập kế hoạch cho video tiếp theo, một đơn vị quản lý nhiều kênh YouTube phải chọn chủ đề, nhóm độ dài và ngày trong tuần để đăng. Chẳng hạn, với cùng một chủ đề, nhóm có thể cân nhắc một video ngắn hơn vào thứ Ba hoặc một video dài hơn vào cuối tuần. Để chấm điểm các phương án này, ContentPilot cần biết liệu học từ nhiều kênh có giúp phân biệt video vượt mức thông thường của kênh tốt hơn một luật dựa trên chính lịch sử kênh đó hay không. Câu hỏi đặc biệt quan trọng khi đơn vị tiếp nhận một kênh chưa góp dữ liệu huấn luyện nhưng đã có lịch sử đăng.

Đối tượng dự kiến là các kênh YouTube tiếng Anh trong YouNiverse có 10.000–100.000 người đăng ký, xác định theo tuần đã kết thúc trước ngày đăng. Theo hướng trở lại bản đăng ký v2, một video nhận nhãn dương khi số lượt xem **lớn hơn** trung vị của 20 video liền trước cùng kênh. Giá trị bằng trung vị thuộc lớp âm. Cửa sổ 10 và 40 video dùng để kiểm tra độ nhạy. Chỉ phương án thực sự được đăng có kết quả quan sát được. Vì vậy, ngay cả khi mô hình chấm điểm tốt trên dữ liệu lịch sử, ta vẫn chưa biết video sẽ đạt bao nhiêu lượt xem nếu đổi chủ đề, độ dài hoặc ngày đăng.

Nhóm đề xuất so sánh hai cách chấm điểm. P1 là hồi quy logistic và P2 là mô hình cây tăng cường gradient LightGBM, cùng học trên nhiều kênh. R1 ưu tiên chủ đề có kết quả tốt gần đây của kênh, còn R2 ưu tiên nhóm độ dài và ngày đăng quen thuộc. Tập validation dùng để chọn một mô hình P và một luật R. Cặp này được cố định trước khi so trên cùng các video kiểm tra. H-maj, H-last, H-0 và tỷ lệ nhãn dương trong lịch sử là các đối chứng bổ sung. Nếu chỉ dùng chuỗi nhãn, một luật sẽ chấm các phương án tại cùng thời điểm như nhau.

Thước đo chính đề xuất là ROC-AUC tính riêng cho từng kênh có cả hai lớp rồi lấy trung bình đều. Phép đo này cho biết phương pháp có xếp video dương cao hơn video âm trong cùng kênh hay không. Nếu lợi thế của P đạt tiêu chí ở §6.2 trên cả kênh đã thấy và kênh giữ ngoài huấn luyện, kết quả sẽ ủng hộ việc kiểm chứng tiếp mô hình chung cho ứng dụng. Nếu lợi thế chỉ xuất hiện ở kênh đã thấy, không thể suy rộng sang kênh mới. Nếu lợi thế nhỏ hoặc bất định, nhóm có cơ sở giữ luật R hoặc chưa đưa ra gợi ý. Kết quả hồi cứu chưa đủ để triển khai dự báo trước đăng.

## §3 Related Work

*Nguyễn Phan Huy Bách (RW)*

### 3.1. Video nào được xem là thành công?

Quy mô kênh và mức vượt kỳ vọng của một video trả lời hai câu hỏi khác nhau. [Tyulemissova et al. (2026)](https://doi.org/10.3390/make8090272) dùng YouNiverse để dự đoán tăng trưởng ở cấp kênh và nhận diện các kênh thuộc nhóm cao nhất trong từng danh mục. Mẫu có ngưỡng trên 10.000 người đăng ký, nhưng không tách riêng dải 10.000–100.000 cho nhiệm vụ video kế tiếp. Đối chứng chỉ dùng số người đăng ký cho biết phần thông tin mà quy mô kênh giải thích được (bảng 9–10). Đối chứng này không cho biết một phương án có phù hợp với lịch sử cụ thể của kênh hay không.

Ngay cả ở cấp video, lượt xem, tỷ lệ thời lượng được xem và phản ứng trên mỗi lượt xem đo những hiện tượng khác nhau. [Wu et al. (2018)](https://arxiv.org/abs/1709.02541) dự đoán tỷ lệ thời lượng được xem trong 30 ngày đầu và mức tương tác đã hiệu chỉnh theo độ dài (§4.1). Một video có thể giữ chân tốt số người đã xem mà vẫn thu hút ít lượt xem hơn thường lệ. Trong ContentPilot, đại lượng cần vượt là trung vị **lượt xem** của các video trước.

### 3.2. Lịch sử kênh là đầu vào, ngưỡng hay đối chứng?

| Vai trò | Tiền lệ và giới hạn của phép so |
|---|---|
| Đầu vào của mô hình | [Huang et al. (2025)](https://www.joebm.com/vol13/JOEBM-V13N4-896.pdf) dùng lượt xem trung bình của ba video trước để phân loại lượt xem thành ba mức. Bảng 2–3 đánh giá mô hình và việc bỏ nhóm đặc trưng. Dùng lịch sử làm đầu vào chưa đo được lợi ích so với một luật lịch sử độc lập. |
| Mốc xác định hiệu suất | [Ebbing et al. (2026)](https://doi.org/10.3390/info17090907) so hạng lượt xem đã điều chỉnh tuổi với hạng trung bình của tối đa năm video trước. Độ lệch này giải thích khoảng cách đến lần đăng tiếp theo (§3). ContentPilot dùng lịch sử để xác định nhãn của chính video đích. |
| Luật đem ra so trực tiếp | [Sargsyan et al. (bản tác giả 2025)](https://arxiv.org/abs/2507.21187) dùng thời gian trung bình của kênh để phân lớp video đạt sớm hay muộn một nửa số lượt xem của 24 giờ đầu. Trên tập A, độ chính xác của luật là 71,35% và của XGBoost là 82,51% (bảng 1, §6.1, bảng 4). Phép so này đo tốc độ tích lũy lượt xem. |

Hai cách dùng lịch sử có thể cùng tồn tại trong một nghiên cứu. Wu et al. dùng thống kê tương tác của video cũ làm đặc trưng và so mô hình chung với mô hình riêng từng kênh (bảng 3, hình 7). Để đo lợi ích của mô hình chung so với luật lịch sử, luật R cũng phải chấm được từng phương án với cùng giới hạn về thông tin. Việc H-last lặp nhãn liền trước không kiểm tra được sự khác biệt giữa hai phương án cho cùng một video.

### 3.3. Khi nào đầu vào và kết quả được quan sát?

Có sẵn bản dựng video khác với đang chọn chủ đề. [Le et al. (2025)](https://doi.org/10.1016/j.entcom.2025.100934) mô tả EnTube với tiêu đề, thẻ, ảnh thu nhỏ, âm thanh và nội dung video để phân loại tương tác. Một số đầu vào đó chỉ có sau khi sản xuất. Nhóm mới kiểm được tóm tắt và phần xem trước, nên cách chia dữ liệu và thời điểm đo nhãn còn chưa rõ.

Sau khi đăng, ngay một ngày quan sát cũng làm thay đổi bài toán. [Xu et al. (2025)](https://openaccess.thecvf.com/content/CVPR2025/papers/Xu_SMTPD_A_New_Benchmark_for_Temporal_Prediction_of_Social_Media_CVPR_2025_paper.pdf) đo theo ngày và biến đổi lượt xem tích lũy thành điểm log₂(1 + lượt xem / số ngày) trên SMTPD. Với cùng mô hình ở ngày 30, MAE trên thang điểm này là 0,732 khi có tín hiệu ngày đầu và 1,563 khi bỏ tín hiệu đó (phương trình 1, bảng 4). Bỏ lượt xem ngày đầu chưa chứng minh mọi trường khác đã sẵn có trước đăng.

Với YouNiverse, lượt xem của video cũ đo lúc thu thập có thể gồm các lượt phát sinh sau ngày đăng video đích. Sắp theo ngày đăng vẫn giữ phần thông tin tương lai này. Theo phân loại của [Kapoor và Narayanan (2023)](https://doi.org/10.1016/j.patter.2023.100804), cần kiểm riêng tính khả dụng của biến và thứ tự thời gian giữa các tập (L2, L3.1–3.2).

- **Nhánh A** so sánh hồi cứu bằng ảnh chụp dữ liệu lúc thu thập. Các video có tuổi khác nhau.
- **Nhánh B** giữ nhãn từ ảnh chụp nhưng giới hạn đầu vào của cả mô hình và luật ở thông tin có thể biết trước ngày đăng. Tiêu đề hoặc thẻ có thể đã được sửa, nên cần xác minh phiên bản trước khi dùng.
- **Nhánh C** chỉ thực hiện nếu có thể đo lượt xem ở cùng một tuổi. Tại thời điểm dự đoán, từng video trong cửa sổ lịch sử phải đủ tuổi và số đo phải đã có sẵn. Kết quả của video đích được đo sau đó.

### 3.4. Mô hình có chuyển sang kênh mới trong tương lai không?

Chia theo thời gian và giữ riêng kênh kiểm tra hai nguồn sai số khác nhau. Trong Wu et al. (2018), 66% kênh kiểm tra từng xuất hiện ở tập huấn luyện (§4.1). Tỷ lệ này mô tả sự chồng lấn, chưa đo riêng hiệu quả trên hai nhóm. [Muttakee (2026)](https://doi.org/10.65136/ejbm.v11i4.296) lần lượt giữ ngoài từng kênh trong 11 kênh dạy tiếng Anh. Với nhãn tổng lượt thích và bình luận, AUC của hồi quy logistic là 0,804 khi kiểm định chéo phân tầng và 0,685 khi giữ ngoài từng kênh (bảng 7). Hai phép chia trên dữ liệu cắt ngang không tương đương với so sánh hai nhóm kênh trong cùng kỳ tương lai.

Hai nghiên cứu bổ sung cho thấy vì sao cần kiểm kỹ định danh và cách chia. Bản thảo [Malegaonkar et al. (2026)](https://www.preprints.org/manuscript/202612.1090) báo riêng kết quả theo tên kênh đã gặp và chưa gặp trong tập kiểm tra theo thời gian. Tên có thể trùng hoặc đổi và đích là tỷ lệ thích trên lượt xem của video từng vào xu hướng (§2, bảng 10). Trên TikTok, [Hosain et al. (2026)](https://doi.org/10.51542/ijscia.v7i6.12) phân tích 112 **bài đăng** của người sáng tạo chưa từng xuất hiện trong tập huấn luyện, ngay trong tập kiểm tra theo thời gian. Kiểm định chéo tách hẳn người sáng tạo là một thí nghiệm riêng (§8.7). Với ContentPilot, cần xác minh cả thứ tự thời gian lẫn việc giữ kênh ngoài huấn luyện. Chỉ dùng GroupKFold chưa bảo đảm dữ liệu huấn luyện có trước kỳ kiểm tra.

### 3.5. Khoảng trống cần kiểm chứng

Nhóm đã rà 34 công trình trong tổng quan chính và đối chiếu riêng các nguồn bổ sung đến ngày 01/01/2027. Với các kênh YouTube có 10.000–100.000 người đăng ký, câu hỏi còn mở là liệu mô hình học chung có dự đoán video kế tiếp vượt trung vị lượt xem gần đây của chính kênh tốt hơn một luật lịch sử đủ mạnh hay không. Nhóm chưa xác minh được nghiên cứu nào thực hiện phép so này và báo cáo riêng kết quả cho kênh đã thấy và kênh giữ ngoài huấn luyện trên cùng một kỳ kiểm tra sau mốc huấn luyện. Phạm vi tìm kiếm có giới hạn và nhóm chưa có toàn văn EnTube.

Đóng góp dự kiến là kiểm chứng phần lợi ích mà mô hình học chung có thể đem lại so với một luật đã được chọn trên validation. Kết quả của từng nhánh chỉ có ý nghĩa trong giới hạn thời điểm đo và thông tin thực sự quan sát được của nhánh đó.

## §4 Research Questions

*Người phụ trách: Lê Tuấn Kiệt (PL)*

**RQ1 (giữ nguyên của GVHD):** For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

**H0 (kênh chưa thấy):** Accuracy theo kênh của mô hình ML **không khác** luật heuristic. **H1:** có khác. Kiểm định: Wilcoxon signed-rank ghép cặp theo kênh, hai phía, α = 0,05; lặp lại cho kênh đã thấy, hiệu chỉnh Holm cho 2 phép thử.

**Ngưỡng chấp nhận thực tiễn:** δ = 0,05 cho trung vị chênh lệch accuracy ghép cặp (ML trừ H-maj). Mức tăng 5 điểm phần trăm tương ứng thêm một dự đoán đúng trên 20 video ở kênh điển hình. Đây là tiêu chí thiết kế trước thực nghiệm chính, chưa được khảo sát với người dùng.

**Mục tiêu:** đo mức chênh lệch dự đoán giữa mô hình chung và luật đơn giản, tách theo kênh đã thấy / chưa thấy.
**Phạm vi:** kênh tiếng Anh 10k–100k subscriber trong YouNiverse, video 2017–2019; **không** gồm thumbnail, nội dung video, likes/comments, YouTube Shorts.

**Đối chứng chính:** H-maj, chốt trước khi chạy thực nghiệm chính vì dùng cùng độ dài lịch sử với nhãn (xem §6). H-last và H-0 chỉ báo cáo mô tả, không dùng để chọn kết quả có lợi.

**Kết quả mini-pilot ảnh hưởng đến RQ (29/12).** Trên 10 kênh, LightGBM tối giản đạt accuracy 54,3% (đã thấy) và 41,5% (chưa thấy), thấp hơn H-last (60,1% và 55,2%). Mẫu quá nhỏ để kiểm định: với 5 cặp, Wilcoxon hai phía không thể đạt p < 0,05. Nhóm giữ nguyên RQ và H0/H1. Mini-pilot dùng để kiểm tra quy trình và làm cơ sở chốt δ = 0,05 và N = 200 kênh mỗi chế độ (power ≈ 88,8% theo mô phỏng ở §6), không dùng để kết luận.

**Giới hạn diễn giải:** lượt xem trong YouNiverse là ảnh chụp lúc crawl (10–11/2019), không phải lượt xem tại thời điểm dự đoán. Kết quả là **đánh giá hồi cứu**, chưa phải bằng chứng cho dự báo trước khi đăng trong thực tế.

## §5 Experiment Protocol

*Người phụ trách: Cao Trần Anh Khoa (LR) — 5.1–5.2, 5.4–5.10 (đã hoàn thiện 29/12/2026); Đặng Hồng Phước (DG) — 5.3*

### 5.1. Công cụ, mô hình và môi trường tái lập

- **Môi trường khóa phiên bản** (theo `scripts/requirements.txt` và `scripts/README.md`, đã kiểm thử ngày 28/12/2026): Python 3.11.9, `numpy==2.4.6`, `pandas==3.1.2`, `scipy==1.15.3`, `pyarrow==27.0.0`, `lightgbm==4.6.0`. Khi bổ sung hai mô hình phụ ở Giai đoạn 3, khóa thêm phiên bản cố định của `scikit-learn` vào `scripts/requirements.txt` và `notes.md` trước khi chạy thực nghiệm chính.
- **Mô hình học máy:**
  - *Mô hình chính (dùng cho 2 kiểm định khẳng định ở §6.2–§6.3):* **LightGBM** (`objective="binary"`, xuất xác suất liên tục `score_ml` để tính ROC-AUC và nhãn nhị phân `pred_ml = 1[score_ml >= 0,5]`, chạy đơn luồng `num_threads=1` để bảo đảm tái lập từng byte).
  - *Mô hình phụ (mô tả và kiểm tra tính bền vững giữa các họ mô hình, không dùng để chọn p-value):* **Random Forest** và **Logistic Regression** (`scikit-learn`).
  - Không dùng mô hình ngôn ngữ lớn (LLM) trong bất kỳ bước dự đoán hay gán nhãn nào.
- **Mã nguồn chuẩn hóa và kiểm thử tự động (`scripts/`):**
  - `scripts/labels_and_heuristics.py`: tính `ref_median`, nhãn `label`, ba luật đối chứng (`h_maj`, `h_last`, `h_0`) và cờ trùng ngày đăng `flag_same_day_uploads`; đã duyệt và kiểm thử tự động qua 8 ca kiểm thử tổng hợp tại `scripts/tests/test_labels_and_heuristics.py` (gồm 3 ca tính tay trong `scripts/README.md`, điều kiện đủ $2k$ video lịch sử, chống rò rỉ giữa kênh và xử lý giá trị thiếu/âm).
  - `scripts/compute_metric.py`: tính accuracy/F1/AUC theo kênh, Wilcoxon signed-rank ghép cặp, rank-biserial $r$ và hiệu chỉnh Holm (`scripts/tests/test_compute_metric.py`).
  - `scripts/mini_pilot.py`: đường ống đầu-cuối trên dữ liệu YouNiverse gốc, đã chạy tái lập giống nhau từng byte trên 10 kênh (`team-synthesis/mini-pilot.md`, `scripts/tests/test_mini_pilot.py`).

### 5.2. Prompt

Không áp dụng. Thực nghiệm hoàn toàn dùng học máy dạng bảng có giám sát và các luật heuristic xác định; không sử dụng LLM để sinh dự đoán hay chấm nhãn.

### 5.3. Dữ liệu và pipeline *(phần của Đặng Hồng Phước — DG, giữ nguyên bản nháp chờ DG cập nhật)*

YouNiverse (Horta Ribeiro & West, ICWSM 2021; Zenodo 4650046; version 1.1, license CC BY 4.0). File dùng: `df_channels_en.tsv.gz` (6,0 MB), `df_timeseries_en.tsv.gz` (571,1 MB), `yt_metadata_helper.feather` (2.831 MB) — tổng ≈ 3,4 GB, không cần file comments (> 77 GB) hay file văn bản 13,6 GB trừ khi dùng đặc trưng tiêu đề/tag (xem `data/raw/README.md`). Chọn kênh: tất cả kênh có 10k–100k subscriber tại tuần đăng video *[hoặc lấy mẫu phân tầng theo category nếu quá lớn]*. Video: đăng 01/2017 – 07/2019 *[chờ chốt]* để lượt xem lúc crawl gần bão hoà. Nhãn: 1 nếu views > median views của **k = [10]** video liền trước cùng kênh. Đặc trưng: thời lượng, category, ngày/giờ đăng, độ dài tiêu đề/mô tả, số tag; lịch sử kênh (median/mean log-views k video trước, tỷ lệ vượt median gần đây, khoảng cách giữa hai lần đăng, subscriber tuần đăng, tuổi kênh).

### 5.4. Gán nhãn tự động và điều kiện lịch sử sạch

- Không cần gán nhãn tay; nhãn nhị phân $y_{c,t} \in \{0, 1\}$ được tính hoàn toàn tự động qua `scripts/labels_and_heuristics.py:add_labels()` trên dữ liệu đã sắp theo `(channel_id, upload_date, video_id)`:
  $$\text{ref\_median}_{c,t} = \operatorname{median}(v_{c,t-k}, \dots, v_{c,t-1}), \qquad y_{c,t} = \mathbb{I}\!\left[v_{c,t} > \text{ref\_median}_{c,t}\right]$$
  chỉ dùng đúng $k$ video hợp lệ liền trước (`shift(1)`, không bao gồm video đích) và bất đẳng thức chặt `>` (bằng đúng median gán `0`).
- **Xử lý thiếu/lỗi và độ dài lịch sử:** bất kỳ dòng nào thiếu đủ $k$ video hợp lệ trước đó, hoặc có `view_count` thiếu (`NaN`), âm hay không hữu hạn, đều nhận `label = NaN` (tuyệt đối không gán mặc định `0`). Vì `H-maj` đòi hỏi đủ $k$ nhãn quá khứ hợp lệ (`require_full_history=True`) và mỗi nhãn quá khứ lại cần $k$ video trước nó, video sớm nhất đủ điều kiện đưa vào đánh giá là video thứ $2k + 1$ của chuỗi sạch liên tiếp (với $k = 10$ là video thứ **21**, khớp §6.1).
- **Trùng ngày đăng:** do `yt_metadata_helper.feather` chỉ lưu `upload_date` ở mức ngày (`00:00:00`), thứ tự giữa hai video đăng cùng ngày của cùng một kênh không xác định được từ dữ liệu. Pipeline dùng `flag_same_day_uploads()` và loại mọi cửa sổ $2k + 1$ chứa ngày đăng trùng hoặc `video_id` trùng/thiếu, đồng thời ghi log số video và số kênh bị loại ở từng bước lọc.

### 5.5. Số lần chạy và kiểm soát tính ngẫu nhiên

- Chạy cố định **$K = 5$ seed** đã khóa trước cho mô hình ML (dãy liên tiếp từ seed gốc, ví dụ `20261228..20261232` như mini-pilot; cố định seed cho chia mẫu, bagging, chọn đặc trưng và `num_threads=1`). Các luật heuristic mang tính tất định nên không phụ thuộc seed.
- Ở mini-pilot, báo cáo **trung vị qua 5 seed** (kèm khoảng min–max) và kiểm tra độ ổn định theo từng seed (`mini-pilot.md`). Ở thực nghiệm chính, lấy **trung vị accuracy qua 5 seed trên cùng tập video của từng kênh** trước khi tính chênh lệch ghép cặp $d_i$ để mỗi chế độ chỉ kiểm định Wilcoxon đúng một lần (khớp §6.2). Tuyệt đối **không** gộp 5 seed trên cùng tập kênh thành $5N$ cặp độc lập và không chọn seed theo p-value.

### 5.6. Thứ tự chạy và quy trình thực thi

Mọi cấu hình chạy trên cùng tập kênh/video đã qua bước lọc và kiểm toán độc lập theo đúng 4 bước nối tiếp:

1. **Xác thực đầu vào và tạo nhãn:** kiểm tra SHA-256 của 3 file YouNiverse gốc (`data/raw/README.md`), ghép điều kiện tuần 10.000–100.000 subscriber, chạy `add_labels()` và `add_heuristics(require_full_history=True)`, lọc cửa sổ $2k+1$ sạch và chạy hàm kiểm toán độc lập `audit()` xác nhận lại từng nhãn và luật trên tập cuối.
2. **Tách tập theo hai chế độ:**
   - *Kênh đã thấy (`seen`):* tách theo thời gian nghiêm ngặt trong từng kênh ($\max t_{\text{train}} < \min t_{\text{test}}$).
   - *Kênh chưa thấy (`unseen`):* tách theo `GroupKFold` trên `channel_id` (tập kênh huấn luyện và kiểm tra hoàn toàn rời nhau; mọi bước imputation, encoding, scaling và chọn siêu tham số chỉ khớp trên fold huấn luyện).
3. **Huấn luyện và sinh dự đoán:** lần lượt huấn luyện mô hình chính (LightGBM) và mô hình phụ (RF, LR) qua đủ $K = 5$ seed; xuất dự đoán ngoài mẫu định dạng chuẩn (`split, channel_id, video_id, label, pred_ml, score_ml, h_maj, h_last, h_0`) vào thư mục chạy mới (từ chối ghi đè thư mục cũ).
4. **Đánh giá và lưu nhật ký:** chạy `scripts/compute_metric.py` để sinh `channels.csv`, `summary.csv`, `comparisons.csv`; ghi phiên bản thư viện, tham số, thời gian chạy và thống kê loại bỏ vào log và `notes.md`.

### 5.7. Đạo đức nghiên cứu

- Nghiên cứu không có người tham gia thí nghiệm và không can thiệp lên hệ thống YouTube đang vận hành.
- Toàn bộ dữ liệu sử dụng là tập công khai YouNiverse v1.1 (Zenodo 4650046, giấy phép CC BY 4.0, trích dẫn đầy đủ Horta Ribeiro & West, 2021); không thu thập bình luận hay dữ liệu định danh cá nhân người xem, không vượt cơ chế bảo vệ nền tảng.
- Cam kết công bố đầy đủ cả kết quả âm (nếu không bác bỏ $H_0$ hoặc ML kém hơn luật heuristic) và công khai mã nguồn/danh sách kênh để tái lập.

### 5.8. Đối chứng công bằng (thống nhất với §6.1–§6.2 và `scripts/compute_metric.py`)

Mọi mô hình ML và luật heuristic được chấm trên **cùng tập video kiểm tra hợp lệ** (đủ $2k$ video lịch sử sạch) trong cùng chế độ `seen`/`unseen`, không truy cập bất kỳ biến tương lai nào:

- **`H-maj` (đối chứng chính — khóa trước cho 2 phép kiểm định khẳng định + Holm ở §6.2–§6.3):** đoán `1` nếu có ít nhất $50\%$ trong đúng $k$ nhãn liền trước của chính kênh bằng `1` ($2 \sum_{j=1}^{k} y_{c,t-j} \ge k$, tính bằng tổng nguyên trong `labels_and_heuristics.py` để tránh sai số dấu phẩy động), ngược lại đoán `0`. Được chọn làm đối chứng chính vì dùng cùng độ dài lịch sử $k$ với định nghĩa nhãn.
- **`H-last` (đối chứng phụ, chỉ mô tả):** lặp lại nhãn của video liền trước cùng kênh ($\hat{y}_{c,t} = y_{c,t-1}$).
- **`H-0` (đối chứng phụ, chỉ mô tả — đã thống nhất với §6.1 và `compute_metric.py`):** luật hằng số **luôn đoán `0`** ("không vượt median"). Quy ước này nhất quán hoàn toàn với kiểm tra `h_0 == 0` trong `scripts/compute_metric.py`, tránh mơ hồ khi lớp đa số biến thiên theo từng kênh/fold, và phù hợp bản chất bất đẳng thức chặt `>` trên phân phối lượt xem lệch phải (mini-pilot ghi nhận tỷ lệ lớp `1` là 43,6% trên seen và 45,0% trên unseen). Nếu cần so thêm luật lớp đa số học từ tập huấn luyện, sẽ tách thành phân tích thăm dò riêng.

### 5.9. Metric không tự xác nhận và hàng rào chống rò rỉ đặc trưng

- Accuracy theo kênh (metric chính), F1 lớp 1 và ROC-AUC (metric phụ) đều tính trên nhãn suy trực tiếp từ `view_count` thật trong dữ liệu gốc, không dùng mô hình hay LLM làm giám khảo.
- **Hàng rào kiểm tra tự động trước khi huấn luyện:** assert loại bỏ tuyệt đối mọi trường sau khi đăng của video đích (`view_count`, `like_count`, `dislike_count`, `comment_count`), không dùng `subscribers_cc` lúc crawl làm đặc trưng hay bộ lọc, và không dùng thống kê tính trên cả tập kiểm tra.
- **Minh bạch tính hồi cứu (retrospective scope):** do `view_count` của cả video đích lẫn $k$ video lịch sử trong YouNiverse đều là ảnh chụp tại ngày crawl cuối 2019 (thiếu chuỗi lượt xem theo ngày của từng video), mọi đặc trưng lịch sử lượt xem và nhãn quá khứ đều được báo cáo rõ là **đánh giá hồi cứu** (khớp §6.1 và `mini-pilot.md`), không diễn giải quá mức thành hiệu quả triển khai thời gian thực trước khi đăng.

### 5.10. Phân loại thất bại (`fail_type`) và quy tắc dừng

- **Phân loại thất bại:** mọi lỗi hoặc ngoại lệ loại bỏ bản ghi trong quá trình chạy được gán mã `fail_type` cố định trong log và tóm tắt ở `notes.md`:
  - `DATA_INTEGRITY`: sai SHA-256 file gốc, thiếu cột bắt buộc, lỗi parse ngày, hoặc `view_count` thiếu/âm/không hữu hạn.
  - `HISTORY_INCOMPLETE`: kênh hoặc video không đủ $2k$ video lịch sử liên tiếp đạt điều kiện 10k–100k subscriber.
  - `AMBIGUOUS_ORDER`: trùng `upload_date` giữa các video trong cùng cửa sổ $2k+1$ của cùng kênh (phát hiện bởi `flag_same_day_uploads()`).
  - `SPLIT_LEAKAGE`: vi phạm mốc thời gian (`max_train >= min_test`), trùng `video_id`, hoặc có kênh giao nhau giữa train và unseen test — chương trình dừng ngay bằng `ValueError`.
  - `MODEL_RUNTIME`: lỗi huấn luyện, tràn bộ nhớ (OOM) hoặc vượt giới hạn thời gian chạy.
  - `METRIC_UNDEFINED`: kênh kiểm tra chỉ có một lớp (ROC-AUC không xác định) hoặc $2\text{TP}+\text{FP}+\text{FN}=0$ (F1 để trống `N/A` theo §6.2, không thay bằng 0).
- **Quy tắc dừng:** thực thi trọn vẹn toàn bộ $N$ kênh hợp lệ (sau khi chốt cỡ mẫu và $\delta$ theo §6.4) $\times$ $K = 5$ seed cho cả hai chế độ `seen` và `unseen`. Không dừng sớm khi quan sát thấy $p < 0{,}05$ và không bổ sung/lược bớt kênh hay seed sau khi đã xem kết quả kiểm định. Mọi điều chỉnh phạm vi do giới hạn phần cứng (như lấy mẫu phân tầng) phải ghi thành amendment trong `notes.md` trước khi chạy lại.

## §6 Evaluation Plan

*Vũ Tiến Đơn (MS) · G3, dự thảo 31/12 theo [scope-traceability](scope-traceability.md) dòng 6–12, chờ thống nhất với §4–5 và GVHD trước khi chạy.*

### 6.1. Đại lượng chính và chọn đối chứng

Dùng **ROC-AUC macro theo kênh**. Trong từng chế độ, tính AUC từ điểm số trước ngưỡng trên cùng video, hòa hạng tính 0,5. Lấy trung vị AUC qua 5 seed trên từng kênh cho mỗi phương pháp, rồi trung bình đều các kênh có cả hai lớp. Báo tổng số kênh, số hợp lệ, số video và số dương. Kênh một lớp có AUC không xác định. Không gộp seed thành quan sát mới.

Đề xuất chọn một P trong P1/P2 và một R trong R1/R2 trên validation độc lập bằng trung bình đều hai macro-AUC seen và unseen. Hòa chọn P1 hoặc R1. Khóa cùng một cặp cho cả hai chế độ và mọi biến thể trước khi mở final test. Validation unseen phải dùng kênh riêng với test unseen. Khi cross-validation lồng nhau, cần khóa cách chọn trong từng vòng ngoài trước khi áp dụng. R1/R2 phải cho điểm từng đích, định nghĩa chiều điểm, quy tắc hòa và fallback. Không coi phương án chưa đăng là quan sát có nhãn. Nhánh A chỉ đánh giá hồi cứu. Nhánh B chỉ dùng đối chứng khả dụng đúng thời điểm. Nhánh C phụ thuộc dữ liệu.

### 6.2. So sánh ghép cặp và tiêu chí dùng scorer

Với từng kênh i, dᵢ = AUC(P) − AUC(R). Báo Δ = trung bình dᵢ, trung vị dᵢ và số hòa. Bootstrap 10.000 lần lấy có hoàn lại các kênh trong từng chế độ, giữ nguyên cặp P/R và mọi seed. CI 95% là phân vị 2,5% và 97,5% của Δ. Đây là CI có điều kiện trên các mô hình đã fit. Kiểm tra độ nhạy bằng sai số chuẩn cụm theo fold và phân tích theo giai đoạn. Khi ít fold hoặc tập huấn luyện chồng lấn, chưa thể giả định cụm độc lập. Nếu kết luận thiếu ổn định, báo chưa đủ bằng chứng.

Theo v2, từng chế độ phải đồng thời đạt **Δ ≥ 0,03 và cận dưới CI 95% > 0**. Không diễn giải thành chứng minh Δ thật vượt 0,03. Chỉ đề nghị dùng scorer nếu cả hai chế độ đạt và đa số biến thể đã khóa cũng đạt trên cả hai. Nếu thiếu bằng chứng, giữ rule-based hoặc từ chối gợi ý. Chốt danh sách biến thể và mẫu số trước test theo dòng 11 của bảng scope. Không đổi đối chứng theo kết quả test. Ngưỡng accuracy 0,05 thuộc thiết kế cũ.

### 6.3. Phân tích phụ

Báo accuracy, balanced accuracy, F1 lớp 1, AUPRC, precision trong top 20%, Brier và calibration khi có xác suất hợp lệ. Ghi mẫu số cho từng metric, để trống nếu không xác định. H-maj, H-last, H-0 và tỷ lệ lịch sử có smoothing là đối chứng bổ sung. H-0 không xếp hạng ứng viên. Kiểm định phụ trên dᵢ dùng Wilcoxon hai phía khi giả định đối xứng hợp lý, đối chiếu sign test và báo effect size, số hòa. Hiệu chỉnh Holm cho hai chế độ của cặp đã khóa. Không dùng p-value phụ để chọn scorer.

### 6.4. Power và tính khả thi

[Mô phỏng tổng hợp](../scripts/auc_power.py) xét N = 100, 200, 400, 800 kênh có AUC hợp lệ mỗi chế độ. Trong [54 kịch bản](../results/auc_power_synthetic.csv), 36 kịch bản cơ sở giả định 10 fold cân bằng, SD/ICC lần lượt 0,15/0, 0,15/0,05 và 0,20/0,10. Sinh dᵢ chuẩn với hiệu ứng fold chung, chặn trong [−1, 1], tương quan hai chế độ 0,5, dịch chuyển 0, 0,03 hoặc 0,05. Mỗi kịch bản dùng 2.000 lần mô phỏng và 499 lượt bootstrap mỗi lần để lập kế hoạch. Không ước lượng các tham số này từ mini-pilot.

Với N = 200, SD = 0,15, ICC = 0,05 và dịch chuyển 0,03, xác suất cận dưới dương ở cả hai chế độ là 60,70%. Khi yêu cầu thêm Δ quan sát ≥ 0,03 ở cả hai, còn 34,15%. Khi dịch chuyển 0, xác suất cận dưới dương ở một chế độ là 8,45%, cao hơn mức danh nghĩa 2,5%. Ở N = 400, dịch chuyển 0,03, xác suất hai cận dưới dương đạt 81,60% theo bootstrap kênh nhưng chỉ 38,70% theo kiểm tra cụm. Không chốt N từ CI có dấu hiệu quá hẹp. Đây là xác suất theo kịch bản cho một cặp cố định, chưa tính điều kiện đa số biến thể.

Thêm 18 kịch bản thay số cụm giả định ở N = 400 và 800. Với N = 400, SD = 0,15, ICC = 0,05 và dịch chuyển 0,03, tỷ lệ hai cận dưới theo cụm cùng dương là 12,65%, 38,70%, 64,75% và 84,00% ở 5, 10, 20 và 40 cụm độc lập. Đây là kiểm tra độ nhạy. Tăng số fold trên dữ liệu có tập train chồng lấn không tạo ra số cụm độc lập tương ứng.

### 6.5. Kiểm tra khả thi ngày 02/01/2027 · chờ xác nhận split

[Đếm từ metadata thật](../results/auc_feasibility.csv) trên 43.605 kênh có đích đủ title và tags theo G1, k = 20. Tạm yêu cầu ít nhất 20/5/10 đích theo ba kỳ. Với validation từ 01/10/2018 và test từ 01/01/2019, 6.265 kênh đủ số đích. Trong kỳ test có 11 kênh chỉ lớp 0, 6 chỉ lớp 1 và **6.248 kênh đủ hai lớp** (176.627 đích). Khi tăng tối thiểu test lên 20, còn 3.585 kênh đủ hai lớp. Với 70/10/20 từng kênh, mức 20/5/10 cho 16.157 kênh đủ hai lớp nhưng không bảo đảm cutoff lịch chung. Ưu tiên cutoff chung để kiểm soát thời gian. Các mốc là kịch bản khả thi, chưa khóa.

Các số trên là trần ứng viên cho tập đích chung trước tách kênh validation, loại pilot và kiểm tra dữ liệu đặc trưng. Không chọn ID theo nhãn test. Báo số kênh một lớp và mọi trường hợp thiếu điểm. Ở unseen, loại lịch sử của kênh test khỏi fit và tuning. N đếm kênh có AUC xác định mỗi chế độ, không cộng hai chế độ hoặc nhân 5 seed.

**Đề xuất lập kế hoạch N = 1.200 kênh đánh giá hợp lệ mỗi chế độ**, dùng cùng kênh khi thiết kế cho phép. [Tính độ nhạy](../results/auc_n_planning.csv) theo t không trung tâm trên trung bình cụm chuẩn, cân bằng, độc lập. Với Δ thật 0,03, SD 0,15 và ICC 0,05 giả định, cần tối thiểu 1.040 / 510 / 440 kênh cho 20 / 30 / 40 cụm để mỗi chế độ đạt xác suất ≥ 90% có cận dưới CI t 95% dương. Mốc 1.200 chia đều cho cả ba cấu hình và có dự phòng so với ngưỡng cao nhất. Cận dưới xác suất cả hai chế độ cùng dương ở 20 cụm là 82,14% theo bất đẳng thức hợp. Đây không phải xác suất đạt toàn bộ điều kiện adoption.

Nếu SD = 0,20 và ICC = 0,10, ngay cả 6.240 kênh chia đều cho 40 cụm cũng không đạt mục tiêu 90% mỗi chế độ. Số fold không tự xác lập số cụm độc lập. Chỉ khóa N sau khi đối chiếu split, mức phụ thuộc, kích thước cụm và số kênh khả dụng thật. Chạy lại kiểm tra độ nhạy nếu thiết kế thay đổi. [Cách tái lập](../scripts/README.md).

## §7 Threats to Validity

*Người phụ trách: Cao Trần Anh Khoa (LR — đã hoàn thiện 29/12/2026), Đặng Hồng Phước (DG — chờ rà soát bổ sung phần dữ liệu §5.3)*

| Loại | Threat (Nguy cơ đe dọa) | Cơ chế ảnh hưởng | Mitigation (Biện pháp giảm thiểu) |
|---|---|---|---|
| **Construct** | **Lượt xem là ảnh chụp lúc crawl cuối 2019 (retrospective snapshot)** | Video đăng trước vẫn có thể tích lũy lượt xem sau ngày dự đoán video đích; video mới đăng gần ngày crawl chưa bão hòa lượt xem. Cả nhãn $y$, đặc trưng lịch sử lượt xem lẫn `H-maj`/`H-last` đều chịu ảnh hưởng. | Giới hạn video đích đến hết `31/07/2019` (tối thiểu ~3 tháng trước đợt crawl 10–11/2019); so sánh trên cùng tập video giữa ML và heuristic; **khai báo rõ phạm vi đánh giá hồi cứu** và không suy rộng thành dự báo triển khai thời gian thực trước khi đăng. |
| **Construct** | **Độ lệch mốc tuần subscriber trong `df_timeseries_en.tsv.gz`** | Mốc thời gian tuần rơi vào 23:00 Chủ nhật hoặc 00:00–01:00 thứ Hai, chưa xác minh tuyệt đối đại diện đầu tuần hay cuối tuần; nếu là cuối tuần có thể chứa vài ngày sau ngày đăng. | Chuẩn hóa khóa tuần về thứ Hai gần nhất, không tự điền tuần thiếu; kiểm tra độ nhạy bằng mốc tuần đã kết thúc hoàn toàn trước ngày đăng (`t - 1 tuần`) khi dùng `subs` làm đặc trưng. |
| **Construct** | **Độ nhạy với độ dài cửa sổ $k$ và quy ước nhãn nhị phân** | Lựa chọn $k = 10$ và bất đẳng thức chặt `>` có thể làm thay đổi độ nhiễu nhãn và lợi thế của luật lịch sử. | Khóa $k = 10$ cho phân tích chính trước khi chạy và báo cáo bắt buộc phân tích độ nhạy với $k \in \{5, 10, 20\}$ trên cùng tập video đủ lịch sử (§6.4). |
| **Internal** | **Rò rỉ thông tin tương lai qua đặc trưng, chia tập hoặc tiền xử lý** | Dùng likes/comments/views của video đích, dùng `subscribers_cc` lúc crawl, để cùng kênh xuất hiện ở train và unseen test, hoặc chuẩn hóa/tinh chỉnh siêu tham số trên toàn dữ liệu sẽ thổi phồng ảo accuracy của ML. | Tách nghiêm ngặt theo thời gian (`max_train < min_test`) cho `seen` và `GroupKFold` theo `channel_id` cho `unseen`; khóa tiền xử lý và chọn siêu tham số bên trong fold huấn luyện; kiểm tra tự động qua `audit()` và bộ unit test (`scripts/tests/`). |
| **Internal** | **Thứ tự đăng mơ hồ khi nhiều video đăng cùng ngày** | `yt_metadata_helper.feather` chỉ có ngày đăng (`00:00:00`); sắp xếp theo `video_id` không bảo đảm thứ tự đăng thật giữa hai video cùng ngày, dễ làm lệch `ref_median` và `h_last`. | Dùng `flag_same_day_uploads()` phát hiện và loại mọi cửa sổ $2k + 1$ chứa ngày đăng trùng trong cùng kênh; báo cáo rõ số dòng/kênh bị loại. |
| **Internal** | **Thiếu đặc trưng văn bản/hình ảnh trong file metadata nhẹ** | `yt_metadata_helper.feather` không chứa tiêu đề, mô tả, tag hay thumbnail; mô hình ML có thể yếu thế hơn mức tối ưu nếu chỉ dùng đặc trưng cấu trúc và lịch sử kênh. | Nêu rõ phạm vi đặc trưng phi văn bản là cấu hình cơ sở công bằng và khả tái lập; nếu mở rộng sang độ dài tiêu đề/mô tả/số tag từ `yt_metadata_en.jsonl.gz` (13,6 GB), đăng ký trước thành nhánh đối chiếu riêng trên cùng tập kênh. |
| **External** | **Giới hạn ngôn ngữ, thời kỳ (2017–2019) và định dạng nền tảng** | YouNiverse chỉ gồm kênh tiếng Anh giai đoạn trước cuối 2019 (trước sự phổ biến của YouTube Shorts và thay đổi thuật toán gợi ý sau 2020) và có thiên lệch theo danh sách kênh xếp hạng SocialBlade. | Giới hạn rõ phạm vi kết luận cho kênh tiếng Anh 10k–100k giai đoạn 2017–2019 (không suy rộng sang Shorts hay hệ sinh thái hiện tại); báo cáo phân rã theo nhóm con `category_cc` định nghĩa trước. |
| **External** | **Thiên lệch sống sót và kênh hoạt động đều (activity bias)** | Yêu cầu chuỗi sạch $\ge 21$ video trong khoảng 10k–100k subscriber (và đủ số video ở cả hai kỳ cho `seen`) loại bỏ kênh mới lập, kênh đăng thưa hoặc kênh đã bị xóa trước ngày crawl. | Công bố đầy đủ phễu lọc số kênh/video qua từng bước (từ 136.470 → 110.999 → 73.041 → $N$ cuối) và giới hạn diễn giải cho nhóm kênh hoạt động ổn định. |
| **Conclusion** | **Đa kiểm định và nguy cơ chọn lọc kết quả sau khi xem số liệu** | Kiểm định đồng thời nhiều luật heuristic, nhiều mô hình phụ, nhiều seed và nhiều nhóm con làm tăng sai lầm loại I. | Khóa trước đúng **2 phép kiểm định khẳng định** (LightGBM vs `H-maj` cho `seen` và `unseen`), áp dụng hiệu chỉnh **Holm** ($\alpha = 0{,}05$); mọi so sánh khác (`H-last`, `H-0`, RF/LR, `category_cc`) chỉ mô tả/thăm dò; chạy cố định 5 seed và báo trung vị qua seed, không gộp thành $5N$ cặp độc lập. |
| **Conclusion** | **Thiếu lực mẫu (low power), bất đối xứng chênh lệch $d_i$ và ngưỡng $\delta$** | Cỡ mẫu nhỏ (như mini-pilot 5 kênh/nhóm chỉ đạt p tối thiểu 0,0625) không đủ lực phát hiện khác biệt thực; phân phối $d_i$ lệch mạnh làm giảm hiệu lực diễn giải trung vị Wilcoxon. | Chốt $\delta > 0$ và mô phỏng lực mẫu (nhắm power $\ge 0{,}80$, có tính tỷ lệ hòa) trước thực nghiệm chính (§6.4); đối chiếu thêm bằng kiểm định dấu nếu $d_i$ bất đối xứng rõ; báo độ nhạy ở $\delta \pm \varepsilon$ và xếp loại thăm dò nếu không đủ cỡ mẫu. |

## §8 Timeline, phân công, chi phí

*Người phụ trách: Lê Tuấn Kiệt (PL)*

| Giai đoạn | Việc | Người phụ trách | Mốc |
|---|---|---|---|
| 2 | rq-check từng người, rq-validation, tải YouNiverse, mini-pilot 10 kênh | Cả nhóm; Đơn tải dữ liệu và chạy mini-pilot | Xong 29/12/2026 |
| 3 | Chốt δ = 0,05, N = 200 kênh/chế độ, H-0 luôn đoán 0 (xong 29/12); proposal.md v1.0; proposal_en.docx (≤ 10 trang, template GVHD); 6 slide; trang cam kết AI; tag `proposal-v1` | PL ghép và nộp; MS chốt δ, N; RW + PL làm slide | 30/12/2026 (nội bộ) · *[hạn GVHD]* |
| 4 | Dựng tập dữ liệu đầy đủ, đặc trưng trước khi đăng, chạy LightGBM/RF/LR và 3 luật trên kênh đã thấy và chưa thấy | DG (dữ liệu), LR (mô hình) | *[mốc GVHD]* |
| 5 | Thống kê (Wilcoxon, Holm, r), phân tích độ nhạy k = 5, 20 | MS | *[mốc GVHD]* |
| 6 | Viết báo cáo, slide bảo vệ cuối | RW, PL | *[mốc GVHD]* |

**Phân công theo vai:** PL Lê Tuấn Kiệt (điều phối, §1, §4, §8, ghép bản); DG Đặng Hồng Phước (dữ liệu, §5.3); LR Cao Trần Anh Khoa (mô hình, §5, §7); MS Vũ Tiến Đơn (thống kê, §6); RW Nguyễn Phan Huy Bách (§2–§3, viết báo cáo). Việc chia lại khi vắng mặt ghi ở `notes.md`.

**Chi phí:** 0 USD API. Tài nguyên: tải ≈ 3,4 GB YouNiverse (13,6 GB thêm nếu dùng đặc trưng văn bản), máy cá nhân/Colab.
**Dự phòng:** không tải được đủ dữ liệu → lấy mẫu phân tầng số kênh (qua amendment); dataset dự phòng: tự thu bằng YouTube Data API v3 (chỉ đổi qua amendment).
