# WP2 — Bàn giao đồng bộ phản hồi ngày 29/09

Ghi chú kỹ thuật do AI soạn; không thay báo cáo tuần của Trí Tâm.

## Bản đang dùng

- Screening: ../du_lieu/20260929_WP2_SCREENING_TriTam_v0.13.csv — 670 mã.
- Kiểm lại: ../du_lieu/20260929_WP2_EXCLUSION_AUDIT_v0.7.csv — chép nguyên văn 69 dòng từ Excel Trí Tâm gửi.
- Phân tầng: ../du_lieu/20260929_WP2_INCLUDE_TIERS_v0.2.csv — giữ 191 ưu tiên lịch sử, thêm 334/669/670 để theo dõi; chỉ dòng include hiện hành có tier hoạt động, không tạo quyết định mới.
- PRISMA: ../du_lieu/20260929_WP2_PRISMA_PARTIAL_v0.11.json.
- Protocol v1.3 giữ quy tắc; đường dẫn trạng thái hiện hành trong gói này thay các đường dẫn v0.12/v0.10 của lúc chuẩn bị protocol.

## Đã kiểm

670 mã duy nhất. 69 lý do/ngày/tên nhập nguyên văn; 601 dòng còn lại giữ nguyên các trường cũ. Mỗi dòng thay có pre_v013_record_json để khôi phục đầy đủ. Phản hồi đọc thô và kết quả AI cũ không bị xóa. User xác nhận v0.12 chép đúng phản hồi gốc, không có phê duyệt mới cho 11 uncertain.

Cột decision:10 include,77 exclude,583 trống. Audit:66 pass,1 reinstate(334),2 uncertain(290/552). Reinstate không tự trở thành include. Các cột human_reported_* và approved_* trước đó là lịch sử, không dùng thay audit_recheck_* mới; WP2-571 giữ cả phản hồi đọc thô và nguồn audit, không đếm thành hai người đọc.

Biên nhận: ../du_lieu/20260929_WP2_SYNC_VERIFICATION_v0.1.json. Mẫu48 và nhóm chủ đích21 tách riêng; cận trên95% hai phía của0/48 là7,40%, không chứng minh tỷ lệ loại sai dưới5%.

## Còn chờ

Hiền đọc độc lập và phản hồi để tính kappa; hai bên giải quyết uncertain/bất đồng. Chưa có consensus mới, PRISMA cuối hoặc kiểm toàn văn ma trận mới. Hai bài669/670 chưa được quyết định. Không tự ghi đã gửi hoặc nghiệm thu.

Commit/PR phần WP2 trên tritam/week03-wp2-provenance. Nhánh này nối từ nhánh rerun trước; khi tạo PR cần chọn base tương ứng hoặc đợi chuỗi trước được gộp để tránh đưa lại các thay đổi WP3B. Không tự merge. Chỉ đưa hồ sơ trong BaoCao/TriTam vào commit; outputs/tritam-week03 là bản làm việc của người đọc, không thêm cả outputs.
