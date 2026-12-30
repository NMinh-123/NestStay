# Nguồn tham khảo

- [Đề xuất Phương án 1](<../02_Nội dung đề xuất theo Phương án 1.pdf>) là bản dự thảo ngày 30/12/2026. Xem [đặc tả](../docs/README.md) để tra cứu tiêu chí nghiệm thu.
- [Bản Markdown](proposal-summary.md) trình bày cùng nội dung và ví dụ như bản PDF dự thảo.
- [PDF gốc ngày 29/12/2026](proposal-original.pdf) được lưu nguyên vẹn để đối chiếu.
- [Harness Engineering](https://github.com/lopopolo/harness-engineering/blob/226c8d35fb6ea3ed55467753dba6dea2b5fd5778/ARCHITECTURE.md) là nguồn tham khảo cho cách tổ chức repo.

[Danh mục máy đọc được](sources.json) lưu đường dẫn và mã kiểm tra PDF dự thảo.

## Kiểm tra tài liệu

Chạy `python sources/scripts/validate.py` từ thư mục gốc với Python 3.8 trở lên. Công cụ kiểm tra đích tệp của liên kết Markdown nội tuyến trong tài liệu dự án và SHA-256 của PDF đề xuất. Liên kết web và hành vi trợ lý nằm ngoài phạm vi kiểm tra.
