# F-01 — Quy tắc so sánh v1.1

Soạn thực tế 16/09/2026, tên tệp theo mốc 18/09. Trí Tâm, AI hỗ trợ. **Quy tắc ba tầng đã thống nhất ngày 15/09**, theo xác nhận của Minh Hiền tại `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` §5. Bản v1.0 giữ nguyên.

## 1. Thay đổi

Chuyển trạng thái từ “đề nghị xác nhận” sang “đã thống nhất”, bổ sung bước phân loại tác động sau so nội dung và quy ước hash LF cho tệp mới. Không đổi artifact cũ hoặc tự chuyển hàm tổng sang math.fsum.

## 2. Ba tầng bắt buộc

1. **Raw bytes:** so SHA-256 bytes nguyên bản. Báo riêng để kiểm tính toàn vẹn.
2. **LF bytes:** chuẩn hóa CRLF thành LF, không bỏ BOM/space, không sắp dòng, không làm tròn. Hash chuẩn cho tệp văn bản mới được ghi sau LF. CR đơn lẻ nếu có phải được báo rõ là chuẩn hóa bổ sung, không ngầm coi là phép so LF-only lịch sử.
3. **CSV theo khóa:** kiểm schema và khóa duy nhất, tập khóa bằng nhau, so từng chuỗi giá trị chính xác. Decision table dùng hierarchy/scenario; paired table thêm comparison/metric. Liệt kê mọi khác biệt, không dùng tolerance để xóa lệch.

Ghi cùng đầu vào/hash, commit và trạng thái dirty, source hash, Python/NumPy, PYTHONHASHSEED nếu có, và phiên bản script phân tích. Hash lịch sử theo CRLF được chẩn đoán bằng chuyển chiều để hiểu provenance, không sửa hash cũ.

## 3. Phân loại ảnh hưởng sau tầng 3

| Loại | Trường ví dụ | Cách xử lý |
|---|---|---|
| Dẫn tới quyết định | mean_difference, mcse, verdict, hncs_vs_*; các trường thực sự được logic quyết định đọc | Rà nhánh quyết định, ngưỡng và phân loại cuối; không coi lệch nhỏ tự động vô hại |
| Mô tả trong artifact đang so | baseline_mean đã xuất để trình bày, khi kết quả logic tương ứng đã xác minh không đổi | Ghi lệch và nguyên nhân, không nâng thành thay đổi kết luận |
| Chưa phân loại | Trường mới/không rõ luồng sử dụng | Giữ trạng thái cần rà, lần theo mã trước khi kết luận |

Phân loại phụ thuộc **cách dùng**, không chỉ tên cột: baseline dùng tính relevance trong mã vẫn có vai trò tính toán; baseline_mean hiển thị lệch ở F-01 không đổi verdict đã xác minh. Nếu downstream dùng lại cột đó tính quyết định, phải đánh giá lại.

## 4. Bằng chứng và giới hạn

Hiền đã replay trên Python 3.10.6, Tâm trên 3.13.0; cùng raw đã kiểm. Hai trường baseline_mean khác chữ số làm tròn; mean_difference, mcse và verdict khớp. Nguồn script/output Hiền: `BaoCao/MinhHien/du_lieu/20260915_WP8_h4_confirmatory_check_v0.1.py` và `20260915_WP8_H4_CONFIRMATORY_CHECK_OUTPUT_v0.1.txt`.

Thống nhất quy tắc không đồng nghĩa bitwise equality trên mọi runtime hoặc tự đóng deviation. Bá Thành quyết ngoại lệ cho dữ liệu lịch sử hay duyệt phép tổng ổn định ở phiên bản mới. DEV-012 đổi dữ liệu do hash seed là vấn đề riêng, không gộp với F-01 làm tròn.

## 5. Trạng thái bàn giao

Đã cập nhật hồ sơ theo phản hồi thật của Hiền. Không gửi tin trong phiên này, không ghi governance, không thay tệp of-record. Các sản phẩm mới của tuần sử dụng LF hashes và lưu thời gian thực tế.
