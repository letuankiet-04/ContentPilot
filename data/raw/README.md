# data/raw — YouNiverse

**Người phụ trách:** Đặng Hồng Phước (DG); Vũ Tiến Đơn tải thay đến 28/12 khi Phước bận.

Không sửa file trong thư mục này. Không commit file dữ liệu lớn lên GitHub.

- **Nguồn:** Horta Ribeiro, M. & West, R. (2021). YouNiverse: Large-Scale Channel and Video Metadata from English YouTube. ICWSM. Zenodo record 4650046, version 1.1 (2021-04-01). https://zenodo.org/records/4650046
- **License:** CC BY 4.0 (ghi trích dẫn khi dùng).
- **Thời điểm thu thập:** lượt xem/subscriber trong metadata là ảnh chụp lúc crawl (khoảng 29/10–23/11/2019); chuỗi theo tuần theo kênh.

## File đã tải (≈ 3,4 GB)

| File | Dung lượng | Dùng để |
|---|---|---|
| `df_channels_en.tsv.gz` | 6,0 MB | Danh sách kênh, category, subscriber lúc crawl |
| `df_timeseries_en.tsv.gz` | 571,1 MB | Chuỗi theo tuần (views, subscribers, số video) → lọc kênh 10k–100k **tại tuần đăng** |
| `yt_metadata_helper.feather` | 2.831,0 MB | Metadata video không có văn bản (channel, upload_date, view_count, duration, …) → nhãn và luật heuristic |

## Metadata văn bản v2 · đã tải và xác minh 01/01/2027

Đơn phụ trách tải [yt_metadata_en.jsonl.gz](https://zenodo.org/records/4650046/files/yt_metadata_en.jsonl.gz?download=1). Zenodo công bố **13.636.127.630 byte**, MD5 `0514b2ee52ffaa2c9c27c539038feb60`. File cục bộ đã khớp số byte và MD5 lúc 23:28 ngày 01/01/2027. SHA-256 tính tại máy là `c9a354dd67d1591fdccfd0e3831646bd4975bfe84a08a91627e8342a20dee49d`. Script kiểm tra số byte và MD5 trước khi đọc toàn bộ, in SHA-256 và lưu cùng bảng kết quả. Không đưa dữ liệu raw vào Git.

Đọc thử 10.000 dòng đầu cho thấy `crawl_date` có timestamp riêng từng video, `tags` là chuỗi phân cách bằng dấu phẩy. Ngày 02/01/2027 đã chạy [lọc v2](../team-synthesis/feature-dictionary.md) trên toàn bộ file M. [CSV](../../results/v2_filter_full.csv) lưu SHA-256 của đầu vào. Dữ liệu comments và các file `_raw_*` nằm ngoài phạm vi.

Bảng ba file và số đếm v0.6 dưới đây dành cho việc tái lập pilot cũ.

## Kiểm tra đầu vào · 28/12/2026

Nguồn [Zenodo 4650046](https://zenodo.org/records/4650046). Tải nguyên tệp, so khớp số byte và MD5 do Zenodo công bố. Bảng ghi SHA-256 tính tại máy. Chỉ đưa tài liệu vào Git.

| File | Ngày tải | Byte | SHA-256 | Người tải |
|---|---|---:|---|---|
| df_channels_en.tsv.gz | 28/12/2026 | 5960728 | `bdc74b72880f000a8b452f69e586c14be89061feb9d0219628e7bc40b9662634` | Vũ Tiến Đơn |
| df_timeseries_en.tsv.gz | 28/12/2026 | 571058429 | `1e189bad1c8d978b1f4370da36bffc436deb09674ffa7f18ae56e39f3c055801` | Vũ Tiến Đơn |
| yt_metadata_helper.feather | 28/12/2026 | 2831015738 | `8373b612bde131ad5281fe7736cb1a4c0cc69cd519859058cb6e9cb9187d1f7e` | Vũ Tiến Đơn |

### Đọc thử 1.000 dòng đầu mỗi file

TSV đọc qua pandas.read_csv với sep="\t" và nrows=1000. Feather đọc batch đầu bằng pyarrow.ipc rồi lấy 1.000 dòng. Kiểu suy ra từ mẫu với pandas 3.1.2 và PyArrow 27.0.0.

| File | Chuỗi | int64 | float64 | Thời gian | Thiếu trong mẫu |
|---|---|---|---|---|---|
| Channels | category_cc, join_date, channel, name_cc | subscribers_cc, videos_cc | subscriber_rank_sb, weights | join_date cần parse | 1 join_date |
| Timeseries | channel, category, datetime | videos, delta_videos, activity | views, delta_views, subs, delta_subs | datetime cần parse | 0 |
| Helper | categories, channel_id, display_id | duration | dislike_count, like_count, view_count | upload_date (datetime64[ns]) | 0 |

Bảng kênh có 136.470 ID duy nhất. Cả 1.000 dòng tuần và 1.000 dòng video trong mẫu đều khớp ID trong bảng kênh. Không suy tỷ lệ thiếu toàn bộ từ mẫu đầu file.

### Kiểm tra điều kiện lấy mẫu

1. Ghép channel_id của video với channel của hai TSV. display_id là ID video. Không dùng subscribers_cc tại ngày crawl để lọc cỡ kênh theo tuần.
2. Trong 18.872.499 dòng tuần có 5.711.357 mốc Chủ nhật 23:00, 10.696.184 mốc thứ Hai 00:00 và 2.464.958 mốc thứ Hai 01:00. Quy datetime về ngày gần nhất rồi dùng thứ Hai làm khóa tuần. Đây là quy ước kiểm tra khả thi, cần xác nhận ý nghĩa mốc đầu hoặc cuối tuần trước khi dùng làm đặc trưng.
3. Với video từ 01/01/2017 đến hết 31/07/2019, lấy thứ Hai cùng tuần và kiểm tra có dòng cùng kênh và tuần thỏa 10.000 ≤ subs ≤ 100.000. Giữ giá trị subs thực, không làm tròn hoặc tự điền tuần thiếu.

Đọc lần lượt các record batch của Feather, chỉ lấy channel_id và upload_date. Toàn bộ 72.924.794 dòng có ngày đăng. Tất cả có thành phần giờ bằng 0. Trong kỳ có 37.460.251 dòng và toàn bộ channel_id khớp bảng kênh.

| Kết quả ghép | Số dòng video |
|---|---:|
| Không có mốc tuần với subs hợp lệ | 2.171.367 |
| Có subs nhưng ngoài khoảng | 19.531.683 |
| Có subs trong khoảng | 15.757.201 |
| Tổng trong kỳ | 37.460.251 |

Đếm ID khác nhau ở nhóm trong khoảng cho 110.999 kênh. Trong đó, 73.041 kênh có ít nhất 21 dòng đủ điều kiện về tuần. Đây là số kiểm tra khả thi trước xử lý trùng video, lịch sử, giới hạn thời gian và chia tập, chưa phải N kiểm định. Không suy ra accuracy, power hoặc δ từ số này.

### Giới hạn

- view_count là ảnh chụp lúc crawl. Lọc ngày đăng trước tháng 8/2019 chưa loại bỏ việc dùng lượt xem tích lũy trong tương lai. Không dùng like_count, dislike_count hoặc view_count của video đích làm đầu vào.
- Helper không có tiêu đề, mô tả hoặc tag. Cần xác minh thứ tự nếu một kênh có nhiều video cùng ngày. Sắp display_id chỉ bảo đảm lặp lại, chưa xác nhận thứ tự đăng thật.
- Xác minh thời điểm số subscriber có thể quan sát. Nếu mốc tuần bao hàm ngày sau khi đăng, cần kiểm tra độ nhạy với tuần đã kết thúc gần nhất.
