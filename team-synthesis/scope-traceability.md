# Bảng đối chiếu bản đăng ký v2 ↔ proposal v0.6 (G2 / P0.2)

**Người phụ trách:** Lê Tuấn Kiệt (PL) · **Trạng thái:** nháp 30/12/2026, chờ nhóm góp ý và GVHD chốt.
**Nguồn:** Capstone Register v2.1 (ChiLTQ6), `team-synthesis/proposal.md` v0.6, review GVHD 30/12/2026.

Quy ước cột "Đề xuất": **giữ v2** = quay về bản đăng ký; **v0.6** = giữ thay đổi, cần GVHD duyệt; **chờ GVHD** = nhóm chưa tự quyết.

| # | Yếu tố | Đăng ký v2 | Proposal v0.6 | Căn cứ thay đổi | Tác động lên RQ | Tác động lên app | Đề xuất |
|---|---|---|---|---|---|---|---|
| 1 | Mục đích nghiên cứu | Chấm điểm và xếp hạng phương án topic × length band × weekday cho video tiếp theo | Phân lớp video tiếp theo có vượt median hay không | Rút gọn để chạy pilot; chưa có đặc trưng topic | v0.6 không trả lời được "phương án nào tốt hơn" | Scorer v0.6 không xếp hạng được phương án ứng viên | **Giữ v2**: mô hình xác suất dùng đặc trưng của phương án, chấm được từng phương án |
| 2 | Định nghĩa nhãn | Vượt median **20** video trước | Vượt median **10** video trước | Giữ được nhiều kênh/video hơn trong pilot | Đổi k làm đổi nhãn, không so trực tiếp với v2 | Không đổi | **Giữ v2** k = 20 cho phân tích chính; k = 10, 40 là độ nhạy (đúng như v2) |
| 3 | Chọn kênh | 10k–100k subscriber, **≥ 100 video** | 10k–100k tại tuần đăng, ≥ 21 video lịch sử sạch | Pilot cần đủ kênh; subscriber theo tuần tránh dùng giá trị lúc crawl | Tập kênh khác nhau → kết quả không so được | Kênh ít video là ca "fallback" của app | **Chờ GVHD**: giữ ≥ 100 video của v2 nhưng lấy subscriber theo tuần đã kết thúc trước ngày đăng (theo review) |
| 4 | Tuổi video / thời kỳ | Video ≥ **6 tháng** tuổi lúc crawl; video đến 10/2019 | Video 01/2017–**07/2019** (~3 tháng trước crawl) | Cắt sớm để lượt xem gần bão hoà | v0.6 lỏng hơn v2, nhãn nhiễu hơn | Không đổi | **Giữ v2** ≥ 6 tháng; độ nhạy 12 tháng |
| 5 | Đặc trưng | Topic (embedding title + tag), length band, weekday, gap, hiệu suất gần đây của kênh | Pilot: duration, gap, weekday; §5.3 dự thảo; helper không có title | File helper không có title/tag; file đầy đủ 13,6 GB chưa tải | Thiếu topic → không kiểm được giả thuyết chính của v2 | Module topic grouping không có căn cứ nghiên cứu | **Giữ v2**: tải `yt_metadata_en.jsonl.gz`, khoá cách xử lý title sửa sau đăng (G1) |
| 6 | Đối chứng | R1 lặp topic tốt nhất gần đây; R2 giữ độ dài và ngày quen thuộc | H-maj, H-last, H-0; kiểm định chính với H-maj | Chưa có topic nên chưa làm được R1/R2 | H-* không phân biệt phương án ứng viên | App cần rule-based scorer xếp hạng được → cần R1/R2 | **Giữ v2** R1, R2 làm đối chứng chính; H-maj, H-last, H-0 và baseline xác suất theo tỷ lệ nhãn lịch sử là đối chứng bổ sung |
| 7 | Mô hình | P1 pooled logistic regression; P2 pooled gradient-boosted trees | LightGBM chính; RF, LR phụ | — | Gần nhau | Không đổi | **Giữ v2**: P1 = LR, P2 = LightGBM; RF chỉ mô tả nếu cần |
| 8 | Chia dữ liệu | Theo thời gian trong kênh 70/10/20 (train/val/test) + kênh held-out | Seen: theo thời gian trong kênh; unseen: GroupKFold | Theo mini-pilot | Review: GroupKFold một mình không bảo đảm time-forward | Không đổi | **Chờ GVHD**: review yêu cầu cutoff thời gian chung; cần chốt giữa 70/10/20 từng kênh và cutoff lịch chung |
| 9 | Metric chính | **ROC-AUC**; phụ: precision top 20%, Brier, phân phối AUC theo kênh | **Accuracy theo kênh**; phụ: F1, AUC | Accuracy dễ so với luật nhị phân H-* | Đổi metric chính là đổi RQ | Adoption rule của v2 dựa trên AUC | **Giữ v2** AUC là primary; accuracy, balanced accuracy, F1, AUPRC, Brier, calibration báo phụ |
| 10 | Tiêu chí adoption / thống kê | Scorer học máy thành mặc định nếu AUC test hơn luật tốt nhất **≥ 0,03, CI 95% bootstrap theo kênh > 0**, trên cả hai chế độ và đa số biến thể độ nhạy | δ = 0,05 accuracy; Wilcoxon + Holm; N = 200 kênh/chế độ | Thiết kế theo accuracy theo kênh | Hai tiêu chí khác nhau (review) | Adoption là đầu vào kỳ 2 | **Giữ v2** cho adoption; Wilcoxon/Holm và power của Đơn chuyển thành phân tích phụ, tính lại power theo AUC margin 0,03 |
| 11 | Độ nhạy | Subscriber 10–30k / 30–100k; median window 10/20/40; 5/8/12 topic; tuổi video 6/12 tháng | k = 5/10/20; nhóm con category | — | — | — | **Giữ v2**, thêm category và số video lịch sử |
| 12 | Rò rỉ thời gian | Giới hạn: lựa chọn quá khứ không ngẫu nhiên → chỉ đo chất lượng dự đoán | Ghi là đánh giá hồi cứu | Review P0.1 | Cả hai đều chưa xử lý việc dùng lượt xem snapshot làm lịch sử | Hit rate trong app phải phân biệt snapshot và tuổi cố định | **Mới, theo review**: 3 nhánh A (snapshot, chính), B (chỉ đặc trưng có trước khi đăng), C (tuổi cố định, nếu có dữ liệu) |
| 13 | Ứng dụng kết quả vào app | Quyết định adoption chọn scorer hoặc fallback rule-based | Chưa nêu | Bị bỏ sót khi viết v0.6 | — | Thiếu đầu vào kỳ 2 | **Giữ v2**, bổ sung vào §2 và §8 |
| 14 | Tên đề tài | ContentPilot – Next-Video Suggestions from Channel History for Agencies Managing Small YouTube Channels | Tên nghiên cứu tiếng Việt về ML xuyên kênh vs luật đơn giản | — | — | — | **Chờ GVHD**: giữ tên v2 cho capstone; tên paper theo gợi ý review |
| 15 | Venue | SoICT 2027 (AI foundations); dự phòng VJCS | Chưa nêu | — | — | — | **Theo review**: SOICT track Applied AI, Big Data; OSNEM nếu đủ mạnh; chốt sau khi có kết quả |

## Việc cần GVHD quyết

1. Chia dữ liệu: 70/10/20 theo thời gian trong từng kênh (v2) hay cutoff lịch chung (review)?
2. Chọn kênh: ≥ 100 video (v2) có giữ không, khi kết hợp subscriber theo tuần?
3. Tên đề tài capstone và tên paper.
4. Nhánh C: có cần tìm dataset tuổi cố định không, hay chốt chỉ hồi cứu (A + B)?
