# Báo cáo sửa phiếu WP2 — 05/10/2026

Phạm vi: việc 4.4, nhánh `tritam/week04-wp2-provenance`. AI hỗ trợ chuyển dữ liệu và kiểm; ba quyết định mới do Trí Tâm cung cấp. Chưa đóng việc 4.4, chưa có xác nhận duyệt của Hiền.

## 1. Đã làm

- Tạo [screening v0.14](../du_lieu/20261005_WP2_SCREENING_TriTam_v0.14.csv), [audit v0.8](../du_lieu/20261005_WP2_EXCLUSION_AUDIT_v0.8.csv), [PRISMA v0.12](../du_lieu/20261005_WP2_PRISMA_PARTIAL_v0.12.json) và [protocol v1.4](20261005_WP2_SEARCH_PROTOCOL_v1.4.md); không sửa bản cũ.
- Trả 27 phản hồi người đọc về lời thô. Giữ AI resolution riêng, không tạo quyết định AI mới.
- Phục hồi 483 ô lịch sử (7 cột × 69 dòng) ra cột cạnh giá trị hiện hành. Giữ snapshot đầy đủ của mọi bản ghi thay đổi.
- Nhập nguyên văn ba phản hồi: 334 giữ/reinstate, 290 và 552 loại, người đọc `TriTam`, ngày đọc/điền 05/10/2026. Lý do AI cũ đặt cạnh lời sửa, cả ba có cờ sai lý do cũ.
- Khai nguồn Claude của 69 lý do trước đây; 66 dòng chưa có lời tự viết mới không còn được trình bày là đã kiểm tay. Không xóa lý do hoặc kết quả lịch sử.

## 2. Cách kiểm chứng

Chạy từ gốc repo:

```powershell
python BaoCao/TriTam/du_lieu/20261005_WP2_verify_correction_v1.0.py
```

Kết quả: `technical_checks=pass`, 670 dòng screening, 69 dòng audit, 483 giá trị lịch sử khớp nguồn, 27 phản hồi thô khớp, 3 phản hồi mới khớp nguyên văn. ID/thứ tự không đổi; các trường AI và metadata nguồn giữ nguyên. Snapshot khôi phục đúng toàn bộ bản ghi cũ. Ba đoạn trích có trong abstract.

Biên nhận và hash LF-only: [CORRECTION_RECEIPT](../du_lieu/20261005_WP2_CORRECTION_RECEIPT_v1.0.json). CSV có BOM UTF-8, phân cách dấu phẩy, trường được quote; nhập Excel bằng Data → From Text/CSV nếu mở trực tiếp không tách cột.

Nội dung cột decision: 11 include, 79 exclude, 580 blank. Đây là đếm cột có lẫn lịch sử nguồn AI, không phải 90 lượt đọc đã được xác minh. Audit hiện có 1 reinstate, 2 pass và 66 chưa có xác nhận tự viết mới.

## 3. Chưa làm được

Chưa có 66 lý do tự viết cho lượt audit theo yêu cầu tuần 04. Không thể dùng khai báo Claude không sửa hoặc đồng ý cả gói để chứng nhận các lý do đó là tự viết. Chưa có Hiền duyệt PR, chưa có URL PR trong chat. Chưa tính kappa, chưa lấy thêm dữ liệu từ nguồn cần quyền truy cập, chưa đưa 334 vào ma trận toàn văn. Các phần này không được báo hoàn tất.

## 4. Giả định đã dùng

Ngày đọc ba bài là 05/10/2026 theo xác nhận rõ ràng của Trí Tâm. Nguồn tự viết của ba phản hồi mới là lời xác nhận của người dùng; không suy từ định dạng văn bản. Khai báo Claude áp dụng bộ 69 cũ, không tự mở rộng sang bộ 30 hoặc ba lời mới. Chuyển giữ/loại sang include/exclude chỉ là mã hóa phản hồi, không thay quyết định.

## 5. Kết quả âm / điều không như mong đợi

Khai nguồn Claude làm mất căn cứ gọi 66 dòng còn lại là audit tự viết. Vì vậy không tiếp tục trình bày cận lỗi từ 0/48 là kết quả kiểm tay đã xác minh; PRISMA mới để null và nêu lý do. WP2-334 không chứng minh mọi diễn giải về từng node chỉ bằng abstract. Bốn lý do ngắn 011/013/014/015 trước đây là ghi chú diễn đạt lại; chuyển về lịch sử, chưa khẳng định là lời nguyên văn.

## 6. Đề xuất việc tiếp theo

Commit gói vào PR hiện có và để Hiền rà. Trí Tâm bổ sung phần tự viết còn thiếu, hoặc nhóm ghi rõ thay đổi yêu cầu audit nếu quyết định khác. Không tự merge và không đóng DEV-017. Phần ma trận 4.5 làm trên nhánh/PR riêng từ main, giữ nguyên nguyên tắc người đọc tự kiểm Guarantee và xác nhận.
