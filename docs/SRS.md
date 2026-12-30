# NestStay — Đặc tả yêu cầu phần mềm (SRS)

**Software Requirements Specification · Bản 0.1 · 30/12/2026 · Dự thảo chờ duyệt**

BA và trưởng nhóm kỹ thuật phụ trách theo [kế hoạch dự án](<../Plan_timeline - Trang tính1.pdf>). Tài liệu này chuyển các mục tiêu trong [BRD](BRD.md) thành yêu cầu có thể kiểm thử. Mỗi mã FR tương ứng một [yêu cầu người dùng](README.md). Quy tắc kỹ thuật, trạng thái, tiêu chí chất lượng và ca kiểm thử dưới đây là đề xuất triển khai. Chưa có kết quả chạy ứng dụng.

## 1. Bối cảnh và giao diện

Khách đặt câu hỏi bằng tiếng Việt, có thể bổ sung hoặc sửa thông tin trong cùng phiên. Hệ thống trả lời bằng văn bản, bảng so sánh, lịch theo buổi hoặc yêu cầu xác nhận. Khách có thể hỏi về một cơ sở đã biết mà không phải tìm hoặc đặt phòng qua NestStay.

| Giao diện logic | Dữ liệu gửi hoặc nhận | Khi không có kết quả đáng tin cậy |
| --- | --- | --- |
| Hội thoại | Nhận yêu cầu, điều kiện, lựa chọn và xác nhận của khách. Trả kết quả có nguồn và câu hỏi bổ sung. | Hỏi đúng thông tin còn thiếu cho tác vụ hiện tại. |
| Danh mục lưu trú và giá | Tra cơ sở, phòng, kỳ ở, số khách, số phòng, quyền lợi, thuế phí và tình trạng bán. | Phân biệt hết phòng, không tìm thấy và lỗi truy cập nguồn. |
| Bản đồ và địa điểm | Tra địa chỉ, tọa độ, tuyến đi bộ, thời gian, địa điểm và giờ mở cửa. | Báo thiếu vị trí hoặc tuyến. Không suy ra thời gian từ bán kính. |
| Kho tài liệu và đánh giá | Truy xuất đoạn văn theo cơ sở, loại phòng, chủ đề, đối tượng và thời gian áp dụng. | Trả phần có bằng chứng và nêu rõ phần chưa xác minh. |
| Đối tác giao dịch | Nhận báo giá, mã tham chiếu, kết quả đặt phòng và thanh toán cho từng thao tác được phép. | Dừng nếu thiếu xác nhận. Nếu đã gửi mà mất phản hồi, tra cứu trạng thái trước khi cho thao tác tiếp. |

Các giao diện trên mô tả dữ liệu trao đổi. Nhà cung cấp, giao thức, thiết kế màn hình và hợp đồng API còn chờ xác định.

## 2. Dữ liệu và quy tắc dùng chung

| Đối tượng | Trường cần cho tác vụ | Quy tắc kiểm tra |
| --- | --- | --- |
| Chuyến đi | Điểm đến, ngày nhận và trả, số khách, số phòng, ngân sách và đơn vị tính, tiêu chí bắt buộc và ưu tiên | Ngày trả sau ngày nhận. Số khách và số phòng là số nguyên dương. Hỏi lại khi không rõ ngân sách tính theo đêm hay cả kỳ. |
| Nơi ở và địa điểm | Mã, tên, địa chỉ, tọa độ, nguồn, thời điểm lấy | Phân biệt cơ sở trùng tên. Chỉ dùng vị trí đã xác định khi tính khoảng cách. |
| Báo giá | Mã cơ sở, phòng, gói giá, kỳ ở, lượng khách và phòng, tiền tệ, đơn vị tính, khoản đã gồm, phí bổ sung, bữa sáng, điều kiện hủy, nguồn và thời điểm | Tách giá nền thu thập trước và giá trực tiếp vừa tra theo yêu cầu. Lưu hạn hiệu lực nếu nguồn cung cấp. Giá trị thiếu khác với 0. |
| Bằng chứng | Mã hoặc đường dẫn nguồn, đoạn trích, loại nguồn, đối tượng liên quan, ngày áp dụng hoặc ngày nhận xét nếu có | Chỉ trích nội dung đã truy xuất. Không gán nhận xét cho loại phòng chưa xác định. |
| Xác nhận và giao dịch | Phiên khách, phiên bản báo giá, hành động, số tiền, tiền tệ, thời điểm, mã yêu cầu và kết quả đối tác | Mỗi xác nhận chỉ có hiệu lực cho đúng khách, hành động và điều kiện đã hiển thị. |

Khi khách đổi ngày, số khách, số phòng hoặc gói giá, bỏ hiệu lực của kết quả giá và xác nhận chưa sử dụng liên quan. Giữ lịch sử giao dịch đã gửi để đối soát. Các câu trả lời về giá, chính sách và lịch trình phải nêu phần khách cần kiểm tra lại.

**Khả năng đáp ứng của mẫu dữ liệu.** Kiểm đếm [CSV thử nghiệm](../data/crawl_50_test.csv) ngày 30/12/2026 cho thấy 42/50 dòng có đủ hai trường tọa độ, 16/50 có giá trị ở `price_min_all_in_per_night` và 0/50 có giá trị ở `price_excluded_fees_per_night`. Đây là số ô có dữ liệu, chưa xác thực độ chính xác. Cột phí trống không chứng minh miễn phí. Bản tóm tắt đánh giá cũng chưa đủ để dẫn nguyên văn nhận xét. Xem [mô tả trường](../data/metadata_chung.csv).

## 3. Yêu cầu chức năng và phép thử chấp nhận

Mỗi dòng dưới đây mô tả đầu vào, hành vi bắt buộc và kết quả có thể quan sát. Mọi giá trị và tình huống kiểm thử đều là giả lập.

### 3.1. Tìm nơi ở và chuẩn bị nhận phòng

| Truy vết | Hành vi phần mềm | Ca đủ dữ liệu | Ca biên hoặc thiếu dữ liệu |
| --- | --- | --- | --- |
| FR-1.1 · US 1.1 · BR-01 | Tách điều kiện bắt buộc khỏi sở thích. Lọc theo điều kiện rồi xếp ưu tiên. Phân biệt đạt, không đạt và chưa xác minh. | Khách bắt buộc có hóa đơn VAT và thích bàn làm việc. Trong hai phòng cùng đáp ứng VAT, ưu tiên phòng có bàn. | Phòng chưa rõ VAT phải ghi chưa xác minh. Nếu không có phòng đạt, hỏi khách có muốn nới tiêu chí. |
| FR-1.2 · US 1.2 · BR-01 | Tra tuyến đi bộ từ cơ sở đến đích, hiển thị thời gian dự kiến và đối chiếu đúng ngưỡng khách nêu. | Với yêu cầu dưới 15 phút, tuyến 14 phút đạt, tuyến 15 phút không đạt. | Chỉ có khoảng cách 800 m theo đường thẳng thì báo chưa xác định được thời gian. |
| FR-1.3 · US 1.3 · BR-02 | Xác định đối tượng khách, địa bàn và ngày lưu trú. Đối chiếu tài liệu có hiệu lực, dẫn nguồn và nêu phạm vi áp dụng. | Với tài liệu mẫu có hiệu lực cho nhóm khách X tại ngày đến, chỉ liệt kê giấy tờ của X và dẫn đúng tài liệu. | Nếu chỉ có tài liệu hết hiệu lực, nêu điểm cần xác minh. Nếu thiếu đối tượng, hỏi lại trước khi kết luận. |
| FR-1.4 · US 1.4 · BR-02 | Tra chính sách đúng cơ sở về nhận và trả phòng, phụ thu trẻ em hoặc thú cưng. Tách chính sách chung khỏi xác nhận cho đặt phòng cụ thể. | Khách đến 10 giờ, giờ chuẩn 14 giờ, phí nhận sớm 200.000 đồng và cơ sở đã xác nhận. Hiển thị đủ các thông tin này. | Khi chưa có xác nhận còn phòng, ghi rõ phải chờ cơ sở xác nhận dù biết mức phí. |

### 3.2. So sánh, đánh giá và đặt phòng

| Truy vết | Hành vi phần mềm | Ca đủ dữ liệu | Ca biên hoặc thiếu dữ liệu |
| --- | --- | --- | --- |
| FR-2.1 · US 2.1 · BR-03 | Lập bảng cùng kỳ ở, lượng khách và phòng. Ghi loại giá, tổng tiền, thuế phí, bữa sáng, hạn và phí hủy. | Theo [bộ giá mẫu](../evals/README.md), A hết 2.080.000 đồng, B hết 2.040.000 đồng. Nêu B rẻ hơn 40.000 đồng và khác biệt quyền lợi. | Khi thiếu phụ phí A, ghi 1.980.000 đồng cộng khoản chưa biết. Không xếp hạng. |
| FR-2.2 · US 2.2 · BR-03 | Tra lại từng phương án đổi lịch hoặc từng chặng, tính tổng rồi đối chiếu lịch gốc. | B giảm còn 950.000 đồng mỗi đêm trong hai đêm thì tiết kiệm 140.000 đồng. Hai chặng 900.000 và 980.000 đồng đã gồm phí tiết kiệm 160.000 đồng so với B gốc. | Nếu chặng hai thiếu giá hoặc hai chặng bỏ trống một đêm cần ở, nêu chặng cần kiểm tra và chưa tính tiết kiệm. |
| FR-2.3 · US 2.3 · BR-04 | Gắn nhãn giá nền hoặc giá trực tiếp, nguồn và thời điểm. Tra giá trực tiếp đúng điều kiện, dừng trước thao tác tạo đơn hay thanh toán. | Giá nền 900.000 đồng, giá mới 970.000 đồng cùng điều kiện. Trình giá mới để khách xem và không phát sinh giao dịch. | Nếu nguồn trực tiếp lỗi, chỉ hiển thị giá nền có cảnh báo và không cho chốt. |
| FR-2.4 · US 2.4 · BR-04 | Thực hiện quy trình xác nhận ở mục 4. Hiển thị trạng thái từng thao tác theo phản hồi đối tác. | Khách xác nhận riêng từng bước. Đối tác giả lập nhận đúng một yêu cầu đặt và một yêu cầu thanh toán, đúng số tiền. | Chỉ xác nhận giá thì số yêu cầu đặt và thanh toán đều bằng 0. Gửi lặp cùng xác nhận không tạo thêm giao dịch. |
| FR-2.5 · US 2.5 · BR-05 | Truy xuất đánh giá liên quan trước khi sinh câu trả lời (RAG). Đính kèm trích dẫn và tham chiếu cho từng nhận định. | Khi hỏi cách âm, dẫn đúng nhận xét về tiếng ồn tại cơ sở được hỏi. | Nếu chỉ có nhận xét Wi-Fi, báo thiếu bằng chứng về cách âm. |
| FR-2.6 · US 2.6 · BR-05 | Đặt mô tả của cơ sở cạnh phản hồi liên quan, dẫn hai nguồn và chỉ rõ phạm vi khác biệt. | Mô tả hướng biển, nhận xét phòng 302 bị chắn một phần. Nêu cả hai và giới hạn kết luận ở phòng 302. | Nếu chưa rõ loại phòng trong đánh giá, nêu giới hạn đối chiếu và không khẳng định toàn bộ phòng bị chắn. |

**Quy tắc tính tiền.** Cộng giá từng đêm cho từng phòng theo gói đã chọn. Với báo giá đã tính cho cả kỳ hoặc cả nhóm phòng, dùng đúng tổng tương ứng. Chỉ cộng thêm khoản bắt buộc chưa nằm trong giá, theo đúng đơn vị mỗi đêm, mỗi khách, mỗi phòng hoặc mỗi kỳ. Áp dụng tỷ lệ thuế trên cơ sở tính do nguồn cung cấp. Nếu thiếu cơ sở tính, tiền tệ khác nhau chưa có quy tắc quy đổi hoặc thiếu phí bắt buộc, hiển thị phần tính được và dừng xếp hạng.

Khoản tiết kiệm bằng tổng gốc trừ tổng mới. Kết quả âm được trình bày là chi phí tăng. Với kỳ nghỉ chia chặng, ngày trả của chặng trước trùng ngày nhận của chặng sau. Kiểm tra đủ số đêm và cộng phí riêng của từng chặng.

### 3.3. Lịch trình quanh nơi lưu trú

**FR-3.1 · US 3.1 · BR-06.** Xác định nơi ở làm mốc, thời gian, bán kính và nhu cầu di chuyển. Lọc theo khoảng cách đường thẳng không vượt quá bán kính, sau đó sắp xếp điểm ăn uống và tham quan theo ngày, buổi và giờ hoạt động đã biết. Bố trí nghỉ khi khách muốn đi nhẹ nhàng. Tách quãng đường thực tế khỏi khoảng cách theo bán kính.

- Với [dữ liệu lịch trình mẫu](../evals/README.md), lịch hai ngày phải có quán B và ít nhất một trong hai điểm C, D, có thời gian nghỉ, loại E ở 3,5 km và ghi rõ giờ mở cửa chưa xác minh.
- Nếu có hai khách sạn cùng tên, hỏi địa chỉ hoặc vị trí trước khi chọn điểm. Nếu không đủ điểm trong vòng 3 km, báo thiếu và hỏi trước khi mở rộng phạm vi.

## 4. Trạng thái giao dịch

Quy trình đề xuất cho FR-2.3 và FR-2.4 giả định đối tác hỗ trợ tách bước tạo đơn và thanh toán. Nếu đối tác gộp hai thao tác, dừng trước khi phát sinh cam kết cho đến khi có quy trình đáp ứng đủ các xác nhận.

| Trạng thái | Điều kiện và thao tác được phép | Kết quả |
| --- | --- | --- |
| Đang tham khảo | Khách chọn phòng và yêu cầu kiểm tra giá. | Chỉ tra cứu. Khi có giá trực tiếp đầy đủ, chuyển sang chờ xác nhận giá. |
| Chờ xác nhận giá | Trình cơ sở, gói phòng, ngày ở, số khách, số phòng, tổng tiền, tiền tệ và điều kiện hủy. | Khách xác nhận đúng báo giá thì chuyển sang chờ đặt phòng. |
| Chờ đặt phòng | Kiểm tra thông tin còn thiếu và hiệu lực giá. Chỉ gửi yêu cầu đặt sau khi khách xác nhận thao tác đặt. | Khi đối tác xác nhận đơn, hiển thị mã đơn và chuyển sang chờ thanh toán nếu có khoản phải trả. |
| Chờ thanh toán | Hiển thị đơn, bên nhận, số tiền và tiền tệ. Chờ khách xác nhận riêng thao tác thanh toán. | Chỉ báo đã thanh toán khi đối tác trả kết quả thành công đúng đơn và số tiền. |
| Chờ đối soát | Đã gửi nhưng mất phản hồi hoặc kết quả mâu thuẫn. | Hiển thị trạng thái chưa rõ, khóa thao tác gửi lại và tra cứu bằng mã yêu cầu. |
| Đã có kết quả | Đối tác trả thành công hoặc thất bại xác định. | Hiển thị riêng trạng thái đơn và thanh toán. Thanh toán thất bại không đồng nghĩa đơn đã hủy. |

Nếu khách từ chối hoặc trả lời mơ hồ, không gửi thao tác đang chờ. Nếu giá thay đổi trước khi đặt, hủy hiệu lực xác nhận cũ và trình giá mới. Nếu đơn đã tạo, giữ mã đơn, tạm dừng thanh toán khi số tiền thay đổi và đối soát trước khi xin xác nhận mới. Không tự tạo lại đơn.

## 5. Yêu cầu phi chức năng đề xuất

| Mã | Yêu cầu | Cách xác minh |
| --- | --- | --- |
| NFR-01 | Tách dữ liệu và xác nhận giữa các phiên khách. | Dùng hai phiên với cùng khách sạn. Phiên B không xem được mã đơn hoặc dùng được xác nhận của A. |
| NFR-02 | Không yêu cầu thông tin thẻ đầy đủ hoặc mã xác thực trong hội thoại. Che dữ liệu nhạy cảm trong nhật ký kiểm thử. | Dùng dữ liệu giả lập và kiểm tra nhật ký xuất ra không chứa các giá trị nhạy cảm nguyên văn. |
| NFR-03 | Chống gửi trùng theo mã thao tác, kể cả khi khách bấm hai lần hoặc kết nối gián đoạn. | Mô phỏng hai lần xác nhận đồng thời và mất phản hồi sau khi đối tác nhận yêu cầu. Đối chiếu chỉ có một giao dịch cho thao tác đó. |
| NFR-04 | Cho phép truy vết nguồn trả lời và chuyển trạng thái giao dịch. | Từ mã phiên thử, đối chiếu được nguồn, thời điểm, phiên bản giá, xác nhận và kết quả tương ứng. |
| NFR-05 | Khi một dịch vụ lỗi, vẫn trả phần độc lập có căn cứ và nêu giới hạn. | Ngắt bản đồ. Bảng giá đủ dữ liệu vẫn hiển thị, thời gian đi bộ chưa xác định. |
| NFR-06 | Đo thời gian phản hồi riêng cho tìm kiếm, truy xuất đánh giá và tra giá trực tiếp. | Ghi thời gian từ lúc nhận yêu cầu đến kết quả, báo cáo phân vị 95, số mẫu và tỷ lệ lỗi theo tác vụ. Ngưỡng đạt, tải đồng thời và thời gian chờ cần thống nhất trước kiểm thử hiệu năng. |

## 6. Kiểm thử và quyết định còn mở

QC dùng mỗi ca ở mục 3 và mục 5 làm một phép thử riêng, ghi mã yêu cầu, đầu vào, phiên bản dữ liệu, kết quả mong đợi, kết quả thực tế và bằng chứng theo [hướng dẫn đánh giá](../evals/README.md). Với mục 4, kiểm tra thêm từ chối, đổi giá, mất phản hồi và thanh toán thất bại sau khi đặt thành công. Dùng đối tác giả lập để đếm yêu cầu và kiểm tra thứ tự. Ghi riêng kết quả tích hợp khi có môi trường thử của đối tác.

Trước khi chốt phiên bản triển khai, PM, BA và trưởng nhóm kỹ thuật cần thống nhất các quyết định trong [BRD](BRD.md), quy tắc làm tròn và quy đổi tiền, múi giờ tính hạn hủy, cơ chế nhận diện khách, giới hạn thời gian chờ và khả năng tra cứu giao dịch của đối tác. Các phép thử trên hiện **chưa chạy**.
