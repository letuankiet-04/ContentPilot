# Protocol tổng quan hệ thống: dự đoán hiệu quả video kênh YouTube bằng học máy

Ngày commit đầu tiên: 2026-12-18 19:58 (+07), commit 5e58fb3 (khóa protocol và IC/EC trước lượt search chính thức đầu tiên).
Ngày dừng tìm: 2026-12-18 (sau ngày này không thêm record từ search string; snowball vẫn làm theo mục 6).
Từ sau commit đầu, mọi thay đổi (thêm từ khóa, đổi bộ lọc năm, thêm nguồn) ghi vào [ThanhVien]/SLR/search-log.md kèm lý do và ngày, và ghi ở mục 12. Không sửa lặng lẽ protocol để khớp kết quả.

## 1. Câu hỏi nghiên cứu

RQ duy nhất (theo PICO của GVHD):

For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

Bản tiếng Việt để nhóm đối chiếu (không thay thế bản gốc của GVHD):

Với các kênh YouTube có từ 10.000 đến 100.000 người đăng ký trong dataset YouNiverse (P), mô hình học máy xuyên kênh có khả năng tổng quát (I) có dự đoán tốt hơn các luật heuristic đơn giản (C) hay không, trong việc dự đoán video kế tiếp của kênh có vượt median lượt xem gần đây hay không, trên cả kênh đã thấy và kênh chưa thấy trong lúc huấn luyện (O)?

Bản chi tiết RQ: team-synthesis/rq-de-tai.md

[Cập nhật sau buổi chốt với GVHD: ghi RQ cuối cùng, các câu bị bỏ hoặc gộp.]

## 2. PICOC

- P (Population): kênh YouTube có 10.000–100.000 người đăng ký trong dataset YouNiverse.
- I (Intervention): mô hình học máy xuyên kênh có khả năng tổng quát.
- C (Comparison): luật heuristic đơn giản.
- O (Outcome): dự đoán video kế tiếp có vượt median lượt xem gần đây hay không, trên kênh đã thấy và chưa thấy.
- C (Context): nghiên cứu học máy dự đoán lượt xem hoặc hiệu quả video trên YouTube.

## 3. Nguồn, người phụ trách và chuỗi tìm

| Nguồn | Người phụ trách | File |
|---|---|---|
| ACM Digital Library; OpenAlex (bổ sung từ 2026-12-18, xem search-log của Kiệt) | Lê Tuấn Kiệt | LeTuanKiet/SLR/01_all_records.csv |
| IEEE Xplore | Đặng Hồng Phước | DangHongPhuoc/SLR/01_all_records.csv |
| Scopus | Cao Trần Anh Khoa | CaoTranAnhKhoa/SLR/01_all_records.csv |
| Web of Science | Vũ Tiến Đơn | VuTienDon/SLR/01_all_records.csv |
| arXiv; Google Scholar (nguồn bổ sung, không tính là cơ sở dữ liệu chính: chỉ xem 1000 kết quả đầu, không xuất hàng loạt) | Nguyễn Phan Huy Bách | NguyenPhanHuyBach/SLR/01_all_records.csv |

Trường tìm: Title, Abstract, Keyword cho mọi nguồn (team chốt 2026-12-18).
Khoảng năm: từ 2017 đến ngày dừng tìm (IC-Y trong ie_criteria.md).

String A (gốc, lấy từ thẻ RQ, không đổi):
```
("recommender system" OR "recommendation algorithm" OR personalization) AND (TikTok OR YouTube) AND (audit OR "sock puppet" OR "algorithmic auditing")
```

String B′ (chuỗi chính thức cho RQ hiện tại, team chốt 2026-12-18; dạng P AND I AND O):
```
("YouTube" OR "YouNiverse")
AND ("machine learning" OR "deep learning" OR "neural network" OR "gradient boosting" OR "regression model")
AND ("view count" OR "video views" OR "video popularity" OR "popularity prediction" OR "video performance")
```

String B′ thay String B (team xác nhận 2026-12-15) vì String B có khối C `(heuristic OR baseline)`, trái quy tắc RBL-1 bước 2. String B cũ để tham chiếu:
```
("YouTube" OR "YouNiverse") AND ("view count" OR "video views" OR popularity OR "video performance") AND ("machine learning" OR prediction) AND (heuristic OR baseline)
```

Mỗi người điều chỉnh cú pháp cho nguồn của mình và ghi chuỗi đã điều chỉnh vào search-log.md của mình. Không đổi chuỗi gốc.

Quy tắc search string (RBL-1 bước 2): dạng (P) AND (I) AND (O), mỗi khối chỉ một loại khái niệm; C không đưa vào string mà kiểm lúc đọc full-text (IC/EC, cột near_rq). Chỉ thêm C khi C là thuật ngữ cụ thể hay xuất hiện trong title/abstract và kết quả vẫn quá lớn sau khi giới hạn Title/Abstract, năm và bỏ từ đồng nghĩa quá chung. Mỗi người chạy thử trên nguồn của mình và ghi vào search-log.md.

## 4. Tiêu chí IC/EC

Xem ie_criteria.md (IC/EC cố định và IC-Y, IC-P, IC-I, EC-O theo RQ).

## 5. Quy trình sàng lọc hai vòng

- Trước khi lọc: bỏ trùng (cùng DOI, hoặc cùng tên + tác giả + năm). Bản hội nghị và bản tạp chí mở rộng của cùng nghiên cứu tính là một, giữ bản tạp chí.
- Vòng 1: một người sàng title/abstract theo ie_criteria.md; người sàng không phải người tìm ra record đó. Record thiếu abstract, hoặc abstract mập mờ về phương pháp (không rõ có thực nghiệm, dataset, metric), ghi Unsure, không EXCLUDE.
- Vòng 2: đọc full text các bài INCLUDE hoặc Unsure. Ghi cột near_rq (khớp mấy yếu tố P/I/C/O).

## 6. Chọn seed và snowballing

- Chỉ bài INCLUDE ở vòng 2 mới được làm seed. Lùi và tiến xem trên Semantic Scholar (tab References, Citations); thiếu thì dùng "Cited by" trên Google Scholar.
- Mỗi người chọn một seed độc lập theo tiêu chí: khớp ≥ 3/4 yếu tố P/I/C/O (cột near_rq), citation 10–200.
- Nếu hòa: ưu tiên bài khớp cả I và O, rồi citation/năm = citation ÷ (năm hiện tại − năm xuất bản + 1).
- Ghi lý do chọn vào search-log.md.
- Mỗi người snowball một lượt lùi (references) và một lượt tiến (citing), không lặp. Record mới ghi source = snowball-back / snowball-fwd (record từ search string ghi source = search) và cột seed = DOI của seed (theo bảng metadata tối thiểu của GVHD), qua cùng hai vòng lọc; PRISMA tách nhánh riêng cho snowball.

## 7. Kiểm chéo

- Người thứ hai quyết định độc lập trên mẫu ngẫu nhiên khoảng 20% record vòng 1, lấy cả record đã nhận lẫn đã loại (bốc bằng seed cố định, ví dụ random.seed(42), ghi seed vào crosscheck.md).
- Báo tỷ lệ đồng thuận kèm số bất đồng thật (Cohen's κ có thể cao giả tạo vì phần lớn record dễ loại). Nhiều bất đồng thì PL viết lại tiêu chí cho cả nhóm.
- Người thứ hai kiểm ít nhất 20% Evidence Table của người khác.
- Ghi kết quả, kể cả chỗ không đồng ý.

## 8. Cột Evidence Table

Paper (DOI/URL) | Tool/LLM | Dataset | Metric | Đối chứng | Kết quả (số, ghi Table/Figure) | Code | Hạn chế | Gắn RQ (P/I/C/O) | Tin cậy

Số liệu lấy từ Table/Figure, không chép abstract. Ô mà paper không báo số liệu ghi N/A; không đoán, không lấy từ phần tóm tắt của tool AI. Ít nhất 50% dòng cột Kết quả có con số thật.

## 9. Đánh giá chất lượng paper (bước 9)

Cột "Tin cậy" chấm chất lượng nghiên cứu, không chấm cách viết, theo bốn câu (Wohlin et al. 2024, mục 4.3):
1. Thiết kế: có thực nghiệm rõ ràng, tách tập huấn luyện/kiểm tra (nêu cách chia, có tránh rò rỉ theo kênh không).
2. Dataset và cỡ mẫu: nêu nguồn, kích thước, khoảng thời gian; công khai hoặc mô tả đủ để lặp lại.
3. Baseline: có đối chứng rõ và báo số của cả mô hình và đối chứng.
4. Metric: metric cụ thể, có công thức hoặc định nghĩa, phù hợp bài toán.

Mỗi câu Có = 1 điểm. Cao: 4. Trung bình: 2–3. Thấp: 0–1. Chất lượng dùng để cân mức quan trọng của từng paper khi tổng hợp, không dùng để loại paper (IC/EC đã khóa). Người thứ hai kiểm chéo cột này.

## 10. Xử lý bất đồng khi lọc và trích xuất

- Hai người thảo luận, ghi lý do và quyết định vào search-log.md.
- Không thống nhất được thì PL quyết; vẫn không thống nhất thì GVHD quyết định cuối cùng.

## 11. Hạn chế của chính review (bước 11)

- Độ phủ nguồn và ngôn ngữ: chỉ tìm trên các nguồn đã chọn và paper tiếng Anh (IC-L).
- Thiên lệch công bố: loại preprint, thesis, báo cáo kỹ thuật (IC-T) có thể bỏ sót kết quả âm.
- Bài không có full-text (EC-A) và tính chủ quan khi lọc (giảm bằng kiểm chéo 20%).
- Ghi đầy đủ vào mục "Hạn chế của review này" trong prisma-team.md.
- Snowballing chỉ một lượt lùi và một lượt tiến từ một seed mỗi người.
- Chỉ số và cách chia dữ liệu giữa các paper khác nhau, nên khó so sánh trực tiếp.
- [chờ team bổ sung sau khi sàng]

## 12. Cách tổng hợp (bước 12)

- Tổng hợp tường thuật (narrative synthesis), nhóm paper theo loại mô hình (I) và loại đối chứng (C). Không gộp kết quả của paper khác dataset hoặc khác metric thành một con số; đặt cạnh nhau và nêu khác ở đâu.
- Lập bảng so sánh chỉ số theo từng paper; chỉ so sánh số giữa các paper khi cùng chỉ số và cùng loại bài toán.
- Không gộp định lượng (meta-analysis) vì chỉ số và dữ liệu không đồng nhất.
- Mỗi yếu tố P/I/C/O ghi ít nhất một paper làm nền hoặc ghi rõ "chưa có" trong rq-evidence-map.md.

## 13. Dừng và báo cáo

- Nếu sau snowballing dưới 12 bài, báo GVHD để chọn cách bổ sung có mục tiêu hoặc điều chỉnh RQ trước khi khóa. Không tự lặp snowballing.
- Số trong PRISMA phải khớp số dòng trong CSV.

## 14. Dùng tool AI

- Tool AI chỉ dùng để gợi ý từ khóa, kiểm độ phủ của string, xếp thứ tự đọc, tóm tắt. Quyết định nhận/loại, số liệu Evidence Table, kiểm chéo, kết luận gap do nhóm làm.
- Đường vào 01_all_records.csv chỉ có hai: chạy search string trên cơ sở dữ liệu (source = search) hoặc snowballing từ seed (snowball-back, snowball-fwd). Paper chỉ tool tìm ra: chỉnh string, ghi lý do, chạy lại; paper gần RQ từ 3 yếu tố mà cơ sở dữ liệu không có thì ghi vào mục ứng viên phản chứng cuối rq-evidence-map.md, không thêm tay vào CSV hay PRISMA.
- Mỗi lần dùng ghi vào search-log.md: tên tool, ngày, câu hỏi nguyên văn, số paper đã mở, số giữ lại và vì sao. Mở từng paper qua DOI trước khi dùng.

## 15. Lịch sử thay đổi

| Ngày | Thay đổi | Người thực hiện |
|---|---|---|
| 2026-12-18 | Tạo repo mới theo cây thư mục chuẩn; protocol v1 theo mẫu RBL-0/RBL-1, chờ team chốt IC-Y, trường tìm, search string, ngày dừng tìm | Lê Tuấn Kiệt |
| 2026-12-18 | Team chốt: IC-Y từ 2017; trường tìm Title/Abstract/Keyword; String B′ (P/I/O) thay String B; ngày dừng tìm 2026-12-18 | Lê Tuấn Kiệt |
| 2026-12-18 | Thêm OpenAlex làm nguồn bổ sung cho Kiệt (ACM bản Basic chỉ ra 5 kết quả); ghi ở search-log của Kiệt | Lê Tuấn Kiệt |
| 2026-12-20 | Cột `seed` ghi DOI của seed thay cho record_id, cho khớp bảng metadata tối thiểu của GVHD (cột seed: "DOI của seed đã dẫn tới paper này") | Lê Tuấn Kiệt |
