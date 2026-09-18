# WP2 — Bàn giao consensus và phiếu đọc mù

Chuẩn bị ngày 16/09/2026; tên tệp theo mốc giao việc. **Chưa gửi cho Bá Thành hoặc Minh Hiền.**

## 1. Consensus được người dùng chấp thuận

Trí Tâm đã trả lời “toi dong y voi quyet dinh nay” trong hội thoại ngày 16/09 đối với bản đề xuất AI 20 bài. Bản v1.1 ghi nhận 18 include, 2 exclude; WP2-015 include, WP2-018/019 exclude. Đây là chấp thuận đề xuất và lý do AI, không phải bằng chứng Trí Tâm tự đọc độc lập hoặc đã tự viết lý do.

[Consensus v1.1](../du_lieu/20260917_WP2_SCREENING_CONSENSUS_v1.1.csv) giữ nguyên chín cột lịch sử của v1.0. Cột `TriTam_confirmation`, `confirmed_by/on`, `ai_assist`, `confirmation_origin` ghi sự kiện mới. Nội dung cũ như “chưa xác nhận” trong cột lịch sử mô tả thời điểm cũ; không dùng nó thay cho cột xác nhận mới. Không sửa quyết định của Bá Thành.

Nguồn phê duyệt: [biên nhận](20260916_WP2_XAC_NHAN_DE_XUAT_TriTam_v0.1.md), JSON cùng tên trong du_lieu. Ngày `approved_on` không phải ngày đọc; `read_date` của phiếu mới vẫn trống.

## 2. Lời đề nghị đính chính — bản nháp để Trí Tâm gửi

> Anh Thành, em đề nghị sửa cách mô tả “17/20 đồng thuận độc lập”. Hai phiếu ban đầu đều có AI hỗ trợ; con số khớp giữa hai phiếu không chứng minh hai lượt đọc độc lập. Ngày 16/09 em đã chấp thuận đề xuất AI cho 20 bài, gồm 18 giữ và 2 loại, được ghi rõ trong consensus v1.1. Xin giữ số liệu lịch sử nhưng bỏ diễn giải “độc lập”; phần kiểm đọc mù sẽ được báo riêng sau khi người đọc thực sự hoàn tất.

Đây là bản nháp, không phải tin nhắn đã gửi hoặc sự đồng ý của người nhận.

## 3. Gói đọc mù 30 bản ghi

Chỉ gửi [phiếu title/abstract](../du_lieu/20260917_WP2_BLIND_READING_30_v0.1.csv) cho người đọc. Phiếu không chứa mã bài, decision, lý do, nhóm ưu tiên hoặc đề xuất AI. Khi trả kết quả, người đọc có thể ghi số thứ tự dòng dữ liệu 1–30, quyết định, lý do, ngày đọc và mức hỗ trợ AI thực tế ở tệp riêng.

Lấy mẫu không hoàn lại bằng `random.Random(20260917).sample`, từ danh sách mã sắp thứ tự của tập lõi có abstract. Manifest nội bộ là `../du_lieu/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json`; không kèm mapping/phiếu quyết định cho người đọc trước khi họ chốt. Các mã thiếu abstract bị loại khỏi khung mẫu được liệt kê trong manifest; không bị loại khỏi review.

Mẫu này kiểm tra mức nhất quán của lượt đọc mới, không biến 20 phiếu cũ thành độc lập. Nếu người đọc đã thấy các quyết định trong repo, cần ghi mức che giấu thực tế; tên “blind” không tự chứng minh làm mù thành công.

## 4. Phần còn chờ

- Người dùng tự gửi gói; chưa có xác nhận Minh Hiền nhận hoặc đọc.
- [Tám đề xuất gần miền](20260917_WP2_DE_XUAT_AI_8_BAI_GAN_MIEN_v0.1.md) còn chờ người dùng xét; cột decision vẫn trống.
- Tổng 610 mã chưa có quyết định trong phiếu Trí Tâm v0.4, gồm 165 mã thuộc tập lõi hiện tại và 445 mã còn lại. Đề xuất AI không được đếm là đã duyệt.
- Mẫu kiểm tay 10% chỉ lập sau khi có tập loại do người đọc xác nhận. Chưa có kết quả kiểm tay; không lấy hai bài nền cũ làm bằng chứng đã audit cả đợt mới.
