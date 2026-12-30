# Cấu trúc NestStay

Repo đang ở giai đoạn đặc tả sản phẩm. Cách phân chia tài liệu dựa trên [Harness Engineering của Ryan Lopopolo](https://github.com/lopopolo/harness-engineering/tree/226c8d35fb6ea3ed55467753dba6dea2b5fd5778).

| Vị trí | Nội dung |
| --- | --- |
| [README.md](README.md) | Mục tiêu và hành trình của khách |
| [AGENTS.md](AGENTS.md) | Hướng dẫn cho trợ lý lập trình, được [CLAUDE.md](CLAUDE.md) tham chiếu |
| [docs/](docs/README.md) | Yêu cầu theo mã US và tiêu chí nghiệm thu đề xuất |
| [playbooks/](playbooks/README.md) | Các bước thực hiện và rà soát thay đổi |
| [evals/](evals/README.md) | Đầu vào giả lập, kết quả mong đợi và cách chấm |
| [sources/](sources/README.md) | Xuất xứ tài liệu và công cụ kiểm tra |

Khi có hình minh họa, đặt ảnh trong `assets/`, dùng đường dẫn tương đối và ghi nguồn nếu ảnh do bên khác cung cấp.

Ví dụ, khi thay đổi cách cộng phụ phí, cập nhật [US 2.1](docs/comparison/README.md), sau đó đối chiếu với [tình huống so sánh giá](evals/README.md). Chỉ sửa phần giới thiệu nếu thay đổi ảnh hưởng đến những gì khách có thể làm.
