# So sánh giá hybrid, đánh giá và đặt phòng

[Danh sách yêu cầu](../README.md) · [Nguồn đề xuất](../../sources/proposal-summary.md)

Gộp nhóm 2 và nhóm 3 ngày 30/12/2026, làm lại bộ US từ US gốc 2.1, 2.2 (nhóm 2) và 3.1, 3.2 (nhóm 3). Nhóm định hướng tìm giá kiểu hybrid: giá có 2 kiểu — lấy đầu tiên là cào data như thông thường (có thể bị cũ), cách 2 là realtime: agent của nhóm tự làm một luồng đến lúc thanh toán để lấy giá chính xác nhất; luồng dừng trước bước thanh toán thật.

**Lưu ý chung** — mọi mức giá và thông tin chỉ mang tính tham khảo; chỉ giá realtime mới đủ tin cậy để quyết định.

## US 2.1 — So sánh ngang các điều kiện *(gốc US 2.1)*

So sánh tổng tiền cùng kỳ ở, số khách và số phòng, kèm bữa sáng và điều kiện hủy.

**Tiêu chí nghiệm thu đề xuất**

Cộng mỗi khoản bắt buộc đúng một lần. Khi thiếu phí, ghi rõ khoản còn thiếu và tránh kết luận nơi rẻ nhất. Kết quả ghi rõ giá đến từ luồng giá nền hay giá realtime.

## US 2.2 — Đổi lịch, chia kỳ nghỉ *(gốc US 2.2)*

Tra lại giá khi đổi ngày hoặc chia kỳ nghỉ.

**Tiêu chí nghiệm thu đề xuất**

Cộng chi phí của cả hai chặng trước khi tính số tiền tiết kiệm so với lịch ban đầu.

## US 2.3 — Tìm giá theo hướng hybrid *(mới)*

Cung cấp giá theo hai luồng: giá nền từ dữ liệu cào (dùng so sánh nhanh) và giá realtime lấy bằng luồng agent dừng trước thanh toán.

**Tiêu chí nghiệm thu đề xuất**

Mỗi mức giá gắn nhãn rõ luồng giá nền hay giá realtime; khi chỉ lấy được giá nền, không dùng làm căn cứ chốt giá.

## US 2.4 — Thanh toán khi đặt phòng *(mới — bắt buộc human in the loop)*

Hỗ trợ chốt phòng và thanh toán khi khách xác nhận.

**Tiêu chí nghiệm thu đề xuất**

Mọi bước chốt phòng, xác nhận giá realtime và thanh toán dừng chờ khách xác nhận. Trợ lý không tự gửi yêu cầu đặt phòng hay tự thanh toán; thông tin còn thiếu giữ trạng thái chưa biết và hỏi lại.

## US 2.5 — Hỏi đáp trải nghiệm trên tập review *(gốc US 3.1)*

Trả lời câu hỏi bằng các đánh giá được truy xuất (RAG).

**Tiêu chí nghiệm thu đề xuất**

Khi khách hỏi về cách âm, dẫn nhận xét liên quan đến tiếng ồn. Nếu chỉ có nhận xét về Wi-Fi, báo thiếu dữ liệu.

## US 2.6 — Đối chiếu quảng cáo với trải nghiệm *(gốc US 3.2)*

Đối chiếu mô tả của cơ sở với phản hồi thực tế của khách.

**Tiêu chí nghiệm thu đề xuất**

Nêu cả mô tả hướng biển và nhận xét về tầm nhìn bị che. Không suy rộng nhận xét của một phòng cho toàn bộ khách sạn.
