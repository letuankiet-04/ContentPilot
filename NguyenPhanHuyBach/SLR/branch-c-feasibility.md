# Nhánh C · Có thể so lượt xem ở cùng tuổi video không?

**Bản rà ngày 01/01/2027 (UTC+07) cho G4 và G1, chờ Phước kiểm.** Chưa có nguồn nào đủ bằng chứng để tái hiện thiết kế chính. Đề nghị giữ C có điều kiện. Ưu tiên xác minh schema SMTPD để biết có thể tiếp tục trên YouTube không. Mẫu TikTok xác nhận có số đo theo ngày để kiểm cách lập cửa sổ, nhưng không đại diện cho quần thể YouTube.

Theo [scope hàng 2–4, 6, 8, 11–12](../../team-synthesis/scope-traceability.md#L11), [G1 §§1–5](../../team-synthesis/feature-dictionary.md#L7) và [§6.1–6.3 đề xuất](../../team-synthesis/proposal.md), nhánh A dùng snapshot hồi cứu. B giới hạn đầu vào của cả mô hình và luật, còn nhãn vẫn có thể dựa vào snapshot. Với C, **cả ngưỡng, lịch sử và video đích** phải quy về cùng tuổi. Tuổi 6/12 tháng lúc crawl ở G1 là điều kiện lọc snapshot, không tạo ra V7/V30. Quyết định có làm C, điều kiện ≥100 video và mốc chia thời gian còn chờ GVHD. Việc sàng bài báo trong [sổ G4](counter-screening.csv) độc lập với quyền và khả năng sử dụng dữ liệu.

## 1. Kết luận cho năm nguồn

Các cột V chỉ xét lượt xem tích lũy. D là chỉ số ngày do nguồn cung cấp. D1, D7 hay D30 chưa bảo đảm đã trôi qua đúng 24, 168 hay 720 giờ. “Chưa rõ” nghĩa là chưa có bằng chứng đủ để dùng.

| Nguồn và mức kiểm | 24 giờ | V7 | V30 | Phạm vi sử dụng có căn cứ |
|---|---|---|---|---|
| [Hosain / TikTok](https://doi.org/10.51542/ijscia.v7i6.12) · bài, thẻ và dòng mẫu hai bản | D1 theo ngày | Thấy D7 ở bản gốc, chưa có trong bản rút gọn đã kiểm | Thấy D30 bản gốc và nhãn train bản rút gọn | **Chỉ đối chiếu phương pháp**. Khác nền tảng và chưa biết đủ lịch sử |
| [SMTPD](https://github.com/zhuwei321/SMTPD) · bài, phụ lục, mã và danh mục tệp | Quan sát theo chu kỳ 24 giờ, chưa xác minh số thô | Có điểm D7 | Có điểm D30 | **Chưa đủ bằng chứng**. Ưu tiên kiểm CSV, định danh, thời điểm đo và quyền dùng |
| [Wu, Tweeted Videos v1.1](https://doi.org/10.7910/DVN/L3UWZT) · bài, DataCite và ví dụ README | Đếm theo ngày | Có thể cộng nếu xác minh ngày khuyết | Tương tự, có lọc theo D30 | **Chỉ đối chiếu phương pháp**. Mẫu chọn theo Twitter và lượt xem tương lai |
| [yt-bench, Track 1](https://github.com/HitfactorApp/yt-bench/blob/main/SPEC.md) · schema và dòng thật | Snapshot trong 24 giờ, không phải V24h | Đã ghép 78 video, 19 kênh, tuổi xấp xỉ | Schema có, ba bản xuất kiểm tra ghi 0 dòng | **Chỉ đối chiếu phương pháp**. Chưa đủ cửa sổ hợp lệ ở mẫu đã ghép |
| [ACTIVE](https://github.com/andrei-rizoiu/hip-popularity#the-active-dataset) · bài và ví dụ README | Lượt phát sinh theo ngày | Có thể cộng theo quy ước ngày | Tương tự | **Không phù hợp** cho phép so chính. Chọn video sống sót và được chia sẻ nhiều đến D120 |

## 2. Cách kiểm một cửa sổ

1. Xác định kênh bằng ID ổn định, loại bản ghi trùng ID video, xác định đúng thứ tự đăng và quy tắc múi giờ. Kiểm riêng Shorts, video ẩn, xóa, thiếu và các lần đăng trùng ngày. Nếu thứ tự bất định, không dùng thứ tự từ ID để tuyên bố lịch sử quan sát được. Cần phân biệt **k lần đăng liền trước** với k hàng còn lại sau lọc.
2. Gọi `t` là mốc chấm điểm trước đăng, `u_j` là giờ đăng video lịch sử j, `h` là tuổi cần đo. Với **từng** video trong đúng k lần đăng trước, kiểm `u_j + h ≤ t`, thời điểm đo nằm trong cửa sổ tuổi đã khóa và số đo thực sự có sẵn tại t. Nếu đo trễ, cần kiểm cả thời điểm bản ghi tới hệ thống. Không nội suy hoặc thay một video chưa đủ tuổi bằng video xa hơn. Nếu chỉ biết ngày, dùng mốc bảo thủ và tách kết quả xấp xỉ.
3. Ngưỡng tại t là median các V(h) đã có. Video đích chỉ có nhãn về sau, bằng 1 nếu V(h) vượt ngưỡng và bằng 0 khi hòa hoặc thấp hơn. Chỉ dùng nhãn đã quan sát xong ở thời điểm fit hoặc validation. Tách kênh khỏi train và tách thời gian là hai phép kiểm độc lập.
4. Kiểm số subscriber có thể biết tại t, ưu tiên tuần đã kết thúc trước ngày đăng theo G1. Giá trị hiện tại, follower TikTok và số người đăng ký phát sinh từ một video đều không thay thế được số subscriber của kênh tại t. Cần kiểm thêm tiếng Anh, khung kênh và độ phủ lịch sử trước khi ngoại suy sang YouNiverse.

**Độ sâu tối thiểu**, tính theo video trước đích, giả sử đầy đủ và mỗi nhãn dùng đúng k video trước nó.

| Cửa sổ k | Ngưỡng nhãn đích | H-last dùng nhãn liền trước | H-maj hoặc tỷ lệ trên k nhãn trước |
|---|---:|---:|---:|
| 10 · độ nhạy | 10 | 11 | 20 |
| 20 · đề xuất chính | 20 | 21 | 40 |
| 40 · độ nhạy | 40 | 41 | 80 |

Cột cuối bằng 2k vì nhãn xa nhất trong k nhãn lại cần k video trước nó. Nếu tỷ lệ hoặc R1 dùng m nhãn trước, cần ít nhất k + m video liên tiếp. Nếu R1 dùng lượt xem thay vì nhãn thì kiểm chính cửa sổ đo đó. R2 cần thứ tự, ngày đăng và độ dài hợp lệ. Chưa khóa độ sâu, cách hòa điểm hay dự phòng của R1/R2. Không gán mặc định 2k cho mọi phương pháp. Khi so P và R phải dùng cùng tập đích và báo số mất theo từng bước.

## 3. Hosain · tách ba mức dữ liệu

### 3.1. Bản gốc của lingbow

- [Thẻ dữ liệu, bản ef0da88](https://huggingface.co/datasets/lingbow/tiktok-video-engagement-200k/blob/ef0da889e05dea58754bc0ce2d0e2ed6b697fdf2/README.md) ghi CC BY-NC 4.0, mục Metadata and Coverage có 209.543 video của 1.872 creator, đăng 24/06–09/11/2024. Bảng engagement có 6.068.955 quan sát, ngày 0–30. Thẻ không bảo đảm mọi cặp video–ngày đều hiện diện hoặc mọi bài đăng của một creator đều được thu. Dữ liệu nghiên cứu phi thương mại, cần rà lại quyền riêng cho ứng dụng.
- **Schema.** `videos.video_id`, `author_id`, `create_time`, `create_date` cho phép nối và sắp xếp theo mô tả. Chưa xác minh giờ, timezone và tính liên tục của toàn bộ bảng video. API mẫu bảng này trả 422/501. [Mẫu creator_daily](https://datasets-server.huggingface.co/rows?dataset=lingbow/tiktok-video-engagement-200k&config=creator_daily&split=train&offset=0&length=3) có `author_id`, `date`, `follower_count` và `video_count`, độ phân giải ngày.
- **Dòng thật.** [Đầu bảng](https://datasets-server.huggingface.co/rows?dataset=lingbow/tiktok-video-engagement-200k&config=engagement_daily&split=train&offset=0&length=64) có D0–5 và D7. [Cuối bảng](https://datasets-server.huggingface.co/rows?dataset=lingbow/tiktok-video-engagement-200k&config=engagement_daily&split=train&offset=6068860&length=95) có video `7435525889439419678` với `days_since_post` 1, 7, 30 và `play_count` lần lượt 443, 791, 1.015 tại các chỉ số 6068867, 6068873, 6068888. `date` là 10/11, 16/11 và 09/12/2024. Không có giờ đo trong các hàng này. Đó là kiểm tra sự tồn tại, chưa ước lượng độ phủ.

### 3.2. Bản rút gọn của Alshahrani

[README commit ad9029a](https://github.com/Abr036/TikTok_Video_Engagement_Prediction/blob/ad9029a/README.md) dòng 11–25 mô tả bài toán dùng D0–5 dự báo tổng D30. Đã đọc **8.192 byte đầu mỗi CSV** bằng HTTP Range, không lấy toàn bộ dữ liệu.

| Tệp tại commit được dẫn ở [17] | Quan sát được |
|---|---|
| [train_videos.csv](https://github.com/Abr036/TikTok_Video_Engagement_Prediction/blob/ad9029a/data/train_videos.csv) | `video_id`, `author_id`, `create_time` tới giây nhưng không có offset, `create_date`, `target_day30_views`. Hàng đầu có nhãn 1.371 |
| [test_videos.csv](https://github.com/Abr036/TikTok_Video_Engagement_Prediction/blob/ad9029a/data/test_videos.csv) | Cùng khóa, header không có `target_day30_views` |
| [engagement_daily.csv](https://github.com/Abr036/TikTok_Video_Engagement_Prediction/blob/ad9029a/data/engagement_daily.csv) | `video_id`, `date`, `days_since_post`, `play_count`. Mẫu đầu có D0–5. Không suy ra V7 hoặc chuỗi D1–30 từ nhãn D30 |
| [creators_daily.csv](https://github.com/Abr036/TikTok_Video_Engagement_Prediction/blob/ad9029a/data/creators_daily.csv) | `author_id`, `date`, `follower_count`, `video_count`. README dòng 38 nói ghép as-of theo ngày tạo. Chưa xác nhận loại ngày trùng hoặc thời điểm trong ngày |

Giấy phép trên thẻ gốc chưa tự xác nhận điều kiện phân phối lại của từng tệp ở commit này. Mẫu rút gọn và việc tách train/test làm đứt lịch sử khả dụng. Chưa xác minh k = 10, 20 hay 40 liên tiếp.

### 3.3. Mẫu dùng trong bài

[Hosain et al., PDF](https://www.ijscia.com/wp-content/uploads/2026/11/Volume7-Issue6-Nov-Dec-No.1121-983-999.pdf) §6.1–6.3, bảng 3 và [17] nêu bản rút gọn 15.001 bài, 12.000 có nhãn D30, giữ 11.884 bài của 1.606 creator có quan sát muộn nhất vào D1. D0 chỉ có ở 37,5%. §6.2 suy ra giờ tạo phù hợp US Central với độ lệch UTC 5/6 giờ quanh 03/11/2024. Đây là kiểm giờ tạo, chưa xác định giờ crawl. §10 nêu tuổi thực tại D1 thay đổi theo lúc đăng và lúc lấy dữ liệu.

Phương trình (4) ghép bản ghi creator mới nhất có ngày **trước** ngày đăng. Đặc trưng lịch sử chỉ lấy bài đủ tuổi D30. Cách chọn này không chứng minh có đủ k bài ngay trước. Đích là top 20% toàn tập huấn luyện. §8.7 so 112 bài của creator mới tự nhiên với nhóm cũ trong test theo thời gian và báo CV tách creator riêng. Chỉ dùng để đối chiếu cách kiểm thời gian và thực thể.

## 4. SMTPD · kiểm trước khi quyết định lấy dữ liệu

**Bài và phụ lục.** [Bài CVPR](https://openaccess.thecvf.com/content/CVPR2025/papers/Xu_SMTPD_A_New_Benchmark_for_Temporal_Prediction_of_Social_Media_CVPR_2025_paper.pdf) §3, bảng 2 tr. 18849 mô tả hơn 402 nghìn quan sát ban đầu, còn khoảng 282,4 nghìn mẫu và 152,7 nghìn người dùng. Nhóm tác giả theo dõi video mới qua API YouTube mỗi 24 giờ trong 30 ngày. Họ loại trường thiếu, lần lấy thất bại, video bị xóa trong 30 ngày và ngoại lệ theo quy tắc 3σ. Tập còn lại thiên về video tồn tại và đo được trọn kỳ. Một lần đăng bị loại có thể phá vỡ cửa sổ lịch sử của nhiều video sau.

[Phụ lục §2 và hình 3–4, trang 3–4](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Xu_SMTPD_A_New_CVPR_2025_supplemental.pdf) cho ví dụ từ 05/2023 đến 02/2024 với Video ID, Release Date, User ID, Followers và Posts. Ví dụ chỉ hiện ngày phát hành. Bài chính tr. 18850 gọi User ID là nickname. Chưa chứng minh có `channel_id` ổn định, lịch sử từng kênh, giờ đăng, giờ gọi API, múi giờ, thời điểm đo follower hay số subscriber hợp lệ trước mỗi đích. Theo dõi mỗi 24 giờ từ lần phát hiện không tự bảo đảm mốc đầu đúng sau đăng 24 giờ.

**Thang đo.** Phương trình (1) dùng `p_d = log₂(1 + v_d/d)`, với v là lượt xem tích lũy. Bảng 4 tr. 18854, cột ngày 30, báo MAE/SRC của mô hình tác giả là 0,732/0,959 khi có tín hiệu ngày đầu (EP) và 1,563/0,848 khi bỏ EP. Hai cặp số mô tả điểm đã biến đổi. Không dùng con số này làm sai số lượt xem thô, không nhập kết quả bảng 5 vào phép so và chưa thể coi cấu hình bỏ EP là trước đăng.

**Tệp công khai và mức đã đọc.** [README dòng 25–33](https://github.com/zhuwei321/SMTPD/blob/main/README.md#L25) dẫn [thư mục tác giả](https://drive.google.com/drive/folders/1PmUrmfCAyH-jzUP-BSk0KeEpx19nOaBM?usp=sharing). Đã thấy [basic_view_pn.csv](https://drive.google.com/file/d/12lVJPuQDWH1tMTZegYVu6XmG65JZW3Nu/view) dung lượng 608.627.296 byte theo metadata. Trang xem trước không hiện dòng dữ liệu qua công cụ. Yêu cầu dải byte chỉ trả trang cảnh báo quét tệp. **Chưa đọc header hay dòng thật của CSV.** Không tải gói ảnh, không vượt cảnh báo. [LICENSE](https://github.com/zhuwei321/SMTPD/blob/main/LICENSE) trong kho ghi Apache 2.0. Chưa xác minh giấy phép riêng cho dữ liệu trên Drive.

**Đọc tĩnh mã công khai** tại nhánh main ngày rà, không thực thi. Chỉ số cột tính từ 0, đầu phải của lát cắt không được lấy.

| Vị trí | Điều có thể kiểm và giới hạn |
|---|---|
| [main.py 32–34](https://github.com/zhuwei321/SMTPD/blob/main/main.py#L32), [smp_data.py 15–36](https://github.com/zhuwei321/SMTPD/blob/main/smp_data.py#L15) | Đường dẫn mặc định `basic_view_pn.csv`. Lớp `youtube_data_lstm` dùng `pd.read_csv`, cột 0 làm video ID. Mặc định trong lớp là `p_i=0`, `seq_len=29`. Không suy cấu hình đã chạy của từng bảng từ mặc định |
| [smp_data.py 52–98](https://github.com/zhuwei321/SMTPD/blob/main/smp_data.py#L52) | Cột 5 được đưa vào văn bản dưới tên `user_id`, 6–9 gồm category, title, keyword, description. `10:15` là năm biến số, chưa xác minh tên. Khi bật EP, cột 15 được dùng làm đầu vào. Với độ dài 29, nhãn lấy `16:45`, nhánh còn lại lấy `15:45`. Chưa có chứng cứ các cột này là số thô |
| [rewrite_s.py 177–191](https://github.com/zhuwei321/SMTPD/blob/main/rewrite_s.py#L177), [utils.py 836–856](https://github.com/zhuwei321/SMTPD/blob/main/utils.py#L836) | Có phép log₂ theo ngày trên một bố cục trung gian từ cột 11 và mã đặt tên Day 1… cho `popularity.csv`. Không đồng nhất hai bố cục với CSV phát hành. Không đảo điểm để dựng số thô khi chưa biết chuẩn hóa, làm tròn và kỳ đo |
| [main.py 117–138](https://github.com/zhuwei321/SMTPD/blob/main/main.py#L117) | Đoạn mã xáo trộn chỉ số mẫu và gán `test_indices = val_indices`. Đoạn này không cung cấp phép thử chuyển kênh về tương lai. Chưa xác nhận đây chính là cấu hình tạo kết quả công bố |

**Điểm dừng.** Cần phân biệt ID với tên, ngày với giờ, số thô với điểm và trạng thái trước đăng với trạng thái crawl. Thiếu bằng chứng ở bất kỳ điểm bắt buộc nào thì giữ trạng thái chưa đủ bằng chứng, kể cả khi bài báo sau này được duyệt INCLUDE.

## 5. Ba nguồn đối chiếu trên YouTube

### 5.1. Wu et al. (2018)

[DataCite cho Harvard Dataverse v1.1](https://api.datacite.org/dois/10.7910/DVN/L3UWZT) ghi CC0 1.0. DOI chuyển về Dataverse nhưng giao diện không trả nội dung và API trực tiếp gặp 429. Dùng [README của tác giả dòng 49–104](https://github.com/avalanchesiqi/youtube-engagement/blob/master/data/README.md#L49) và [bản tác giả §§2.1–2.2, 4.1](https://arxiv.org/pdf/1709.02541). Không đọc tệp dữ liệu gốc.

- Tweeted Videos có 5.331.204 video của 1.257.412 kênh, tháng 7–8/2016. Điều kiện gồm được nhắc trên Twitter, có thống kê và đạt ít nhất 100 lượt xem trong 30 ngày đầu. Thiếu video ít được chú ý hoặc không chia sẻ có thể đổi cả median lẫn phân phối kết quả.
- Ví dụ JSON có `id`, `snippet.channelId`, `publishedAt` UTC có phần nghìn giây, `insights.startDate`, `days`, `dailyView`, `totalView`, `dailySubscriber`. Các chỉ số ngày có khoảng trống. Không coi ngày không ghi là 0, không lấy phần tử thứ 7 làm V7. Cần xác nhận ranh giới ngày, ý nghĩa ngày khuyết, giờ thu và độ trễ trước khi cộng. Không có căn cứ dùng `dailySubscriber` như số subscriber toàn kênh tại t. Chưa xác minh k = 10/20/40.

### 5.2. yt-bench · tái kiểm 78 video và 19 kênh

[README dòng 18–21](https://github.com/HitfactorApp/yt-bench/blob/main/README.md#L18) phân biệt cohort thật và fixtures tổng hợp. [SPEC §§1–2 và schema](https://github.com/HitfactorApp/yt-bench/blob/main/SPEC.md#L9) mô tả Track 1 cho video dài hơn 180 giây, kênh có ít nhất 10 video cùng điều kiện sau thay đổi quy tắc 24/08/2026. Snapshot trong 24 giờ đầu. D7/D30 cho phép sai lệch ±24 giờ và lọc `views ≥ 100` khi phân giải kết quả. Điều kiện này chọn mẫu theo biến sau đăng. [MIT](https://github.com/HitfactorApp/yt-bench/blob/main/LICENSE) áp dụng cho kho theo README, chưa xác minh riêng quyền tái sử dụng metadata YouTube. Chưa có subscriber tại t trong các trường đã kiểm.

Đã đọc JSONL công khai, không dùng fixtures. [Manifest W49](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W49/manifest-track1-2026-W49.jsonl) có 104 video, 31 kênh. Mốc công bố và mốc đọc là ISO 8601 UTC tới mili giây. Ghép chính xác theo `(channel_id, video_id)`, chỉ lấy `age_days=7`, đếm ID phân biệt. Mỗi tệp bên dưới là một bản xuất riêng, không cộng số dòng giữa các tuần.

| Bản xuất | D7 trong tệp | Khớp W49 | Kênh khớp | D30 theo export-summary |
|---|---:|---:|---:|---:|
| [W51](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W51/outcomes-track1-d7.jsonl) | 151 | 38 | 5 | [0](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W51/export-summary-2026-W51.json) |
| [W52](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W52/outcomes-track1-d7.jsonl) | 237 | 75 | 19 | [0](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W52/export-summary-2026-W52.json) |
| [W53](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W53/outcomes-track1-d7.jsonl) | 305 | 78 | 19 | [0](https://raw.githubusercontent.com/HitfactorApp/yt-bench/main/cohorts/2026-W53/export-summary-2026-W53.json) |

- **Tuổi đo.** W53 xuất ngày 30/12/2026. Với 78 cặp khớp, `read_at − published_at` nằm trong 166,30–176,65 giờ, 27 lần sớm hơn 168 giờ. Chưa xác định lý do 26 video W49 không khớp. Đây là số video có D7 của phép ghép cụ thể, chưa phải số đích đủ lịch sử.
- **Kiểm cửa sổ.** Dùng `t = published_at` của đích làm giới hạn muộn nhất. Trong 13/78 trường hợp, `channel_history` có mục không sớm hơn t. Chỉ xét các mục có `published_at < t`, sắp giảm dần và lấy đúng k mục đầu, không lùi thêm để bù thiếu. Trong 36/78 trường hợp có mục cũ nhưng `read_at ≥ t`. `views_at_cutoff` không phải V7. Chuỗi có thể có trùng giờ và không đại diện mọi video thực đăng.
- **Kiểm điều kiện cần cho V7.** Chỉ 2/78 đích có video trước gần nhất trong danh sách đã đủ 168 giờ. Với hai đích này, trong 10 video trước chỉ tìm được lần lượt 9 và 3 cặp D7 ở W53, trước cả khi kiểm giờ đọc. Vì thế không đích nào đạt đồng thời `u_j + 168h ≤ t`, có bản ghi D7 của đúng video và `read_at ≤ t` cho k = 10, 20 hoặc 40. Đây là giới hạn của phép ghép hiện có. Không suy ra mọi cohort tương lai đều thất bại.

### 5.3. ACTIVE

[Rizoiu et al., trang 5 và phụ lục](https://arxiv.org/pdf/1602.06033) chọn 13.738 video còn trực tuyến, có ít nhất 120 ngày lịch sử và đạt cả 100 tweet lẫn 100 lượt chia sẻ đến ngày 120, có lọc danh mục hiếm. Điều kiện tương lai có thể loại nhiều video liền trước. [README tác giả dòng 50–135](https://github.com/andrei-rizoiu/hip-popularity/blob/master/README.md#L50) mô tả `active-dataset.json.bz2` và một bản ghi minh họa với `YoutubeID`, `channelId`, `uploadDate`, `dailyViewcount` và các trường khác. Metadata có thể thiếu. `numSubscriber` chưa chứng minh được quy mô kênh theo thời điểm. [License dòng 364–368](https://github.com/andrei-rizoiu/hip-popularity/blob/master/README.md#L364) ghi CC BY-NC 4.0 cho cả dữ liệu và mã, chưa thấy số phiên bản dữ liệu riêng.

Mã ví dụ gắn phần tử đầu với ngày đăng. Nếu đủ dữ liệu có thể tính tổng theo ngày lịch sau khi khóa quy ước. Chưa xác minh giờ lấy, múi giờ, độ trễ, mốc chính xác sau đăng hoặc k = 10/20/40 liên tiếp. Chỉ đọc mô tả và ví dụ trong tài liệu.

## 6. Phiếu kiểm tiếp cho Phước

- [ ] SMTPD trước tiên. Với quyền hợp lệ, đối chiếu header và vài dòng đã lược thông tin với cột 0, 5, 10–14 và 15–44. Tìm khóa kênh, định nghĩa ngày đầu, quy tắc biến đổi, thời điểm đo follower và giấy phép dữ liệu. Nếu chỉ có nickname hoặc score không truy nguyên được thì dừng đánh giá tái hiện chính.
- [ ] Nếu có nguồn YouTube phù hợp, lập bảng lọc theo từng tuổi, k, độ sâu lịch sử thực của R1/R2 và nhóm seen/held-out. Kiểm cả video thiếu, giờ trùng, thời điểm nhận số liệu, subscriber trước t, kênh đủ hai lớp và giao các đích mà P/R cùng chấm được. Không dùng số lượng video thô thay cho cỡ mẫu.
- [ ] Nếu chỉ có dữ liệu gần đúng theo ngày, trình Kiệt và GVHD lựa chọn giữa giới hạn A+B hoặc một phép đối chiếu phụ có sai số tuổi báo rõ. Chưa ghi nhận Phước xác nhận, chưa xin quyền hoặc liên hệ tác giả.
