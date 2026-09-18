# WP2 — Bàn giao đọc mù, bản v0.2

Hoàn thiện 17/09/2026. **Chưa gửi; chưa có người đọc trả kết quả.** Bản v0.1 chưa gửi được giữ làm lịch sử. Mẫu v0.2 cập nhật sau khi lấy đủ arXiv, không chọn lại vì biết kết quả người đọc.

## Tệp chuyển cho người đọc

Chỉ chuyển [30 title/abstract](../du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv). Không kèm phiếu Trí Tâm, đề xuất AI, gói audit, registry hoặc mapping nội bộ. Người dùng tự gửi.

Phiếu chỉ có hai cột title và abstract. Người đọc trả số thứ tự dòng dữ liệu 1–30, decision, lý do, ngày thực đọc, ai_assist thực tế và thông tin đã tiếp xúc quyết định của người khác hay chưa. Không dùng số dòng Excel có tính header làm số thứ tự bản ghi.

## Lấy mẫu và giới hạn

Python random.Random(20260917).sample lấy 30 mã từ khung 215 mã lõi có abstract, sắp ID tăng dần. Chín mã lõi thiếu abstract vẫn ở registry, không bị loại khỏi review. Khung lõi là cách ưu tiên đọc, không phải quyết định đủ điều kiện; mẫu có thể chứa bài không liên quan.

Mapping chỉ lưu nội bộ ở du_lieu/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json. Đây là mẫu title/abstract, không phải 30 lượt đọc toàn văn. Nếu người đọc đã nhìn quyết định trong repo, ghi rõ điều đó; không tự coi nhãn blind là bằng chứng độc lập.

## Lời đính chính để Trí Tâm gửi — bản nháp

> Anh Thành, em đề nghị sửa diễn giải “17/20 đồng thuận độc lập”. Hai phiếu ban đầu đều có AI hỗ trợ nên số khớp không chứng minh hai lượt đọc độc lập. Em đã chấp thuận đề xuất AI cho 20 bài và tám bài gần miền ngày 16/09, có ghi provenance riêng. Consensus 20 bài giữ 18/2; tám bài bổ sung chưa có xác nhận consensus mới của hai người. Gói 30 title/abstract v0.2 đã chuẩn bị để làm lượt đọc mới và báo mức che giấu thực tế. Xin giữ số liệu lịch sử nhưng đính chính diễn giải độc lập.

Đoạn trên chưa được gửi và không phải sự đồng ý của người nhận. Phê duyệt gợi ý AI không thay lượt đọc độc lập hoặc kiểm tay 10%.
