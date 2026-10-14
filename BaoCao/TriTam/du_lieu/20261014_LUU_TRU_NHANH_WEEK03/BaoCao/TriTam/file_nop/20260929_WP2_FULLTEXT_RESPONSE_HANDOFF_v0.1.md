# WP2 — Nhận phản hồi sáu bài của Trí Tâm

Ngày nhận 29/09/2026; Trí Tâm xác nhận ngày kiểm cả sáu bài là 29/09/2026. Nguồn gồm năm ảnh do người dùng gửi trong chat. AI chép lại câu chữ, chuẩn hóa ngắt dòng và cách biểu diễn công thức; không tự viết thêm Guarantee hoặc kết luận thay người đọc.

- [Ma trận nháp hiện hành v0.6](../du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.6.csv): 24 dòng, 18 dòng cũ giữ nguyên. Sáu mã 261/387/150/394/166/572 có Guarantee, khác biệt, verified_by và verified_on từ phản hồi.
- [Bản chép có ánh xạ mã–ảnh](../du_lieu/20260929_WP2_FULLTEXT_RESPONSE_TriTam_v0.1.json); [ảnh gốc](../du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/01.png) cùng thư mục chứa đủ 01–05.png.
- [Kiểm nhập](../du_lieu/20260929_WP2_FULLTEXT_RESPONSE_VERIFICATION_v0.1.json): 6 phản hồi khớp bản chép, 5 hash ảnh đạt, prior JSON phục hồi đủ nội dung v0.5.
- [Báo cáo tuần nháp cập nhật v0.2](20260929_BAOCAO_TUAN03_TriTam_DRAFT_v0.2.md).

`verified_by` ghi nhận người gửi phản hồi kiểm đọc, không phải người nghiệm thu chứng minh. `human_fulltext_concerns` giữ nguyên các nghi vấn người dùng; chưa kiểm độc lập các phát biểu này. Không diễn giải chúng thành kết luận bài sai. Các cột AI cũ giữ riêng và không đổi; không cập nhật screening, consensus hoặc PRISMA từ lần nhập này.

Phạm vi đọc là các phần phương pháp/định lý được yêu cầu, không khẳng định đã kiểm mọi trang/phụ lục. Bản nguồn của bài Cell Ontology vẫn khóa theo URL `2410.23786v3` và hash PDF trong gói trích xuất; chưa có xác nhận riêng phiên bản người dùng đã mở nên cần đối chiếu trước khi giải quyết khác biệt về DAG. Câu “Bạn cần ghi rõ phiên bản” được lưu như một phần phản hồi, không coi là chứng cứ về phiên bản đã đọc.

Hiền cần rà những điểm còn mở trong cột concerns, đặc biệt điều kiện và fallback của WP2-166, cơ chế UCB/ngưỡng nới của TRIAGE. Với TRIAGE, ghi chú của người đọc nói về phần đã xem; không suy thành toàn bài không có số bệnh nhân. Gói AI trước dẫn Section 4.1/Table 2 cho thông tin calibration. Không tự sửa câu của người đọc bằng suy luận này.

## Bổ sung vào hướng dẫn commit

Giữ thứ tự khôi phục → fulltext → báo cáo trong `20260929_WEEK03_COMMIT_HANDOFF_v0.1.md`. Ở bước fulltext, ngoài bốn tệp gói v0.5, stage thêm:

```powershell
git add -- BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1 BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_RESPONSE_TriTam_v0.1.json BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_RESPONSE_VERIFICATION_v0.1.json BaoCao/TriTam/du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.6.csv BaoCao/TriTam/file_nop/20260929_WP2_FULLTEXT_RESPONSE_HANDOFF_v0.1.md
```

Ở bước báo cáo, stage cả v0.1 và v0.2 để giữ lịch sử; bản dùng để đọc là v0.2:

```powershell
git add -- BaoCao/TriTam/file_nop/20260929_BAOCAO_TUAN03_TriTam_DRAFT_v0.2.md
```

Chưa commit/push, chưa tạo PR hoặc biên nhận gửi. Trí Tâm tự thực hiện; không tự merge.
