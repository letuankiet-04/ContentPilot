# Search log: DangHongPhuoc

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

## Mẫu

- Ngày:
- Nguồn:
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```

  ```
- Bộ lọc:
- Số kết quả:
- Người thực hiện:
- Lý do quyết định:

## Lượt tìm

### Lượt 1 · IEEE Xplore · String B′ (chính thức)

- Ngày: 2026-12-18
- Nguồn: IEEE Xplore
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```
  ("YouTube" OR "YouNiverse") AND ("machine learning" OR "deep learning" OR "neural network" OR "gradient boosting" OR "regression model") AND ("view count" OR "video views" OR "video popularity" OR "popularity prediction" OR "video performance")
  ```
- Bộ lọc: Year 2017–2026 (IC-Y). Trường tìm: All Metadata (lệch protocol Title/Abstract/Keyword, xem lý do). Không lọc loại ấn phẩm.
- Số khối: 3 (P AND I AND O; không có khối C)
- Số kết quả: 42 (Conferences 32, Journals 9, Magazines 1)
- Cách xuất: Export → Citations → BibTeX, "Citation and Abstract", chọn cả 42 kết quả trên một trang (rowsPerPage=50). Tab Results (CSV) yêu cầu đăng nhập IEEE nên không dùng. File gốc: SLR/ieee_export_2026-12-18.bib (42 entry: 32 @INPROCEEDINGS, 10 @ARTICLE).
- Chuyển vào 01_all_records.csv: 42 dòng, IEEE-0001 đến IEEE-0042 theo thứ tự xuất (Relevance); url = https://ieeexplore.ieee.org/document/<số bài>; source = search; notes = IEEE Xplore.
- Kiểm ô trống (2026-12-18): doi 0/42, abstract 0/42, year 0/42
- Bỏ trùng trong nguồn (EC-D, bước 4, 2026-12-18): tool Zotero desktop; import SLR/ieee_export_2026-12-18.bib vào collection ieee_export_2026-12-18, mục Duplicate Items (dò theo DOI, tên, tác giả, năm): 0 mục. Trước 42, sau 42, loại 0. Không có cặp bản hội nghị / bản tạp chí mở rộng của cùng nghiên cứu. Bỏ trùng giữa các nguồn do PL làm khi gộp.
- Paper dẫn chứng trên thẻ RQ: chưa thêm (chờ danh sách).
- Người thực hiện: Đặng Hồng Phước
- Lý do quyết định: chạy String B′ đã chốt ở review-protocol.md mục 3, giữ nguyên từ khóa. All Metadata bao trùm Title/Abstract/Keyword nên không mất bài, chỉ thêm record nhiễu để loại ở vòng 1; 42 record đủ nhỏ để sàng; giới hạn từng trường bằng tiền tố "Document Title"/"Abstract"/"Author Keywords" làm chuỗi quá dài so với giới hạn từ khóa của IEEE. Cần báo PL về việc lệch trường tìm. Toàn bộ 42 record export CSV vào 01_all_records.csv (IEEE-0001 đến IEEE-0042).

### Chạy thử trên IEEE Xplore (không dùng, không export)

| Ngày | Chuỗi | Số kết quả | Lý do không dùng |
|---|---|---|---|
| 2026-12-18 | String A (review-protocol.md mục 3): `("recommender system" OR "recommendation algorithm" OR personalization) AND (TikTok OR YouTube) AND (audit OR "sock puppet" OR "algorithmic auditing")` | 3 | Chuỗi gốc từ thẻ RQ cũ, về audit hệ gợi ý; không khớp P/I/O của RQ hiện tại, và bài hệ gợi ý thuộc EC-O(1). |
| 2026-12-18 | String B (review-protocol.md mục 3): `("YouTube" OR "YouNiverse") AND ("view count" OR "video views" OR popularity OR "video performance") AND ("machine learning" OR prediction) AND (heuristic OR baseline)` | 25 | Có khối C `(heuristic OR baseline)`, trái RBL-1 bước 2; team đã thay bằng String B′. |

## Full text chưa lấy được (bước 5)

- Ngày ghi: 2026-12-20
- Tình trạng: 21/25 bài INCLUDE + Unsure vòng 1 đã có PDF trong SLR/papers/. Ban đầu Đặng Hồng Phước báo 5 bài dưới đây không tải được; IEEE-0024 sau đó đã tải được (2026-12-20), còn thiếu 4 bài.
- Đã tra bản mở (Đặng Hồng Phước chạy, dùng Claude Code, 2026-12-20): OpenAlex và Semantic Scholar theo DOI, arXiv theo tiêu đề.
- Thư viện trường, Unpaywall, trang tác giả: Đặng Hồng Phước báo đã thử hết, không lấy được 4 bài (2026-12-20).
- Quyết định (Đặng Hồng Phước, 2026-12-20): loại IEEE-0002, IEEE-0007, IEEE-0009, IEEE-0035 ở vòng 2 theo EC-A; đã ghi v2_decision = EXCLUDE, reason_v2 = EC-A trong 02_after_screening_v1.csv.

| record_id | DOI | Vòng 1 | OpenAlex / Semantic Scholar | arXiv | Thư viện trường | Unpaywall | Trang tác giả | Kết luận |
|---|---|---|---|---|---|---|---|---|
| IEEE-0002 | 10.1109/AIDE69088.2026.11544851 | INCLUDE | Không có bản mở | Không thấy | Đã thử, không có | Đã thử, không có | Đã thử, không có | EXCLUDE vòng 2, EC-A |
| IEEE-0007 | 10.1109/ICITR64794.2024.10857802 | Unsure | Không có bản mở | Không thấy | Đã thử, không có | Đã thử, không có | Đã thử, không có | EXCLUDE vòng 2, EC-A |
| IEEE-0009 | 10.1109/ICERA72709.2026.11666734 | INCLUDE | Không có bản mở | Không thấy | Đã thử, không có | Đã thử, không có | Đã thử, không có | EXCLUDE vòng 2, EC-A |
| IEEE-0024 | 10.1109/TCSS.2023.3289410 | INCLUDE | Có bản mở (hybrid) trên IEEE Xplore: https://ieeexplore.ieee.org/document/10173777 | Không thấy | Không cần | Không cần | Không cần | Đã có PDF: papers/Jang_2024_BrandThumbnails.pdf |
| IEEE-0035 | 10.1109/IIAI-AAI-Winter69777.2025.00025 | INCLUDE | Không có bản mở | Không thấy | Đã thử, không có | Đã thử, không có | Đã thử, không có | EXCLUDE vòng 2, EC-A |

## Sàng vòng 2 (bước 6)

- Ngày: 2026-12-20
- Người quyết định: Đặng Hồng Phước (duyệt toàn bộ 21 đề xuất của Claude Code, xem mục "Dùng tool AI").
- Kết quả: 25 record vào vòng 2; INCLUDE 13, EXCLUDE 12 (EC-A 4, IC-P 3, IC-I 2, EC-D 1, EC-O(1) 1, IC-E 1).
- Cách ghi near_rq: P = video/kênh YouTube; I = học máy có giám sát; C = có so với luật heuristic đơn giản (không thấy bài nào có); O = phân lớp video có đạt một mức xem/độ phổ biến hay không (hồi quy số view không tính là khớp O). Cách hiểu O này chờ nhóm thống nhất.
- Ứng viên phản chứng (near_rq từ 3 yếu tố, đều là P I O), cần báo PL ghi vào team-synthesis/rq-evidence-map.md: IEEE-0004 (10.1109/GEM66882.2025.11155646), IEEE-0012 (10.1109/Confluence52989.2022.9734220), IEEE-0015 (10.1109/TBC.2022.3231100).
- Bài cần xem lại khi kiểm chéo:
  - IEEE-0010 (EC-D): bảng R² trùng gần hết với IEEE-0011, nội dung rất giống, không trích dẫn IEEE-0011. Cần báo PL.
  - IEEE-0034 (IC-I): có bảng điểm nhưng không thấy mô tả cách huấn luyện và đánh giá.
  - IEEE-0014 (EC-O(1)): hệ gợi ý influencer, không nêu rõ biến cần dự đoán.
  - IEEE-0006 (IC-P): nhãn là Like/Dislike, không giải thích liên hệ với độ phổ biến.
  - IEEE-0038 (IC-E): ban đầu INCLUDE, Đặng Hồng Phước đổi thành EXCLUDE cùng ngày. Độ chính xác dự đoán view 72% chỉ nằm trong lời văn; Table 4 chỉ có tham số mô hình lan truyền.
- Đổi quyết định vòng 1 của IEEE-0015 (Đặng Hồng Phước, 2026-12-20): từ Unsure thành INCLUDE trong cả 01, 02 và 03. Ban đầu ghi Unsure vì abstract không nêu nền tảng (IC-P?); full text cho thấy dữ liệu là video trending của YouTube. Vẫn 25 bài vào vòng 2, nay gồm 17 INCLUDE và 8 Unsure. Quyết định vòng 2 không đổi. Đã hoàn lại cùng ngày (mục "Sửa trước khi merge"): số hiện tại là 16 INCLUDE và 9 Unsure.

### Vòng 2 cho 10 bài snowball (bước 8, 2026-12-24)

- Vòng 1 do Cao Trần Anh Khoa sàng (nhánh rbl1/cao-tran-anh-khoa, commit 241d1c3): 15 bài gồm 2 INCLUDE, 8 Unsure, 5 EXCLUDE. Đã chép screen_v1 và reason_v1 của Khoa sang 01, thêm 10 dòng INCLUDE/Unsure vào 02 (25 + 10 = 35 dòng).
- Trạng thái: Đặng Hồng Phước dùng Claude Code đề xuất và ghi vào CSV (2026-12-24). Đặng Hồng Phước duyệt cả 7 quyết định ngày 2026-12-25: giữ IEEE-SB-0009; loại IEEE-SB-0001, 0002, 0003, 0004, 0005, 0008. Ba bài Unsure chưa quyết.
- Kết quả tạm: INCLUDE 1, EXCLUDE 6 (đều EC-O(4)), Unsure 3 (chưa có full text).

| record_id | v2_decision | Mã | near_rq | Căn cứ | Bản đã đọc |
|---|---|---|---|---|---|
| IEEE-SB-0001 | EXCLUDE | EC-O(4) | | 4.090 video của trang Facebook NowThisNews và 38.182 bài báo; không có YouTube | Preprint arXiv 1707.06806 |
| IEEE-SB-0002 | EXCLUDE | EC-O(4) | | 8.955 video Tencent Video và microblog Sina Weibo; không có YouTube | Bản đã đăng, kho PolyU (hdl 10397/87624) |
| IEEE-SB-0003 | EXCLUDE | EC-O(4) | | Abstract ghi chỉ đánh giá trên dữ liệu iQIYI | Chỉ abstract, không có bản mở |
| IEEE-SB-0004 | EXCLUDE | EC-O(4) | | Dữ liệu Vine (NUS) và Xigua; README repo HMMVED của tác giả ghi cùng hai bộ này | Preprint arXiv 2003.12724 (bản trước, khác tiêu đề) |
| IEEE-SB-0005 | EXCLUDE | EC-O(4) | | 37.042 video Facebook của hơn 160 nhà sáng tạo (mục IV.A); không có YouTube | PDF bản đã đăng: papers/Bielski_2018_SelfAttentionPopularity.pdf (Phước tải 2026-12-24) |
| IEEE-SB-0008 | EXCLUDE | EC-O(4) | | Abstract ghi dữ liệu thu từ Bilibili; repo RolyPo1y/TIML cũng chỉ có Bilibili | Chỉ abstract trên trang Springer |
| IEEE-SB-0009 | INCLUDE | | P I O | 12.589 YouTube Shorts, phân lớp phổ biến / không phổ biến bằng stacked ensemble, 5-fold CV, có số trong Table 7–12 | Toàn văn trên MDPI |
| IEEE-SB-0012 | Unsure | | | Chưa rõ video giáo dục lấy từ nền tảng nào | Chưa có full text |
| IEEE-SB-0013 | Unsure | | | Abstract có dấu hiệu P I O (YouTube Shorts, học máy, F1 và accuracy) | Chưa có full text |
| IEEE-SB-0015 | Unsure | | | Abstract khớp P I (khoảng 15.000 video YouTube trên Kaggle, 5 mô hình); chưa kiểm được cách chia dữ liệu và bảng kết quả | Chưa có full text |

- Ứng viên phản chứng mới, cần báo PL: IEEE-SB-0009 (10.3390/app16094160), near_rq = P I O.
  - Nhãn: 15% video có điểm phổ biến cao nhất, tính từ lượt xem trung bình mỗi ngày chia cho số người đăng ký. Không dùng mốc median của kênh, không tách kênh chưa thấy, không so với luật heuristic.
  - Nghi rò rỉ: Subset A đưa videoViewCount và subscriberCount vào đặc trưng, trong khi nhãn tính từ hai đại lượng này. Chỉ dùng metadata đã đạt accuracy 0,979, gần bằng mô hình đầy đủ 0,980 (Table 10). Subset B bỏ lượt xem của video nhưng còn like và comment: accuracy 0,949 (Table 8).
  - Bài dùng lại bộ dữ liệu của IEEE-SB-0013 (AMPS), nên hai bài không độc lập về dữ liệu.
- IEEE-SB-0001 bị loại vì nền tảng, nhưng cách gán nhãn gần với O của RQ: "phổ biến" là vượt median lượt xem theo tháng. BiLSTM đạt accuracy 0,6711, BoW + SVM đạt 0,5832 (Table 1). Nên báo PL để tham khảo cách gán nhãn.
- IEEE-SB-0005 cũng bị loại vì nền tảng và cũng gán nhãn theo median: log2 của lượt xem chia số người theo dõi, chia hai lớp ở median của toàn bộ dữ liệu (không phải median của từng kênh). Đặc trưng chỉ lấy từ khung hình và tiêu đề, tức là có trước khi đăng.
- IEEE-SB-0003: reason_v1 của Khoa ghi abstract không nêu nền tảng, nhưng câu gần cuối abstract có nêu iQIYI. Giữ nguyên quyết định vòng 1. Kiệt cũng đã loại bài này theo EC-O(4) (LeTuanKiet SB-0048).
- Bài trùng DOI với record của Kiệt: IEEE-SB-0002 = SB-0046 (Kiệt đang chờ full text, có thể dùng bản PolyU ở trên), IEEE-SB-0003 = SB-0048, IEEE-SB-0013 = OA-0097, IEEE-SB-0015 = OA-0026.

Full text còn thiếu (tra lại 2026-12-25; chưa ghi EC-A vì chưa thử thư viện trường và chưa hỏi tác giả):

| record_id | DOI | OpenAlex / Semantic Scholar | arXiv | Trang nhà xuất bản | Thư viện trường | Unpaywall | Trang tác giả |
|---|---|---|---|---|---|---|---|
| IEEE-SB-0012 | 10.1016/j.eswa.2025.131027 | Không có bản mở | Không thấy | ScienceDirect: CAPTCHA | Chưa thử | Không có bản mở | Tìm web không thấy PDF |
| IEEE-SB-0013 | 10.1016/j.jretconser.2024.103778 | Không có bản mở | Không thấy | ScienceDirect: CAPTCHA (Kiệt thử 2026-12-19) | Chưa thử | Không có bản mở | Tìm web không thấy PDF |
| IEEE-SB-0015 | 10.1049/icp.2024.0947 | Không có bản mở | Không thấy | IET Digital Library: chặn truy cập tự động | Chưa thử | Không có bản mở | Tìm web không thấy PDF |

- Unpaywall: tra bằng unpaywall.org/<DOI>, cả ba DOI đều chuyển về trang nhà xuất bản, tức là không có bản mở.
- IEEE-SB-0012: chưa nguồn nào nêu nền tảng của video. Cần mở tay abstract trên ScienceDirect (công cụ bị CAPTCHA). Nếu bài chỉ dùng dữ liệu ngoài YouTube thì loại được theo EC-O(4) mà không cần full text, như IEEE-SB-0003 và 0008.
- IEEE-SB-0015: nhóm đang có quyết định vòng 1 trái nhau cho cùng DOI. Khoa (bài này) và Phước (OA-0026 của Kiệt) ghi INCLUDE. Bách (VTD-OA-0011 của Đơn) ghi EXCLUDE theo IC-P, vì biến đích là lượt xem quảng cáo (ad views) còn lượt xem video là đặc trưng đầu vào. Cần Kiệt chốt ad views có thuộc IC-P không.

## Sửa trước khi merge (2026-12-20, Lê Tuấn Kiệt làm thay Đặng Hồng Phước)

- Gộp nhánh rbl1/cao-tran-anh-khoa vào nhánh này, giải quyết xung đột ở 01_all_records.csv và 02_after_screening_v1.csv.
- Vòng 1 giữ quyết định của người sàng (Cao Trần Anh Khoa): IEEE-0015 trở lại Unsure (vòng 2 vẫn INCLUDE sau khi đọc full text, nên kết quả cuối không đổi); IEEE-0036 giữ reason_v1 = EC-O(4).
- Chép v2_decision, reason_v2, near_rq từ 02_after_screening_v1.csv sang 01_all_records.csv để 03 khớp với 01.
- Thêm query và retrieved_date cho 15 dòng snowball (IEEE-SB-0001..0015). screen_v1 của 15 dòng này để Khoa sàng.
- Soạn evidence-table.md cho 13 bài INCLUDE từ PDF trong papers/ (người chạy: Lê Tuấn Kiệt, dùng Claude). Phước cần đối chiếu các ô ghi "chưa trích được số".

## Đối chiếu evidence table (2026-12-25)

- Phạm vi: hai ô ghi "chưa trích được số" (IEEE-0024, IEEE-0039) và hai dòng cũng còn để ngỏ số (IEEE-0012 ghi "cần đối chiếu cột Table I", IEEE-0030 chỉ ghi "MAPE theo mô hình ở Table II–III").
- Trạng thái: Đặng Hồng Phước dùng Claude Code đọc bảng trong PDF và ghi vào evidence-table.md, chờ Đặng Hồng Phước xác nhận.

| record_id | Trước | Sau | Chỗ cần xem trong PDF |
|---|---|---|---|
| IEEE-0024 | "MAPE < 5%", không có số từng mô hình | MAPE train và test của 5 mô hình | Trang 7, Table VI (bảng là hình vẽ nên pdftotext không đọc được) |
| IEEE-0039 | Không có số; dataset N/A | Accuracy, F1, AUC của 6 mô hình; dataset là USvideos.csv, bài không báo số video | Trang 4, Table II; trang 3, mục III.1 |
| IEEE-0012 | "ROC AUC tới 91.12%" | 91.12% là accuracy 10-fold CV; ROC AUC của RF là 89.69% | Trang 4, Table I |
| IEEE-0030 | "11 mô hình, Gradient Boost accuracy 79.7%", 2 tập A/B | 5 mô hình, 3 tập A/B/C, RF tốt nhất. Con số 79.7% và 11 mô hình là của một bài khác được nhắc ở phần Introduction | Trang 5–6, Table II–IV; trang 2 (chỗ lấy nhầm) |

- Số cần thận trọng khi dùng:
  - IEEE-0039: confusion matrix ở Fig. 3 cho accuracy 0.75 (metadata-only) và 0.92 (Fusion + TCN), còn Table II ghi 0.83 và 0.93. Bài cũng nói nhãn trending nhị phân có sẵn trong USvideos.csv, nhưng hai mô tả công khai của file ([CMU](https://stat.cmu.edu/capstoneresearch/spring2022/315files_s22/team14.html), [cybertraining-dsc](https://cybertraining-dsc.github.io/report/fa20-523-327/project/project/)) không có cột này và cho biết file chỉ gồm video đã trending. Chưa mở file gốc để kiểm.
  - IEEE-0024: công thức (1) không nhân 100 nhưng Table VI ghi %. Fig. 5 cho thấy mô hình dự đoán lượt xem gốc (trục 1e7), nên MAPE 1.055 có thể là tỉ lệ (105,5%) chứ không phải 1,055%. Đây là suy luận, bài không nói rõ.
  - IEEE-0012: nhãn tính bằng likes/views trong khi likes và views đều là đặc trưng đầu vào. Table II (KNN) và Table IV (RF) giống hệt nhau, có F1 = 0.99 không khớp với precision 0.86 và recall 0.94.
- Chín dòng còn lại: số ở cột Kết quả khớp PDF. Hai chỗ thiếu ở IEEE-0001 và IEEE-0026 đã bổ sung, xem mục dưới.

### Thêm IEEE-SB-0009 và viết lại cột Hạn chế (2026-12-25)

- Trạng thái: Đặng Hồng Phước dùng Claude Code ghi vào evidence-table.md, chờ Phước xác nhận.
- Thêm dòng IEEE-SB-0009, bài INCLUDE duy nhất còn thiếu. Bảng nay đủ 14 dòng như 03_final_included.csv. Số lấy từ Table 7–10 trên trang web MDPI; PDF chưa có trong papers/.
- Viết lại cột Hạn chế của 13 dòng cũ theo lời tác giả (hướng dẫn RBL-1, bước 9). Đã tìm trong toàn văn từng bài, không chỉ phần kết luận.
  - Tác giả có nêu hạn chế hoặc giới hạn phạm vi (8 bài): IEEE-0005, 0011, 0012, 0024, 0026, 0033, 0039, IEEE-SB-0009.
  - Tác giả không nêu, nên ghi hướng nghiên cứu tiếp (6 bài): IEEE-0001, 0004, 0015, 0016, 0022, 0030.
- Nhận xét của người đọc (cách chia, rò rỉ, cỡ mẫu) chuyển từ cột Hạn chế sang phần trong ngoặc của cột Tin cậy. Mức tin cậy của 13 dòng cũ giữ nguyên.
- Các chỗ bổ sung và sửa khác:

| record_id | Trước | Sau | Chỗ cần xem trong PDF |
|---|---|---|---|
| IEEE-0001 | Thiếu mô hình GBR | GBR R² = 75.9% | Trang 4, Table 1 |
| IEEE-0026 | Không ghi nguồn số; thiếu MAE và đối chứng FC-ANN | RMSE và MAE của 3 mô hình | Trang 7, Table 3 |
| IEEE-0026 | "attention RNN" | Mạng attention không hồi quy (attention-based non-recursive neural network) | Trang 1 và trang 3 |
| IEEE-0001, IEEE-0016 | Ghi là chia ngẫu nhiên | Bài không nêu cách chia: IEEE-0001 chỉ ghi "train-test split", IEEE-0016 chỉ ghi test 20% | Trang 4 của mỗi bài |

- Số cần thận trọng khi dùng:
  - IEEE-SB-0009, Avg-F1 ở Table 9 không cùng cách tính. Hai dòng FUSEPOP là trung bình cộng F1 của hai lớp; các bài khác gần với trung bình có trọng số theo cỡ lớp. Tính lại theo trung bình cộng thì AMPS là 0.680, không phải 0.812. Khi so với AMPS nên dùng F1 lớp phổ biến: 0.939 so với 0.486.
  - IEEE-SB-0009, accuracy: 84.0% video thuộc lớp không phổ biến, nên luôn đoán lớp này đã được 0.840, cao hơn mọi bài trước trong Table 9 (0.712–0.797).
  - IEEE-SB-0009, tập test: bài nói dùng 5-fold CV, nhưng confusion matrix ở Fig. 4 và Fig. 5 chỉ có 2,518 video (20% của 12,589) và khớp với Table 7, Table 8. Vậy số là của một tập test, không phải trung bình 5 fold.
  - IEEE-0015: bài loại video ngoài khoảng 0.1–10 triệu view (trang 6), nên không có kết quả cho video dưới 100,000 view. Cần lưu ý vì P của RQ là kênh 10.000–100.000 người đăng ký.
- Mức Tin cậy cần Phước quyết (protocol mục 9):
  - IEEE-SB-0009: đề xuất Trung bình (3/4, không đạt câu thiết kế vì nghi rò rỉ và không tách theo kênh).
  - IEEE-0012, IEEE-0030: đang ghi "Thấp–trung bình", không có trong thang Cao / Trung bình / Thấp. Chấm theo bốn câu thì mỗi bài được 2/4, tức Trung bình: đạt baseline (so giữa các mô hình, có đủ số) và metric; không đạt thiết kế (dùng likes, dislikes hoặc views sau đăng, không tách theo kênh) và dataset (không nêu thời gian thu, không công khai dữ liệu).
  - IEEE-0011, IEEE-0015: đang ghi Cao (4/4), nhưng câu thiết kế có hỏi việc tránh rò rỉ theo kênh. IEEE-0015 chia ngẫu nhiên theo video; IEEE-0011 dùng 10-fold CV và không nói có tách theo kênh. Nếu tính chặt thì mỗi bài còn 3/4, tức Trung bình. Cần Kiệt (PL) chốt cách tính để cả nhóm chấm giống nhau.

## Xử lý kết quả kiểm chéo (2026-12-25)

- Nguồn: crosscheck.md do Vũ Tiến Đơn ghi ngày 2026-12-24 (commit 3a9fb1f, đã có trên main).
- Trạng thái: Đặng Hồng Phước dùng Claude Code đọc lại PDF và ghi; Đặng Hồng Phước duyệt ngày 2026-12-25.
- Vòng 1: hai mẫu, mỗi mẫu 12/57 record. Trùng nhãn 11/12 (κ 0,874) và 9/12 (κ 0,571). Đơn giữ quyết định của Khoa ở cả bốn bài khác nhãn và nêu điểm cần xem ở vòng 2.
- Kết quả xem lại: quyết định vòng 2 của bốn bài không đổi, nên 03 vẫn 14 dòng và các tổng trong PRISMA giữ nguyên.

| record_id | Điểm Đơn nêu | Quyết định vòng 2 | Căn cứ |
|---|---|---|---|
| IEEE-0013 | Nhãn chất lượng có đo độ phổ biến không | EXCLUDE, IC-P | Không. Nhãn reputable / non-reputable lấy sẵn từ bộ dữ liệu Kaggle; lượt xem và lượt thích là đặc trưng đầu vào (trang 3) |
| IEEE-SB-0003 | Có dữ liệu YouTube không | EXCLUDE, EC-O(4) | Abstract chỉ nêu dữ liệu iQIYI; chưa có full text |
| IEEE-0024 | Có học có giám sát và đánh giá ngoài mẫu không | INCLUDE | Có. 5 mô hình hồi quy; huấn luyện trên 10.660 mẫu đến hết năm 2020, kiểm tra trên 5.618 mẫu năm 2021–2022 (trang 7) |
| IEEE-0011 | Như IEEE-0024 | INCLUDE | Có. ELM, FFNN, Random Forest và các mô hình khác, 10-fold CV, báo RMSE và R² (trang 4–5) |

- Evidence Table (Đơn kiểm 3 bài): IEEE-0004 khớp. IEEE-0012 nhầm cột, đã sửa 2026-12-25. IEEE-0015 đúng số, nhưng 15,33 và 6,47 là điểm phần trăm (56,71% so với 41,38% và 50,24%, trang 7, Table II); chưa sửa trong evidence-table.md.
- Cách ghi near_rq cần Kiệt chốt; chưa sửa trong 03:
  - Yếu tố P: log này tính P khi bài dùng video/kênh YouTube (mục "Sàng vòng 2"). crosscheck.md và evidence-table-merged.md chỉ tính P khi bài giới hạn cỡ kênh hoặc dùng YouNiverse. Tìm trong toàn văn thì không bài nào trong 14 bài INCLUDE đạt cách tính này. Nếu áp dụng, 4 bài P I O (IEEE-0004, 0012, 0015, IEEE-SB-0009) còn I O, và seed IEEE-0015 chỉ khớp 2/4, dưới mức 3/4 của protocol mục 6.
  - Yếu tố C: 03 ghi IEEE-0033 là P I, còn Kiệt ghi cùng bài (OA-0089) là I C O. Bài có so với luật Szabo-Huberman, nên câu "không thấy bài nào có" C ở mục "Sàng vòng 2" cần xem lại.

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- Ngày: 2026-12-20
- Seed đã chọn: IEEE-0015, Sarkar và cộng sự (2023), "ViViD: View Prediction of Online Video Through Deep Neural Network-Based Analysis of Subjective Video Attributes", IEEE Transactions on Broadcasting, DOI 10.1109/TBC.2022.3231100. Trang Semantic Scholar: https://www.semanticscholar.org/paper/10b7d6f3947bd24b05528ec1f37a8667d512de94
- Lý do chọn: đạt cả 4 điều kiện và hơn IEEE-0012 ở tiêu chí phá hòa citation/năm.
  - INCLUDE ở vòng 2: có trong 03_final_included.csv.
  - Khớp ≥ 3/4 yếu tố: near_rq = P I O. Trong 13 bài INCLUDE chỉ có IEEE-0004, IEEE-0012, IEEE-0015 đạt; 10 bài còn lại chỉ khớp P I.
  - Citation 10–200: 12 theo Google Scholar (Semantic Scholar đếm 9, sát ngưỡng dưới). IEEE-0012 cũng đạt với 11. IEEE-0004 chỉ có 2 nên không đạt.
  - Loại bài: xuất bản 2023, đủ mới để đi hướng tiến.
  - Phá hòa: IEEE-0015 và IEEE-0012 khớp số yếu tố bằng nhau và cùng khớp cả I và O, nên xét citation/năm: 3,0 so với 2,2. Thứ tự này giống nhau ở cả bốn nguồn đếm.
  - Phụ thuộc cách hiểu O (mục "Sàng vòng 2"): ở đây hồi quy số view không tính là khớp O. Nếu nhóm tính cả hồi quy thì IEEE-0033 cũng là P I O, có 177 citation theo Semantic Scholar (17,7/năm), đứng đầu phá hòa và phải chọn lại seed.

| record_id | near_rq | Năm | Google Scholar | Semantic Scholar | OpenAlex | Crossref | Citation/năm (Google Scholar) |
|---|---|---|---|---|---|---|---|
| IEEE-0015 | P I O | 2023 | 12 | 9 | 11 | 10 | 12 ÷ (2026 − 2023 + 1) = 3,0 |
| IEEE-0012 | P I O | 2022 | 11 | 6 | 9 | 7 | 11 ÷ (2026 − 2022 + 1) = 2,2 |
| IEEE-0004 | P I O | 2025 | 2 | 1 | 1 | 1 | Không xét, dưới 10 citation |

| DOI seed | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số include cuối |
|---|---|---|---|---|---|
| 10.1109/TBC.2022.3231100 (IEEE-0015) | 1 | Lùi (References) | 31 | 6 | 0 |
| 10.1109/TBC.2022.3231100 (IEEE-0015) | 1 | Tiến (Citations) | 12 | 9 | 1 (còn 3 bài chờ full text) |
| Tổng | | | 43 | SS = 15 | KK = 1 (tạm, còn 3 bài chờ full text) |

- Hướng lùi, 31 mục: thêm 6 (IEEE-SB-0001 đến IEEE-SB-0006), trùng 1 (IEEE-0033), đúng chủ đề nhưng trước 2017 (IC-Y) 9, chỉ về ảnh 4, công cụ hoặc kiến trúc mạng 6, không phải paper 5.
  - Nguồn: danh sách tài liệu tham khảo trong PDF của seed. Tab References của Semantic Scholar ghi 33 nhưng chỉ hiện 27 mục, cả 27 đều nằm trong 31 mục này.
  - 9 bài trước 2017, không thêm vào 01: West 2011 (không có DOI), Broxton 2013 (10.1007/s10844-011-0191-2), Pinto 2013 (10.1145/2433396.2433443), Berger 2013 (10.2478/gfkmir-2014-0022), Jiang 2014 (10.1145/2578726.2578754), Vallet 2015 (10.1145/2806416.2806556), Tan 2016 (10.1109/TBC.2016.2540522), Wu 2016 (10.1109/TMM.2016.2579600), Chen 2016 (10.1145/2964284.2964314).
- Hướng tiến, 12 bài: thêm 9 (IEEE-SB-0007 đến IEEE-SB-0015), trùng 1 (IEEE-0016), ngoài chủ đề 2 (10.3390/s24144518 về bộ nhớ đệm D2D; 10.1109/ICIP61757.2026.11629901 về năng lượng khi streaming).
  - Nguồn: tab Citations của Semantic Scholar có 9 bài; "Cited by" của Google Scholar có 12, gồm đủ 9 bài đó.
  - Bộ lọc năm ≥ 2017: cả 12 bài đều từ 2023 trở đi nên không bỏ bài nào.
- Rà hướng tiến tìm dấu hiệu trả lời đúng RQ (9 bài, 2023–2026, theo title/abstract): chưa thấy trong phạm vi đã xem. Không abstract nào nhắc YouNiverse, kênh 10.000–100.000 người đăng ký, mốc median của kênh, kênh chưa thấy lúc huấn luyện, hay so với luật heuristic.
  - Gần nhất là IEEE-SB-0013 (AMPS, 2024): video YouTube Shorts, học máy, đo bằng F1 và accuracy, nên có dấu hiệu P I O. IEEE-SB-0009 (FUSEPOP, 2026) có dấu hiệu I O, abstract không nêu nền tảng.
  - near_rq của các dòng snowball để trống cho tới khi đọc full text ở vòng 2. Bài nào khớp từ 3 yếu tố thì báo PL đưa vào danh sách ứng viên phản chứng.
- Quy tắc giữ: tiêu đề nói về độ phổ biến, lượt xem hoặc tương tác, trừ khi ghi rõ đối tượng không phải video (ví dụ ảnh). Tiêu đề chưa rõ thì vẫn thêm để vòng 1 quyết. Không lọc theo từ khóa P/I vì seed có dưới 200 citation.
- Cách ghi 15 dòng mới trong 01_all_records.csv: record_id từ IEEE-SB-0001 đến IEEE-SB-0015 (SB = snowball); database = nơi thấy paper; query ban đầu để trống vì không chạy chuỗi tìm, sau đó Kiệt đã điền (mục "Sửa trước khi merge"); seed = DOI của seed theo hướng dẫn và checklist Bước 7. review-protocol.md mục 6 và prisma-team.md còn ghi record_id, nên record_id của seed ghi thêm ở notes. Cần báo PL sửa hai file này cho khớp.
- Chưa có abstract: IEEE-SB-0008 và IEEE-SB-0012 (Crossref, OpenAlex, Semantic Scholar, OpenAIRE đều không có). Đọc được trên Google Scholar.
- DOI: cả 15 bài đều mở được qua doi.org và khớp tiêu đề (kiểm 2026-12-20).
- Sàng vòng 1: Cao Trần Anh Khoa sàng ngày 2026-12-20 (người tìm không tự sàng record của mình, README). Vòng 2: xem mục "Vòng 2 cho 10 bài snowball".
- Dừng sau 1 lượt, không snowball tiếp từ bài mới.

## Dùng tool AI

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-18 | Đặng Hồng Phước | Claude Code (Claude Opus 5.5) | "từ pico này làm string A gồm P I O"; "string B thì ra 25 bài nên lấy string A hay B"; "export về hộ tôi"; "ghi log vào search-log.md giúp tôi" | 0 | 0. Không dùng để tìm paper. Chỉ hỗ trợ: đối chiếu chuỗi với protocol (chọn String B′), thao tác Export BibTeX trên IEEE, chuyển BibTeX → 01_all_records.csv bằng script (kiểm 42 dòng, 0 ô trống doi/abstract/year), kiểm trùng sơ bộ trước khi kiểm bằng Zotero, soạn nội dung log. Mọi record đến từ export IEEE; quyết định nhận/loại chưa làm và do người sàng quyết. |
| 2026-12-20 | Đặng Hồng Phước | Claude Code (Claude Opus 5.5) | Gửi ảnh hướng dẫn "Bước 6 · Lọc vòng 2 và ghi near_rq"; sau đó "đồng ý hết, ghi vào 02 và tạo 03" | 21 (trích chữ từ PDF trong SLR/papers/, đọc các đoạn về dữ liệu, phương pháp, kết quả; không đọc trọn từng bài) | Đề xuất giữ 14, loại 7 kèm lý do; Đặng Hồng Phước duyệt cả 21, sau đó loại thêm IEEE-0038 (còn 13). 4 bài EC-A do Đặng Hồng Phước quyết trước đó. |
| 2026-12-20 | Đặng Hồng Phước | Claude Code (Claude Opus 5.5) | Gửi ảnh hướng dẫn "Bước 7 · Chọn seed và snowball một lượt"; "làm kỹ"; "tại sao lại chọn 15 làm seed"; "v chuyển nó sang include đi"; "xong bước 7 rồi đk"; gửi ảnh checklist Bước 7 | 15 (mức title/abstract, DOI đều mở được; chưa đọc full text). Lướt 43 tiêu đề (31 lùi, 12 tiến); đọc lại vài đoạn trong PDF của IEEE-0015 và IEEE-0012 | 15, thêm vào 01 để sàng vì tiêu đề nói về độ phổ biến, lượt xem hoặc tương tác. Bỏ 2 bài trùng; không thêm 26 mục (9 bài trước 2017, 17 mục ngoài chủ đề hoặc không phải paper). Đề xuất seed IEEE-0015. Nhận hay loại do người sàng vòng 1 quyết. |
| 2026-12-24 | Đặng Hồng Phước | Claude Code (Claude Opus 5.6) | "Vòng 2 cho 10 bài snowball" | 6 (5 bài đọc các đoạn về dữ liệu, phương pháp, kết quả trong toàn văn: IEEE-SB-0001, 0002, 0004, 0005, 0009; 1 bài đọc abstract trên trang nhà xuất bản: IEEE-SB-0008). IEEE-SB-0003 quyết theo abstract có sẵn trong 01. | Đề xuất giữ 1 (IEEE-SB-0009, P I O), loại 6 theo EC-O(4) vì không có dữ liệu YouTube, để Unsure 3 bài chưa có full text. Đặng Hồng Phước duyệt cả 7 ngày 2026-12-25. |
| 2026-12-25 | Đặng Hồng Phước | Claude Code (Claude Opus 5.6) | "Đối chiếu các ô “chưa trích được số” trong evidence table" | 13 (bảng kết quả trong PDF của cả 13 bài ở evidence-table.md) | Không dùng để tìm hay sàng paper. Điền số cho IEEE-0024, IEEE-0039, sửa IEEE-0012, IEEE-0030, xem mục "Đối chiếu evidence table". Chờ Đặng Hồng Phước xác nhận. |
| 2026-12-25 | Đặng Hồng Phước | Claude Code (Claude Opus 5.6) | "xong hết chưa"; "có, làm luôn đi" (trả lời câu hỏi có thêm dòng IEEE-SB-0009, viết lại cột Hạn chế, bổ sung IEEE-0001 và IEEE-0026 không) | 14 (PDF của 13 bài: đọc phần kết luận và hạn chế, tìm từ khóa về hạn chế trong toàn văn; IEEE-SB-0009: đọc các mục dữ liệu, phương pháp, kết quả, hạn chế trên web MDPI) | Không dùng để tìm hay sàng paper. Nội dung đã sửa: xem mục "Thêm IEEE-SB-0009 và viết lại cột Hạn chế". Chờ Đặng Hồng Phước xác nhận. |
| 2026-12-25 | Đặng Hồng Phước | Claude Code (Claude Opus 5.6) | "Cập nhật 03, PRISMA, search-log;"; "duyệt, ghi vào search-log" (trả lời câu hỏi có duyệt 7 quyết định vòng 2 của snowball và phần xử lý kiểm chéo không) | 5 (đọc lại vài đoạn trong PDF của IEEE-0004, 0011, 0013, 0015, 0024); tìm từ khóa trong toàn văn 14 bài INCLUDE | Không thêm paper, không đổi quyết định nào. Đếm lại 01, 02, 03 và PRISMA; tra lại bản mở của 3 bài chờ full text; ghi kết quả kiểm chéo của Đơn; sửa ghi chú IEEE-SB-0009 trong 01, 02, 03. Đặng Hồng Phước duyệt cùng ngày phần xử lý kiểm chéo và 7 quyết định vòng 2 của snowball; phần còn lại của dòng này chờ xác nhận. |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp rq-check.md từ evidence-table của Phước: bảng P/I/C/O, câu khoảng trống ban đầu, kết luận. Phước duyệt, sửa bằng lời của mình và ghi ngày duyệt: ……
