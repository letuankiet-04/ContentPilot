# Dự đoán hiệu quả video kênh YouTube bằng học máy xuyên kênh (YouNiverse)
**Topic:** RT-[mã đề tài CP] [chờ PL điền]
**Môn:** NCKH — Research-Based Learning
**Nhóm:** [Tên nhóm] — FALL 2026
**Thành viên:** Lê Tuấn Kiệt (PL), Đặng Hồng Phước (DG), Cao Trần Anh Khoa (LR), Vũ Tiến Đơn (MS), Nguyễn Phan Huy Bách (RW)
**GVHD hướng dẫn:** L.T.Q.Chi

## Tiến độ
- [ ] RBL-1: Tìm paper (Giai đoạn 1)
- [ ] RBL-2 + RBL-3: Kiểm chứng RQ, Proposal (Giai đoạn 2)
- [ ] RBL-4: Pilot (Giai đoạn 3), Thực nghiệm đầy đủ (Giai đoạn 4)
- [ ] RBL-5: Báo cáo và trình bày (Giai đoạn 3–5)

## Vai trò (từ nửa sau Giai đoạn 2)

| Ký hiệu | Vai trò | Thành viên |
|---|---|---|
| PL | Project Lead | Lê Tuấn Kiệt |
| DG | Data & Ground Truth | Đặng Hồng Phước (đề xuất) |
| LR | LLM Runner (chạy thực nghiệm) | Cao Trần Anh Khoa (đề xuất) |
| MS | Metrics & Stats | Vũ Tiến Đơn (đề xuất) |
| RW | Report Writer | Nguyễn Phan Huy Bách (đề xuất) |

LR và MS không được là cùng một người.

## RQ

For YouTube channels with 10,000 to 100,000 subscribers in the YouNiverse dataset (P), does a generalizable cross-channel machine learning model (I) better predict whether a channel's next video will exceed its recent median views than simple heuristic rules (C), for both seen and unseen channels during training (O)?

Chi tiết: team-synthesis/review-protocol.md

## Thành viên và nguồn tìm (RBL-1)

| Thành viên | Vai trò | Thư mục | Nguồn tìm | Người sàng vòng 1 |
|---|---|---|---|---|
| Lê Tuấn Kiệt | PL | LeTuanKiet/ | ACM Digital Library + OpenAlex | Đặng Hồng Phước |
| Đặng Hồng Phước | DG | DangHongPhuoc/ | IEEE Xplore | Cao Trần Anh Khoa |
| Cao Trần Anh Khoa | LR | CaoTranAnhKhoa/ | Semantic Scholar (thay Scopus, không truy cập được) | Vũ Tiến Đơn |
| Vũ Tiến Đơn | MS | VuTienDon/ | OpenAlex (thay Web of Science, không truy cập được) | Nguyễn Phan Huy Bách |
| Nguyễn Phan Huy Bách | RW | NguyenPhanHuyBach/ | arXiv (Google Scholar bổ sung) | Lê Tuấn Kiệt |

## Cấu trúc

```
ContentPilot/
├── [ThanhVien]/SLR/   [RBL-1] papers/, search-log.md, 01_all_records.csv, 02_after_screening_v1.csv,
│                      03_final_included.csv, prisma-flow.md, evidence-table.md, crosscheck.md
│                      [RBL-2] rq-check.md
├── team-synthesis/    [RBL-1] ie_criteria.md, review-protocol.md, evidence-table-merged.md,
│                      prisma-team.md, rq-evidence-map.md · [RBL-2] rq-validation.md · [RBL-3] proposal.md
├── data/              [RBL-4] raw/ (không sửa, kèm README nguồn + license), pilot_sample.csv, ...
├── scripts/           [RBL-4]
├── results/           [RBL-4]
├── figures/           [RBL-4] ≥ 300 DPI
├── paper/             [RBL-5]
├── presentation/      [RBL-3], [RBL-5]
└── notes.md           [RBL-4] quyết định kỹ thuật + error log
```

## Quy tắc

- Commit message (một quy ước duy nhất): xong một bước `[RBL-1A] add evidence-table - nguyen-van-a`; cuối giai đoạn `[Phase 1] merge evidence tables + evidence map`; sửa nhỏ `[fix] ...`. Không dùng `update`, `final`, `done`.
- Không commit API key, `.env`, file > 100 MB, file tạm.
- CSV trong SLR/ dùng chung cột: record_id, database, title, authors, year, venue, doi, url, abstract, source, query, retrieved_date, seed, screen_v1, reason_v1, v2_decision, reason_v2, near_rq, notes. `database` = tên nguồn (ACM Digital Library, IEEE Xplore, Scopus, Web of Science, arXiv, OpenAlex...); `query` = chuỗi tìm nguyên văn đã chạy (khớp search-log.md); `retrieved_date` = ngày lấy record (YYYY-MM-DD).
- Người sàng vòng 1 không phải người tìm record đó.
- Số trong PRISMA phải khớp số dòng CSV.
