# Tìm phản chứng bổ sung (G4 / P0.6)

**Người chạy:** Lê Tuấn Kiệt (PL), 01/01/2027, làm bổ sung cho phần G4 của Nguyễn Phan Huy Bách (RW) theo yêu cầu của GVHD ngày 30/12/2026. Bách đối chiếu và đưa vào PRISMA nhóm (nhánh "nguồn khác").
**Công cụ:** Consensus (connector, gói Free), WebSearch và WebFetch qua Claude; DOI kiểm qua Crossref.
**Trạng thái:** nháp. Chưa sàng hai vòng theo `ie_criteria.md`; bảng dưới chỉ là ứng viên phản chứng.

## 1. Kết luận chính

Nhận định "0/34 bài đánh giá trên kênh chưa thấy" chỉ đúng trong 34 bài INCLUDE; ngoài tập đó đã có ít nhất ba bài 2026 đánh giá trên creator hoặc kênh chưa thấy. Chưa thấy bài nào kết hợp đủ bốn điểm của đề tài: kênh YouTube cỡ vừa, nhãn tương đối theo chính kênh, đối chứng là luật lịch sử kênh, và so sánh kênh đã thấy với kênh held-out theo thời gian. Vì vậy proposal không được viết "chưa ai làm"; chỉ được nói khoảng trống nằm ở sự kết hợp này.

Hosain et al. 2026 là đối chiếu gần nhất về phương pháp: tách theo thời gian, có CV nhóm theo creator, có baseline heuristic. Bài này còn có snapshot tương tác theo ngày và lượt xem ngày 30, nên đáng kiểm tra làm dữ liệu cho nhánh C (tuổi video cố định), dù là TikTok chứ không phải YouTube.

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

## 4. Tác động lên proposal

1. **§2–§3:** bỏ các câu dạng "không bài nào đánh giá trên kênh chưa thấy". Viết lại thành: trong 34 bài INCLUDE không bài nào làm; ngoài tập đó có Hosain et al. 2026, Wu et al. 2026, Malegaonkar et al. 2026, nhưng khác nền tảng hoặc đích và không dùng luật lịch sử kênh làm đối chứng.
2. **Đối chứng:** Hosain et al. 2026 dùng heuristic theo follower và đạt ROC-AUC 0,882, tức baseline đơn giản rất mạnh. Điều này củng cố yêu cầu của GVHD về đối chứng đủ mạnh (R1/R2, H-last, baseline tỷ lệ nhãn).
3. **Nhánh C:** kiểm tính sẵn có và license của dữ liệu Hosain et al. 2026 (snapshot theo ngày, lượt xem ngày 30) và SMTPD. Cả hai không phải kênh YouTube 10k–100k, nên chỉ dùng làm kiểm chứng phụ nếu dùng.
4. **Diễn giải H-last:** Tariq 2026 cho thấy lượt xem trong cùng kênh phụ thuộc mạnh vào lịch sử hit của kênh, khớp với việc H-last thắng trong mini-pilot.
5. **Mô hình gộp:** Liu et al. 2026 cảnh báo hệ số gộp có thể sai hướng với creator held-out; thêm vào §7 (Threats).

## 5. Việc còn lại

- [ ] Bách sàng hai vòng các ứng viên trên theo `ie_criteria.md`, ghi vào PRISMA nhóm (nguồn khác) và evidence table nếu INCLUDE
- [ ] Chạy lại hai truy vấn bị giới hạn tốc độ; thêm truy vấn "group held-out", "time-aware evaluation", "same-age views" trên Semantic Scholar/OpenAlex
- [ ] Đọc toàn văn Wu, Rizoiu & Xie 2018; SMTPD 2025; Liu et al. 2026; Tariq 2026
- [ ] Kiểm dữ liệu Hosain et al. 2026 và SMTPD cho nhánh C
