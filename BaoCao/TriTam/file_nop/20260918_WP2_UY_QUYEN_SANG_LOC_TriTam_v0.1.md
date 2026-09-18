# WP2 — Sàng lọc theo ủy quyền của Trí Tâm

Ngày thực hiện: **18/09/2026**. Trí Tâm giao AI thực hiện phần xem và chốt 640 đề xuất, gồm 16 trường hợp chưa rõ. Hồ sơ ghi **Trí Tâm phụ trách, ủy quyền AI đọc và sàng lọc**; không ghi Trí Tâm đã trực tiếp đọc từng bài hoặc đã thực hiện lượt đọc độc lập.

## Phạm vi và nguồn gốc quyết định

Đây là thay đổi cách thực hiện theo yêu cầu trực tiếp của người dùng, sau protocol v1.1. Bản protocol cũ giữ nguyên để truy vết. Ủy quyền này cho phép điền decision/lý do của lượt AI; không được hiểu là nhóm đã miễn yêu cầu đọc độc lập, kiểm tay, hoặc đã nghiệm thu review.

Nguồn đầu vào là phiếu Trí Tâm v0.6 và các đề xuất có căn cứ tiêu đề/abstract đã chuẩn bị. AI đọc lại abstract của 16 trường hợp uncertain và chốt vòng sàng lọc: 13 giữ để kiểm toàn văn, 3 loại vì ngoài tiêu chí. Bài chỉ rà tiêu đề vẫn ghi title_only; không gọi toàn bộ 640 là đã đọc abstract hoặc toàn văn.

Kết quả đợt mới: **165 include, 475 exclude**. Tổng phiếu 668 mã: **191 include, 477 exclude**, gồm 28 quyết định đã được người dùng chấp thuận trước đó. Include có nghĩa giữ qua vòng tiêu đề/abstract, chưa phải included cuối của systematic review.

## Cách ghi trong phiếu mới

- `reader = AI (delegated by TriTam)` và `screening_actor = AI` ở 640 dòng mới.
- `delegated_by = TriTam`, `delegated_on = 2026-09-18`; `decision_origin` ghi ủy quyền rõ ràng.
- `ai_assist = suggestion`; decision và reason ghi kết quả AI thực hiện.
- `approved_by`, `approved_on`, `read_date` để trống ở dòng mới: không bịa việc người dùng đã đọc/chấp thuận riêng từng bài.
- `review_status = delegated_AI_screening_pending_human_validation`. Người dùng có thể kiểm/sửa lại trước commit; nghiệm thu của nhóm là bước riêng.
- 28 dòng cũ giữ nguyên các trường của v0.6; không sửa phiếu Bá Thành hoặc thêm consensus.

## Xử lý 16 bài trước đây chưa rõ

Giữ sang toàn văn: WP2-226, 278, 321, 358, 365, 388, 402, 403, 464, 478, 510, 649, 653. Các bài có liên hệ conformal sets/intervals, phân phối đa biến, selective/risk hoặc uncertainty của nhãn/nguồn; lý do từng mã ghi rõ điểm còn phải kiểm. Giữ thận trọng tránh loại sớm, không xác nhận claim guarantee trong abstract.

Loại WP2-571: artifact minh bạch/provenance cho clinical NLP/ICD, chưa có bất đồng chuyên gia hoặc set/CRC target. Loại WP2-658: điều chỉnh ngưỡng classifier và ROC cho sinh báo cáo, không mô tả set calibration/CRC/expert disagreement. Loại WP2-664: chẩn đoán fixed thresholds và khuyến nghị CP, không trình bày phương pháp/kết quả CP thực hiện. Không loại do kết quả âm.

## Mẫu kiểm loại và bằng chứng

Tập loại đợt mới đổi từ 472 sang 475 mã, nên đã lấy lại mẫu không hoàn lại ceil(10%) = 48 theo seed 20260919. Hai bài loại lịch sử không thuộc đợt mới này. Mẫu v0.3 kế thừa 43 ghi chú rà AI có abstract trùng khớp; năm dòng khác chưa có ghi chú rà lần hai. Mọi cột human_* còn trống. Mẫu này chưa chứng minh đã kiểm tay; nếu người dùng/nhóm đổi tập loại thì lấy lại mẫu theo quy tắc.

- [Phiếu Trí Tâm v0.7](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.7.csv).
- [Nhật ký 640 quyết định, lý do và nguồn](../du_lieu/20260918_WP2_DELEGATED_SCREENING_v0.1.json).
- [Mẫu kiểm loại v0.3](../du_lieu/20260918_WP2_EXCLUSION_AUDIT_v0.3.csv).
- [Kiểm chứng](../du_lieu/20260918_WP2_DELEGATION_VERIFICATION_v0.1.json): passed; giữ 28 dòng cũ và các CSV trước, không bịa lượt đọc người.

Phiếu mù 30 title/abstract v0.2 giữ nguyên, chưa gửi/nhận kết quả. Người dùng tự kiểm và commit; việc sàng lọc được ủy quyền đã thực hiện, các yêu cầu đọc độc lập và kiểm tay của nhóm vẫn chưa hoàn thành.
