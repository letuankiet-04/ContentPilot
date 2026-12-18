# Tiêu chí đưa vào và loại trừ (IC/EC)

RQ: xem review-protocol.md mục 1. Mọi thay đổi sau commit protocol ghi vào [ThanhVien]/SLR/search-log.md kèm lý do và ngày.

## IC/EC cố định (không sửa)

| Mã | Ý nghĩa |
|---|---|
| IC-L | Paper viết bằng tiếng Anh |
| IC-T | Đăng trên conference hoặc journal (không phải blog, thesis, preprint chưa đăng) |
| IC-E | Có ít nhất 1 con số kết quả trong Table hoặc Figure |
| EC-D | Trùng với paper đã có |
| EC-A | Không tải được full-text sau khi đã thử đủ các cách ở bước 5 (ghi các cách đã thử vào search-log.md) |
| EC-S | Dưới 4 trang (abstract, poster) |
| EC-N | Không có thực nghiệm (vision paper, tutorial) |

## Điền theo RQ đã thống nhất với GVHD

| Mã | Nội dung | Lấy từ đâu |
|---|---|---|
| IC-Y | Từ năm [chờ team chốt] trở đi. Lý do: [chờ team]. Gợi ý để team chọn: (a) từ 2013, năm có các mô hình dự đoán lượt xem YouTube từ chuỗi lượt xem sớm làm baseline kinh điển; (b) từ 2021, năm công bố dataset YouNiverse. | Thống nhất với GVHD |
| IC-P | Task: dự đoán lượt xem hoặc hiệu quả (popularity) của video YouTube, ở cấp video hoặc kênh. Loại dữ liệu: metadata video/kênh và chuỗi thời gian lượt xem hoặc số người đăng ký (ví dụ YouNiverse, dữ liệu thu qua YouTube Data API). | PICO.P trên thẻ RQ |
| IC-I | Mô hình học máy có giám sát (phân lớp hoặc hồi quy, ví dụ cây quyết định tăng cường, mạng nơ-ron) huấn luyện trên dữ liệu nhiều kênh hoặc nhiều video, được đánh giá trên dữ liệu không dùng khi huấn luyện. | PICO.I trên thẻ RQ |
| EC-O | Loại các task hay bị nhầm với IC-P: (1) hệ thống đề xuất và xếp hạng (CTR, watch-time trong recommender, audit thuật toán đề xuất); (2) phát hiện nội dung trên YouTube (misinformation, hate speech, quảng cáo không phù hợp); (3) dự đoán độ phổ biến để cache hoặc tối ưu mạng/QoE streaming; (4) dự đoán độ phổ biến trên nền tảng khác (TikTok, Kuaishou, Weibo, Twitter) mà không có dữ liệu YouTube. | Thống nhất với GVHD |

## Quy ước ghi khi sàng

- Cột `screen_v1` / `v2_decision`: INCLUDE, EXCLUDE hoặc Unsure.
- Cột `reason_v1` / `reason_v2`: ghi mã IC/EC vi phạm (ví dụ `EC-O(1)`, `IC-Y`).
- Trước khi lọc: bỏ trùng theo DOI, hoặc tên + tác giả + năm (EC-D). Bản hội nghị và bản tạp chí mở rộng của cùng nghiên cứu: giữ bản tạp chí.
- Vòng 1 (title/abstract): chỉ loại khi chắc chắn vi phạm. Thiếu abstract, hoặc abstract mập mờ về phương pháp, ghi Unsure.
- Preprint (arXiv): xem mục Journal reference/DOI hoặc Semantic Scholar trước khi loại theo IC-T; nếu đã đăng thì ghi venue và DOI bản đã đăng. Preprint giống RQ từ 3 yếu tố vẫn đưa vào danh sách ứng viên phản chứng.
- EC-A chỉ dùng khi đã thử hết các cách lấy PDF hợp pháp (thư viện trường, Unpaywall, trang tác giả, arXiv); ghi các cách đã thử vào search-log.md.
- Vòng 2 (full text): kiểm tra IC-E trên Table/Figure, ghi cột `near_rq` bằng các yếu tố khớp, ví dụ `P I O`. Từ 3 yếu tố là ứng viên phản chứng.
