# Search log: CaoTranAnhKhoa

Mỗi lượt tìm một khối. Chuỗi gốc (String A, String B) nằm ở team-synthesis/review-protocol.md mục 3, không đổi.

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

### Scopus (nguồn được giao) — KHÔNG TRUY CẬP ĐƯỢC

- Ngày: 17/12/2025
- Nguồn: Scopus
- Chuỗi: không chạy
- Số kết quả: 0
- Người thực hiện: Cao Trần Anh Khoa
- Lý do: trang đăng nhập Elsevier không có FPT University trong danh sách tổ chức; thử email trường khác (@hcmut.edu.vn) cũng báo "No institutions found". Không mượn tài khoản của người hoặc trường khác. Cần PL quyết định nguồn thay thế.

### Lượt 2026-12-20 (Semantic Scholar, String B′) — LƯỢT CHÍNH THỨC thay Scopus (PL Lê Tuấn Kiệt đồng ý ngày 2026-12-20)

- Ngày: 2026-12-19, khoảng 00:30 (+07). Lưu ý: sau ngày dừng tìm 2026-12-18 của protocol.
- Nguồn: Semantic Scholar Graph API (bulk search)
- Chuỗi đã chạy (nguyên văn, cú pháp S2):
  ```
  ("youtube" | "youniverse") + ("machine learning" | "deep learning" | "neural network" | "gradient boosting" | "regression model") + ("view count" | "video views" | "video popularity" | "popularity prediction" | "video performance")
  ```
- Bộ lọc: year=2017-2026. Semantic Scholar tìm theo tiêu đề và tóm tắt.
- Số kết quả: 68 bản ghi, không trùng nhau theo DOI và tiêu đề chuẩn hóa. Theo đối chiếu ngày 20/12, 65 bài đã có trong dữ liệu của các thành viên khác (PL gộp trùng ở bước 4).
- Người thực hiện: Cao Trần Anh Khoa (dùng Claude chạy API)
- Lý do quyết định: Scopus không truy cập được. PL đồng ý dùng Semantic Scholar thay Scopus, chỉ lấy lượt String B′ (68 record). Đã đưa đủ 68 record vào 01_all_records.csv (CTAK-S2-0001 đến CTAK-S2-0068), database = Semantic Scholar, screen_v1 để trống.

### Lượt 2026-12-20 (Semantic Scholar, bảy chuỗi mở rộng S02a đến S02g) — PL KHÔNG đồng ý dùng; không đưa vào 01_all_records.csv

- Ngày: 2026-12-20
- Nguồn: Semantic Scholar Graph API (bulk search), year=2017-2026
- Chuỗi đã chạy (nguyên văn, cú pháp S2):
  ```
  S02a
  "youtube" + (predict* | forecast*) + (view* | viewership | popularity | engagement)

  S02b
  youniverse

  S02c
  "youtube" + (viewership | "view count*" | "view growth" | "view dynamics" | "popularity dynamics" | "popularity growth" | "popularity distribution" | lifespan | "life span") + (predict* | forecast* | model*) -sentiment* -recommend* -patient* -medical -health* -surgery -clinical -disease* -student*

  S02d
  "youtube" + (viral | virality | trending) + (predict* | forecast* | classif*) -sentiment* -recommend* -patient* -medical -health* -surgery -clinical -disease* -student*

  S02e
  "youtube" + (engagement | "click-through" | "watch time" | retention) + (predict* | "machine learning" | "deep learning" | regression) -sentiment* -recommend* -patient* -medical -health* -surgery -clinical -disease* -student*

  S02f
  "youtube" + ("time series" | arima | prophet | lstm | "growth curve*" | "epidemic model*" | hawkes) + (views | viewership | popularity | subscribers) -sentiment* -recommend* -patient* -medical -health* -surgery -clinical -disease* -student*

  S02g
  ("youtube viewership"~4 | "youtube popularity"~4 | "youtube engagement"~4 | "youtube views"~4 | "youtube subscribers"~4 | "youtube virality"~4) + (model* | "machine learning" | regression | "time series" | "deep learning" | analytic*) -sentiment* -recommend* -patient* -medical -health* -surgery -clinical -disease* -student* -"view count" -"video views" -"video popularity" -"popularity prediction" -"video performance"
  ```
- Số kết quả: 1741 bản ghi (S02a 813, S02b 15, S02c 94, S02d 212, S02e 280, S02f 76, S02g 251), chưa gộp trùng giữa chuỗi. Sau lọc và loại trùng với dữ liệu team: 61 bài mới, rút còn 23 bài.
- Người thực hiện: Cao Trần Anh Khoa (dùng Claude chạy API)
- Lý do quyết định: tìm thêm bài khi String B′ cho ít kết quả; trùng với team tối đa 10%. Bỏ khối I và khối O của B′. Không đưa vào 01_all_records.csv và không tính vào PRISMA (PL quyết định ngày 2026-12-20: chỉ dùng lượt String B′).

### Lens.org — CHƯA CHẠY

- Lens yêu cầu bước xác minh người dùng (CAPTCHA) mà Khoa chưa thực hiện. Chưa có dữ liệu.

## Vòng 2: Tìm full-text và sàng lọc (2026-12-25)

- **Nguồn đầu vào:** 36 bài (`4 INCLUDE` + `32 Unsure`) trong `02_after_screening_v1.csv` sau khi Vũ Tiến Đơn hoàn thành sàng vòng 1 và PL merge vào `main`.
- **Các nguồn hợp pháp đã thử để lấy full-text PDF:**
  1. Đối chiếu PDF đã có sẵn trong repo nhóm (`LeTuanKiet/SLR/papers/`, `DangHongPhuoc/SLR/papers/`): khớp chính xác **12/36 bài** (xác thực DOI và tiêu đề trang 1–2).
  2. Tra cứu Open Access qua OpenAlex API, Unpaywall API, Semantic Scholar API, arXiv API, Europe PMC, Figshare API và tải trực tiếp từ trang NXB Open Access: tải được thêm **8/36 bài** (`CTAK-S2-0012`, `0036`, `0042`, `0050`, `0060`, `0062`, `0065`, `0066`).
  3. Tải tay qua trình duyệt từ trang NXB Open Access chính thức (do NXB chặn script tự động): tải được thêm **7/36 bài** (`CTAK-S2-0021`, `0032`, `0034`, `0044`, `0047`, `0051`, `0057`).
  - **Tổng đã đọc và xác thực qua PDF gốc:** **27/36 bài** → **14 `INCLUDE`** (giữ 14 file PDF trong `papers/`) và **13 `EXCLUDE`** (xóa 13 PDF bị loại khỏi `papers/` để giữ repo gọn).
- **9/36 bài chưa lấy được full-text (giữ `v2_decision = Unsure`, chưa ghi `EC-A`):**
  - 7 bài Closed Access (paywall, không có bản OA trên OpenAlex/Unpaywall/Semantic Scholar/arXiv/PMC): `CTAK-S2-0018` (Springer), `0024` (Taylor & Francis), `0025` (IEEE ICERA 2026), `0027` (ACM BDCA 2017), `0029` (IEEE AIDE 2026), `0045` (IEEE ICITR 2024), `0059` (IEEE BDICN 2022).
  - 2 bài OA chưa tải được file: `CTAK-S2-0041` (SSRN 3611735 lỗi SSL khi tải tự động; bản đăng sau ở *Decision Support Systems* 2022), `CTAK-S2-0056` (IJCISIM Diamond OA nhưng server `cspub-ijcisim.org` timeout).
  - Lý do chưa ghi `EC-A`: chưa thử tìm qua thư viện trường và chưa gửi email xin bản thảo từ tác giả (theo `team-synthesis/ie_criteria.md`).

## Seed và snowballing

Seed: chỉ bài INCLUDE vòng 2, khớp ≥ 3/4 P/I/C/O (cột near_rq), citation 10–200. Hòa thì ưu tiên khớp cả I và O, rồi citation/năm.

- **Seed đã chọn:** `CTAK-S2-0017` — Mishra, Rizoiu & Xie (AAAI ICWSM 2018, *"Modeling Popularity in Asynchronous Social Media Streams with Recurrent Neural Networks"*, DOI bản hội nghị `10.1609/icwsm.v12i1.15030`, arXiv `10.48550/arXiv.1804.02101`, OpenAlex `W2963974565`; 24 citations trên Semantic Scholar / 25 citations trên OpenAlex, 33 references).
- **Lý do chọn:** Trong 14 bài INCLUDE phễu chính không có bài nào đạt ≥ 3/4 yếu tố `near_rq` (tương tự ngoại lệ đã ghi ở `LeTuanKiet/SLR/search-log.md`). Áp dụng luật hòa: chọn bài INCLUDE khớp `I O`, citation nằm trong khoảng 10–200 trên cả Semantic Scholar và OpenAlex, không trùng seed của Kiệt (`ACM-0001` / `CTAK-S2-0016` LARM) và Phước (`IEEE-0015` Sarkar 2023), đồng thời đi thẳng vào bài toán cốt lõi dự báo chuỗi lượt xem YouTube (thay vì `CTAK-S2-0065` vốn thiên về altmetrics/khoa học).
- **Cách lấy (2026-12-25):** OpenAlex API — Lùi: `filter=cited_by:W2963974565`; Tiến: `filter=cites:W2963974565`. Lưu kết quả gốc tại `raw_snowball_RNNMAS_openalex_2026-12-25.json` (58 bản ghi: 33 lùi + 25 tiến; `CTAK-SB-0001`..`CTAK-SB-0058`). V1 do Khoa sàng nháp và ghi chú chờ Vũ Tiến Đơn xác nhận độc lập theo phân công.

| Hướng | Seed | Số record mới | Sau loại trùng | INCLUDE vòng 1 | Ghi chú |
|---|---|---:|---:|---:|---|
| Lùi (references) | `10.1609/icwsm.v12i1.15030` (`CTAK-S2-0017`) | 33 | 33 | 2 (`CTAK-SB-0026`, `CTAK-SB-0030`) | 26 bài trước 2017 (`IC-Y`), 5 bài ≥ 2017 loại (`EC-O(4)` 2, `IC-P` 3). Cả 2 bài `INCLUDE` đã đọc PDF gốc arXiv và chốt `INCLUDE` vòng 2. |
| Tiến (citing) | `10.1609/icwsm.v12i1.15030` (`CTAK-S2-0017`) | 25 | 24 (1 `EC-D` trùng `CTAK-S2-0060`) | 0 (+ 2 `Unsure`: `CTAK-SB-0049`, `0052`) | 22 bài loại V1 (`EC-O(4)` 9, `IC-P` 4, `EC-N` 2, `EC-O(2)` 2, `EC-O(3)` 2, `IC-T` 2, `EC-O(1)` 1). 2 bài `Unsure` thiếu abstract & Springer closed access nên giữ `Unsure` ở V2. |

## Dùng tool AI

| Ngày | Người chạy | Tool | Câu hỏi nguyên văn | Số paper đã mở | Số giữ lại và vì sao |
|---|---|---|---|---|---|
| 2026-12-19 | Cao Trần Anh Khoa | Claude + Gemini | "giúp tôi sàng vòng 1 cho phước, làm chi tiết nhất" | 26 | Đề xuất screen_v1 và reason_v1 cho 42 record IEEE của Phước: 16 INCLUDE, 17 EXCLUDE, 9 Unsure, dựa trên tiêu đề và tóm tắt. Khoa duyệt rồi nộp (commit 951e4e9). |
| 2026-12-20 | Cao Trần Anh Khoa | Claude | "thử chạy String B′ trên Semantic Scholar và Lens.org đi hãy tìm tầm 60 bài" | 0 | Chạy String B′ trên Semantic Scholar (68 bản ghi). Lens không chạy được (cần CAPTCHA). Chưa quyết định nhận/loại. |
| 2026-12-20 | Cao Trần Anh Khoa | Claude | "tim kiếm bài mới, hạn chế việc trùng lăp, tối đa chỉ được trùng 10% trên tổng số" | 87 | Chạy bảy chuỗi S02a đến S02g, loại trùng với dữ liệu team, còn 61 bài. Chưa quyết định nhận/loại; PL không dùng kết quả này. |
| 2026-12-20 | Cao Trần Anh Khoa | Claude | "kiểm duyêt lại chất lượng và rút thành 23 bài tinh túy và thỏa mãn các yêu cầu đề ra nhất" | 7 bài đọc chi tiết; 3 trang nhà xuất bản mở để lấy tóm tắt | Chấm 61 bài theo IC/EC và bốn câu hỏi chất lượng, đề xuất 23 bài xếp hạng. Chỉ là gợi ý; nhóm quyết định nhận/loại. |
| 2026-12-20 | Cao Trần Anh Khoa | Claude | "Sàng vòng 1 cho 15 bài snowball của Phước" | 0 | Đề xuất screen_v1 và reason_v1 cho IEEE-SB-0001 đến 0015 (DangHongPhuoc/SLR/01_all_records.csv): 2 INCLUDE, 5 EXCLUDE, 8 Unsure, dựa trên tiêu đề và abstract. Khoa duyệt lại rồi nộp. |
| 2026-12-25 | Cao Trần Anh Khoa | Gemini (Antigravity) | "làm bước 2, kiểm kĩ càng" / "làm bước 3 đi" / "giữ unsure, ở điểm 1 và điểm 2. còn điểm 3 ok" | 27 file PDF đọc toàn văn (12 từ repo nhóm, 8 tải Open Access, 7 tải tay) + 9 bài rà metadata/abstract | Hỗ trợ đối chiếu PDF, trích xuất nội dung Table/Figure và tổng hợp đề xuất vòng 2 cho 36 bài theo `ie_criteria.md`. Khoa tự quyết định giữ `Unsure` cho 2 bài chưa có PDF (`CTAK-S2-0041`, `0056`), chốt 14 `INCLUDE`, 13 `EXCLUDE`, 9 `Unsure` và duyệt ghi file. |
| 2026-12-25 | Cao Trần Anh Khoa | Gemini (Antigravity) | "làm 2 việc chưa làm kia" (kiểm chéo 20% Kiệt + snowball Khoa) | 2 PDF snowball arXiv (`CTAK-SB-0026`, `CTAK-SB-0030`) + 5 PDF trong `LeTuanKiet/SLR/papers/` (`OA-0024`, `0035`, `0091`, `SB-0035`, `0037`) + 21 abstract mù kiểm chéo V1 Kiệt | Chạy snowball OpenAlex 1 lượt từ `CTAK-S2-0017` (58 bản ghi → thêm 2 `INCLUDE` mới hoàn toàn cho nhóm và 2 `Unsure`); kiểm chéo độc lập 21/105 (20%) vòng 1 Phước sàng cho Kiệt (đồng thuận 95,24%, κ = 0,918, 0 bất đồng thật) và 5/21 (23,8%) Evidence Table của Kiệt ghi vào `LeTuanKiet/SLR/crosscheck.md`. |
| 2026-12-29 | Cao Trần Anh Khoa | Gemini (Antigravity) | "kiểm tra tiến độ của khoa" / "làm tất cả 4 việc đó cho tôi chi tiết nhất" | 10 bản ghi mù trong `VuTienDon/SLR/01_all_records.csv` (ẩn cột quyết định của Kiệt) + hồ sơ 16 bài INCLUDE cá nhân + `scripts/` + `team-synthesis/proposal.md` | Hỗ trợ trích xuất mù metadata và đối chiếu kiểm chéo 10/48 bài V1 cho Đơn (`VuTienDon/SLR/crosscheck.md`: 8/10 = 80,0%, κ = 0,661, 0 bất đồng thật); rà P/I/C/O và hoàn thiện `rq-check.md`; sửa lỗi và viết 8 unit test cho `scripts/labels_and_heuristics.py`; soạn chi tiết `proposal.md` §5 (trừ §5.3) và §7. Không tìm thêm hay thêm bài mới. Khoa kiểm tra và tự duyệt trước khi nộp PR. |

## Lịch sử điều chỉnh

| Ngày | Nguồn | Chuỗi trước | Chuỗi sau | Lý do | Người thực hiện |
|---|---|---|---|---|---|
| 2026-12-20 | Scopus thay bằng Semantic Scholar | Scopus (không truy cập được) | String B′ cú pháp S2, 2017–2026 | FPT không có trong danh sách tổ chức Elsevier; PL đồng ý 2026-12-20 | Cao Trần Anh Khoa |
| 2026-12-20 | Semantic Scholar | String B′ (68 bản ghi) | Bảy chuỗi mở rộng S02a đến S02g | Tìm bài mới, trùng tối đa 10%; bỏ khối I và O của B′; PL không đồng ý, không dùng | Cao Trần Anh Khoa |

## 27/12/2026 · Hỗ trợ AI giai đoạn 2

Người chạy: Lê Tuấn Kiệt (PL), dùng Claude soạn nháp rq-check.md từ evidence-table của Khoa: bảng P/I/C/O, câu khoảng trống ban đầu, kết luận. Khoa duyệt, sửa bằng lời của mình và ghi ngày duyệt: **29/12/2026** (đã cập nhật đầy đủ trong `CaoTranAnhKhoa/SLR/rq-check.md`).
