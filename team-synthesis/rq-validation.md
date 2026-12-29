# rq-validation.md — Kiểm chứng RQ (nhóm)

**Người phụ trách:** Lê Tuấn Kiệt (PL) — gộp từ 5 file rq-check, chốt mục 6 sau họp GVHD. **Trạng thái:** nháp v0.5 (27/12/2026).

## 1. Năm cổng kiểm evidence table (RBL-2 Bước 1)

Kiệt đối chiếu với 5 cổng P1–P5 trong RBL-2 Bước 1 *(điền tên cổng đúng theo tài liệu của cô)*. Kết quả kiểm tra hiện có:

| Kiểm tra | Kết quả | Đạt? |
|---|---|---|
| Số paper INCLUDE duy nhất ≥ 12 | 34 (từ 65 dòng INCLUDE của 5 người, bỏ 31 trùng) | ✅ |
| Mỗi số liệu ghi nguồn Table/Figure, có N/A khi thiếu | Có ở cả 34 dòng; kiểm chéo evidence ≥ 20% ở Khoa (4/4 khớp), Phước (3/13, sửa 2 ô) | ✅ |
| Kiểm chéo vòng 1 ≥ 20% mỗi nguồn | 5/6 phần đã xong; còn Khoa kiểm 10 bài Kiệt sàng cho Đơn | ⚠️ |
| Bỏ trùng có nhật ký | `dedup-log.csv` 153 dòng; 0 cặp trùng mâu thuẫn | ✅ |
| Cột near_rq đã chấm | 34/34; cách chấm P chưa thống nhất (Phước chấm rộng) | ⚠️ |

## 2. Nguồn đã gộp

ACM + OpenAlex (Kiệt), IEEE Xplore (Phước), Semantic Scholar thay Scopus (Khoa), OpenAlex thay Web of Science (Đơn), arXiv (Bách), 4 nhánh snowball, 5 bài bổ sung qua Consensus. Chi tiết: `prisma-team.md`.

## 3. Phản chứng và nhãn tính mới

**RQ đã có ai làm chưa?** Chưa. Không paper nào khớp 4/4. Gần nhất:

| Paper | Khớp | Khác RQ ở đâu |
|---|---|---|
| Tyulemissova et al. 2026, MAKE (CS-0001) | P I C (3/4) | Dự đoán ở **cấp kênh** (peak weekly view growth), chia ngẫu nhiên 80/20, không có kênh chưa thấy, subscriber đo lúc crawl |
| Sargsyan et al. 2025, LOD (SB-0035) | I C (2/4) | Target là độ trễ half-life; chỉ 71 kênh tin tức |
| Trzciński & Rokita 2017; F7NML 2020; Rizoiu 2017 | I C O theo cách chấm rộng | Luật đơn giản cần lượt xem sớm sau khi đăng |

**Khoảng trống mạnh (≥ 3 paper cùng mắc):** (G1) không đánh giá trên kênh chưa thấy — 34/34; (G2) dùng dữ liệu sau khi đăng (likes, comments, lượt xem sớm); (G3) không có baseline heuristic theo lịch sử kênh — 29/34; (G4) nhãn/ngưỡng không theo từng kênh; (G5) chưa có bài giới hạn kênh 10k–100k.

**Nhãn tính mới: extension** của Tyulemissova 2026 — cùng dữ liệu YouNiverse và ý tưởng so với baseline đơn giản, nhưng (1) chuyển xuống cấp **video kế tiếp** với ngưỡng tương đối của chính kênh, (2) chỉ dùng đặc trưng có trước khi đăng, (3) đánh giá riêng trên **kênh chưa thấy**, (4) giới hạn kênh 10k–100k.

## 4. Khả thi

### Phần A — kiểm định được không

| Mục | Giá trị đề xuất | Trạng thái |
|---|---|---|
| Metric chính | Accuracy theo kênh (gộp từng kênh), phụ: F1, AUC | ✅ tính tự động |
| Kiểm định | Wilcoxon signed-rank ghép cặp theo kênh (ML vs heuristic trên cùng kênh), hai phía, α = 0,05; effect size rank-biserial r | ✅ |
| Threshold | Case 3 (chưa có paper cùng metric, cùng bài toán) → mini-pilot 5–10 kênh | [Đã chạy 10 kênh](mini-pilot.md), δ = 0,05 (5 điểm phần trăm) |
| N | [73.041 kênh có ≥ 21 dòng đạt điều kiện tuần](../data/raw/README.md) | Mục tiêu 200 kênh hợp lệ mỗi chế độ theo [§6.4](proposal.md), cần xác nhận số thực sau lọc |

### Phần B — đủ nguồn lực không (≈ 2 tuần thực nghiệm)

| Mục | Giá trị | Đánh giá |
|---|---|---|
| Dữ liệu | YouNiverse công khai (Zenodo 4650046, v1.1, CC BY 4.0); chỉ cần 3 file ≈ 3,4 GB (kênh 6 MB, chuỗi tuần 571 MB, metadata video không văn bản 2,8 GB) | ✅ tải được trên máy cá nhân |
| Đối chứng | Luật heuristic tự viết (vài dòng code) | ✅ |
| Gán nhãn | Không cần, nhãn tính tự động từ lượt xem | ✅ |
| Chi phí | 0 USD (không gọi API trả phí) | ✅ |
| Giới hạn dữ liệu | Lượt xem là ảnh chụp lúc crawl (29/10–23/11/2019) | ⚠️ Chỉ đánh giá hồi cứu vì thiếu lượt xem từng video tại thời điểm dự đoán |

## 5. Phát biểu khoảng trống và câu lợi ích

**Khoảng trống:** Các nghiên cứu dự đoán lượt xem YouTube bằng học máy đạt kết quả cao chủ yếu nhờ dữ liệu sau khi đăng và được đánh giá trên các kênh đã có trong tập huấn luyện; chưa nghiên cứu nào kiểm tra một mô hình chung có dự đoán đúng hơn luật đơn giản theo lịch sử kênh hay không khi áp dụng cho **kênh chưa thấy**, ở cấp video kế tiếp, cho kênh cỡ vừa.

**Câu lợi ích (30 giây):** Kết quả giúp creator kênh 10k–100k và các công cụ phân tích cho creator biết có nên tin dự đoán của một mô hình huấn luyện trên kênh khác trước khi đăng video, hay chỉ cần nhìn lịch sử của chính kênh mình. Nếu mô hình không hơn luật đơn giản, đó cũng là bằng chứng rằng các con số R² cao trong tài liệu chủ yếu đến từ rò rỉ và cách chia dữ liệu.

## 6. Quyết định (chốt sau họp GVHD 28/12)

- [ ] Giữ RQ của GVHD, không đổi yếu tố nào *(đề xuất)*
- [ ] RQ2: không đề xuất (giữ một câu hỏi)
- [ ] Các định nghĩa cần cô duyệt: k video để tính median, luật heuristic, tỷ lệ tách kênh, khoảng thời gian dữ liệu (xem `proposal.md` §4–§5)
