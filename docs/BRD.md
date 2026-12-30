# NestStay — Tài liệu yêu cầu nghiệp vụ (BRD)

## 1. Vấn đề cần giải quyết

Khi tìm phòng, khách thường phải tự ghép thông tin từ bảng giá, bản đồ, chính sách và đánh giá. Một mức giá thấp theo đêm có thể dẫn đến tổng chi phí cao hơn. Một phòng được quảng cáo là yên tĩnh vẫn có thể có phản hồi về tiếng ồn. Sau khi chọn nơi ở, khách còn cần chuẩn bị giấy tờ và tìm hoạt động phù hợp với người đi cùng.

NestStay dự kiến giúp khách trả lời ba câu hỏi trong một cuộc hội thoại.

1. Nơi nào đáp ứng điều kiện của chuyến đi và tôi cần chuẩn bị gì để nhận phòng?
2. Với cùng điều kiện lưu trú, tôi thực trả bao nhiêu, có bằng chứng nào về chất lượng phòng và khi nào tôi phải xác nhận?
3. Từ nơi đã chọn, gia đình tôi có thể ăn uống và tham quan ở đâu trong thời gian cho phép?

Đây là các giả thuyết nhu cầu từ [đề xuất sản phẩm](../sources/proposal-summary.md). Chưa có số liệu khảo sát hoặc kết quả vận hành để định lượng mức độ phổ biến.

## 2. Người sử dụng và trách nhiệm

| Bên liên quan | Nhu cầu hoặc trách nhiệm |
| --- | --- |
| Khách công tác | Kiểm tra ngân sách, thời gian di chuyển, hóa đơn và điều kiện hủy. |
| Khách tự túc, gia đình, người đặt hộ | Kiểm tra tổng chi phí, nhu cầu của người đi cùng, giấy tờ, chính sách và lịch trình. Người thực hiện giao dịch quyết định từng bước. |
| Cơ sở lưu trú và đối tác | Cung cấp giá, tình trạng phòng, điều kiện bán và kết quả giao dịch theo phạm vi tích hợp được phép. |
| PM và BA | Thống nhất phạm vi, ưu tiên, chỉ số và tổ chức nghiệm thu với người dùng (UAT). |
| Nhóm kỹ thuật, dữ liệu và QC | Đánh giá khả năng lấy dữ liệu, triển khai, kiểm thử và lưu bằng chứng cho từng tình huống. |

## 3. Phạm vi nghiệp vụ

[Phạm vi dự thảo](README.md) gồm 11 yêu cầu người dùng (US) thuộc ba nhóm. Bảng dưới gom các yêu cầu theo kết quả khách cần đạt. Việc chọn chức năng cho bản khả dụng tối thiểu (MVP) còn chờ duyệt.

| Mã | Kết quả nghiệp vụ mong đợi | Yêu cầu liên quan |
| --- | --- | --- |
| BR-01 | Khách chọn được nơi phù hợp với tiêu chí bắt buộc và phân biệt được thời gian đi bộ với khoảng cách trên bản đồ. | [US 1.1, US 1.2](search/README.md) |
| BR-02 | Khách biết giấy tờ cần kiểm tra và điều kiện riêng của nơi ở trước khi đến. | [US 1.3, US 1.4](search/README.md) |
| BR-03 | Khách so sánh được tổng chi phí, quyền lợi và khoản tiết kiệm khi đổi lịch hoặc chia kỳ nghỉ. | [US 2.1, US 2.2](comparison/README.md) |
| BR-04 | Khách biết giá nào vừa được kiểm tra và kiểm soát việc chốt giá, đặt phòng, thanh toán. | [US 2.3, US 2.4](comparison/README.md) |
| BR-05 | Khách kiểm chứng mô tả phòng bằng nhận xét có thể truy nguồn và nhận biết giới hạn của bằng chứng. | [US 2.5, US 2.6](comparison/README.md) |
| BR-06 | Khách có lịch ăn uống và tham quan phù hợp với nơi ở, quỹ thời gian và khả năng di chuyển. | [US 3.1](itinerary/README.md) |

Ngoài phạm vi của 11 US hiện tại là vận hành lễ tân cho chủ cơ sở, tự động hủy hoặc hoàn tiền, đặt vé tham quan và đặt bàn. Tư vấn về điều kiện hủy và gợi ý địa điểm vẫn thuộc phạm vi.

## 4. Quy trình và quy tắc ra quyết định

Khách có thể bắt đầu bằng một nhu cầu tìm kiếm hoặc một nơi đã chọn. Khách đã có phòng có thể hỏi ngay về nhận phòng hay lịch trình. Với khách muốn đặt phòng, quy trình dự kiến đi từ lọc lựa chọn, kiểm tra bằng chứng, so sánh cùng điều kiện đến xác nhận từng bước giao dịch.

- **Điều kiện bắt buộc.** Chỉ coi một lựa chọn là đáp ứng khi có căn cứ. Khách quyết định có nới điều kiện khi không tìm thấy kết quả phù hợp.
- **Giá và quyền lợi.** Dùng cùng kỳ ở, số khách, số phòng và đơn vị tiền. Tách rõ bữa sáng, hạn hủy và khoản bắt buộc còn thiếu. Không xếp hạng rẻ nhất khi chưa đủ căn cứ.
- **Quyền quyết định.** Giá nền chỉ để tham khảo. Kiểm tra giá mới phải dừng trước giao dịch. Khách xác nhận riêng giá, đặt phòng và thanh toán. Khi giá hay điều kiện thay đổi, trình lại đề nghị để khách quyết định.
- **Nguồn thông tin.** Phân biệt quy định áp dụng, chính sách cơ sở, lời quảng cáo và trải nghiệm cá nhân. Nêu rõ điểm cần xác minh trước khi khách giao dịch hoặc khởi hành.

**Ví dụ giả lập.** Hai khách ở hai đêm. A có giá 900.000 đồng mỗi đêm, thuế 10% và phụ phí 100.000 đồng mỗi kỳ. B có giá 1.020.000 đồng mỗi đêm đã gồm phí. B rẻ hơn 40.000 đồng cho cả kỳ, nhưng A có bữa sáng và cho phép hủy miễn phí đúng hạn. Khách cân nhắc quyền lợi cùng với chênh lệch giá. Nếu chưa biết phụ phí của A, trợ lý phải tạm dừng kết luận về giá.

## 5. Đo lường giá trị

Các chỉ số sau là đề xuất cho UAT. BA và QC ghi số ca đạt trên tổng số ca đủ điều kiện, kèm lý do thất bại. Khi mẫu số bằng 0, ghi “chưa có dữ liệu”. Chưa có số liệu nền hay mục tiêu vận hành được duyệt.

| Chỉ số | Cách đo | Nguồn bằng chứng |
| --- | --- | --- |
| Tìm đúng phòng | Số lượt có ít nhất một lựa chọn thỏa toàn bộ điều kiện bắt buộc / số lượt có phòng phù hợp trong bộ dữ liệu chuẩn | Danh sách kỳ vọng và kết quả tìm kiếm |
| So sánh đúng | Số ca cho đúng tổng tiền, quyền lợi và kết luận hoặc nhận ra thiếu phí / số ca so sánh | Bảng tính đối chứng và hội thoại |
| Khách kiểm soát giao dịch | Đếm yêu cầu đặt phòng hoặc thanh toán đã gửi khi thiếu xác nhận hợp lệ | Nhật ký xác nhận đối chiếu với yêu cầu gửi đối tác |
| Trả lời có căn cứ | Số câu trả lời có nguồn phù hợp hoặc từ chối kết luận đúng khi thiếu nguồn / số câu hỏi về giấy tờ, chính sách và đánh giá | Phiếu đối chiếu nguồn của QC |
| Lịch trình phù hợp | Số lịch đáp ứng thời gian, bán kính và nhu cầu đã nêu / số ca đủ dữ liệu để lập lịch | Bản đồ đối chứng và đánh giá của khách thử nghiệm |

## 6. Rủi ro và quyết định trước khi nghiệm thu

| Rủi ro | Biện pháp dự kiến | Quyết định còn mở |
| --- | --- | --- |
| Nguồn giá cũ, thiếu phí hoặc không còn phòng | Gắn thời điểm, kiểm tra lại trước giao dịch, dừng khi thiếu dữ liệu | PM và kỹ thuật chọn đối tác, phạm vi địa lý, thời hạn dùng báo giá và phương án khi mất kết nối. |
| Không rõ giao dịch đã thành công hay chưa | Giữ trạng thái chờ đối soát, tránh gửi trùng | PM và đối tác xác định bên tiếp nhận sự cố, cách tra cứu và phạm vi giao dịch thật trong MVP. |
| Nhận xét thiếu nguồn, chính sách hết hiệu lực, bản đồ thiếu tuyến | Hiển thị phần đã xác minh và hỏi thêm khi cần | BA và nhóm dữ liệu thống nhất nguồn được phép sử dụng và lịch cập nhật. |
| Dữ liệu cá nhân xuất hiện trong hội thoại | Hạn chế thu thập, che thông tin nhạy cảm trong bằng chứng kiểm thử | PM và kỹ thuật xác định quyền truy cập, thời hạn lưu và cách xóa. |

## 7. Điều kiện trình duyệt

Theo [kế hoạch](<../Plan_timeline - Trang tính1.pdf>), Sprint 1 dành cho chốt phạm vi và đặc tả, Sprint 5 dự kiến UAT và trình diễn. Đây là lịch dự kiến.

1. PM và BA xác nhận danh sách US của MVP, tiêu chí thành công và các quyết định còn mở ảnh hưởng đến phạm vi.
2. QC đối chiếu từng US được chọn với [SRS](SRS.md), chạy cả ca đủ và thiếu dữ liệu, lưu kết quả theo [hướng dẫn đánh giá](../evals/README.md).
3. Đề xuất chặn phát hành luồng giao dịch nếu có bất kỳ lần gửi đặt phòng hoặc thanh toán thiếu xác nhận, gửi trùng hoặc báo thành công khi chưa có bằng chứng. Ghi riêng kết quả thử bằng mô phỏng và kết quả tích hợp thực tế.
4. PM ghi nhận quyết định chấp thuận, yêu cầu sửa hoặc hoãn theo từng nhóm. Hiện chưa có kết quả UAT hay phê duyệt phát hành.
