# rq-check.md — Nguyễn Phan Huy Bách

**Người phụ trách:** Nguyễn Phan Huy Bách (RW)

**Trạng thái:** Ngày 29/12/2026, Nguyễn Phan Huy Bách xác nhận bảng P/I/C/O, cách diễn đạt khoảng trống nghiên cứu, phân loại năm hạn chế và kết luận RQ. AI hỗ trợ tổng hợp và rà soát kỹ thuật.

## 1. Khoảng trống ban đầu

Ngày bản nháp gốc: 27/12/2026. Chưa có căn cứ xác nhận Bách viết câu này trước khi đếm.

> **Câu nháp của phiên Claude do Kiệt chạy.** Chưa có nghiên cứu nào kiểm tra một mô hình học máy chung cho nhiều kênh có dự đoán đúng hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của kênh hay không, khi đánh giá trên kênh chưa thấy, với kênh YouTube 10k–100k người đăng ký.

**Đề xuất ngày 28/12/2026**

Với các kênh YouTube có 10.000–100.000 người đăng ký, liệu một mô hình học máy dùng chung cho nhiều kênh có dự đoán chính xác hơn luật heuristic đơn giản việc video kế tiếp vượt median lượt xem gần đây của chính kênh đó không? Cần kiểm chứng riêng trên kênh đã thấy và kênh chưa xuất hiện khi huấn luyện, chỉ dùng thông tin có sẵn trước khi đăng.

## 2. Bảng đối chiếu P/I/C/O (2 bài INCLUDE, nguồn arXiv)

Cách chấm chung (chặt): **P** ✔ = giới hạn cỡ kênh hoặc dùng YouNiverse; **I** ✔ = một mô hình ML chung nhiều kênh, chỉ đặc trưng có trước khi đăng (+ lịch sử kênh), đánh giá trên dữ liệu không huấn luyện; **C** ✔ = có so với luật/baseline đơn giản; **O** ✔ = nhãn tương đối theo kênh **và** đánh giá trên kênh chưa thấy. ✔ khớp · ◐ một phần · ✘ không. "Khớp /4" chỉ đếm ✔.

Khi chưa đạt ✔ ở P, mức khớp một phần được xét theo phạm vi đối tượng. Mishra xét video YouTube không giới hạn vào chủ đề khoa học (◐). Shaikh chỉ xét video dẫn công trình khoa học (✘). Cả hai dùng tập khác YouNiverse và chưa thấy bộ lọc 10k–100k.

| record_id | Paper | P | I | C | O | Khớp /4 | Hạn chế (theo evidence table) |
|---|---|---|---|---|---|---|---|
| ARX-0002 | Mishra et al. (2018) | ◐ Active+tweets, 13.738 video | ◐ Khởi tạo chung, khớp riêng từng chuỗi, cần 90 ngày đầu | ✘ HIP, VoRNN-S/TS | ◐ Dự báo views ngày 91–120 | 0 | Chia theo thời gian từng video, chưa thấy kiểm tra kênh mới (tr. 4–6, Fig. 2b) |
| ARX-0004 | Shaikh et al. (online 2022) | ✘ C2, 93.931 video dẫn bài khoa học | ◐ Học có giám sát, có dùng số bình luận sau đăng | ✘ Decision Tree, KNN, Bernoulli NB | ◐ Median 1.139 của tập B | 0 | CV 20 fold, chưa rõ tách theo kênh (tr. 7–12, 18, Fig. 11–12) |

Việc đánh giá ngoài mẫu chưa đủ để xác nhận mô hình tổng quát hóa sang kênh mới. Mishra giữ lại giai đoạn sau của từng video để đánh giá. Shaikh đánh giá mô hình trên các phần dữ liệu giữ lại trong 20 lượt kiểm định chéo, nhưng chưa rõ các video của cùng một kênh có nằm ở cả hai tập hay không. Điểm RBL-2 chỉ đếm ✔ và độc lập với near_rq dùng chọn seed ở V2.

**Kết luận RQ**

Trong hai nghiên cứu arXiv đưa vào [Evidence Table](evidence-table.md), chưa bài nào đáp ứng đủ P/I/C/O. Cả hai đạt 0/4 theo tiêu chí chặt của Giai đoạn 2. Mishra cần quan sát video sau đăng. Shaikh dùng median toàn tập B và chưa cho thấy mô hình tổng quát hóa được trên kênh mới. Hai công trình bổ sung bằng chứng cho nhóm nhưng chưa đủ ngưỡng ba công trình ở nguồn cá nhân.

**Đối chiếu cấp nhóm.** Trong 34 công trình sau gộp trùng, [rq-validation §3](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/team-synthesis/rq-validation.md) ghi CS-0001 (Tyulemissova et al., 2026) đạt 3/4 (P, I, C), dự báo ở cấp kênh. Nhóm đề xuất mở rộng sang video kế tiếp với ngưỡng riêng từng kênh, đầu vào trước đăng và đánh giá riêng kênh chưa thấy. Chưa xác minh nguyên văn bốn tên kết luận RBL-2 từ hướng dẫn gốc.

## 3. Khoảng trống sau khi đếm (2 bài)

Đếm theo hai công trình riêng biệt, đối chiếu evidence-table.md và PDF. 02 = ARX-0002, 04 = ARX-0004. Mỗi hàng đếm riêng hai công trình, không cộng số bài giữa các hàng. Ngưỡng mạnh là ít nhất 3 công trình độc lập cùng mắc (rq-validation.md §3), nên riêng hai bài chưa đủ. Mức yếu chỉ xét nguồn cá nhân. Mã phân loại theo [rq-check của Đơn §3](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/VuTienDon/SLR/rq-check.md), nguồn gián tiếp khi chưa có RBL-0 gốc.

| Hạn chế hoặc điểm cần kiểm tra | Số bài | Căn cứ và phạm vi | Loại T/M/D/C | Mức |
|---|---|---|---|---|
| Chưa thấy đánh giá riêng trên kênh ngoài tập huấn luyện | 2/2 | 02 chia theo thời gian từng video, 04 báo CV 20 fold, chưa rõ chia theo kênh | M — Measurement | Yếu |
| Chưa thấy giới hạn kênh 10.000–100.000 người đăng ký | 2/2 | 02 Active+tweets, 04 video dẫn bài khoa học. Cả hai dùng tập khác YouNiverse | D — Data/Domain | Yếu |
| Chưa thấy luật heuristic dựa trên hiệu quả video trước của từng kênh | 2/2 | 02 so HIP và VoRNN, 04 so các bộ phân loại. Không coi ngưỡng tạo nhãn là đối chứng | C — Comparison | Yếu |
| Dùng đầu vào của video đích sau đăng | 2/2 | 02 dùng 90 ngày đầu. 04 có số bình luận của video (Fig. 12), chưa rõ thời điểm đo so với nhãn | T — Technical | Yếu |
| Đích khác vượt median gần đây của chính kênh | 2/2 | 02 dự báo lượt xem, 04 dùng median 1.139 của tập B | M — Measurement | Yếu |

Chưa đủ căn cứ kết luận có rò rỉ nhãn. Số đếm trên không thay thế thống kê nhóm sau gộp trùng.

## 4. Khả thi

Theo [rq-validation §4](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/team-synthesis/rq-validation.md), dữ liệu YouNiverse công khai (ba file khoảng 3,4 GB), nhóm có thể tự viết đối chứng và tính metric tự động. [Kiểm tra dữ liệu ngày 28/12](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/data/raw/README.md) ghi 110.999 kênh có ít nhất một dòng đủ điều kiện tuần, trong đó 73.041 có ít nhất 21 dòng. Đây là số sơ bộ trước xử lý. Số cặp kiểm định và δ chưa chốt. [Proposal §4 và §6](https://github.com/letuankiet-04/ContentPilot/blob/03eee9f50d0834ae0fb7b22fab7cd075306e8da2/team-synthesis/proposal.md) còn dự kiến mini-pilot 5–10 kênh cho Case 3, chưa thấy kết quả trong các tài liệu này.

- Theo đề xuất §5–6, lọc số người đăng ký ở tuần đăng. Nhãn bằng 1 khi lượt xem vượt median của k video trước cùng kênh (k = 10 đang đề xuất). H-maj dự đoán vượt nếu ít nhất một nửa trong k video trước vượt ngưỡng tương ứng.
- So accuracy của mô hình và H-maj theo cặp trên cùng kênh. Tách theo thời gian cho kênh đã thấy và giữ riêng toàn bộ kênh kiểm tra cho chế độ chưa thấy. Cần đủ lịch sử hợp lệ cho từng chế độ.
- Lượt xem là ảnh chụp khi thu thập. Cần kiểm tra tuổi video và thời điểm đo các biến lịch sử, tránh đưa thông tin tương lai vào đặc trưng. Khả thi sơ bộ chưa chứng minh hiệu quả dự báo.
