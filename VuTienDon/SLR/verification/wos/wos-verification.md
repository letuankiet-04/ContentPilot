# Kiểm chứng WoS theo từng công trình · VTD-OA-S01

## Vì sao chọn 10 trong 93 record?

VTD-OA-S01 có 93 record từ một cơ sở dữ liệu là OpenAlex. Cả 93 đã được kiểm tra metadata và trùng nội bộ. Do tài khoản không có quyền WoS Document Search, Đơn tra bổ sung qua hồ sơ tác giả. Danh sách ban đầu ưu tiên các bài có tiêu đề hoặc abstract gần bài toán dự báo lượt xem, độ phổ biến hoặc trending trên YouTube bằng ML, có tên tác giả và DOI để đối chiếu.

Mười bài là phạm vi tra thủ công ban đầu theo cách chọn có chủ đích. Nhóm chưa xác lập cỡ mẫu thống kê cho việc này. Có thể bỏ sót bài do tên tác giả mơ hồ hoặc hồ sơ chưa hiển thị đủ công bố. 83 record còn lại nằm ngoài đợt tra thủ công này. Không dùng kết quả 2/10 để ước lượng tỷ lệ lập chỉ mục của 93 record.

### Phạm vi và cách dùng kết quả

- Lần đối chiếu 6 bài qua nguồn công khai bên dưới trùng 5 bài với danh sách thủ công. Tổng cộng có 11 ID riêng biệt qua hai hoạt động. Chỉ 10 ID thuộc lượt Researcher Search của Đơn.
- Hai mã trong notes của 01 và 02 lấy từ URL do Đơn cung cấp. Chỉ đổi sang DIRECT_VERIFIED sau khi đối chiếu trực tiếp tiêu đề, DOI và mã trên WoS. Tám lượt chưa tìm được Full Record vẫn giữ bằng chứng riêng nếu có.
- Khi chốt INCLUDE V2, dự kiến đối chiếu từng bài với DOI hoặc URL gốc, nơi công bố và bản toàn văn đã đọc. Ghi sai khác và nguồn đối chiếu theo ID. Tình trạng WoS không phải tiêu chí sàng và không làm tăng số record PRISMA.

## Researcher Search thủ công · 19/12/2026

Vũ Tiến Đơn báo tìm được **2 đường dẫn WoS Full Record trong 10 bài**. Tám bài còn lại chưa tìm được qua hồ sơ tác giả. Cả 10 DOI đều khớp tiêu đề trong Crossref. Chưa tìm thấy qua Researchers không đủ để kết luận bài không tồn tại hoặc không được lập chỉ mục.

Hai UT dưới đây lấy từ URL Đơn gửi. Codex chưa mở được nội dung WoS để đối chiếu độc lập. Giữ mức SECONDARY_VERIFIED cho 0002 và 0032 theo OUCI cho đến khi xác nhận tiêu đề và DOI trên từng Full Record. Đây là kiểm chứng bổ sung cho OpenAlex, không tính lượt tìm mới, không sàng lọc và không cộng vào PRISMA.

| STT | Record | Tiêu đề và DOI (năm trong 01) | Tên trong danh sách tra | Kết quả Đơn báo |
|---|---|---|---|---|
| 1 | VTD-OA-0002 | [Optimizing Prediction of YouTube Video Popularity Using XGBoost](https://doi.org/10.3390/electronics10232962) (2021) | Mazin Abed Mohammed | [Full Record WOS:000734565400001](https://www.webofscience.com/wos/woscc/full-record/WOS:000734565400001) |
| 2 | VTD-OA-0032 | [Trending or not? Predictive analysis for youtube videos](https://doi.org/10.1007/s13198-023-02034-8) (2023) | Mangey Ram | [Full Record WOS:001044871400001](https://www.webofscience.com/wos/woscc/full-record/WOS:001044871400001) |
| 3 | VTD-OA-0015 | [Youtube Trending Videos: Boosting Machine Learning Results Using Exploratory Data Analysis](https://doi.org/10.1093/comjnl/bxab142) (2021) | Sana Khanam | Chưa tìm thấy tên tác giả |
| 4 | VTD-OA-0040 | [Analysis of Influential Factors for the Prediction of YouTube Views Using Tree-based Machine Learning](https://doi.org/10.9728/dcs.2025.26.1.175) (2025) | Changho Son | Thấy tên, chưa thấy bài. Thử Chang-Ho Son |
| 5 | VTD-OA-0005 | [Prediction of YouTube View Count using Supervised and Ensemble Machine Learning Techniques](https://doi.org/10.1109/icacrs55517.2022.10029277) (2022) | A. Manimuthu | Tên mơ hồ, chưa xác định đúng hồ sơ và chưa thấy bài |
| 6 | VTD-OA-0006 | [Predicting YouTube Video Popularity Using Machine Learning: A Comprehensive Analysis of Engagement Metrics](https://doi.org/10.1109/gem66882.2025.11155646) (2025) | Shu-Chen Chang | Chưa tìm thấy, chưa rõ ở bước nào |
| 7 | VTD-OA-0039 | [Predicting Popularity of YouTube videos using Viewer Engagement Features](https://doi.org/10.1109/confluence52989.2022.9734220) (2022) | Harshitha Batta | Chưa tìm thấy tên tác giả |
| 8 | VTD-OA-0019 | [Honey Badger Algorithm with Voting Ensemble Based Computational Linguistics Enabled YouTube Video Popularity Prediction](https://doi.org/10.1109/iiceta57613.2023.10351441) (2023) | Mohammed Kadhim Obaid | Chưa tìm thấy tên tác giả |
| 9 | VTD-OA-0025 | [Popularity Prediction of Sinhala YouTube Videos](https://doi.org/10.1109/icitr64794.2024.10857802) (2024) | C.L. Gunawardana | Chưa tìm thấy tên tác giả |
| 10 | VTD-OA-0009 | [A Comparative Study of Machine Learning and Ensemble Methods for YouTube Video Popularity Prediction](https://doi.org/10.1109/aide69088.2026.11544851) (2026) | Asher Pinto | Chưa tìm thấy tên tác giả |

## Đối chiếu công khai ban đầu · 6 bài, có 5 bài chung với danh sách trên

**Ngày kiểm tra 19/12/2026** cho cả sáu dòng. Từ [93 record OpenAlex](../../01_all_records.csv), đối chiếu bài XGBoost do Đơn cung cấp và chọn thêm năm bài theo tiêu đề hoặc abstract về lượt xem, popularity hoặc trending trên YouTube. Đây là kiểm chứng metadata, không phải lượt Official Search WoS hay quyết định V1. Không thay đổi nguồn thu thập, CSV hoặc PRISMA.

| Record | Năm trong 01 | Trạng thái | Tác giả ưu tiên tìm trong Researchers |
|---|---|---|---|
| VTD-OA-0002 | 2021 | SECONDARY_VERIFIED | Danish Mahmood |
| VTD-OA-0032 | 2023 | SECONDARY_VERIFIED | Mohammed Shahid Irshad |
| VTD-OA-0015 | 2021 | JOURNAL_ONLY | Sana Khanam |
| VTD-OA-0005 | 2022 | UNVERIFIED | A. Manimuthu |
| VTD-OA-0039 | 2022 | UNVERIFIED | Harshitha Batta |
| VTD-OA-0043 | 2024 | UNVERIFIED | Xiao-Jun Zeng |

**WoS Accession Number (UT)** chưa xác minh độc lập được trong lần đối chiếu ban đầu. Trạng thái áp dụng cho bằng chứng hiện có. Chưa đủ bằng chứng không đồng nghĩa bài không được lập chỉ mục.

- DIRECT_VERIFIED cần WoS xác nhận đúng bài, ví dụ bản ghi WoS hoặc danh sách chỉ hiển thị Core Collection có thể đối chiếu định danh.
- SECONDARY_VERIFIED có nguồn thứ cấp ghi rõ WoS cho chính bài theo DOI. Không suy ra chỉ mục thành phần cụ thể.
- JOURNAL_ONLY chỉ có căn cứ ở cấp tạp chí, chưa xác nhận bài hoặc năm bao phủ.
- UNVERIFIED chưa có bằng chứng lập chỉ mục đủ tin cậy. DOI, trang publisher, bài được trích dẫn hoặc hội nghị có trong IEEE Xplore không tự chứng minh trạng thái WoS.

## Hồ sơ kiểm chứng

### VTD-OA-0002 · Optimizing Prediction of YouTube Video Popularity Using XGBoost

- 2021 · [10.3390/electronics10232962](https://doi.org/10.3390/electronics10232962) · [MDPI, Electronics 10(23), 2962](https://www.mdpi.com/2079-9292/10/23/2962). Mô hình XGBoost dự đoán popularity.
- [WoS Researcher Profile của Danish Mahmood theo ID AEO-1880-2022](https://www.webofscience.com/wos/author/record/AEO-1880-2022). ID và việc thấy bài trong Publications do Đơn cung cấp. Công cụ web không truy cập được hồ sơ để kiểm tra bộ lọc. Đối chiếu thêm Meher UN Nisa.
- [OUCI](https://ouci.dntb.gov.ua/en/works/4EnkpVzl/) khớp DOI, tên bài, tác giả, năm và ghi “Indexed in Web of Science” = Yes. **SECONDARY_VERIFIED**.

### VTD-OA-0032 · Trending or not? Predictive analysis for youtube videos

- 2023 · [10.1007/s13198-023-02034-8](https://doi.org/10.1007/s13198-023-02034-8) · [Springer](https://link.springer.com/article/10.1007/s13198-023-02034-8), công bố trực tuyến 09/08/2023. Dự đoán trạng thái trending, cần phân biệt với ngưỡng median của RQ.
- WoS Profile URL chưa xác minh. Tìm Irshad, Mohammed Shahid. Đối chiếu Adarsh Anand hoặc Mangey Ram.
- [OUCI](https://ouci.dntb.gov.ua/en/works/lDxPEPzl/) khớp DOI, tiêu đề và ba tác giả, ghi “Indexed in Web of Science” = Yes. **SECONDARY_VERIFIED**.

### VTD-OA-0015 · Youtube Trending Videos: Boosting Machine Learning Results Using Exploratory Data Analysis

- [10.1093/comjnl/bxab142](https://doi.org/10.1093/comjnl/bxab142) · [Oxford Academic](https://academic.oup.com/comjnl/article-abstract/66/1/35/6404045). Online 20/10/2021, The Computer Journal 66(1), tháng 1/2023, tr. 35–46. Tra cả hai năm. Bài liên quan ML trên video trending, chưa khẳng định mục tiêu dự đoán views.
- WoS Profile URL chưa xác minh. Tìm Khanam, Sana, [ORCID 0000-0003-4232-2852](https://orcid.org/0000-0003-4232-2852), Jamia Hamdard University. Đồng tác giả Safdar Tanweer, Syed Sibtain Khalid.
- [Danh mục chỉ mục do Oxford công bố](https://academic.oup.com/comjnl/pages/about?login=false) có Science Citation Index Expanded. Chưa xác minh WoS cho DOI này. **JOURNAL_ONLY**.

### VTD-OA-0005 · Prediction of YouTube View Count using Supervised and Ensemble Machine Learning Techniques

- 2022 · [10.1109/ICACRS55517.2022.10029277](https://doi.org/10.1109/ICACRS55517.2022.10029277) · [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/10029277). Kết quả công khai của IEEE khớp tiêu đề và DOI. Trang chi tiết chưa mở trực tiếp được. Mục tiêu view count và supervised ML gần IC-P/IC-I.
- WoS Profile URL chưa xác minh. Tìm Manimuthu, A. hoặc Manikandan, P. Đối chiếu ICACRS 2022 và Sharmila Rajam J.
- Chưa thấy xác nhận WoS cấp bài. 10029277 là mã tài liệu IEEE. **UNVERIFIED**.

### VTD-OA-0039 · Predicting Popularity of YouTube videos using Viewer Engagement Features

- 2022 · [10.1109/Confluence52989.2022.9734220](https://doi.org/10.1109/Confluence52989.2022.9734220) · [IEEE Xplore](https://ieeexplore.ieee.org/document/9734220). Trang IEEE yêu cầu JavaScript. [Mục lục Confluence 2022](https://www.proceedings.com/content/062/062963webtoc.pdf#page=4) có tiêu đề. DOI lấy từ 01, cần đối chiếu lại trên IEEE. Bài dùng đặc trưng tương tác để dự đoán popularity.
- WoS Profile URL chưa xác minh. Tìm Batta, Harshitha. Đối chiếu Anjana V. Murthy và Sofie Savitri.
- Chưa thấy xác nhận WoS cấp bài. 9734220 là mã tài liệu IEEE. **UNVERIFIED**.

### VTD-OA-0043 · Predicting the Popularity of YouTube Videos: A Data-Driven Approach

- 2024 · [10.1007/978-3-031-47508-5_48](https://doi.org/10.1007/978-3-031-47508-5_48) · [Springer, chương sách](https://link.springer.com/chapter/10.1007/978-3-031-47508-5_48). [University of Manchester](https://research.manchester.ac.uk/en/publications/predicting-the-popularity-of-youtube-videos-a-data-driven-approac/) mô tả dự đoán popularity giờ tiếp theo, khác mục tiêu video kế tiếp.
- WoS Profile URL chưa xác minh. Tìm Zeng, Xiao-Jun, University of Manchester hoặc Al Jamea, Alaa. [Hồ sơ trường để phân biệt tác giả](https://research.manchester.ac.uk/en/persons/x.zeng/).
- Chưa có bằng chứng WoS cho chương này. **UNVERIFIED**.

## Cách xác nhận trực tiếp bằng quyền hiện có

1. Mở [Web of Science](https://www.webofscience.com/) → Researchers. Tìm theo ResearcherID hoặc họ và tên ở trên. Kiểm tra cơ quan, ORCID và đồng tác giả trước khi dùng hồ sơ.
2. Theo [hướng dẫn Clarivate](https://webofscience.zendesk.com/hc/en-us/articles/25550482080401-Introduction-to-your-Web-of-Science-Researcher-Profile), danh sách mặc định chỉ hiện Core Collection. Kiểm tra **Include publications not indexed in Core Collection** đang tắt. Nếu giao diện không cho biết phạm vi, giữ nguyên trạng thái khi chưa có bằng chứng khác.
3. Đối chiếu title, DOI và năm. Lưu URL hồ sơ, ngày, ảnh có tiêu đề và trạng thái bộ lọc hoặc URL bản ghi WoS. Nếu giao diện cho phép xem Full Record, chép nguyên Accession Number dạng WOS:… từ bản ghi. Không suy từ DOI, ResearcherID hoặc mã IEEE.
4. Ưu tiên 0002 và 0032. Chỉ nâng trạng thái khi có bằng chứng trực tiếp. Việc không tìm thấy bài trên một hồ sơ không đủ để kết luận bài không được lập chỉ mục.

## Đối chiếu bổ sung ngày 19/12/2026

Chrome ở chế độ xem miễn phí yêu cầu xác minh người dùng khi mở AEO-1880-2022. Đã dừng tại đó. Không xem được danh sách Publications hoặc bộ lọc. Không có UT đối chiếu được đúng DOI của sáu bài. Không nâng trạng thái.

| ID | Căn cứ mới và đầu mối tra cứu |
|---|---|
| 0002 | [ORCID Danish Mahmood](https://orcid.org/0000-0002-2511-6638) có DOI bài và ResearcherID [R-2197-2017](https://www.webofscience.com/wos/author/record/R-2197-2017). Khác AEO-1880-2022 do Đơn cung cấp. Chưa xác định quan hệ giữa hai hồ sơ. |
| 0002 | Hai đồng tác giả có cùng DOI trong ORCID. [Mazin Abed Mohammed](https://orcid.org/0000-0001-9030-8102) có liên kết WoS [E-3910-2018](https://www.webofscience.com/wos/author/record/E-3910-2018). [Ghufran Ahmed](https://orcid.org/0000-0002-0077-9638) có ResearcherID [F-8876-2012](https://www.webofscience.com/wos/author/record/F-8876-2012). Ưu tiên đối chiếu Mazin nếu hồ sơ Danish chưa rõ. |
| 0032 | [ORCID Mangey Ram](https://orcid.org/0000-0002-8221-092X) có ResearcherID [B-8214-2012](https://www.webofscience.com/wos/author/record/B-8214-2012). Chưa thấy DOI bài trong dữ liệu ORCID đã đọc của ba tác giả. |
| 0015 | [ORCID Sana Khanam](https://orcid.org/0000-0003-4232-2852) và [Syed Sibtain Khalid](https://orcid.org/0000-0001-5038-2850) khớp DOI. Chưa có mã WoS cấp bài. |
| 0005 | [Crossref](https://api.crossref.org/works/10.1109/ICACRS55517.2022.10029277) xác nhận DOI và tiêu đề. Tên theo Crossref gồm Manikandan P và Manimuthu A. Thử thêm cách viết này khi tìm. |
| 0039 | [Crossref](https://api.crossref.org/works/10.1109/Confluence52989.2022.9734220) xác nhận tiêu đề, DOI và URL IEEE. Tên tác giả thứ ba hiển thị S Savitri. Cả hai bản ghi IEEE không trả ORCID trong danh sách tác giả. |
| 0043 | [ORCID Alaa Al Jamea](https://orcid.org/0000-0002-4864-5532) khớp DOI chương 48. Kết quả công khai có mã WoS cho chương 39 của cùng sách, đã bỏ qua vì DOI khác. |

Đối chiếu qua API công khai ORCID theo đường dẫn https://pub.orcid.org/v3.0/{ORCID}/record và Crossref. Link WoS theo ResearcherID là đầu mối tra cứu, chưa xác nhận hồ sơ trực tiếp. ResearcherID thuộc tác giả, không dùng làm UT của bài.
