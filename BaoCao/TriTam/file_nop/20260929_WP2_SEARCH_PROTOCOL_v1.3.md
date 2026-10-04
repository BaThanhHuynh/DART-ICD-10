# WP2 — Search và screening protocol v1.3

Cập nhật 29/09/2026; cập nhật sau tìm kiếm, không đăng ký trước hồi tố. Thay mô tả trạng thái của v1.2; kế thừa chuỗi truy vấn, cutoff09/09, bảy nguồn và tiêu chí(a)–(d) của v1.1. Bản cũ giữ nguyên.

## Nguồn quyết định và DEV-017

Ngày18/09, 640 quyết định được AI sàng lọc theo ủy quyền. DEV-017 ghi nhận sai lệch này; ủy quyền hoặc duyệt cả gói không phải đọc độc lập. Cột ai_delegated_* giữ nguyên.

Phiếu hiện hành: ../du_lieu/20260929_WP2_SCREENING_TriTam_v0.12.csv. Theo việc3.4 của phiếu25/09, phục hồi bằng thao tác chép chính xác phản hồi thô đã có: 4giữ/12loại;11chưa chắc để decision trống;3đãxemtrước báo riêng. Không có quyết định AI mới. Lý do nguyên văn lấy từ BLIND_RESPONSE ngày23/09, không diễn đạt lại.

27 kết quả sau đề xuất AI chuyển sang ai_resolution_after_read và ai_resolution_reason_after_read. pre_v012_record_json giữ toàn bộ bản ghi trước chuyển. Các human_* và ngày đọc cũ được bảo toàn như lịch sử; không dùng chúng để suy ra độc lập. approved_by/on lịch sử không phải bằng chứng phê duyệt lại quyết định vừa phục hồi.

Bộ69 kiểm tay cũ chưa được xác minh lại: cần Trí Tâm tự đọc/gõ từng lý do theo việc3.6; đặc biệt334 và552. Không tự sửa quyết định của69dòng bằng AI. WP2-571 có cả lịch sử audit và phản hồi30; giữ hai nguồn, không tính hai người đọc. AI không đề xuất quyết định hoặc viết lại lý do ở vòng đọc người. Bất đồng do Trí Tâm/Hiền giải quyết.

Kappa chỉ tính khi có phản hồi thô của Hiền, trước giải quyết bất đồng; 3bài từng xem và các mục chưa chắc báo riêng. Không ép uncertain thành giữ/loại.

## Tìm kiếm và PRISMA

Registry v0.6 có670mã. ACL v0.4 đã đủ15truy vấn trên snapshot chính thức,4bài duy nhất, thêm669/670; đây là tìm metadata snapshot, không phải giao diện tìm kiếm ACL trực tiếp. PubMed/arXiv mỗi nguồn15truy vấn. Các nguồn và hash ở gói xuất cũ giữ nguyên.

Giới hạn arXiv: all:"conformal" có thể khớp toàn bộ trường và các nghĩa vật lý/hình học ngoài conformal prediction. Không dùng hit, regex hoặc từ conformal đơn lẻ làm quyết định giữ/loại. Lọc ở bước screening có lý do thực tế; không thay hồi tố truy vấn đã chạy.

PRISMA hiện hành: ../du_lieu/20260929_WP2_PRISMA_PARTIAL_v0.10.json. Tổng ô decision chỉ mô tả nội dung cột, chưa là số nghiên cứu cuối hoặc tổng lượt đọc độc lập. Scopus/WoS/IEEE/ACM giữ null; quyền qua UTH chưa xác nhận, không kết luận trường không có thuê bao.

## Ma trận và kiểm chứng

Tầng191 cũ là ưu tiên từ sàng lọc AI lịch sử, không phải tập included hiện hành. Chưa tính lại tầng theo các quyết định chưa được người đọc giải quyết. Toàn văn là yêu cầu của ma trận: AI có thể tóm tắt, người đọc tự đối chiếu định lý/trang/giả định và ghi Guarantee, Khác gì DART, verified_by. Abstract không thay toàn văn cho bước này. v0.3 vẫn of-record.

Kiểm chuyển phiếu:670ID đúng thứ tự;27bản ghi trước chuyển khôi phục được đầy đủ; các dòng khác và metadata nguồn/human_* không đổi. Biên nhận: ../du_lieu/20260929_WP2_RAW_RESTORE_RECEIPT_v0.1.json.
