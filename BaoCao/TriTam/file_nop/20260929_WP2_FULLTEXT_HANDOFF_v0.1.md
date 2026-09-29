# WP2 — Sáu trích xuất toàn văn bổ sung

Ngày 29/09/2026. AI trích xuất từ phần phương pháp/lý thuyết của toàn văn; không phải xác nhận người đọc hoặc thẩm định độc lập chứng minh. Không tạo quyết định sàng lọc mới.

[Ma trận nháp v0.5](../du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.5.csv): 24 dòng, 18 dòng cũ giữ nguyên nội dung; 6 dòng mới có ghi chú AI riêng. Bản of-record v0.3 không đổi.

| Mã | Nguồn toàn văn | Vị trí cần kiểm (trang PDF tính từ 1) |
|---|---|---|
| WP2-261 | [FavMac](https://arxiv.org/pdf/2302.00839v3) | tr.5, Theorems 4.5–4.6; chứng minh tr.13–14 |
| WP2-387 | [Tree-based multilabel CP](https://arxiv.org/pdf/2404.19472v1) | tr.11–12, Section 4; Theorem -2 theo số in bản nguồn |
| WP2-150 | [Cell-type graph CRC](https://arxiv.org/pdf/2410.23786v3) | tr.4–6, Sections 2.2–2.3, equations 2–3 |
| WP2-394 | [Multi-Scale CP](https://arxiv.org/pdf/2502.05565v1) | tr.4–5, Theorem 1 và chứng minh union bound |
| WP2-166 | [CRC non-monotone](https://arxiv.org/pdf/2604.01502v2) | tr.7–8, Theorem 1; Appendix B.1 bắt đầu tr.24 |
| WP2-572 | [TRIAGE](https://arxiv.org/pdf/2608.14321v1) | tr.11–12, Section 3.3.2, Figure 4 |

[Ghi chú trích xuất và SHA-256 PDF](../du_lieu/20260929_WP2_FULLTEXT_EXTRACTION_v0.1.json) chứa tóm tắt, điều kiện, giới hạn và so sánh nháp của AI. PDF tải ở thư mục làm việc cục bộ `outputs/tritam-week03/fulltext_20260929/`, không đưa toàn bộ thư mục outputs lên Git. Gói nộp dùng URL phiên bản và mã băm để truy vết.

Trí Tâm cần mở đúng vị trí nguồn, tự điền `Guarantee`, `Khác gì DART-ICD`, `verified_by`, `verified_on` ở sáu dòng mới. Các cột `ai_*` là hỗ trợ, không thay phần tự kiểm. Không coi tên xuất hiện trong báo cáo là chữ ký xác nhận.

Ưu tiên kiểm điều kiện fallback và mức hiệu chỉnh của WP2-166; tính hợp lệ công thức p-value của WP2-387; bảo đảm sau bước nới ngưỡng của WP2-572. Đây là câu hỏi rà chứng minh, không phải kết luận các bài sai. Mục tiêu 6 bản trích xuất AI đã đạt; 6 lượt xác minh của người đọc chưa đạt, mục tiêu mở rộng 8 bài chưa làm.

Không cập nhật decision hoặc PRISMA bằng việc thêm dòng ma trận. WP2-334 vẫn chờ sàng lọc lại; WP2-290/552 chưa chắc; không tự đưa các bài đó vào nhóm include. Hiền vẫn cần đọc độc lập để tính kappa và consensus.
