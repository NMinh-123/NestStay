# NestStay

NestStay là dự án trợ lý AI giúp khách tìm và so sánh nơi lưu trú, kiểm tra đánh giá, chuẩn bị nhận phòng và lên lịch trình quanh nơi ở. Dự án đang ở giai đoạn đặc tả. Các ví dụ dưới đây minh họa tính năng dự kiến.

## Tài liệu dự án

| Bạn muốn tìm hiểu | Bắt đầu từ |
| --- | --- |
| Mục tiêu, phạm vi và cách đo giá trị cho khách | [Yêu cầu nghiệp vụ (BRD)](docs/BRD.md) |
| Hành vi phần mềm, dữ liệu và cách kiểm thử | [Đặc tả phần mềm (SRS)](docs/SRS.md) |
| Phạm vi và tiêu chí nghiệm thu của 11 yêu cầu | [Đặc tả sản phẩm](docs/README.md) |
| Cách tổ chức repo và hướng dẫn cho AI | [Cấu trúc repo](ARCHITECTURE.md) · [AGENTS.md](AGENTS.md) |
| Cách phát triển và kiểm tra một tính năng | [Quy trình](playbooks/README.md) · [Tình huống đánh giá](evals/README.md) |
| Đề xuất ban đầu và tài liệu tham khảo | [Danh mục nguồn](sources/README.md) |

## NestStay hỗ trợ khách như thế nào?

### 1. Tìm nơi ở theo nhu cầu chuyến đi

> Tôi đi công tác hai ngày gần Khu Công nghệ cao Hòa Lạc, cần phòng dưới 1,2 triệu đồng, có bàn làm việc và xuất được hóa đơn VAT.

Trợ lý phân tích yêu cầu để xác định điều kiện bắt buộc và các tiêu chí ưu tiên. Với yêu cầu như “cách hồ Hoàn Kiếm dưới 15 phút đi bộ”, NestStay kết hợp dữ liệu phòng với bản đồ để tính thời gian di chuyển theo tuyến đường thực tế.

### 2. So sánh tổng chi phí và điều kiện đặt phòng

> Trong ba khách sạn này, nơi nào rẻ nhất sau thuế phí? Nếu phải đổi kế hoạch sát ngày, tôi có thể hủy miễn phí ở đâu?

NestStay dự kiến đặt các lựa chọn vào cùng một bảng để khách so sánh theo cùng ngày ở, số khách và số phòng.

| Tiêu chí | Thông tin cần đối chiếu |
| --- | --- |
| Tổng chi phí | Giá phòng cho cả kỳ lưu trú, thuế, phụ phí bắt buộc và tổng tiền cuối cùng |
| Bữa sáng | Giá phòng đã bao gồm bữa sáng hay khách cần trả thêm |
| Hủy phòng | Hạn hủy miễn phí và mức phí sau thời hạn đó |
| Thay đổi lịch ở | Số tiền có thể tiết kiệm khi dời ngày hoặc chia kỳ nghỉ giữa hai nơi ở |

Để tính khoản tiết kiệm, trợ lý sẽ tra lại giá cho từng phương án và so sánh với tổng chi phí của lịch ban đầu.

Giá thu thập trước có thể đã cũ và chỉ dùng để so sánh nhanh. Khi khách muốn đặt phòng, trợ lý dự kiến kiểm tra lại giá theo thời gian thực và dừng trước khi thanh toán. Khách cần xác nhận từng bước khi chốt giá, đặt phòng và thanh toán.

### 3. Kiểm chứng thông tin qua đánh giá của khách

NestStay dự kiến dùng RAG (kết hợp truy xuất dữ liệu và tạo câu trả lời) để tìm và trích dẫn những đánh giá liên quan đến câu hỏi cụ thể, chẳng hạn phòng có cách âm tốt hay Wi-Fi có ổn định không.

Trợ lý cũng đối chiếu mô tả của cơ sở lưu trú với phản hồi của khách. Ví dụ, nếu khách sạn quảng cáo phòng hướng biển nhưng nhiều khách cho biết tầm nhìn bị che khuất, trợ lý sẽ nêu rõ điểm khác biệt và dẫn lại nhận xét liên quan.

### 4. Chuẩn bị giấy tờ và thủ tục nhận phòng

Trợ lý phân biệt hai nguồn thông tin khi giải đáp thắc mắc của khách.

- **Quy định lưu trú** gồm giấy tờ và thủ tục áp dụng cho từng trường hợp, chẳng hạn khách Việt Nam, khách nước ngoài hoặc trẻ em chưa có thẻ căn cước đi cùng người thân.
- **Chính sách của từng cơ sở** gồm giờ nhận và trả phòng, điều kiện nhận phòng sớm, phụ thu trẻ em và quy định về thú cưng.

### 5. Lên lịch trình và gợi ý trải nghiệm quanh nơi lưu trú

> Nhà tôi có người lớn tuổi, ở khách sạn A hai ngày một đêm. Trong bán kính 3 km có chỗ nào ăn ngon và tham quan nhẹ nhàng không?

NestStay dự kiến gợi ý quán ăn và điểm tham quan theo từng buổi, xen kẽ thời gian nghỉ. Trợ lý lấy nơi lưu trú làm mốc và phân biệt khoảng cách theo bán kính với quãng đường thực tế.
