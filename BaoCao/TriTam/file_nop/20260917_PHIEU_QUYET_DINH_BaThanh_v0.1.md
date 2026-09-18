# Các quyết định trình Bá Thành — bản chưa ký

Chuẩn bị ngày 17/09/2026 từ phân tích đã có. Trí Tâm/AI chỉ soạn hồ sơ; chưa ghi nhận quyết định của Bá Thành, chưa gửi.

| Vấn đề | Nội dung cụ thể để quyết | Nguồn |
|---|---|---|
| DEV-012 | Chọn A: giữ of-record và ghi ngoại lệ; hoặc B: sửa thứ tự RNG/số học, validation gamma mới rồi confirmatory mới | [So sánh A/B và khuyến nghị](20260918_WP3B_DEV012_QUYET_DINH_v0.1.md) |
| Randomized U | Có duyệt chuyển sang U theo dataset seed không; phạm vi áp dụng và phối hợp với DEV-012 để tránh chạy lại hai lần | [Đề xuất deviation](20260918_WP3B_DE_XUAT_DEVIATION_U_v0.1.md), [bằng chứng A/B](20260918_WP3B_BASELINE_REPORT_v1.1.md) |
| DEV-006/008, DOCX | Chốt dòng/cột governance theo đề xuất, giữ impact đã duyệt; chấp nhận giải thích thay đổi DOCX hay yêu cầu xử lý khác | [Audit và đề xuất](20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md) |
| F-01 | Áp dụng ba tầng so đã được Hiền xác nhận 15/09; không đồng nhất đồng thuận phương pháp với bytewise equality | [Protocol v1.1](20260918_F01_COMPARISON_PROTOCOL_v1.1.md) |
| WP2 | Ghi nhận đính chính AI-assisted, bố trí lượt đọc mù và giải quyết 16 trường hợp phạm vi | [Gói duyệt](20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md) |

## Biên bản quyết định để trống

- DEV-012 — chọn A/B: __________
- U — đồng ý/không đồng ý/yêu cầu bổ sung, phạm vi: __________
- Governance — dòng/cột được duyệt và điều kiện: __________
- DOCX — chấp thuận giải thích hoặc hướng xử lý: __________
- WP2 — người đọc/điều kiện và phạm vi cần chốt: __________
- Người quyết định, ngày, bằng chứng phê duyệt: __________

Không diễn giải việc Trí Tâm duyệt các đề xuất WP2 là Bá Thành đã chọn A/B hoặc cho sửa production. Hiện giữ generator, gamma, hai lưới và CSV governance nguyên trạng. Phần tiếp theo chỉ thực hiện đúng phạm vi được quyết.
