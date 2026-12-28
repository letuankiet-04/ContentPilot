# Kiểm chứng RQ · Vũ Tiến Đơn (MS)

Vũ Tiến Đơn duyệt kết luận ngày 28/12/2026.

## 1. Khoảng trống ban đầu

Giả thuyết ghi ngày 27/12/2026 trước khi đếm, diễn đạt lại ngày 28/12. Khi chuẩn bị đăng video, chủ kênh đã biết lịch sử của kênh nhưng chưa biết lượt xem hay phản ứng của khán giả với video mới. Với kênh có 10.000–100.000 người đăng ký, liệu một mô hình học từ các kênh khác có dự báo video kế tiếp vượt trung vị lượt xem của 10 video gần đây tốt hơn một luật dùng lịch sử của chính kênh đó không?

## 2. Đối chiếu P/I/C/O

Phạm vi gồm 8 bài OpenAlex và 3 bài snowball trong [03](03_final_included.csv). Vị trí bảng và DOI theo [Evidence Table](evidence-table.md). Số trang tính từ đầu PDF. Bảng này dùng tiêu chí RBL-2, giữ nguyên near_rq của vòng sàng.

- **P** giới hạn quy mô kênh hoặc dùng YouNiverse.
- **I** mô hình chung nhiều kênh, dùng thông tin có thể biết trước đăng và được kiểm tra ngoài mẫu.
- **C** có luật hoặc baseline đơn giản. Theo quy ước nhóm, tính cả hồi quy đơn biến UL nhưng phân biệt với luật lịch sử kênh có thể chạy trước đăng.
- **O** nhãn tương đối theo kênh và kiểm tra riêng kênh chưa thấy khi huấn luyện.

✔ khớp, ◐ có phần liên quan nhưng thiếu điều kiện hoặc bằng chứng, ✘ khác mục tiêu hoặc thiếu đối chứng. Chỉ cộng ✔.

| record_id | Paper | P | I | C | O | Khớp /4 | Căn cứ và giới hạn |
|---|---|---|---|---|---|---:|---|
| VTD-OA-0002 | Nisa et al. | ◐ | ✘ | ✘ | ◐ | 0 | Tr. 9, 14, Tables 5 và 9. Likes, dislikes và bình luận sau đăng. So với cây quyết định và XGBoost. |
| VTD-OA-0003 | Nagale et al. | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 6–7, Table II. Dự báo lượt xem bảy ngày, chưa rõ tách kênh hoặc thời điểm đo đặc trưng. |
| VTD-OA-0005 | Manikandan et al. | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 2–4, Table 1. Video trending ở năm nước, có likes và comments. MLR là mô hình đa biến. |
| VTD-OA-0006 | Chang & Chien | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 1–3, Tables IV–V. 370 kênh, ngưỡng một triệu lượt xem. avg_day_views có nguy cơ làm lộ nhãn. |
| VTD-OA-0037 | Yan & Chen | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 6–8, Table 3. Hồi quy log lượt xem trên 895 phim ngắn. Chưa rõ subscriber được đo khi nào. |
| VTD-OA-0039 | Batta et al. | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 2–4, phương trình 1 và Table I. Tỷ lệ likes/views tạo nhãn, cả hai biến cũng làm đầu vào. |
| VTD-OA-0076 | F7NML | ◐ | ◐ | ✔ | ◐ | 1 | Tr. 4–6, §5.1 và Table 3. UL dùng lượt xem sớm. Mô hình cần bảy ngày sau đăng. |
| VTD-OA-0085 | Javed et al. | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 7, 10–11. Bốn lớp popularity gắn với tương tác. Quy tắc tạo nhãn không phải đối chứng. |
| VTD-SB-0008 | Trzciński & Rokita | ◐ | ◐ | ✔ | ◐ | 1 | Tr. 6, Table I. Có UL. Dùng lượt xem đến ngày 6 để dự báo ngày 30 trong so sánh này. |
| VTD-SB-0012 | Ma et al., LARM | ◐ | ◐ | ✘ | ◐ | 0 | Tr. 3, 8, Tables 1, 5–6. Quan sát lượt xem sớm, kiểm định chéo ba phần. |
| VTD-SB-0020 | Sargsyan et al. | ◐ | ✔ | ✔ | ✘ | 2 | Tr. 7–11, 16, Tables 4–5. Đặc trưng kênh, tiêu đề và lịch đăng. So với half-life trung bình kênh. Đích là thời điểm đạt 50% lượt xem 24 giờ. |

**Kết luận cá nhân — RQ đứng vững trong phạm vi 11 bài.** Không bài nào đạt 3/4 hoặc 4/4. SB-0020 gần nhất vì so sánh mô hình với lịch sử kênh. Một video có thể đạt nửa tổng lượt xem trong vài giờ nhưng tổng lượt xem vẫn thấp hơn mức thường lệ của kênh. Vì vậy kết quả đó chưa trả lời RQ. Ở cấp nhóm, [rq-validation](../../team-synthesis/rq-validation.md) đề xuất **Extension** dựa trên Tyulemissova et al. (CS-0001), ngoài tập cá nhân.

## 3. Khoảng trống sau khi đếm

Theo RBL-0, T là kỹ thuật, M là khía cạnh đo lường, D là miền hoặc quy mô dữ liệu, C là đối chứng. Mẫu số 11 là số bài cá nhân. Cột mạnh ghi nhận hạn chế lặp lại ở ít nhất ba công trình có căn cứ khác nhau, cần đối chiếu lại khi gộp toàn nhóm. Đây là nhận xét từ thiết kế được báo cáo, không mặc định tác giả tự thừa nhận hạn chế. Tiền tố ID trong bảng dưới rút gọn VTD-.

| Hạn chế trong tập bài | Số bài | Căn cứ và phần đã được giải quyết | Loại | Mức |
|---|---:|---|:---:|---|
| Chưa thấy điểm kiểm tra riêng cho các kênh ngoài tập huấn luyện | 11/11 | OA-0006 tr. 2, OA-0039 tr. 4 và SB-0020 tr. 11 có chia tập hoặc CV nhưng chưa chứng minh tách kênh. | M | Mạnh |
| Một số phương pháp cần quan sát video đích sau đăng | Ít nhất 6/11 | OA-0005, OA-0006, OA-0039 dùng tương tác hoặc views. OA-0076, SB-0008 và SB-0012 dùng lượt xem sớm. SB-0020 dùng metadata nhưng dự báo độ trễ. | T | Mạnh |
| Thiếu so sánh với baseline đơn giản theo quy ước ở mục 2 | 8/11 | OA-0002, OA-0006, OA-0039 chủ yếu so mô hình. OA-0076 và SB-0008 có UL cần lượt xem sớm. SB-0020 dùng trung bình kênh cho đích khác. | C | Mạnh |
| Chưa thấy nhãn vượt median gần đây của chính kênh | 11/11 | OA-0006 dùng mốc tuyệt đối, OA-0037 dùng log lượt xem, SB-0020 dùng thời gian đạt nửa lượt xem. | M | Mạnh |
| Chưa thấy đánh giá riêng nhóm kênh 10k–100k tại tuần đăng | 11/11 | OA-0005 lọc theo trending, OA-0039 theo thể loại, SB-0020 theo kênh tin tức. Các tập này có thể có kênh cỡ vừa nhưng chưa cho biết kết quả riêng. | D | Mạnh |

Một số đoạn gốc để kiểm tra cách đếm, đọc cùng các bảng ở mục 2:

- OA-0006 tr. 2, “split into training (80%) and testing (20%) sets”. Tỷ lệ chia chưa cho biết có giữ riêng kênh hay không.
- OA-0076 tr. 4, “we used the first seven days view count as input for prediction”. Dữ liệu này chưa có trước đăng.
- OA-0039 tr. 2, “focus on the Entertainment category”. SB-0020 tr. 7 mô tả “10,591 videos from 71 channels”.
- SB-0020 tr. 11, “the predicted category is derived from the channel’s average half-life”. Có đối chứng theo kênh nhưng biến đích khác.

## 4. Khả thi

Có thể tạo nhãn tự động và so sánh trên cùng video. [Dữ liệu YouNiverse](../../data/raw/README.md) có ID kênh, ngày đăng và subscriber theo tuần. Kiểm tra sơ bộ tìm thấy 110.999 kênh có ít nhất một video thỏa cỡ kênh theo tuần trong kỳ, trước khi lọc lịch sử và chia tập. File video không có văn bản nên chưa dùng độ dài tiêu đề hoặc số tag. Cần kiểm tra thời điểm quan sát vì thứ tự đăng trước không bảo đảm lượt xem đo lúc crawl đã có khi dự đoán. Nếu không dựng được lịch sử đúng thời điểm thì chỉ diễn giải kết quả hồi cứu.

Ưu tiên kiểm tra trên kênh chưa thấy. Nếu mô hình không cải thiện đủ so với luật lịch sử, nhóm chưa có căn cứ để khuyến nghị dùng mô hình cho kênh mới. [Kế hoạch đánh giá §6](../../team-synthesis/proposal.md) để mở ngưỡng thực tiễn và cỡ mẫu cho đến khi có mini-pilot và thống nhất với GVHD.
