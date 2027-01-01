# Feature dictionary và audit thời gian (G1 / P0.1)

**Người phụ trách:** Đặng Hồng Phước (DG). Từ 01/01/2027 Lê Tuấn Kiệt (PL) làm thay phần tài liệu theo quy tắc 48 giờ (`notes.md`); Phước rà soát khi quay lại.
**Trạng thái:** nháp 01/01/2027. Các ô *[kiểm]* phải xác minh trên dữ liệu thật trước khi khoá protocol (G5).
**Căn cứ:** Capstone Register v2.1, review GVHD 30/12/2026, `data/raw/README.md`, `team-synthesis/scope-traceability.md`.

## 1. Mốc thời gian dùng trong audit

Mỗi video đích *t* của kênh *c* có **thời điểm dự đoán** = ngày đăng của *t* (chỉ có độ phân giải ngày). Một trường chỉ được dùng ở nhánh B nếu giá trị của nó **đã quan sát được trước ngày đó**.

Ví dụ as-of (theo review):

| Thời điểm | Sự kiện | Thông tin được phép dùng |
|---|---|---|
| 01/03/2019 | Đăng video A | — |
| 01/06/2019 | Chuẩn bị đăng video B (thời điểm dự đoán) | Lượt xem của A **quan sát đến 01/06/2019** |
| 10–11/2019 | YouNiverse crawl | `view_count` của A và B là số tích luỹ cuối kỳ. Dùng `view_count` của A để dự đoán B là thông tin tương lai |

YouNiverse không có chuỗi lượt xem theo ngày cho từng video, nên không dựng lại được lượt xem của A tại 01/06/2019.

## 2. Ba nhánh bằng chứng

| Nhánh | Dùng gì | Diễn giải |
|---|---|---|
| **A — Snapshot hồi cứu (chính)** | Mọi trường trong bảng dưới, kể cả lượt xem và nhãn lịch sử lấy từ snapshot | Phân lớp hồi cứu; không gọi là dự báo trước khi đăng |
| **B — Đặc trưng đúng thời điểm (bổ trợ)** | Chỉ trường đánh dấu ✅ ở cột "Biết trước khi đăng" | Không dùng lượt xem hay nhãn lịch sử snapshot; đối chứng cũng chỉ dùng thông tin tương ứng |
| **C — Tuổi video cố định (nếu khả thi)** | Dataset khác có timestamp và lượt xem ở tuổi cố định (24 giờ, 7 ngày) | Chưa có nguồn; đang tìm (Phước + Bách) |

## 3. Bảng trường dữ liệu

Nguồn: **Ch** = `df_channels_en.tsv.gz`, **TS** = `df_timeseries_en.tsv.gz`, **H** = `yt_metadata_helper.feather`, **M** = `yt_metadata_en.jsonl.gz` (chưa tải). Thời điểm crawl: khoảng 29/10–23/11/2019.

| Trường / đặc trưng | Đơn vị | Nguồn (cột) | Đo lúc nào | Biết trước khi đăng? | Nhánh | Dùng làm gì / lý do loại |
|---|---|---|---|---|---|---|
| ID kênh | — | H `channel_id`; Ch, TS `channel` | — | ✅ | A, B | Khoá ghép, nhóm khi chia kênh |
| ID video | — | H/M `display_id` | — | ✅ | A, B | Khoá video; sắp thứ tự phụ khi cùng ngày (không phải thứ tự đăng thật) |
| Ngày đăng | ngày (giờ = 00:00) | H/M `upload_date` | Lúc đăng | ✅ | A, B | Thứ tự video, weekday, khoảng cách đăng, tuổi video lúc crawl. Không có giờ đăng |
| Thứ trong tuần | 0–6 | suy từ `upload_date` | Lúc đăng | ✅ | A, B | Đặc trưng phương án (v2) |
| Khoảng cách từ video trước | ngày | suy từ `upload_date` | Lúc đăng | ✅ | A, B | Đặc trưng nhịp đăng (v2) |
| Thời lượng | giây | H/M `duration` | Lúc đăng *[kiểm: có bị sửa sau không]* | ✅ | A, B | Nhóm độ dài < 4, 4–15, > 15 phút (v2) |
| Category video | nhãn | H/M `categories` | Lúc crawl *[kiểm: có đổi sau khi đăng]* | ⚠️ thường đặt lúc đăng nhưng có thể sửa | A; B nếu xác minh | Đặc trưng phụ |
| Tiêu đề | văn bản | M `title` | **Lúc crawl** | ⚠️ có thể bị sửa sau khi đăng | A; B có ghi giới hạn | Gom topic (embedding). Không dựng lại được title gốc; ghi là giới hạn |
| Tag | danh sách | M `tags` | **Lúc crawl** | ⚠️ có thể bị sửa | A; B có ghi giới hạn | Gom topic cùng title |
| Mô tả | văn bản | M `description` | Lúc crawl | ⚠️ | Không dùng | Dài, nhiễu, hay chứa link; ngoài v2 |
| Topic của video | cụm 1…K | embedding title + tag, K-Means/HDBSCAN | Lúc crawl (theo title/tag) | ⚠️ theo title/tag | A; B có ghi giới hạn | Đặc trưng phương án chính của v2; K = 5/8/12 là độ nhạy. Fit clustering chỉ trên tập train |
| Lượt xem video đích | lượt | H/M `view_count` | **Lúc crawl** | ❌ | Chỉ để tạo nhãn | Không bao giờ là đầu vào |
| Lượt xem các video trước | lượt | H/M `view_count` | **Lúc crawl** | ❌ snapshot tương lai | Chỉ A | Median tham chiếu của nhãn, hiệu suất gần đây, H-maj, H-last, R1 |
| Nhãn các video trước | 0/1 | suy từ `view_count` | Lúc crawl | ❌ | Chỉ A | H-maj, H-last, baseline tỷ lệ nhãn, R1 |
| Like, dislike | lượt | H/M `like_count`, `dislike_count` | Lúc crawl, sau khi đăng | ❌ | Không dùng | Thông tin sau khi đăng của video đích |
| Subscriber theo tuần | người | TS `subs` | Mốc tuần (CN 23:00 hoặc T2 00:00–01:00) | ✅ nếu lấy **tuần đã kết thúc trước ngày đăng** | A, B | Lọc kênh 10k–100k và đặc trưng cỡ kênh. Độ nhạy: cùng tuần |
| Lượt xem kênh theo tuần | lượt | TS `views`, `delta_views` | Mốc tuần | ✅ nếu tuần đã kết thúc | B *[cân nhắc]* | Thay thế đúng thời điểm cho "hiệu suất gần đây" ở nhánh B |
| Số video kênh theo tuần | video | TS `videos`, `delta_videos` | Mốc tuần | ✅ nếu tuần đã kết thúc | B *[cân nhắc]* | Nhịp đăng của kênh |
| Subscriber lúc crawl | người | Ch `subscribers_cc` | Lúc crawl | ❌ | Không dùng | Cấm dùng làm bộ lọc hay đặc trưng (review) |
| Số video lúc crawl | video | Ch `videos_cc` | Lúc crawl | ❌ | Chỉ mô tả | Không dùng để lọc ≥ 100 video; đếm video thật trong metadata |
| Category kênh | nhãn | Ch `category_cc` | Lúc crawl | ⚠️ | Nhóm con | Phân tích nhóm con định nghĩa trước |
| Ngày lập kênh | ngày | Ch `join_date` | Cố định | ✅ | A, B | Tuổi kênh *[cân nhắc]* |
| `weights`, `subscriber_rank_sb` | — | Ch | Lúc crawl | ❌ | Không dùng | Trọng số lấy mẫu của bộ dữ liệu, không phải đặc trưng |

## 4. Định nghĩa nhãn (theo v2)

- Với video đích *t* của kênh *c*, sắp các video của kênh theo `upload_date`, rồi `display_id`.
- **y(c,t) = 1** nếu `view_count`(c,t) > median `view_count` của **20 video liền trước** cùng kênh; ngược lại **0**. Bằng median thì gán 0.
- Độ nhạy: cửa sổ 10 và 40 video.
- Video đích phải **≥ 6 tháng tuổi lúc crawl** (đăng trước khoảng 29/04/2019); độ nhạy 12 tháng.
- Loại: `view_count` thiếu, âm hoặc không hữu hạn; `display_id` trùng hoặc thiếu; cửa sổ có nhiều video cùng ngày đăng (không xác định được thứ tự).
- Nhãn luôn dựa trên snapshot lúc crawl, nên thuộc nhánh A. Ở nhánh B nhãn vẫn như vậy, chỉ đầu vào bị giới hạn.

## 5. Lọc kênh (theo v2, chờ chạy)

| Bước | Điều kiện | Số kênh | Số video |
|---|---|---:|---:|
| 0 | Toàn bộ YouNiverse | 136.470 | ~72,9 triệu |
| 1 | Có video trong kỳ và subscriber tuần đã kết thúc trước ngày đăng trong 10k–100k | *[chạy]* | *[chạy]* |
| 2 | ≥ 100 video trong metadata | *[chạy]* | *[chạy]* |
| 3 | Video đích ≥ 6 tháng tuổi lúc crawl, đủ 20 video lịch sử hợp lệ | *[chạy]* | *[chạy]* |
| 4 | Bỏ cửa sổ trùng ngày đăng, ID trùng hoặc thiếu | *[chạy]* | *[chạy]* |
| 5 | Có title/tag trong `yt_metadata_en.jsonl.gz` | *[chạy]* | *[chạy]* |

Số cũ của Đơn (110.999 và 73.041 kênh) dùng điều kiện v0.6 (cùng tuần, ≥ 21 video), không dùng cho bảng này.

## 6. License và trích dẫn

- YouNiverse v1.1, Zenodo 4650046, **CC BY 4.0**. Trích dẫn: Horta Ribeiro, M. & West, R. (2021). YouNiverse: Large-Scale Channel and Video Metadata from English-Speaking YouTube. ICWSM.
- Không phân phối lại file raw trong repo; chỉ commit script, danh sách ID kênh/video đã khoá và hash.
- Dataset cho nhánh C (nếu có) phải kiểm license riêng trước khi dùng.

## 7. Việc còn lại của G1

- [ ] Tải `yt_metadata_en.jsonl.gz` (13,6 GB), ghi byte, MD5 Zenodo, SHA-256 vào `data/raw/README.md`
- [ ] Xác minh tên cột của file M và các ô *[kiểm]*
- [ ] Chạy bảng lọc kênh ở mục 5
- [ ] Kiểm độ nhạy subscriber: tuần đã kết thúc trước ngày đăng so với cùng tuần
- [ ] Phước rà soát toàn bộ file khi quay lại
