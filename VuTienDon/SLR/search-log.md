# Search log: VuTienDon

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B′) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

## Mẫu

- Ngày:
- Nguồn:
- Chuỗi đã điều chỉnh cú pháp (nguyên văn):
  ```

  ```
- Bộ lọc:
- Số kết quả:
- Người thực hiện:
- Lý do quyết định:

## Lượt tìm

### 19/12/2026 · VTD-OA-S01 · Official Search · PL đã xác nhận

- Người thực hiện Vũ Tiến Đơn. Nguồn OpenAlex Web, trường Title/Abstract. Tài khoản cá nhân không có subscription cho Document Search trên Web of Science. Researcher Search chỉ hỗ trợ đối chiếu từng bài.
- **Lý do đổi nguồn WoS → OpenAlex.** OpenAlex Web cho phép tìm theo tiêu đề và tóm tắt bằng chuỗi cá nhân, lọc năm và xuất metadata để tái lập lượt tìm. Theo xác nhận của Vũ Tiến Đơn, PL đã duyệt nguồn và substring cá nhân cho lượt chính thức này. Ngày chạy thực tế 19/12 khác mốc 18/12 trong protocol 5e58fb3. Không thay đổi protocol chung.
- Cấu trúc P AND I AND O theo mục 3. Giữ YouTube/YouNiverse, chọn nhóm I về học có giám sát, chuyển giao, xuyên kênh, phân lớp, mô hình dự đoán và ensemble. Nhóm O dùng các cách diễn đạt về popularity, dự đoán views, viewership và hiệu suất video. Không bắt buộc khối C. Đây là biến thể từ khóa cá nhân, khác String B′ và không bao gồm trường Keyword.
- Chuỗi thực tế do người tìm cung cấp

```text
get works with (
  ("YouTube" OR "YouNiverse")
  AND
  ("machine learning" OR "supervised learning"
   OR "transfer learning" OR "cross-channel"
   OR "classification" OR "predictive model"
   OR "ensemble learning")
  AND
  ("video popularity" OR "view prediction"
   OR "view count" OR "viewership"
   OR "popularity forecasting"
   OR "video performance")
) in the title or abstract
```

- Trước lọc năm có 100 kết quả theo người tìm. Sau lọc 2017–2026 có 93 kết quả, đối chiếu đủ 93 dòng dữ liệu × 120 cột. Các bộ lọc khác chưa được báo cáo.
- Raw [CSV OpenAlex](raw/raw_openalex_vutienDon_string01_2026-12-19.csv). SHA-256 `9759dbf11b0f083c699a17decc24b82dcad3e9d286368f99d86a98504501152c`.
- Trong raw có 52 abstract có văn bản, 41 ô trống gồm 28 dòng gắn Has abstract và 13 dòng No abstract. Thiếu 4 DOI, 2 Source, 62 PDF URL và 38 Open access URL.
- Không trùng nội bộ theo Work ID, DOI hay tiêu đề + tác giả + năm chuẩn hóa. Đối chiếu 105 dòng OpenAlex của Kiệt ở `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` cho 38 Work ID chung, đều khớp tiêu đề + tác giả + năm, trong đó 35 khớp DOI và 3 thiếu DOI. Có 55 Work ID bổ sung so với riêng tập này. Chưa loại dòng nào.
- Dùng ID VTD-OA-xxxx theo thứ tự raw. URL ưu tiên DOI, sau đó dùng Work ID. [Đối chiếu từng dòng](staging/mapping.csv). Mapping mô tả raw trước bổ sung. [01 chính thức](01_all_records.csv) giữ đủ 93 dòng, gồm cả 38 dòng chung với Kiệt. Chưa sàng lọc hoặc cập nhật PRISMA.
- Bổ sung nguyên văn 14 abstract từ `8bdfb1c:LeTuanKiet/SLR/raw_openalex_stringB_2026-12-18.csv` khi khớp Work ID, DOI, tiêu đề, tác giả, năm và venue. Ghi ID nguồn trong notes và [báo cáo bàn giao V1](handoff-v1.md). Sau bổ sung có 66 abstract, còn thiếu 27.

### Rà soát trước V1 · 19/12/2026

- Sau lọc năm có 93 dòng. Trước và sau kiểm trùng nội bộ đều có 93 dòng, 93 Work ID và 93 record_id riêng biệt. Hash raw khớp giá trị trên. Đã đối chiếu từng dòng theo mapping, tiêu đề, tác giả, năm và DOI nếu có.
- Không phát hiện trùng DOI khác rỗng hay tiêu đề chuẩn hóa. Rà các cặp chung tên tác giả 0017/0056, 0022/0032, 0060/0062 và 0074/0092 theo tiêu đề và danh sách tác giả. Chủ đề hoặc mục tiêu khác nhau, chưa đủ căn cứ gộp bản hội nghị và tạp chí. Giữ cả 93 cho V1.
- Trong 01 thiếu 0 năm, 4 DOI, 27 abstract, 2 venue. Mapping có 55 dòng có PDF URL hoặc Open access URL, chưa xác nhận khả năng tải. Không dùng độ đầy đủ metadata để tự động loại.
- Ghi quyết định V1 trên [01](01_all_records.csv). [02](02_after_screening_v1.csv) chỉ chứa các bài INCLUDE và Unsure sau khi sàng. 40 ID giao với các tập đã đối chiếu vẫn nằm trong V1. PL xử lý trùng liên nguồn ở bước 11. Chưa tính PRISMA.

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- Seed đã chọn:
- Lý do chọn:

| Hướng | Seed | Số record mới | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---|---|---|---|
| Lùi (references) | | | | | |
| Tiến (citing) | | | | | |

## Dùng tool AI

| Ngày | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|
| 19/12/2026 | Codex | “Kiểm tra trùng lặp nội bộ và đối chiếu với dữ liệu OpenAlex của PL trên branch `origin/rbl1/le-tuan-kiet` nếu có thể đọc được mà không cần chuyển branch hoặc merge.” | 0 | Không quyết định giữ/loại. Chỉ chuẩn hóa và đối chiếu metadata của 93 dòng. |
| 19/12/2026 | Codex | “Xác minh 14 records thiếu abstract có abstract tương ứng trong dữ liệu của Kiệt bằng Work ID, DOI và thông tin thư mục. Nếu khớp và protocol cho phép, bổ sung abstract vào dữ liệu chuẩn hóa, ghi rõ nguồn file, commit và record ID.” | 0 | Đối chiếu metadata, không quyết định nhận/loại. |
| 19/12/2026 | Codex (web công khai) | “Áp dụng phương pháp kiểm chứng tương tự thông qua các nguồn công khai được phép truy cập.” | 0 toàn văn dùng cho screening. Kiểm tra metadata của 6 bài, mở được 4 trang bài của publisher, 2 trang IEEE hạn chế hiển thị. | Không quyết định giữ/loại. Không thêm record. |
| 19/12/2026 | Codex, web công khai, ORCID, Crossref | “bạn có thể tìm kiếm và làm giùm mình được ko?” | 0 toàn văn, đối chiếu metadata 6 bài | Không sàng lọc. Tìm thêm 4 ResearcherID, WoS yêu cầu xác minh người dùng nên dừng. Chưa có UT. |
| 19/12/2026 | Codex và web công khai | “ok vậy hoàn thành theo thứ tự từng cái giúp mình nhé” | 0 bài mở để screening. Tra metadata 6 dòng thiếu DOI hoặc venue, ghi 4 đường dẫn để đối chiếu trong handoff-v1.md. | 0 record mới. Chỉ chuẩn bị dữ liệu, chưa quyết định nhận hoặc loại. |
| 19/12/2026 | Codex | “PL đã xác nhận rồi nhé bạn hãy làm ý mình nhé” | 0 toàn văn mở. [Xếp thứ tự đọc 93 ID và tóm tắt 15 abstract đợt đầu](https://github.com/letuankiet-04/ContentPilot/blob/08285037e7c8d074175401e7c552cfd2f518bc96/VuTienDon/SLR/staging/v1-review.md) từ 02. | 0 bản ghi mới. Chưa quyết định giữ hoặc loại. |
| 19/12/2026 | Codex, web công khai | “rồi làm đi nhé” | 0 toàn văn dùng để sàng. Tóm tắt thêm 51 abstract từ 02. Tra 27 tiêu đề thiếu abstract theo tiêu đề và DOI, [phiếu đọc](https://github.com/letuankiet-04/ContentPilot/blob/08285037e7c8d074175401e7c552cfd2f518bc96/VuTienDon/SLR/staging/v1-review.md) ghi 21 nguồn trích đoạn và 6 bài chỉ diễn giải từ tiêu đề. | 0 bản ghi mới. Hỗ trợ đọc, chưa quyết định sàng hoặc thay metadata. |
| 19/12/2026 | Codex | “vậy giúp mình hoàn thành cho đầy đủ nhé.” | 0 toàn văn. Đối chiếu 10 ID, tiêu đề và DOI với CSV. Hai URL WoS chưa mở được bằng công cụ web. | 0 record mới. Ghi nguồn mã WoS vào notes của 01 và 02. |
| 21–22/12/2026 | Codex | “bạn hãy đọc đối chiếu và ra quyết định kèm lý do luôn để mình hoàn thánh task của PL á” | 68 tiêu đề, 67 abstract, 0 toàn văn của Khoa. AI đề xuất nhãn và lý do từng dòng, vượt phạm vi hỗ trợ theo mục 14. Đơn xác nhận duyệt toàn bộ đề xuất trước khi ghi CSV. | 4 INCLUDE, 32 Unsure, 32 EXCLUDE. Chuyển 36 bài sang V2. Cần PL xem xét cách sử dụng AI trước khi chốt. |

## Chuẩn bị dữ liệu V1 · 19/12/2026

Theo phân công mới nhất của PL, Nguyễn Phan Huy Bách phụ trách sàng V1 cho 93 record của Vũ Tiến Đơn. Lê Tuấn Kiệt kiểm chéo độc lập.

Đồng bộ 01, 02 và 03 theo 19 cột của mẫu PL tại 4e9ffc3. Với VTD-OA-S01, database là OpenAlex, query giữ chuỗi nguyên văn ở trên và retrieved_date là 2026-12-19. Bộ lọc năm thực hiện riêng trên giao diện.

## Kiểm chứng WoS bổ sung · 19/12/2026

Trong 93 record OpenAlex đã kiểm tra metadata, Vũ Tiến Đơn chọn có chủ đích 10 bài gần RQ dựa trên tiêu đề hoặc abstract, có tác giả và DOI để tra thủ công qua Researchers. Đây là phạm vi đối chiếu ban đầu khi thiếu quyền Document Search. Không suy rộng kết quả cho 83 record ngoài lượt tra hoặc dùng để quyết định IC/EC. Đã nhận hai URL Full Record do Đơn cung cấp cho VTD-OA-0002 [WOS:000734565400001](https://www.webofscience.com/wos/woscc/full-record/WOS:000734565400001) và VTD-OA-0032 [WOS:001044871400001](https://www.webofscience.com/wos/woscc/full-record/WOS:001044871400001). Chưa đối chiếu độc lập DOI trên WoS. Tám bài còn lại chưa tìm thấy qua cách tra này. Crossref khớp tiêu đề của cả 10 DOI. [Chi tiết từng bài](verification/wos/wos-verification.md). Không thêm record hay số PRISMA.

Lần tra công khai trước đó. Đối chiếu 0002 và năm record 0005, 0015, 0032, 0039, 0043 từ VTD-OA-S01 qua DOI, publisher và nguồn công khai. Không mở được hồ sơ WoS trực tiếp trong phiên. Hai SECONDARY_VERIFIED (OUCI), một JOURNAL_ONLY và ba UNVERIFIED. Lúc đó chưa có UT. [Chi tiết và hướng dẫn kiểm tra thủ công](verification/wos/wos-verification.md). Đây là kiểm chứng metadata sau thu thập. Nguồn chính thức vẫn là OpenAlex, không tính thêm lượt tìm hoặc số PRISMA.

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
| 19/12/2026 | OpenAlex Web | WoS, String B′ theo phân công | VTD-OA-S01, Title/Abstract, 2017–2026 | Thiếu quyền Documents trên WoS, PL đã duyệt OpenAlex và substring cá nhân làm Official Search | Vũ Tiến Đơn |
