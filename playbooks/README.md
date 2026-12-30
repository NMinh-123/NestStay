# Quy trình làm việc

Khi bổ sung hoặc sửa hành vi của trợ lý, làm theo [quy trình phát triển một yêu cầu](feature.md).

## Rà soát repo

1. Xem `git status --short` và kiểm tra cả tệp mới chưa được Git theo dõi.
2. Lần theo mã US từ [mục lục](../docs/README.md) đến đặc tả, nguồn và tình huống đánh giá nếu có.
3. Chạy `python sources/scripts/validate.py` tại thư mục gốc.
4. Ghi lại lỗi kèm đường dẫn, ảnh hưởng tới người dùng và cách kiểm tra lại. Phân biệt lỗi tài liệu với lỗi hành vi ứng dụng.
