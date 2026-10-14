# Báo cáo Trí Tâm — 2026-09-29

**BẢN NHÁP CHỜ TRÍ TÂM KIỂM.** AI soạn theo yêu cầu trực tiếp của Trí Tâm ngày 29/09, dựa trên chứng cứ trong repo. Phiếu tuần 03 yêu cầu Tâm tự viết; bản này công khai ngoại lệ về cách soạn, chưa phải báo cáo tự viết hoặc đã ký. Phạm vi chốt số liệu đến 29/09, chưa tuyên bố hoàn tất cả tuần đến hạn 03/10. Hiền/Thành chưa nghiệm thu gói mới.

Bản v0.2 cập nhật sau khi nhận 5 ảnh phản hồi sáu bài và xác nhận ngày đọc từ Trí Tâm. Bản v0.1 giữ nguyên để truy vết.

## 1. Đã làm

- DEV-018: sửa test, kiểm tương thích, áp thay đổi đã duyệt; bắt buộc `dataset_seed` ở ba tầng gọi. Metadata ghi runtime và PYTHONHASHSEED. Các gói ngày 29/09: TEST_REVIEW, APPLY_REVIEW, RUNTIME_VALIDATION, SEED_CONTRACT trong thư mục này.
- Chạy bổ sung APS/RAPS randomized: 12 ô, 200 seed mỗi ô, tổng 4.800 dòng, hiệu chỉnh 150/kiểm 300. Runtime Python 3.13.0, NumPy 2.5.3, PYTHONHASHSEED=0; mã nguồn `e08bdbe06c5ed491e66f5a14e2f8cc615412444b`.
- [Báo cáo chạy bổ sung](20260929_DEV018_SUPPLEMENT_REPORT_v0.1.md), dữ liệu `results/wp3b_dev018_supplementary_20260929/`, [summary](../du_lieu/20260929_DEV018_SUPPLEMENT_SUMMARY_v0.1.json). Kết quả supplementary, không thay of-record.
- WP2: phục hồi phản hồi thô bộ 30: 4 giữ, 12 loại, 11 chưa chắc, 3 đã thấy trước. Kết quả AI cũ lưu riêng; protocol v1.3. Không gọi phê duyệt chung là đọc độc lập.
- Nhập nguyên văn Excel Trí Tâm gửi ngày 29/09: 69 dòng kiểm lại, 66 pass, 1 reinstate (334), 2 uncertain (290/552). Tên người kiểm trong nguồn là `Tam`; ngày kiểm 29/09/2026. Audit v0.7, screening v0.13, tiers v0.2, PRISMA partial v0.11; [bàn giao và liên kết](20260929_WP2_SYNC_HANDOFF_v0.1.md).
- [Khôi phục hồ sơ](20260929_RESTORE_REVIEW_v0.1.md): năm báo cáo, một JSON và DOCX đúng mốc Git được duyệt.
- [Toàn văn](20260929_WP2_FULLTEXT_HANDOFF_v0.1.md): thêm 6 trích xuất AI; đã nhận phản hồi của Trí Tâm cho cả 6 bài, ngày kiểm được xác nhận là 29/09/2026. Ma trận nháp v0.6 có 24 dòng, nhập nội dung từ 5 ảnh, giữ các nghi vấn riêng. Không thêm quyết định sàng lọc.

## 2. Cách kiểm chứng

- Toàn suite ở gói seed contract: `Ran 244 tests`, `OK`; không skip/expected failure trên runtime chuẩn. Nguồn: [log](../du_lieu/20260929_DEV018_SEED_CONTRACT_SUITE_v0.1.txt). Đây là kiểm đã chạy ở gói trước, không tuyên bố chạy lại trong phiên soạn báo cáo.
- Lưới bổ sung được kiểm đủ 12 ô, seed 0–199, cỡ mẫu, hash mã/config/metadata; script tổng hợp từ raw từng ô. Không dùng all_runs.csv để quyết định.
- [Receipt WP2](../du_lieu/20260929_WP2_SYNC_VERIFICATION_v0.1.json): `status: passed`, 670 mã, 69 dòng nhập nguyên văn, 601 dòng ngoài audit không đổi; bản trước phục hồi được từ prior JSON. Đếm cột decision là 10 include/77 exclude/583 trống, không phải số consensus cuối.
- [Receipt khôi phục](../du_lieu/20260929_RESTORE_VERIFICATION_v0.1.json): `PASS: 7/7 exact Git blob matches`.
- [Trích xuất toàn văn](../du_lieu/20260929_WP2_FULLTEXT_EXTRACTION_v0.1.json) ghi URL phiên bản, hash PDF, vị trí định lý/trang. Ma trận v0.6 giữ 18 dòng cũ và ghi phản hồi Trí Tâm ở 6 dòng mới; kiểm cấu trúc không thay thẩm định khoa học. Receipt FULLTEXT_RESPONSE_VERIFICATION_v0.1: 24 dòng, 6 phản hồi, 5 ảnh nguyên byte; các ghi chú AI cũ không đổi.

## 3. Chưa làm được

- Chưa có phản hồi đọc độc lập mới của Hiền cho bộ 30; chưa tính kappa, chưa chốt consensus. Còn 11 uncertain của phản hồi thô; audit 290/552 uncertain, 334 cần sàng lọc lại; 669/670 chưa quyết định.
- Đã nhận ghi chú Guarantee/khác biệt và ngày kiểm của Trí Tâm cho 6 dòng mới; còn các điểm chưa rõ cần Hiền rà. Không coi verified_by là chứng nhận mọi phát biểu đúng hoặc đã được nhóm nghiệm thu. Chưa đạt mục tiêu mở rộng 8 bài; v0.6 là nháp, v0.3 of-record giữ nguyên.
- Scopus/WoS/IEEE/ACM chưa có xuất trực tiếp theo protocol với quyền truy cập UTH được xác nhận. Không dùng lần thử tài khoản HUB làm bằng chứng quyền UTH. Tổng PRISMA cuối chưa chốt; không thay nguồn thiếu bằng số 0.
- Chưa có URL PR/biên nhận gửi hoặc nghiệm thu của Hiền/Thành trong gói này. Push nhánh không tự tạo PR hay biên nhận. Hồ sơ khôi phục, ma trận mới và báo cáo nháp còn chờ Trí Tâm commit.

## 4. Giả định đã dùng

- Dữ liệu và cây là mô phỏng tổng hợp; không phải bệnh nhân hay ICD codebook thật. Không suy thành bằng chứng lâm sàng.
- Giữ target, protocol và gamma đã khóa; khối bổ sung dùng cùng cỡ mẫu xác nhận nhưng không tự thay khối of-record. Không bảo đảm dưới OOD.
- Bảo đảm trong bài nguồn chỉ được trích kèm điều kiện, không chuyển tự động sang DART. Đọc abstract phục vụ sàng lọc, không thay kiểm toàn văn/định lý.
- Giữ dữ liệu lịch sử để truy vết; human/approved cũ không thay lượt audit mới; hai phiếu AI-assisted không chứng minh hai người đọc độc lập.

## 5. Kết quả âm / điều không như mong đợi

- Khối OOD vẫn suy giảm mạnh; ví dụ APS unbalanced_30/ood_cross_chapter có intersection coverage 0.150100, missed expert mass 0.903955 (SUPPLEMENT_REPORT). Không che các ô âm; chưa so ghép cặp khối cũ do DEV-012/runtime.
- Audit mới không còn là 69 pass: có 1 cần đưa lại và 2 chưa chắc. Mẫu ngẫu nhiên 48 có 0 reinstate, nhưng cận trên Clopper–Pearson 95% hai phía là 7,40%, không chứng minh tỷ lệ loại sai dưới 5%. Nhóm chủ đích 21 báo riêng: 18 pass/1 reinstate/2 uncertain.
- Ghi chú AI cũ của 334/552 bị người đọc chỉ ra sai; đã bảo toàn phản hồi sửa và dữ liệu trước, không hợp thức hóa thành đọc độc lập.
- Biên bản khôi phục gọi `894ab6c` là blob; thực tế là commit. Đã ghi khác biệt và khôi phục đúng blob của DOCX, không sửa lịch sử biên bản.

## 6. Đề xuất việc tiếp theo

- Trí Tâm kiểm bản báo cáo nháp này và bản chép từ ảnh; Hiền rà các nghi vấn đã lưu ở 6 bài trước khi chốt nội dung khoa học.
- Commit riêng khôi phục, toàn văn và báo cáo; tạo PR đúng base nhánh nối tiếp, gửi Hiền rà WP2 và Thành rà DEV-018/khôi phục. Không tự merge main.
- Hiền đọc độc lập bộ 30 trước khi trao đổi quyết định; sau đó tính kappa trên 27 dòng chưa thấy trước, giữ uncertain riêng và giải quyết bất đồng có lưu vết.
- Hoàn tất sàng lọc các mã còn mở, bổ sung nguồn trực tiếp khi có quyền UTH, rồi mới chốt PRISMA/ma trận. Chưa tuyên bố tính mới, hơn/kém HNCS về kích thước tập hoặc bảo đảm OOD.
