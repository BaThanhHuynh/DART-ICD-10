# WP2 — Tiếp nhận phiếu kiểm lại 69 bài

Nguồn: tệp Excel Trí Tâm gửi ngày29/09, tên gốc và SHA-256 trong biên nhận. Đây là ghi chú kỹ thuật nhập dữ liệu, không phải báo cáo tuần của Trí Tâm.

Đủ69mã theo mẫu cũ, các trường nguồn không đổi. Đã chép nguyên văn bốn cột human_* vào auditv0.7; tên người đọc giữ đúng “Tam”, ngày2026-09-29. Không sửa hoặc diễn đạt lại lý do. Bản Excel nộp lưu nguyên byte ở du_lieu, không ghi đè bản làm việc.

- Tổng:66pass,1reinstate(WP2-334),2uncertain(WP2-290,WP2-552).
- Mẫu ngẫu nhiên48:48pass,0reinstate,0uncertain. Với0/48, cận trên khoảng tin cậy nhị thức chính xác Clopper–Pearson hai phía95% là7,40%; cận trên một phía95% là6,05%. Vì vậy chưa loại trừ tỷ lệ loại sai5%.
- Nhóm chủ đích21:18pass,1reinstate,2uncertain. Không cộng nhóm này vào tỷ lệ đại diện của mẫu48. Tỷ lệ reinstate quan sát1/21; hai uncertain chưa phải pass.
- Chưa chạm ngưỡng hành động4reinstate. Không suy điều đó thành đã nghiệm thu toàn bộ475bài bị AI loại.
- Phần sửa lý do AI ở334/552 chép lại chính lời người đọc về lỗi cũ vào cột riêng; không tạo nhận xét quyết định mới.

Sản phẩm: ../du_lieu/20260929_WP2_EXCLUSION_AUDIT_v0.7.csv và ../du_lieu/20260929_WP2_AUDIT_IMPORT_RECEIPT_v0.1.json. Phiếu screeningv0.12 và PRISMA chưa đồng bộ đợt audit này: cần phiên bản tiếp theo. Reinstate là đưa lại vào sàng lọc, không tự coi là included cuối hoặc bài đã đọc toàn văn. Hai uncertain cần người đọc/Hiền xử lý tiếp.
