# WP2 — Search và screening protocol v1.4

Ngày cập nhật: 05/10/2026. Cập nhật sau tìm kiếm theo việc 4.4 của phiếu 04/10; không đăng ký trước hồi tố, không đổi truy vấn hay cutoff 09/09/2026. Kế thừa chuỗi truy vấn, bảy nguồn và tiêu chí tại [v1.1](20260916_WP2_SEARCH_PROTOCOL_v1.1.md). Các phiên bản cũ giữ nguyên.

## 1. Tệp hiện hành

- [Phiếu screening v0.14](../du_lieu/20261005_WP2_SCREENING_TriTam_v0.14.csv): 670 mã, giữ thứ tự registry.
- [Audit v0.8](../du_lieu/20261005_WP2_EXCLUSION_AUDIT_v0.8.csv): 69 mã, gồm 48 mẫu ngẫu nhiên và 21 mã chỉ thuộc nhóm có chủ đích. Một mã thuộc cả mẫu 48 và danh sách cờ 22; không đếm hai lần.
- [PRISMA partial v0.12](../du_lieu/20261005_WP2_PRISMA_PARTIAL_v0.12.json): đếm theo nguồn gốc, chưa phải PRISMA cuối.
- [Biên nhận kiểm dữ liệu](../du_lieu/20261005_WP2_CORRECTION_RECEIPT_v1.0.json) và [báo cáo sửa](20261005_WP2_CORRECTION_REVIEW_v1.0.md).

## 2. Phạm vi giữ nguyên

(a) Partial/set/distribution/credal conformal; (b) hierarchical/structured set prediction, representation complexity; (c) CRC/multi-risk/selective prediction; (d) bất đồng chuyên gia trong medical text/coding/differential diagnosis có thông tin đối sánh. Không bắt buộc miền y khoa cho bài phương pháp. Survey dùng truy tìm tài liệu, không coi là baseline gốc. Không loại chỉ vì chưa lấy được toàn văn hoặc có kết quả âm.

Từ “conformal”, “hierarchical” hoặc miền ứng dụng không tự quyết định giữ/loại. Nhận xét ba bài ngày 05/10 là quyết định của Trí Tâm, không phải AI áp một bộ quy tắc loại mới. Hiền cần rà cách áp tiêu chí cho từng bài, nhất là các trường hợp conformal regression nằm ngoài ma trận chính.

## 3. Phản hồi người đọc và lịch sử AI

Ngày 18/09 có 640 quyết định do AI sàng lọc theo ủy quyền (DEV-017). Không biến ủy quyền, phê duyệt cả gói hoặc hai người đồng ý với cùng nhận xét AI thành hai lượt đọc độc lập.

Với 27 phản hồi thô của bộ 30, `human_reported_decision` và `human_reported_reason` chép đúng `blind_raw_decision`/`blind_raw_reason`; giữ nguyên tiếng Việt, không đưa kết quả AI vào hai cột này. `decision` giữ mã include/exclude; “chưa chắc” để trống. `ai_resolution_after_read` và lý do AI giữ nguyên. Ba bài từng xem báo riêng. Không diễn đạt lại lý do người đọc.

Bảy cột `reader`, `reason`, `read_date`, `review_blinding`, `review_status`, `screening_actor`, `decision_origin` có cột `_truoc_v013` ngay bên cạnh trên cả 69 dòng. Giá trị lấy đúng `pre_v013_record_json`. `legacy_v013_record_json` bảo toàn bản ghi v0.13 của các dòng thay đổi; `legacy_v07_record_json` bảo toàn audit v0.7.

Ngày 05/10, Trí Tâm khai bộ 69 lý do trước đây do Claude tóm tắt và không sửa. Audit v0.8 chuyển lý do cũ sang `claude_reason_20260929` và kết quả đã nộp sang `legacy_submitted_check`. Không coi các lý do này là tự viết. Có 66 dòng chưa có phản hồi tự viết mới; các trường `human_*` của chúng để trống. Trong screening, quyết định lịch sử vẫn được giữ nhưng nguồn là AI và không được tính là đã kiểm tay. WP2-571 còn phản hồi thô riêng trong bộ 30; giữ phản hồi đó ở screening, không dùng nó để chứng nhận lượt audit 29/09.

Ba phản hồi mới tại [phiếu Trí Tâm](../du_lieu/20261005_WP2_PHAN_HOI_3_BAI_TriTam_v1.0.md) và [xác nhận ngày đọc](../du_lieu/20261005_WP2_XAC_NHAN_NGAY_DOC_3_BAI.md): WP2-334 giữ, WP2-290/552 loại. Trí Tâm xác nhận tự viết, đọc và điền ngày 05/10/2026. Người đọc dùng mã `TriTam`; AI chỉ chép nội dung, chuẩn hóa mã quyết định và ngày ISO. Đây là đọc abstract sau tiếp xúc AI, không phải đọc mù/toàn văn. Chưa có nghiệm thu của Hiền.

`ai_reason_original` đặt ngay cạnh `ai_reason_correction` trong audit. Cột sau là lời sửa nguyên văn của người đọc đối với lý do AI cũ, không phải quyết định mới do AI tạo. Cả 290, 334, 552 đều gắn cờ lý do AI cũ sai. Câu trích abstract và liên hệ tiêu chí của người đọc giữ ở cột riêng. Diễn giải WP2-334 về từng node chưa được xác minh bằng toàn văn.

Bốn ghi chú ngắn trong `human_reported_reason` của 011/013/014/015 không phải bản chép nguyên văn nên được giữ trong snapshot lịch sử và bỏ khỏi cột hiện hành. Không thay quyết định, ngày hoặc tuyên bố có lượt đọc mới của bốn bài đó. Mọi cột lịch sử, tên `human_*` cũ trong JSON hoặc `_truoc_v013` chỉ là bằng chứng nguồn, không phải xác nhận hiện hành.

## 4. Kappa và PRISMA

Bộ 30 chỉ có 20 mã đủ điều kiện theo phiếu tuần 04 sau loại trước 002, 010, 020, 128, 177, 137, 572, 261, 394, 166. Danh sách đầy đủ ở PRISMA v0.12. Chỉ tính kappa khi có phản hồi thô của Hiền trước giải quyết bất đồng; báo “chưa chắc” riêng, không ép thành giữ/loại. Kappa hiện là null.

Registry giữ 670 mã. Không tìm kiếm/xuất thêm trong lần sửa này. PubMed/arXiv mỗi nguồn 15 truy vấn; ACL 15 truy vấn trên snapshot metadata chính thức, không phải giao diện tìm kiếm trực tiếp. PubMed/arXiv có 375 lượt kết quả truy vấn; ACL có 6 lượt kết quả, 4 công trình duy nhất và thêm mã 669/670. Không cộng số duy nhất từng nguồn thành số nghiên cứu đã khử trùng chéo nguồn.

Scopus/WoS/IEEE/ACM giữ null. Quyền qua UTH chưa được xác nhận, không kết luận trường không có thuê bao. Không dùng kết quả truy cập của HUB thay cho UTH.

Các số include/exclude/blank chỉ mô tả cột, có cả quyết định lịch sử nguồn AI, không phải tổng nghiên cứu cuối hoặc consensus. Không tiếp tục dùng cận lỗi 0/48 từ audit cũ như kết quả kiểm tay đã xác minh sau khai báo nguồn Claude. Cận này trong PRISMA mới là null; các nguồn cũ vẫn giữ nguyên để truy vết.

## 5. Ma trận và trạng thái nghiệm thu

Tầng ưu tiên 191 bài cũ vẫn là phân tầng AI lịch sử, chưa tính lại và không phải tập included cuối. WP2-334 đã có quyết định giữ ở screening nhưng còn chờ toàn văn/trích xuất cho việc 4.5. Không tự điền Guarantee hoặc verified_by. Ma trận v0.3 vẫn of-record; cập nhật nháp ma trận thuộc PR riêng.

Gói này hoàn tất sửa cấu trúc và nhập ba phản hồi mới. Việc 4.4 chưa đóng: 66 lý do tự viết của lượt audit chưa có và Hiền chưa duyệt. Nếu nhóm điều chỉnh yêu cầu lượt audit, phải lưu quyết định điều chỉnh rõ ràng trước khi thay trạng thái, không suy từ phê duyệt chung.
