# Hướng dẫn đóng góp / Contributing

Tài liệu này giữ quy tắc kỹ thuật từng nằm ở cuối hồ sơ, để trang giới thiệu tập trung vào người đọc. Thảo luận qua [Issues](https://github.com/duongdvh/duongdvh/issues) hoặc mở pull request; những gợi ý bên dưới dành cho thay đổi mới.

## Quy tắc đặt tên và commit

Những điểm bên dưới ghi nhận cấu trúc hiện có và đề xuất cách thống nhất cho thay đổi mới; không yêu cầu đổi tên tệp hoặc sửa commit cũ.

### Đặt tên

- `README.md` và `README.en.md` được tạo từ hai khối ngôn ngữ trong `PROFILE_README_SOURCE.md` bằng `scripts/sync-profile-readmes.py`. Giữ nguyên các marker `README:vi:start/end`, `README:en:start/end` và tên file; chỉnh nguồn thay vì chỉ sửa đầu ra.
- Với tệp/thư mục mới, ưu tiên tên mô tả rõ, chữ thường và gạch ngang khi phù hợp với loại dự án; không áp dụng máy móc cho tên framework, file Python hoặc những tên đã có. Đường dẫn phân biệt chữ hoa/thường; khi đổi tên cần sửa mọi tham chiếu.
- Nhánh mới có thể đặt theo mục đích như `feat/mo-ta-ngan` hoặc `fix/mo-ta-ngan`; giữ nguyên nhánh mặc định hiện tại.

### Commit

Lịch sử gần đây chủ yếu dùng thông điệp mô tả trực tiếp bằng tiếng Anh. Với commit mới, dùng câu ngắn bắt đầu bằng động từ, ví dụ `Add image preview`, `Fix mobile layout`, `Update setup guide`. Một số commit cũ có thể khác; không viết lại lịch sử.

- Chỉ đưa một nhóm thay đổi liên quan vào mỗi commit; kiểm tra `git status`, `git diff`, phần đã chọn bằng `git diff --cached` và chạy kiểm tra phù hợp trước khi commit.
- Không commit mật khẩu, token, `.env` thật, dữ liệu riêng tư hoặc file sinh không cần thiết. Khi dùng mã/tài nguyên bên ngoài, kiểm tra giấy phép, giữ thông báo bản quyền và ghi nguồn theo yêu cầu.
- Nếu có đồng tác giả thật sự, chỉ thêm `Co-authored-by: Tên <email>` khi thông tin chính xác và được đồng ý; không sửa tác giả hay viết lại lịch sử đã chia sẻ.
- Trên GitHub dùng **Commit changes…**; trên máy có thể chọn tệp bằng `git add <đường-dẫn>`, xem `git diff --cached`, rồi dùng `git commit -m "Mô tả thay đổi"`. Đẩy lên nhánh đã chọn và tạo pull request khi cần xem lại.

---

## Naming and commit conventions

These notes describe the current structure and suggest a consistent approach for new changes; existing file names and history are not automatically renamed or rewritten.

### Naming

- `README.md` and `README.en.md` are generated from language blocks in `PROFILE_README_SOURCE.md` by `scripts/sync-profile-readmes.py`. Preserve the `README:vi:start/end` and `README:en:start/end` markers and file names; edit the source rather than only the generated outputs.
- Prefer descriptive names for new files and folders; use lowercase kebab-case where appropriate, without overriding framework conventions or existing Python/module names. Paths are case-sensitive; update references if a rename is necessary.
- New branch names may describe their purpose, e.g. `feat/short-description` or `fix/short-description`; keep the existing default branch.

### Commits

Recent history mainly uses direct English descriptions. Use a concise imperative subject for new commits, e.g. `Add image preview`, `Fix mobile layout`, `Update setup guide`; do not rewrite existing history.

- Keep each commit focused; inspect `git status`, `git diff`, and `git diff --cached`, then run the checks relevant to the change.
- Never commit secrets, real `.env` files, private data, or unnecessary generated files. Check third-party licenses and retain required notices and attribution.
- Add a `Co-authored-by: Name <email>` trailer only for a real consenting co-author; do not rewrite shared history. On GitHub use **Commit changes…**, or stage specific files and use `git commit -m "Describe the change"`.
