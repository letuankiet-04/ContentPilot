# Kiểm chéo

Người kiểm: Lê Tuấn Kiệt (kiểm chéo cho Vũ Tiến Đơn; soạn cùng Claude)
Ngày quyết định độc lập: 2026-12-19 · Ngày đối chiếu: 2026-12-25

## Thay đổi phạm vi (2026-12-25)

Vòng 1 của Đơn có hai người sàng: Nguyễn Phan Huy Bách 45 bài (21/12) và Lê Tuấn Kiệt 48 bài (25/12, PL chia lại vì Bách quá hạn; xem `notes.md`). Người kiểm không được kiểm phần do chính mình sàng, nên:

- **Phần Bách sàng (45 bài):** Kiệt kiểm, dùng các record của mẫu cũ rơi vào phần Bách (9 bài = 20% của 45).
- **Phần Kiệt sàng (48 bài):** Đặng Hồng Phước kiểm 20% (≈ 10 bài), bốc mẫu mới, ghi ở mục riêng bên dưới.

## Mẫu ngẫu nhiên — phần Bách sàng

Seed bốc mẫu gốc: 20261219 (Python `random.seed(20261219); random.sample(record_id, 19)` trên 93 record). 9/19 record của mẫu thuộc phần Bách sàng. Kiệt quyết định ngày 19/12, trước khi Bách sàng, nên hai quyết định độc lập.

| record_id | Quyết định gốc (Bách) | Quyết định người kiểm (Kiệt) | Đồng ý? | Ghi chú |
|---|---|---|---|---|
| VTD-OA-0021 | INCLUDE | INCLUDE | Có | |
| VTD-OA-0023 | INCLUDE | INCLUDE | Có | |
| VTD-OA-0027 | EXCLUDE (IC-P) | Unsure | Không | Target là chất lượng video. Bài trùng OA-0030 của Kiệt, đọc full text xác nhận target là chất lượng → **giữ EXCLUDE IC-P** |
| VTD-OA-0041 | Unsure (IC-I) | EXCLUDE (IC-I) | Không | Kiệt cho là phân tích mô tả. Theo quy tắc nhóm (chỉ loại khi chắc chắn, quyết định người sàng được giữ) → **giữ Unsure**, xác định ở vòng 2 |
| VTD-OA-0045 | EXCLUDE (IC-P) | EXCLUDE (IC-I) | Có (khác mã) | Đều loại; khác mã ghi chú, không đổi |
| VTD-OA-0048 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |
| VTD-OA-0059 | Unsure (IC-P; IC-I) | Unsure | Có | |
| VTD-OA-0064 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |
| VTD-OA-0066 | EXCLUDE (IC-P) | EXCLUDE (IC-P) | Có | |

## Kết quả — phần Bách sàng

- Số kiểm: 9/45 (20%). Đồng ý về quyết định: 7/9 = **77,8%**.
- Cohen's κ (3 lớp INCLUDE/Unsure/EXCLUDE, tham khảo vì mẫu nhỏ): p_o = 0,778; p_e = (2·2 + 2·2 + 5·5)/81 = 0,407; **κ = 0,62**.
- Bất đồng thật (nhận nhầm / loại nhầm): 0. Hai bất đồng đều liên quan Unsure, không có bài INCLUDE bị loại hay bài EXCLUDE bị nhận.
- Xử lý: VTD-OA-0027 giữ EXCLUDE (có bằng chứng full text từ bài trùng); VTD-OA-0041 giữ Unsure.

## Mẫu ngẫu nhiên — phần Kiệt sàng (Phước điền)

10/19 record của mẫu cũ (0061, 0068, 0070, 0072, 0076, 0077, 0078, 0080, 0088, 0091) rơi vào phần Kiệt sàng nên **không dùng làm kiểm chéo** (cùng một người). Phước bốc mẫu mới ≈ 10 bài từ 48 bài có `notes` chứa "V1 (Kiệt", quyết định trước rồi mới so.

| record_id | Quyết định gốc (Kiệt) | Quyết định người kiểm (Phước) | Đồng ý? | Ghi chú |
|---|---|---|---|---|
| | | | | |

Ghi chú để Phước xem: quyết định của Kiệt ngày 19/12 (độc lập) và 25/12 khớp nhau về INCLUDE/EXCLUDE ở 9/10 bài; chỉ VTD-OA-0076 đổi Unsure → INCLUDE vì ngày 25/12 đã có abstract (F7NML). Một số mã khác nhau giữa hai lần: VTD-OA-0088 (19/12: EC-N vì là survey; 25/12: IC-I) — EC-N chính xác hơn, đã đổi ngày 25/12.

## ≥ 20% Evidence Table

| Paper | Cột kiểm | Khớp nguồn? | Ghi chú |
|---|---|---|---|
| (chờ Đơn hoàn thành evidence-table.md) | | | |
