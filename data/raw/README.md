# data/raw — YouNiverse

**Người phụ trách:** Đặng Hồng Phước (DG); Vũ Tiến Đơn tải thay đến 28/12 khi Phước bận.

Không sửa file trong thư mục này. Không commit file dữ liệu lớn lên GitHub (thêm `data/raw/*.gz`, `data/raw/*.feather` vào `.gitignore`).

- **Nguồn:** Horta Ribeiro, M. & West, R. (2021). YouNiverse: Large-Scale Channel and Video Metadata from English YouTube. ICWSM. Zenodo record 4650046, version 1.1 (2021-04-01). https://zenodo.org/records/4650046
- **License:** CC BY 4.0 (ghi trích dẫn khi dùng).
- **Thời điểm thu thập:** lượt xem/subscriber trong metadata là ảnh chụp lúc crawl (khoảng 29/10–23/11/2019); chuỗi theo tuần theo kênh.

## File cần tải (≈ 3,4 GB)

| File | Dung lượng | Dùng để |
|---|---|---|
| `df_channels_en.tsv.gz` | 6,0 MB | Danh sách kênh, category, subscriber lúc crawl |
| `df_timeseries_en.tsv.gz` | 571,1 MB | Chuỗi theo tuần (views, subscribers, số video) → lọc kênh 10k–100k **tại tuần đăng** |
| `yt_metadata_helper.feather` | 2.831,0 MB | Metadata video không có văn bản (channel, upload_date, view_count, duration, …) → nhãn và luật heuristic |

Không cần: `yt_metadata_en.jsonl.gz` (13,6 GB, có tiêu đề/mô tả/tag — chỉ tải nếu dùng đặc trưng văn bản), các file comments (> 77 GB), các file `_raw_*`.

## Kiểm tra sau khi tải (DG)

- [ ] Ghi ngày tải, kích thước file, SHA-256 vào bảng dưới
- [ ] Đọc thử 1.000 dòng mỗi file, ghi tên cột và kiểu dữ liệu
- [ ] Đếm số kênh có 10k–100k subscriber tại tuần đăng ít nhất 1 video 2017–07/2019

| File | Ngày tải | Kích thước | SHA-256 | Người tải |
|---|---|---|---|---|
| | | | | |
