# WP2 — Đối soát số lượng, 08/11/2026 (v1.0)

Nguồn trong du_lieu; phiên bản Git: fadd9d53f2505ebf779de6cfc72ec25f1d1596b6. Người lập: Codex hỗ trợ Trí Tâm. Kiểm tra số học và tập mã: PASS. Kiểm độc lập (Minh Hiền) và chốt phiên bản (Bá Thành): PENDING.

| Tệp nguồn | Ngày snapshot | Đại lượng | Số lượng | Giải thích chênh lệch |
|---|---|---|---:|---|
| 20260919_WP2_SCREENING_TriTam_v0.7.csv | 19/09 | Quyết định lịch sử trong 668 dòng | 191 giữ + 477 loại = 668 | 28 quyết định có trước, 640 do AI thực hiện theo ủy quyền; không phải hai người đọc. |
| 20260923_WP2_RECORD_REGISTRY_v0.6.json | 23/09 | Mã trong danh mục v0.6 | 670 | Thêm WP2-669 và WP2-670 từ ACL. Hai mã này chưa tồn tại trong phiếu 19/09; không phải hai ô trống trong phiếu đó. |
| 20261019_WP2_SCREENING_TriTam_v0.16.csv và 20261019_WP2_PRISMA_PARTIAL_v0.14.json | 19/10 | Cột quyết định trong phiếu hiện hành | 11 giữ + 79 loại + 580 trống = 670 | Phiếu tách quyết định người đọc khỏi lịch sử AI. Trống không đồng nghĩa loại. PRISMA vẫn partial. |

Cùng 670 mã ở registry v0.6 và screening v0.16. WP2-669 và WP2-670 đều có nguồn ACL, trạng thái cột decision ngày 19/10 lần lượt: trống, trống. Đưa cả hai vào danh mục đối soát vòng mới; không tự gán giữ/loại.

Đề xuất dùng registry v0.6 làm nguồn 670 mã cho MASTER_REGISTRY v2. Số 670 chưa phải mẫu số sau kiểm trùng, số toàn văn hay số nghiên cứu cuối. Giữ ba snapshot riêng; không cộng chúng hoặc tái sử dụng nhãn cũ làm đầu vào cho người đọc. Chưa phát hành phiếu đọc.
