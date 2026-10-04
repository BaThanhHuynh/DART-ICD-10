# Khôi phục hồ sơ — 29/09/2026

Thực hiện việc 3.8 phiếu tuần 03 và QĐ10 biên bản Bá Thành v1.5. Ghi chú kỹ thuật do AI soạn.

Đã khôi phục nguyên byte từ commit `649b850`: năm báo cáo ngày 09/09, 10/09, 12/09 và hai bản tuần 01 v1.0/v1.1 ngày 19/09; cùng `20260918_WP2_DELEGATED_AUTHOR_INPUT_v0.1.json`. Đây là chứng cứ lịch sử, không phải kết quả sàng lọc hiện hành.

DOCX `docs/document/DART_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx` được trả về bản trong commit `894ab6c`, blob `15d5ea99c64628df68165522d8e4bd0974281433`. Biên bản gọi `894ab6c` là blob và nói tệp bị xóa; kiểm Git cho thấy đó là commit, và DOCX vẫn hiện diện trước khôi phục với blob `2b9554ff86955b261cffa128df93d563bc4e9f3e`. Phục hồi nội dung đúng mốc được duyệt; không sửa biên bản để che khác biệt mô tả.

Kiểm chứng: **PASS: 7/7 exact Git blob matches**. [Biên nhận từng tệp, kích thước, SHA-256 trước/sau](../du_lieu/20260929_RESTORE_VERIFICATION_v0.1.json).

Không chỉnh nội dung hay bố cục DOCX bằng trình soạn thảo; chỉ khôi phục binary và kiểm byte. Không suy lời kể “chỉ mở đọc” thành bằng chứng cố ý hoặc vô ý lưu. Không sửa MANIFEST/governance; không xóa chứng cứ cleanup cũ.

Nhánh đề nghị: `tritam/week03-restore-records`, base `tritam/week03-wp2-provenance` nếu chưa merge. Chưa commit, chưa tạo PR, chưa gửi và chưa nghiệm thu tại thời điểm viết.
