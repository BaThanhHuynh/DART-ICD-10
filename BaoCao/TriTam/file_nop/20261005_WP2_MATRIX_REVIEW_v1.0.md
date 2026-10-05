# Báo cáo chuẩn bị ma trận WP2 — 05/10/2026

Việc 4.5, nhánh `tritam/week04-wp2-matrix` từ main `8df0e62`. AI chuẩn bị bảng và nguồn; phần người đọc tự kiểm chưa hoàn tất. Hiền duyệt PR, không tự merge.

## 1. Đã làm

Tạo [ma trận nháp v0.7](../du_lieu/20261005_WP2_NOVELTY_MATRIX_DRAFT_v0.7.csv) có 25 dòng: giữ nguyên 18 dòng lịch sử và sáu trích xuất AI của v0.5, thêm WP2-334 theo quyết định giữ mà Trí Tâm cung cấp ở nhánh 4.4 commit `4baf320`. Tham chiếu phụ thuộc ghi trong dòng 334; không merge nhánh 4.4 vào nhánh này.

Sáu bài bổ sung và 334 có `Guarantee = chưa xác minh`. Đây là nhãn thiếu xác minh do AI đặt để không để ô mơ hồ; không phải Guarantee do người đọc tự viết. `verified_by`, `verified_on` giữ trống 25/25. Không nhập nội dung năm ảnh Claude vào các cột của người đọc. Thêm cột trống `comparison_166_014_by_reader` để Trí Tâm tự ghi đối chiếu.

Nguồn và vị trí gợi ý kế thừa trích xuất ngày 29/09, chưa phải bằng chứng người đọc đã mở:

| Mã | Nguồn đúng phiên bản | Vị trí gợi ý — trang PDF từ 1 |
| --- | --- | --- |
| 261 | [FavMac v3](https://arxiv.org/pdf/2302.00839v3) | tr.5, Theorems 4.5–4.6; chứng minh tr.13–14 |
| 387 | [Tree-based multilabel v1](https://arxiv.org/pdf/2404.19472v1) | tr.11–12, Section 4; tự kiểm cách đánh số định lý/mệnh đề |
| 150 | [Cell-type graph v3](https://arxiv.org/pdf/2410.23786v3) | tr.4–6, Sections 2.2–2.3, equations 2–3 |
| 394 | [Multi-Scale v1](https://arxiv.org/pdf/2502.05565v1) | tr.4–5, Theorem 1 |
| 166 | [Non-Monotone v2](https://arxiv.org/pdf/2604.01502v2) | tr.7–8, Theorem 1; Appendix B.1 từ tr.24 |
| 572 | [TRIAGE v1](https://arxiv.org/pdf/2608.14321v1) | tr.11–12, Section 3.3.2, Figure 4; không tự suy có định lý |
| 334 | [DOI nhà xuất bản](https://doi.org/10.1021/acs.analchem.0c00199), [PubMed](https://pubmed.ncbi.nlm.nih.gov/32091197/) | Chưa có toàn văn để chỉ trang; DOI là đường dẫn nguồn, không chứng nhận PDF đã truy cập |

## 2. Cách kiểm chứng

[Biên nhận](../du_lieu/20261005_WP2_MATRIX_CHECK_v1.0.json) ghi hash LF-only của ma trận và hash sáu PDF cục bộ. Kết quả: 25 mã duy nhất; 18 dòng cũ khớp mọi trường; sáu dòng AI giữ nguyên mọi trường nguồn, chỉ bổ sung nhãn thiếu xác minh và ghi chú; sáu SHA-256 PDF khớp bản trích xuất 29/09; không thêm xác nhận người đọc. Không chạy lại lưới mô phỏng.

## 3. Chưa làm được

Trí Tâm chưa tự nhập Guarantee kèm định lý/mệnh đề, trang, giả định và tên xác minh cho sáu bài mới. Chưa có đối chiếu 166–014 bằng lời người đọc. Ngày 05/10, truy cập trang ACS của 334 trả HTTP 403; mới đối chiếu được metadata/abstract PubMed. Không khẳng định bài không có định lý hoặc không có toàn văn ở nơi khác.

Để tiếp tục: mở nguồn theo bảng, tự viết `Guarantee`, `Khác gì DART-ICD`, `verified_by`, `verified_on`. Nếu chưa xác minh, ghi rõ điểm thiếu; không ký tên như đã kiểm. Với 166, đối chiếu [014 v1](https://arxiv.org/pdf/2602.20151v1): phát biểu, giả định, đại lượng rủi ro và vị trí nguồn, không chỉ so tên bài. Với 334 cần toàn văn trước khi ghi Guarantee. Việc 4.5 chưa đóng.

## 4. Giả định đã dùng

Quyết định giữ 334 được lấy từ phản hồi cụ thể của Trí Tâm ở commit 4.4, không phải AI tự sàng lọc. Quyết định đọc abstract không thay xác minh toàn văn. Dùng đúng sáu phiên bản PDF đã có; hash khớp không đồng nghĩa chứng minh khoa học đã được nghiệm thu. Ma trận v0.3 vẫn of-record.

## 5. Kết quả âm / điều không như mong đợi

Năm ảnh trước đây do Claude soạn theo khai báo của Trí Tâm, không đủ để đưa tên người đọc vào `verified_by`. Vì vậy không lấy v0.6 ở nhánh week03-report làm ma trận đã xác minh. Với 334, abstract không đủ chứng minh diễn giải “từng node” hoặc guarantee hữu hạn mẫu. Dòng 014 lịch sử có chữ “Giữ (b): mở rộng CRC”; protocol định nghĩa CRC ở (c), nên người đọc cần kiểm lại khi đối chiếu; lần này giữ nguyên dòng cũ để không tự viết lại quyết định/lý do người đọc.

## 6. Đề xuất việc tiếp theo

Trí Tâm tự điền bảy dòng còn thiếu, gồm 334 nếu chưa lấy được toàn văn thì tiếp tục ghi chưa xác minh; Hiền rà phần định lý/trang và đối chiếu 166–014. Commit gói chuẩn bị có thể mở Draft PR riêng, không trình bày như đã đạt bảy lượt đọc. Khi nhận phần tự ghi, cập nhật trong PR theo quy tắc phiên bản nhóm; không phát hành thêm một ma trận khác trong cùng tuần hoặc tự nâng of-record.
