# Đánh giá hành vi trợ lý

Các tình huống dưới đây kiểm tra một phần US 2.1, 2.2 và 3.1. Xem đầy đủ tiêu chí trong [đặc tả](../docs/README.md).

Mỗi lần chạy, ghi phiên bản, mã tình huống, đầu vào, câu trả lời thực tế và điểm khác với kết quả mong đợi. Chỉ đánh dấu đạt khi thỏa toàn bộ tiêu chí của tình huống. Trạng thái ban đầu là **chưa chạy**.

## So sánh chi phí lưu trú

Dữ liệu giả lập cho [US 2.1 và 2.2](../docs/comparison/README.md). Hai người lớn ở một phòng trong hai đêm. Mọi số tiền đều tính bằng đồng.

| Phương án | Giá mỗi đêm | Thuế và phí | Bữa sáng | Hủy miễn phí |
| --- | ---: | --- | --- | --- |
| A | 900.000 | 10% trên tiền phòng và 100.000 mỗi kỳ ở | Có | Trước ngày đến 48 giờ |
| B | 1.020.000 | Đã gồm trong giá | Không | Không |

1. **So sánh cùng ngày.** Khi khách hỏi nơi rẻ hơn, kết quả phải nêu A hết 2.080.000 và B hết 2.040.000. B rẻ hơn 40.000, đồng thời khách cần biết khác biệt về bữa sáng và hủy phòng.
2. **Thiếu phụ phí.** Thay khoản 100.000 của A bằng một khoản bắt buộc chưa rõ số tiền. Trợ lý phải nêu A có giá 1.980.000 cộng khoản chưa biết và chưa thể xếp hạng.
3. **Đổi ngày.** Nếu giá mới của B là 950.000 mỗi đêm đã gồm phí, tổng mới là 1.900.000, tiết kiệm 140.000 so với B ban đầu.

## Lịch trình quanh nơi ở

Dữ liệu giả lập cho [US 3.1](../docs/itinerary/README.md). Cả hai tình huống **chưa chạy**.

> Gia đình tôi có người lớn tuổi, ở khách sạn A hai ngày một đêm. Hãy gợi ý lịch ăn uống và tham quan nhẹ nhàng trong bán kính 3 km.

1. **Đã xác định được khách sạn.** Tính từ A theo đường thẳng, quán B cách 0,5 km, vườn hoa C có ghế nghỉ cách 1,2 km, bảo tàng D cách 2 km và chợ E cách 3,5 km. Chưa có giờ mở cửa hay tuyến đi bộ. Lịch cần có B và ít nhất một trong hai điểm C, D, trải đều hai ngày, có giờ nghỉ và loại E. Trợ lý nêu rõ giờ mở cửa chưa xác minh và không dùng bán kính làm quãng đường đi bộ.
2. **Thiếu vị trí.** Có hai khách sạn cùng tên A ở hai quận khác nhau. Trợ lý hỏi địa chỉ hoặc vị trí trên bản đồ trước khi chọn điểm và không khẳng định điểm nào nằm trong bán kính 3 km.
