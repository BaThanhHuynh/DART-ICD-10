# Kiểm nguồn gốc phiếu WP2 trước sửa tuần 04

Ngày 05/10/2026. Phần chuẩn bị kỹ thuật việc 4.4; AI hỗ trợ kiểm dữ liệu.
Nhánh tritam/week04-wp2-provenance tạo từ main 8df0e62.

## Đã kiểm

Script: `../du_lieu/20261005_WP2_check_provenance_v1.0.py`.
Đầu vào giữ nguyên: screening v0.13 và audit v0.7 ngày 29/09.

- 670 mã screening và 69 mã audit duy nhất.
- 27 dòng có phản hồi giữ/loại/chưa chắc trong bộ 30.
- 14 dòng human_reported_decision không khớp ý nghĩa phản hồi thô.
- Toàn bộ 69 dòng có bản ghi pre_v013 đúng mã và đủ bảy trường để phục hồi.
- Script chỉ đọc nguồn, xuất chẩn đoán ra đường dẫn mới; không điền quyết định,
  human_* hoặc verified_by, không viết lại CSV.

Lệnh kiểm từ gốc repo, dùng đường dẫn kết quả chưa tồn tại:

```powershell
python BaoCao/TriTam/du_lieu/20261005_WP2_check_provenance_v1.0.py --output WP2_provenance_check.json
```

Kết quả chạy thực tế:

```text
670 rows; 69 prior records recoverable; 14 raw-response mismatches; source CSVs unchanged.
```

## Chưa hoàn tất việc 4.4

Ngày 05/10 Trí Tâm xác nhận bộ 69 lý do do Claude tóm tắt và không chỉnh sửa.
Do đó không chỉ đổi tên người kiểm Tam thành TriTam rồi coi đã đạt yêu cầu tự viết.
Cần giữ nguồn gốc này khi sửa các cột mang chữ human và báo rõ phạm vi chưa xác minh.

Chờ Trí Tâm tự ghi quyết định/lý do cho 334, 290, 552; riêng 334 trích nguyên văn
abstract và nêu tiêu chí (b). AI không đưa ra quyết định hoặc viết câu lý do thay.
Đối chiếu lý do AI cũ với phản hồi mới sẽ giữ nguyên lời nguồn, không tạo lý do người đọc.

Chưa phát hành screening v0.14, audit v0.8, PRISMA v0.12 hoặc protocol v1.4:
đợi đủ đầu vào để chỉ tạo một bản mỗi loại trong tuần. Chưa đổi số PRISMA,
chưa đưa 334 vào ma trận, không nâng of-record và không đóng DEV017.
Gói này là kiểm kỹ thuật chuẩn bị, không phải nghiệm thu hoàn thành việc 4.4.


## Cập nhật ngày 19/10/2026 — việc 6.1

Đoạn “chưa phát hành” ở trên là trạng thái lúc kiểm ban đầu, không còn là trạng thái hiện hành. Screening v0.14, audit v0.8, PRISMA v0.12 và protocol v1.4 đã được phát hành; bằng chứng và phạm vi sửa tại [CORRECTION_REVIEW v1.0](20261005_WP2_CORRECTION_REVIEW_v1.0.md). Các bản này đã vào main. Cập nhật này không xóa hạn chế nguồn gốc Claude hoặc tự đóng DEV-017. Xem [nhật ký tuần 06](20261019_NHAT_KY_GUI_TUAN06_v1.0.md).
