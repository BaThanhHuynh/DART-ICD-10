# Các bản WP2 và WP3 được thay thế trong báo cáo tuần 07

Ngày đối chiếu 13/11/2026. Các cặp dưới đây xác định phiên bản dùng cho báo cáo nộp ngày 09/11.

| Bản ngày 08/11 | Bản thay thế ngày 09/11 | Lý do |
|---|---|---|
| [20261108_WP2_MASTER_REGISTRY_v2.csv](../du_lieu/20261108_WP2_MASTER_REGISTRY_v2.csv) | [20261109_WP2_MASTER_REGISTRY_v2.csv](../du_lieu/20261109_WP2_MASTER_REGISTRY_v2.csv) | Bản 09/11 có 13 cột và 670 mã, là bản v2 dùng trong báo cáo 7.2. Bản v2.1 có thêm đợt IEEE. |
| [20261108_WP2_COUNT_RECONCILIATION_v1.0.md](20261108_WP2_COUNT_RECONCILIATION_v1.0.md) | [20261109_WP2_COUNT_RECONCILIATION_v1.0.csv](20261109_WP2_COUNT_RECONCILIATION_v1.0.csv) | Bản đối soát hiện hành là 20261109_WP2_COUNT_RECONCILIATION_v1.0.csv. Đề xuất lấy registry v0.6 trong bản .md đã hết hiệu lực. Đề xuất dùng registry v2 đang chờ Bá Thành chốt. |
| [20261108_WP2_SCREENING_GUIDELINE_v2.md](20261108_WP2_SCREENING_GUIDELINE_v2.md) | [20261109_WP2_SCREENING_GUIDELINE_v2.0.md](20261109_WP2_SCREENING_GUIDELINE_v2.0.md) | Bản 09/11 dùng ví dụ từ bộ 30 bài và giữ ba câu hỏi quy tắc chờ Bá Thành quyết. |
| [20261108_DECISION_WP3_v2.md](20261108_DECISION_WP3_v2.md) | [20261109_DECISION_WP3_v2.0.md](20261109_DECISION_WP3_v2.0.md) | Bản 09/11 dùng bảng đối chiếu bảy chỉ số và có tài liệu tái lập D06 đi kèm. |

Gói sao lưu ngày 08/11 (historical_blobs.zip và manifest.json) tiếp tục lưu bằng chứng gốc. Tệp MASTER_REGISTRY_TRACE ngày 08/11 ghi nguồn gốc của bản registry cùng ngày.

Đã kiểm sau commit 20b7115: SHA-256 của nội dung Git lưu cho [20261109_WP3B_BASELINE_REPORT_v1.6.md](20261109_WP3B_BASELINE_REPORT_v1.6.md) là `430508a5a2dd00d00039d6eff7bbc29eab718f1d331a7909f4c9c25fbe7ee121`, khớp trường new_sha256 trong [20261109_WP3B_V1_6_CHECK_v1.0.json](../du_lieu/20261109_WP3B_V1_6_CHECK_v1.0.json).

Đã lập bảng thay thế bốn cặp tệp · Kiểm tra tám đường dẫn trong Git và tính SHA-256 trên byte của báo cáo đã commit · PASS.
