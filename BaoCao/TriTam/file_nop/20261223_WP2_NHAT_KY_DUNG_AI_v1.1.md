# Nhật ký dùng AI WP2 v1.1

| Ngày | Công cụ và phiên bản | Đầu vào | AI trả ra gì | Kết quả được dùng vào đâu |
|---|---|---|---|---|
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Hướng dẫn v1.8, QĐ33–QĐ38 và đường dẫn các tệp làm việc. | Xác định lệnh nhóm, vị trí bản gốc ngoài repo và tệp đã khóa. | Chuẩn bị đối chiếu nguồn cho nhiệm vụ 1 và tạo bảng trống cho nhiệm vụ 2. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Hai đường dẫn phiếu A ngày 18/12 và script `20261222_WP2_so_cot_phieu_v1.0.py`. | Chạy lệnh so cột. Hai mã SHA-256 khớp nhật ký v1.0. Kết quả `reader_id: 50`, `prior_exposure: 50`, 12 cột còn lại đều 0. | Kiểm tra cấu trúc 50 dòng, 14 cột. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Lệnh đã chạy, đầu ra so cột và xác nhận của Trí Tâm về giờ đọc. | Chép lệnh, đầu ra nguyên văn và cụm «không nhớ» theo xác nhận của Trí Tâm vào tệp Markdown. | Lưu kết quả so cột phiếu A và thông tin giờ đọc ngày 18/12. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Lệnh `tao` của nhóm với R_A, registry v2.2, danh sách B1 và đường dẫn nguồn AI v0.16. | Script nhóm tạo bảng tiếp xúc trống gồm 669 bài sau khi trừ 50 bài B1, có 621 dòng `ai_trong_repo = co`. | Tạo mẫu để Trí Tâm tự khai. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Lệnh `dem` của nhóm, bảng R_A mới tạo, registry v2.2 và danh sách B1. | `DEM: FAIL (1 loi)` do 669 ô `da_thay_ai` còn trống. | Kiểm tra trạng thái ban đầu trước khi Trí Tâm tự điền. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Đầu ra kỹ thuật, tên tệp, lịch sử thao tác và mẫu năm cột của nhật ký v1.0. | Lập nhật ký v1.1, kiểm tra định dạng, đối chiếu SHA-256 và kiểm tra phạm vi tệp nộp. | Lưu dấu vết hỗ trợ kỹ thuật cho hai nhiệm vụ. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Bảng R_A do Trí Tâm gửi từ Downloads, mẫu trống, registry v2.2 và danh sách B1. | Chạy `dem` và đối chiếu cấu trúc. Cột A–E khớp mẫu, 669 dòng có khai báo. `DEM: FAIL (1 loi)` do 218 dòng thiếu `ghi_chu` khi `ai_trong_repo = co` và `da_thay_ai = khong`. | Báo lỗi để Trí Tâm tự kiểm tra. Bản đã kiểm có SHA-256 `e51e528d28ce92dd940dea3717478190c55efe91b2c3c5150d461167fb5ebf0c`. Chưa khóa. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Lệnh và đầu ra kiểm bảng R_A, mã commit nhiệm vụ 1. | Chép nguyên lệnh và đầu ra vào bản nháp tin báo lỗi, cập nhật nhật ký kỹ thuật. | Chuẩn bị thông báo cho Minh Hiền. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Bản R_A cập nhật do Trí Tâm gửi, mẫu trống, registry v2.2 và danh sách B1. | Chạy `dem`, kiểm cấu trúc và băm SHA-256. Các cột A–E khớp mẫu. `DEM: PASS`, 669 dòng, 334 `co`, 335 `khong_nho`, 0 mâu thuẫn, `DUOC DOC` bằng 0. | Báo kết quả trước khi khóa. SHA-256 bản cập nhật là `6f9ea404d02c6771804a58aea54583f4ba3b55acc1cd97e2ae4e58ed0fa5f502`. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Kết quả đếm và thông tin Trí Tâm xác nhận về lượt trước. | Đối chiếu cách tính `DUOC DOC` theo QĐ35. Trí Tâm cho biết đã đọc abstract của tất cả các bài và đã xem đề xuất AI khi quyết định ở lượt trước. | Phân biệt lịch sử đọc abstract với số bài đủ điều kiện cho lượt chính. Giữ nguyên các ô do người đọc khai. |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Bảng tiếp xúc R_A đã được Trí Tâm xác nhận là bản cuối, registry v2.2 và danh sách B1. | Chép nguyên tệp vào repo, chạy `khoa` của nhóm và đối chiếu SHA-256 với tệp nguồn. Log có đúng một dòng R_A, khóa lúc 17:44:15 ngày 23/12/2026. | Lưu [bảng đã khóa](../du_lieu/20261223_WP2_BANG_TIEP_XUC_R_A_v1.0.xlsx) và [log khóa](../du_lieu/20261223_WP2_BANG_TIEP_XUC_KHOA_LOG_v1.0.csv). |
| 23/12/2026 | Codex, không rõ phiên bản ứng dụng | Xác nhận của Trí Tâm về việc đọc abstract, kết quả kiểm và log khóa. | Ghi nhận phạm vi đọc trước đây, soạn tin báo kết quả và kiểm tra danh sách tệp nộp. | Báo cáo số bài đủ điều kiện cho lượt chính theo QĐ35. |

## Phạm vi đọc và ý nghĩa của kết quả

Theo xác nhận của Trí Tâm ngày 23/12/2026, Tâm đã đọc abstract của toàn bộ 669 bài ở lượt trước. Khi đưa ra quyết định, Tâm có xem đề xuất của AI.

Kết quả `DUOC DOC = 0` chỉ áp dụng cho lượt đọc chính sắp tới theo QĐ35. Bảng R_A ghi 334 dòng `co` và 335 dòng `khong_nho`. Không có dòng nào đồng thời thỏa hai điều kiện `da_thay_ai = khong` và `ai_trong_repo` trống.
