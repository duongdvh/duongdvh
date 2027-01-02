# Đề xuất áp dụng dev-kit cho profile

PR này giữ nguyên README.md, README.en.md, PROFILE_README_SOURCE.md, LICENSE và workflow đồng bộ README hiện có.

## Activity

Chưa thêm activity.yml hoặc bật ngoại lệ push trực tiếp. GitHub cho thấy main không được đánh dấu protected và danh sách rulesets trả về rỗng, nhưng quyền kết nối hiện tại không cho đọc chi tiết branch protection hoặc cấu hình quyền Actions. Workflow sync-profile-readmes.yml hiện có cũng push README được sinh lên main. Cần chủ sở hữu xác nhận các quy tắc và quyền trước khi quyết định ngoại lệ cho activity.yml; không tắt bảo vệ nhánh.

## Thông báo

Telegram workflow chỉ được đề xuất trong PR; các secrets TELEGRAM_BOT_TOKEN và TELEGRAM_CHAT_ID cần được cấu hình an toàn trên GitHub. Không xác nhận đã tồn tại secrets. Chưa kiểm tra hoặc cấu hình Discord webhook do thiếu biến môi trường và quyền quản lý webhook; không tạo webhook trùng khi chưa kiểm tra.

## Kiểm tra sau khi merge và cấu hình

- [ ] Kiểm tra Telegram thực tế cho push, PR, issue và comment; PR fork thiếu secrets được bỏ qua.
- [ ] Xác minh webhook Discord hiện có, bổ sung sự kiện cần thiết và kiểm tra tin nhận được.
- [ ] Sau khi quyết định về Activity, kiểm tra bot cập nhật ACTIVITY.md và quyền push nhánh mặc định.
- [ ] Giữ README và nguồn sinh đồng bộ theo CONTRIBUTING.md.
