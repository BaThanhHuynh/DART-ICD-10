# LUẬT WP6 VÀ WP7: NGUỒN CA, ĐẠO ĐỨC, PILOT

> Cập nhật: 26/12/2026. HD05 = hướng dẫn của thầy 05/11/2026; HD31 = 31/07/2026. Số trong ngoặc là mục của HD05.
> Đọc cùng `rules/LUAT_CHUNG.md` và `rules/DUNG_AI.md`.

## 1. Nguồn ca và đạo đức (4.1, 4.2)

- Ca pilot là **ca giả định do bác sĩ biên soạn**. Không chép bệnh án, không dựng theo một bệnh nhân cụ thể.
- Mỗi ca có đủ: `case_id`, `source_type`, `author_id`, `specialty`, `version`, `narrative`, `inclusion_reason`, `is_synthetic`,
  `provenance`, `license_or_permission`, `QC_status`, `created_on`.
- Người viết ca nên khác người gán ca đó. Không đủ người thì ghi `author_is_annotator = true` và phân tích riêng khi bỏ các ca này.
- Đã có bác sĩ gán mà sửa lời ca thì thành phiên bản ca mới, không viết đè.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» khi chưa có văn bản. Nộp hồ sơ chưa phải là được duyệt.

## 2. Bảy điều kiện mở pilot (4.3)

Thiếu một điều kiện thì ghi NO-GO / pending, không tự làm.

1. Văn bản đạo đức / cho phép, đúng phiên bản protocol.
2. Rõ đơn vị chủ trì, người chịu trách nhiệm, nơi lưu, thời hạn lưu, cách xử lý dữ liệu.
3. 100 ca có nguồn và quyền dùng rõ, qua kiểm kỹ thuật, bảo mật và bác sĩ duyệt; danh sách khoá.
4. Sổ 15 mã và hướng dẫn đã duyệt; phiếu thử đạt; bất đồng nghiêm trọng ở WP5 đã xử lý.
5. D01–D03, ADJ01 và nhóm mở rộng (nếu có) có giấy đồng ý; phân vai và làm mù rõ.
6. Kế hoạch phân tích, ngưỡng, script, kế hoạch gán lại 20 ca và phân xử đã khoá, đã thử trên dữ liệu giả.
7. Biên bản GO do thầy hoặc người phụ trách nghiên cứu chấp thuận.

Trong pilot còn các việc cấm ở `docs/knowledge/luat_pilot.md`.
