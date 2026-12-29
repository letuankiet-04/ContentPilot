# Mini-pilot ContentPilot trên 10 kênh YouNiverse

Ngày 28/12/2026 · RBL-2 · Đánh giá hồi cứu, thăm dò

**Kết luận cho proposal.** Đã chạy được quy trình từ dữ liệu gốc đến kiểm định theo kênh. H-last có accuracy trung bình cao nhất ở cả hai nhóm trong mẫu. Chưa đủ cơ sở kết luận phương pháp nào tốt hơn khi triển khai trước đăng. Với 5 kênh mỗi nhóm, ngay cả khi cả 5 chênh lệch cùng dấu và khác 0, p hai phía nhỏ nhất của kiểm định chính xác là 2/32 = 0,0625.

## Mẫu và thời gian

Dùng [YouNiverse v1.1](https://zenodo.org/records/4650046) của Ribeiro và West, CC BY 4.0. [Ba file và SHA-256](../data/raw/README.md) giữ nguyên. Chuẩn hóa thời điểm tuần về ngày gần nhất (thứ Hai), ghép tuần chứa ngày đăng. Chỉ dùng subscriber để chọn mẫu.

1. Trong 136.470 kênh, 79.091 kênh có ít nhất 40 tuần với 10.000–100.000 subscriber từ thứ Hai 26/12/2016 đến 29/07/2019. Lấy ngẫu nhiên 300 kênh không hoàn lại theo thứ tự file gốc với seed 20261228.
2. Từ 01/01/2017 đến 31/07/2019 có 69.960 dòng video của mẫu, 51.787 dòng đạt điều kiện tuần. Giữ thứ tự gốc theo ngày trước khi lọc cửa sổ. Mỗi đích cần thời lượng dương và đủ 21 video liên tiếp cùng kênh, tất cả đạt điều kiện tuần, lượt xem hữu hạn không âm, ID không thiếu hoặc trùng trong mẫu và không có ngày đăng mơ hồ trong kênh.
3. Có 33 kênh đạt ít nhất 20 đích trước 2019 và 10 đích trong 01–07/2019. Lấy 10 kênh đầu theo thứ tự bốc mẫu. Năm kênh đầu đóng góp 381 đích huấn luyện trước 2019 và 236 đích kiểm tra từ 2019 (seen). Năm kênh sau chỉ đóng góp 151 đích kiểm tra từ 2019 (unseen). Lịch sử riêng vẫn dùng để tạo nhãn và đối chứng. Có 103 và 68 nhãn dương tương ứng.
4. Kiểm tra thứ tự thời gian, ID video không giao nhau và kênh unseen không xuất hiện trong huấn luyện. Tính lại độc lập nhãn và hai luật từ 20 video trước cho đủ 768 đích. Mẫu ưu tiên kênh hoạt động đều, có dữ liệu cả hai kỳ. Việc chọn dựa trên hoạt động kỳ sau giới hạn khả năng ngoại suy.

## Thiết kế

Nhãn bằng 1 khi lượt xem vượt trung vị của 10 video trước. H-maj đoán 1 khi ít nhất 5 trong 10 nhãn trước bằng 1. H-last lặp nhãn trước. H-0 luôn đoán 0 theo §6, thống nhất với §5.8 ngày 29/12. Mọi phương pháp dùng chung đích kiểm tra.

LightGBM nhị phân dùng thời lượng, số ngày từ video trước và thứ trong tuần. Không đưa lượt xem, nhãn lịch sử hay subscriber vào mô hình. Dùng 50 vòng, 7 lá tối đa, learning rate 0,05, bagging 80% mỗi vòng, một luồng, ngưỡng 0,5. Năm seed 20261228–20261232 thay đổi huấn luyện trên cùng mẫu. Đây là mô hình tối giản, chưa khảo sát toàn bộ đặc trưng §5.

## Kết quả

Tính metric trên từng kênh, trung bình với trọng số bằng nhau trong từng nhóm rồi lấy trung vị qua 5 seed. F1 cho lớp 1. AUC dùng xác suất ML.

| Phương pháp | Accuracy seen | Accuracy unseen | F1 seen | F1 unseen |
|---|---:|---:|---:|---:|
| LightGBM | 54,30% | 41,49% | 0,440 | 0,385 |
| H-maj | 49,99% | 47,28% | 0,398 | 0,448 |
| H-last | 60,09% | 55,20% | 0,488 | 0,511 |
| H-0 | 58,88% | 54,15% | 0 | 0 |

AUC của ML đạt 0,569 và 0,429. Số video kiểm tra mỗi kênh dao động 18–81 (seen) và 10–42 (unseen).

Với từng seed, tính d = accuracy ML trừ accuracy H-maj trên từng kênh. Báo trung vị qua seed cho ba cột đầu. Độ lệch chuẩn mẫu tính giữa các kênh. Wilcoxon signed-rank hai phía bỏ cặp hòa, hiệu chỉnh Holm cho hai nhóm trong từng seed. Các seed dùng lại cùng kênh nên không gộp thành 25 cặp. Không chọn seed theo p.

| Nhóm | Trung vị d (điểm %) | SD d (điểm %) | Số cặp hòa | Khoảng p Holm |
|---|---:|---:|---:|---:|
| Seen | 0 | 11,68 | 1/5 | 0,4375–1 |
| Unseen | −5 | 3,27 | 0/5 | 0,125–1 |

Trung vị chênh lệch ghép cặp có thể bằng 0 dù hai accuracy trung bình khác nhau. Các so sánh với H-last và H-0 chỉ dùng mô tả.

## Giới hạn và quyết định trước thực nghiệm chính

- Lượt xem ghi khi crawl cuối 2019. Video đăng trước vẫn có thể tích lũy lượt xem sau ngày dự đoán. Cả nhãn, H-maj và H-last đều chịu ảnh hưởng. Tách thời gian và cắt ở tháng 7 không khôi phục lượt xem tại ngày đăng. Chuỗi tuần cấp kênh không cung cấp lịch sử từng video. Nếu muốn tuyên bố dự báo trước đăng, cần số đo theo thời điểm cho từng video hoặc điều chỉnh thiết kế với GVHD.
- Cần xác minh ý nghĩa đầu/cuối tuần của subscriber. Có thể thử tuần hoàn tất gần nhất để kiểm tra độ nhạy. Mẫu hiện tại không đại diện toàn bộ kênh 10k–100k.
- Chốt δ theo lợi ích tối thiểu trước thực nghiệm chính. Ví dụ nếu nhóm coi thêm một lần đoán đúng trên 20 video là hữu ích thì δ = 0,05. Đây chỉ là minh họa. Dùng nhiều kịch bản về độ phân tán và tỷ lệ hòa để tính power theo §6.4. Xem [§6.4 cập nhật 29/12](proposal.md) cho quyết định sau pilot.

## Tái lập

[Xem hướng dẫn chạy](../scripts/README.md) và [mã nguồn](../scripts/mini_pilot.py). Hai lần chạy độc lập từ raw trên cùng môi trường cho ba CSV giống nhau từng byte.

- [50 dòng theo kênh và seed](../results/mini-pilot/channel_results.csv)
- [10 dòng tổng hợp theo nhóm và seed](../results/mini-pilot/summary.csv)
- [30 so sánh gồm W, p, p Holm và rank-biserial](../results/mini-pilot/statistical_tests.csv)
