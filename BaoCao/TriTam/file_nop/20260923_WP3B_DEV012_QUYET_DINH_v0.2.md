# DEV-012 — Cập nhật theo quyết định đã ban hành

Ngày cập nhật 23/09/2026; thay trạng thái còn trình duyệt trong v0.1, không đổi quyết định.
Nguồn: quyết định 3, biên bản Bá Thành ngày 16/09/2026 v1.1; KNOWN_LIMITATIONS mục 11.

Phương án A đã được chọn: giữ kết quả of-record, không sửa generator, không chọn lại gamma.
Hash seed lịch sử thiếu không thể khôi phục từ seed NumPy; nguồn có git_dirty phải báo thật.
Các lượt tương lai phải ghi runtime và PYTHONHASHSEED; không hứa bitwise qua mọi phiên bản.

DEV-018 là sửa riêng cách rút U, không mở lại quyết định về generator.
Gói rà năm kiểm và patch đã có; chưa có chữ ký độc lập nên chưa áp dụng vào production,
chưa chạy lưới randomized bổ sung. Kết quả A/B một ô đã có chỉ là chẩn đoán.
