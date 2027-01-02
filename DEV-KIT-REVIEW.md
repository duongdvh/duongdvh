# Đề xuất áp dụng dev-kit cho profile

PR này giữ nguyên README.md, README.en.md, PROFILE_README_SOURCE.md, LICENSE và workflow đồng bộ README hiện có.

## Activity

Theo quyết định của chủ sở hữu, không thêm activity.yml cho repo profile. Workflow sync-profile-readmes.yml hiện có vẫn hoạt động như trước và được giữ nguyên; không mở rộng ngoại lệ push trực tiếp.

## Thông báo

Telegram workflow chỉ được đề xuất trong PR; các secrets TELEGRAM_BOT_TOKEN và TELEGRAM_CHAT_ID cần được cấu hình an toàn trên GitHub. Không xác nhận đã tồn tại secrets. Chưa kiểm tra hoặc cấu hình Discord webhook do thiếu biến môi trường và quyền quản lý webhook; không tạo webhook trùng khi chưa kiểm tra.

## Kiểm tra sau khi merge và cấu hình

- [ ] Kiểm tra Telegram thực tế cho push, PR, issue và comment; PR fork thiếu secrets được bỏ qua.
- [ ] Xác minh webhook Discord hiện có, bổ sung sự kiện cần thiết và kiểm tra tin nhận được.
- [ ] Giữ README và nguồn sinh đồng bộ theo CONTRIBUTING.md.
