# Tìm phản chứng bổ sung (G4 / P0.6)

**Bàn giao ngày 01/01/2027.** Lê Tuấn Kiệt (PL) tìm bổ sung sau góp ý GVHD 30/12/2026 bằng Consensus, WebSearch và WebFetch qua Claude, kiểm DOI qua Crossref. Nguyễn Phan Huy Bách phụ trách G4. Lượt đối chiếu sau bàn giao do Codex hỗ trợ, chờ người kiểm.

**Tra cứu.** [Sổ sàng và lý do loại](../NguyenPhanHuyBach/SLR/counter-screening.csv) · [Ma trận theo từng bài](../NguyenPhanHuyBach/SLR/counter-evidence.md) · [Truy vấn, lỗi và danh mục theo hạng](../NguyenPhanHuyBach/SLR/search-log.md#g4-log) · [Nhánh nguồn khác](prisma-team.md#g4-flow).

## 1. Kết luận trong phạm vi đã kiểm

Chưa xác minh một nghiên cứu thỏa đồng thời cả bốn điều kiện. Có tiền lệ so theo kênh, so theo thời gian và dùng lịch sử kênh. Con số 0/34 trong tổng hợp cũ chỉ mô tả tập INCLUDE đã gộp và định nghĩa đánh giá của nhóm. Chưa thể suy rộng ra toàn bộ tài liệu.

> **Lưu vết.** §2–§3 ngay dưới là bản bàn giao nguyên trạng của Kiệt. Cột đọc, khớp RQ và ghi chú truy vấn ở đây mô tả thời điểm bàn giao. Dùng §4–§5 và sổ G4 cho kết quả kiểm lại. Thứ tự 9 hàng tương ứng CE-01 đến CE-09, không phải ánh xạ với Q1–Q7.

## 2. Nhật ký tìm kiếm

| # | Ngày | Nguồn | Truy vấn | Số kết quả xem | Ứng viên giữ |
|---|---|---|---|---:|---:|
| 1 | 01/01/2027 | Consensus | video popularity prediction cold-start new channels creators unseen during training | 30 | 3 |
| 2 | 01/01/2027 | WebSearch | "unseen users" OR "new users" social media popularity prediction evaluation split by user | 10 | 2 |
| 3 | 01/01/2027 | WebSearch | YouTube video views relative to channel average prediction machine learning creator baseline | 10 | 1 |
| 4 | 01/01/2027 | WebSearch | popularity prediction same age views fixed horizon normalization video age bias | 10 | 1 |
| 5 | 01/01/2027 | WebSearch | leave-one-channel-out OR "held-out channels" YouTube view prediction generalization | 10 | 1 |
| 6 | 01/01/2027 | WebSearch | Hosain 2026 "Leakage-Safe Features" TikTok popularity prediction stage-aware | 10 | 3 |
| 7 | 01/01/2027 | Consensus | predicting whether a creator's next post outperforms their own previous posts | 20 | 4 |

Hai truy vấn Consensus khác bị giới hạn tốc độ và chưa chạy lại: "temporal data leakage evaluation social media popularity prediction time-aware split" và "relative popularity prediction normalized by channel or user history YouTube videos before upload". Các cụm "group/entity held-out" và "time-aware evaluation" mới được phủ một phần qua truy vấn 1, 5, 6. Cần chạy thêm trên Semantic Scholar/OpenAlex trước khi khoá G4.

## 3. Ứng viên phản chứng

"Đọc" ghi mức đã đọc: **toàn văn** (đã mở toàn văn qua công cụ) hoặc **abstract** (chưa đọc toàn văn).

| Bài | Nền tảng, dữ liệu | Đích | Đặc trưng có trước khi đăng? | Đối chứng | Mức tách | Kết quả chính | Khớp RQ | Đọc |
|---|---|---|---|---|---|---|---|---|
| [Hosain et al. 2026](https://doi.org/10.51542/ijscia.v7i6.12) | TikTok, 11.884 post, 1.606 creator, 06–11/2024, snapshot theo ngày | Top 20% lượt xem ngày 30, ngưỡng toàn cục từ tập train | Có, ở mốc cold start | Heuristic theo số follower; Szabo–Huberman cho ngày 1 | Theo thời gian (80/20); phụ: CV 5 fold nhóm theo creator, 112 post của creator chưa thấy | Cold start ROC-AUC 0,942 so với heuristic 0,882; CV nhóm creator 0,930 so với 0,865; creator chưa thấy 0,948 trên mẫu nhỏ | I C O (một phần); khác P, nhãn không theo creator | toàn văn |
| [Wu et al. 2026 (TimePop)](https://doi.org/10.1007/s44163-026-02322-9) | TikTok, 2.200 video, 15 creator, 2019–2022 | log lượt xem và tương tác | Có giờ/ngày đăng; follower lấy lúc thu thập | LR, RF, XGBoost, LightGBM, MLP, LSTM, Transformer; không có luật lịch sử | 80/10/10 (không rõ cách chia); leave-one-creator-out 15 fold | LOCO R² 0,681 so với Transformer 0,587 | I O (một phần) | toàn văn |
| [Malegaonkar et al. 2026](https://doi.org/10.20944/preprints202612.1090.v1) (preprint) | YouTube trending Ấn Độ, 16.306 video, 1.421 tên kênh, 2017–2018 | log tỷ lệ like/view | Có; lịch sử kênh chỉ tính nếu quan sát trước ≥ 2 ngày | Median, Ridge, RF, XGBoost | Theo thời gian 60/20/20, 5 fold expanding window; báo riêng kênh đã thấy/chưa thấy, chưa có held-out kênh thật | RF R² 0,607 (kênh đã thấy) so với 0,356 (kênh chưa thấy) | I O (một phần); mẫu trending, đích khác | toàn văn (qua trang preprint) |
| [Ebbing et al. 2026](https://doi.org/10.3390/info17090907) | YouTube, 57 kênh công nghệ, 9.985 lượt chuyển video, 2025 | Không dự đoán; đo phản ứng của creator | — | — | Panel trong kênh | Video dưới mức thường lệ của kênh (so với trung bình hạng của tối đa 5 video trước, đã trừ tuổi video) đi kèm khoảng cách đăng ngắn hơn | Không; dùng chung định nghĩa hiệu suất tương đối theo kênh và ghi rõ giới hạn snapshot | toàn văn |
| [Wu, Rizoiu & Xie 2018](https://doi.org/10.1609/icwsm.v12i1.15031) | YouTube, 5,3 triệu video | Mức tương tác (watch percentage) | Có; có bộ dự đoán dự phòng khi thiếu đặc trưng kênh | Bộ dự đoán riêng theo kênh | — | Bộ dự đoán chung đạt tương đương bộ dự đoán riêng từng kênh | I (một phần) | abstract (not read in full) |
| [Shulman, Sharma & Cosley 2016](https://doi.org/10.1609/icwsm.v10i1.14748) | Twitter, Flickr … | Độ phổ biến | Phân biệt có và không "peeking" | — | — | Dự đoán khó hơn nhiều khi không được xem tín hiệu sớm | Nền lý thuyết cho nhánh B | abstract (not read in full) |
| [Xu et al. 2025 (SMTPD)](https://doi.org/10.1109/cvpr52734.2025.01756) | YouTube, benchmark đa ngôn ngữ | Độ phổ biến theo thời gian | Có lượt xem sớm | — | — | Căn chỉnh thời gian và lượt xem sớm quan trọng | Có thể là nguồn dữ liệu tuổi cố định cho nhánh C | abstract (not read in full) |
| [Liu, Padmanabhan & Viswanathan 2026](https://arxiv.org/abs/2608.26584) (preprint) | Instagram, 232.088 post, 1.527 creator | Tương tác | — | Hệ số gộp nhiều creator so với hiệu ứng trong creator | Creator held-out | Dùng hệ số gộp cho creator held-out bỏ lỡ 31% mức cải thiện có thể đạt | Cảnh báo về mô hình gộp nhiều kênh | abstract (not read in full) |
| [Tariq 2026](https://arxiv.org/abs/2609.32925) (preprint) | YouTube vlogger, 56.419 video | Lượt xem | — | — | Trong kênh | 36 đặc trưng nội dung giải thích tối đa 1,1% chênh lệch lượt xem trong cùng kênh; hit đầu tiên nâng lượt xem về sau trung bình 164% | Giải thích vì sao luật lịch sử (H-last) mạnh | abstract (not read in full) |

## 4. Hiệu chỉnh sau khi mở nguồn gốc

- **CE-01 và CE-02.** Cả hai chỉ dùng TikTok. Hosain §8.7 báo CV nhóm creator riêng với 112 bài của creator mới tự nhiên trong test thời gian. TimePop §3.5 và §4.5 tách chia 80/10/10 và LOCO, có nhắc chia ngẫu nhiên. Không có căn cứ ghép hai phép thử thành một.
- **CE-03 và CE-04.** Socially bảng 10 tách theo tên kênh trong mẫu trending, đích like/view. Ebbing §3 dùng hiệu suất tương đối để giải thích khoảng cách tới lần đăng sau.
- **CE-05 đến CE-07.** Đã đọc lại bản tác giả Wu và Shulman, bản CVPR của Xu. Wu §4.1 có tách thời gian, đích chuẩn theo độ dài. Shulman thuộc ICWSM 2016. SMTPD (1) dùng điểm biến đổi theo tuổi, EP có đầu vào D1. Còn thiếu xác nhận khả năng dùng dữ liệu D7/D30 đúng mốc đăng và quyền sử dụng.
- **CE-08 và CE-09.** DIRECT bảng 2 ước lượng phần cải thiện bỏ lỡ của hai quy tắc trên Instagram. Tariq bảng 3 dùng 1.262 video từ 319 kênh chia nhóm theo kênh. Bảng 4 xét sự kiện breakout trong phân tích khác. Không dùng để giải thích kết quả H-last.
- **Đầu mối §3 proposal.** SEC-01 EnTube còn thiếu toàn văn. SEC-02 Muttakee bảng 7 kiểm LOCO trên YouTube cắt ngang. SEC-03 Kapoor và Narayanan làm căn cứ kiểm rò rỉ. Wu là CE-05, không lập hồ sơ mới.

## 5. Phạm vi bổ sung đã rà ngày 01/01/2027

| Cụm | Semantic Scholar | OpenAlex | Web thay thế và phát hiện |
|---|---|---|---|
| Nhóm thực thể | SG3 xem 2 | OG3 xem 1 | WG xem 5. Tìm lại CE-02, CE-03 và SEC-02 qua các nguồn. Chưa thấy LOCO đi kèm so sánh tương lai trên cùng tập |
| Thời gian | ST3 xem 5 | OT4 xem 5 | WT xem 5, W8 xem 5. NEW-01 phân tích mốc thời gian, NEW-05 dự báo trong video. CS-0001 đã có trong tập chính |
| Cùng tuổi | SA3 xem 2 | OA4 xem 2 | WA xem 5. CE-07 được tìm lại qua cụm thời gian. CTAK-S2-0012 còn cần phân biệt 7 ngày đầu và 7 ngày tiếp |
| Chuẩn lịch sử | — | — | W9 xem 5. CE-05 đã có trong PL9. WEB-01 có đích vượt trung bình 5 video trước, là tài liệu phần mềm |

Q8/Q9 chưa lấy được kết quả trực tiếp từ Consensus. Không thay số cũ bằng lượt web. Chưa tìm thấy bản review gốc trong repo để đối chiếu thêm cụm khác. Chỉ báo độ phủ cho hai câu và ba cụm chỉ định. Mức phủ vẫn hữu hạn do số kết quả, trường tìm, quyền tải và phiên bản.

Bước chờ người kiểm gồm xác nhận IC/EC cùng đối chiếu nguồn, xử lý hai trường hợp còn Unsure và thống nhất cách ghi nguồn sau cutoff. Chưa sửa proposal, evidence table, protocol hoặc các CSV chính.
