# WP2 — Search và screening protocol v1.2

Ngày cập nhật thực tế: 23/09/2026. Bản cập nhật sau export, không phải đăng ký trước hồi tố.
Kế thừa nguyên truy vấn, bảy nguồn, tiêu chí (a)–(d), quy tắc khử trùng và export của
[v1.1](20260916_WP2_SEARCH_PROTOCOL_v1.1.md); chỉ thay cách ghi nguồn quyết định và kiểm tay.

## 1. Nguồn và trạng thái

Registry v0.5 và export v0.4 giữ nguyên; không cấp lại ID hoặc chạy lại export đã đủ.
Thiếu quyền truy cập Scopus/WoS/IEEE/ACM vẫn là thiếu dữ liệu, không phải không có bài.
ACL đợt truy vấn v1.1 vẫn chưa có tổng hoàn chỉnh; dữ liệu ACL lịch sử giữ riêng.
PRISMA hiện hành: `../du_lieu/20260923_WP2_PRISMA_PARTIAL_v0.6.json`.

## 2. Phiếu v0.8 và provenance

`../du_lieu/20260923_WP2_SCREENING_TriTam_v0.8.csv` giữ 668 ID và metadata nguồn v0.7.
640 quyết định AI theo ủy quyền chuyển vào `ai_delegated_decision/reason`.
`prior_*`, `ai_suggested_*`, `approved_by/on` bảo toàn lịch sử, không diễn giải phê duyệt
đề xuất cũ thành đọc độc lập. `decision/reason/reader/read_date` dành cho lượt đọc người
thật đã được xác nhận; ô trống nghĩa là chưa có bằng chứng tương ứng.

Sáu mã 010/011/013/014/015/020: Trí Tâm đọc abstract ngày 22/09/2026 và đồng ý include.
AI chuẩn bị ghi chú trước và tổng hợp hồ sơ; người đọc và quyết định là Trí Tâm.
Không ghi đây là đọc mù hoặc đọc toàn văn. Nhận xét 001–006 trước đó đã được đính chính.

Theo Trí Tâm báo lại trao đổi với Minh Hiền ngày 23/09, đọc abstract đủ cho phần nắm
nội dung/cốt lõi được giao. Tệp phản hồi đính kèm chỉ xác nhận quy tắc audit, không chứa
điều chỉnh toàn văn; hồ sơ phân biệt hai nguồn này. Áp dụng phạm vi abstract theo chỉ dẫn
người dùng; không đổi tên abstract thành full-text hoặc tuyên bố kiểm đầy đủ định lý.

## 3. Thứ tự đọc 191 bài

`../du_lieu/20260923_WP2_INCLUDE_TIERS_v0.1.csv` chứa đúng 191 include lịch sử.
T1: old20 còn include và near_domain8; T2: CP_vocabulary/new_Q13_Q15; T3: phần còn lại.
Đây là thứ tự ưu tiên AI đề xuất từ cờ đã có, không phải quyết định loại hoặc đánh giá chất lượng.
Ma trận draft v0.4 giữ 18 hàng v0.3 và bổ sung ghi nhận abstract của sáu bài;
không coi đó là sáu bài mới, không nâng ma trận of-record và không tuyên bố tính mới.

## 4. Bộ kiểm tay đã đính chính: 69 mã

Nguồn phản hồi: `../du_lieu/20260923_MinhHien_22_MA_REPLY.txt` (bản sao tệp người dùng cung cấp).
Giữ mẫu 48 từ audit v0.3, seed 20260919. Lấy 22 mã v0.7 theo:
`ai_evidence_basis=title_only`, abstract chứa `conformal` và ít nhất một chuỗi
`uncertaint|coverage|calibrat|quantile|predict`, không phân biệt hoa thường.
WP2-127 thuộc cả hai; WP2-334 đã thuộc 22. Hợp là 69, không phải 71.

Audit v0.4 có `nguon_chon`: `mau_48`, `co_22`, `ca_hai`.
48 ngẫu nhiên gồm cả ca_hai; 21 còn lại là nhóm có chủ đích. Không lấy mẫu lại.
`human_check` dùng pass/reinstate/uncertain; cần human_reason, human_checked_by/on thật.
AI rà lại chỉ đi vào cột AI, không tự điền human_*.

Tỷ lệ chính = số reinstate trong mẫu 48 / 48, chỉ chốt khi cả mẫu đã kiểm xong.
Nhóm 21 báo riêng với mẫu số 21; không suy rộng nhóm có chủ đích ra 475 bài.
Ngưỡng hành động riêng theo phản hồi: từ 4 reinstate trên hợp 69 thì báo Hiền mở rộng mẫu.
Không gọi tỷ lệ trên 69 là ước lượng đại diện cho 475. Chưa kiểm thì tỷ lệ là null.
Điều kiện hoàn tất: 69/69 có quyết định chắc chắn và các trường người kiểm đầy đủ;
uncertain phải được giải quyết trước khi chốt loại.

## 5. Đọc mù và giới hạn

Giữ bộ 30 title/abstract v0.2; không lộ mapping/decision cho người đọc mù.
Gửi/nhận, hiệu chỉnh 17/20 và nghiệm thu chỉ ghi khi có bằng chứng thật.
Sáu nhận xét có xem note AI không thay thế bộ đọc mù hoặc audit 69.
Không thay phiếu Bá Thành, consensus, governance hoặc MANIFEST trong đợt cập nhật này.
