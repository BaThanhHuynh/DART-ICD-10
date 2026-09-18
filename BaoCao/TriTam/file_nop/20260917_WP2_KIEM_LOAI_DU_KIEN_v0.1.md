# WP2 — Mẫu kiểm loại dự kiến, chưa phải kiểm tay

Chuẩn bị 16/09, hoàn thiện 17/09/2026. Nguồn: 472 đề xuất exclude của AI; chưa phải tập loại đã được người đọc chốt.

## Cách lấy mẫu

Sắp mã tăng dần, dùng Python random.Random(20260919).sample, chọn ceil(472 × 0.1) = 48 không hoàn lại. [JSON](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json) lưu toàn bộ population, sample, thuật toán và hash abstract; [CSV](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv) để người dùng kiểm.

## Rà lại của AI

AI đã đọc abstract cả 48 mã và giữ đề xuất loại. Hai nhãn lý do quá rộng được sửa: WP2-071 là phương pháp lưới Voronoi/SurfaceNets, WP2-099 là cấu trúc chromatin Hi-C. Không có quyết định người dùng mới được suy ra từ bước này. Kết quả này không ước lượng tỷ lệ sai sót của toàn bộ tập, không chứng minh kiểm tay đã đạt.

## Người kiểm ghi gì

1. Sau khi người dùng chốt tập loại, đối chiếu population với JSON. Nếu khác, tạo mẫu mới cùng quy tắc; giữ mẫu dự kiến này như lịch sử.
2. Đọc tiêu đề/abstract nguồn, đối chiếu tiêu chí (a)–(d) trong protocol v1.1. Ghi human_check = agree/disagree/uncertain; human_reason, human_checked_by và human_checked_on theo thực tế.
3. Nếu phát hiện bài có khả năng phù hợp, mở lại quyết định và ghi biên bản giải quyết. Không chỉ sửa nhãn để khớp với AI.
4. Báo riêng số đã kiểm, bất đồng, chưa rõ và xử lý; chưa có các dữ liệu đó thì để trống, không ghi 0 lỗi như kết quả kiểm tay.

Tệp này có đề xuất/lý do AI nên không được gọi là đọc mù. Tất cả cột human_* hiện để trống. Nếu cần người đọc độc lập, dùng phiếu mù riêng và ghi mức tiếp xúc với kết quả trước đó.
