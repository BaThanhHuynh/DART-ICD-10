# D08 — Đạo đức nghiên cứu và nguồn gốc ca WP6 · v1.1

- **Thay thế:** `20261126_WP6_ETHICS_AND_CASE_PROVENANCE_v1.0.md` (**đã rút theo QĐ24** tại commit `c0a9282`; tham chiếu lịch sử commit gốc `dd4b0de`, không còn tồn tại ở HEAD).
- **Ngày lập:** 2026-12-02 · **Phiên bản:** v1.1 · **Người lập:** Văn Hoàng (Data + Annotation QC).
- **Căn cứ quyết định:** D01 v1.1 (`BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md`, ngày 2026-11-16, cập nhật 2026-11-18) QĐ16 (dòng 30); D01 v1.2 (`BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md`, ngày 2026-11-25, Bá Thành ký 2026-11-27) QĐ20 (dòng 16), QĐ24 (dòng 38), QĐ25 (dòng 39), mục 3–5 (dòng 62, 78, 85–86, 91); `governance/DEVIATION_LOG.csv` DEV-057 (dòng 58).

---

## 1. Hồ sơ dữ liệu và đạo đức WP6 hiện hành (v1.2)

- **Tài liệu hiện hành:** `BaoCao/VanHoang/file_nop/20261202_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md` (phiên bản v1.2, ngày 2026-12-02; thay cho bản `v1.1` ngày 2026-11-22 được giữ nguyên).
- **Nội dung đã rà soát trong bản v1.2:**
  - Loại bỏ toàn bộ đường dẫn không tồn tại ở bản v1.1 và thay bằng đường dẫn có thật tại HEAD (`20260929_BIEN_BAN_QUYET_DINH_v1.5.md`, `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`, `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`, `20260926_BIEN_BAN_QUYET_DINH_v1.4.md`).
  - Đối chiếu số dòng thực tế cho từng khẳng định về dữ liệu không thu thập, tính bất biến của nhãn gán thô (mục 1 & mục 7 protocol v1.8), quyền ghi bảng phân xử của `ADJ01` (QĐ13), bảng ghép mã do Bá Thành giữ ngoài repo (QĐ12) và thời điểm cấp/thu hồi quyền (QĐ14).
  - Ghi nhận **CHƯA CÓ TỆP** đề cương nghiên cứu v1.0 ngày 05/09/2026 và mô tả đúng `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` (protocol khoá ngày 01/09/2026 chỉ cho WP1 và WP3).
  - Các điểm còn **PENDING** trong v1.2: mở trực tiếp hai URL VBPL (Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP) để tự kiểm tra và ghi ngày truy cập thực tế (do phiên 2026-12-02 lỗi `curl` exit `6` không phân giải được `vbpl.moj.gov.vn`), phụ lục Thông tư 33/2025/TT-BYT, bốn thông tin đơn vị còn trống ở QĐ14 dòng 241–242, bản cam kết đã ký của `D01`–`D03` và `ADJ01`.

---

## 2. Nguồn gốc ca vignette tổng hợp / khử định danh

- **Phân quyền và truy cập nguồn ca theo QĐ14:** `BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 (ngày 2026-09-29, dòng 227–244) quy định thời điểm cấp/thu hồi quyền theo các vai trong hồ sơ WP6 mục 3 (Trưởng nhóm, Data + QC, Statistics cấp quyền ngày cổng WP6 mở; Algorithm chỉ nhận `pilot_v1.0` sau khi khoá; `D01`–`D03`, `ADJ01` cấp quyền ngày ký cam kết mục 4), đồng thời ghi rõ bốn thông tin của đơn vị vẫn còn phải lấy từ đơn vị phối hợp (dòng 241–243).
- **20 ca đào tạo WP5 hiện có trong repo:** `BaoCao/VanHoang/du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv` là 20 ca tổng hợp tự dựng, không chứa dữ liệu bệnh nhân thật và nằm ngoài phạm vi chặn của cổng WP6 theo `BaoCao/BaThanh/file_nop/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 (ngày 2026-09-26, dòng 64–78) và `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (ngày 2026-11-12, dòng 10).
- **Nguyên tắc đối với pilot 100 ca (WP7):** Theo `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (ngày 2026-09-05, dòng 9–11 và mục 3.6 V6 dòng 368–380), đề tài không mã hoá hồ sơ bệnh án; mọi ca bệnh nhân thật hoặc ca pilot ngoài 20 ca tổng hợp bị chặn bởi cổng WP6 và hiện **chưa thu thập ca thật nào**.

---

## 3. Trạng thái cổng WP6 và bằng chứng ngoài repo (QĐ16 / DEV-057)

- **Trạng thái cổng WP6:** **ĐÓNG**.
- **Căn cứ đối chiếu mới nhất trong repo:**
  - Theo QĐ16 (`BaoCao/BaThanh/file_nop/20261116_DECISION_AND_DEVIATION_v1.1.md`, dòng 30) và `governance/DEVIATION_LOG.csv` DEV-057 (ngày 2026-11-18, dòng 58), nhóm đã huỷ gửi thư hỏi Hội đồng Đạo đức (`BaoCao/BaThanh/file_nop/20261116_WP6_THU_HOI_HDDD_v1.2.md` dòng 3–4) theo định hướng GVHD và chuyển sang cơ chế văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare.
  - Theo D01 v1.2 (`BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md`, dòng 51, 62, 85–86) và `docs/KNOWN_LIMITATIONS.md` mục 12 (dòng 46–55): đến thời điểm lập báo cáo 2026-12-02, **văn bản đồng ý có số, ngày, chữ ký, đóng dấu của Phòng khám Đa khoa Saigon Healthcare** (dự thảo tại `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`) và **email hướng dẫn của GVHD** vẫn chưa có trong `BaoCao/BaThanh/du_lieu/`.
  - **Không tuyên bố thẩm định HĐĐĐ và không ghi chữ ký chưa có:** Nghiên cứu chưa được Hội đồng Đạo đức nào thẩm định, chấp thuận hay miễn trừ; trong repo hiện cũng chưa có phiếu trả về hay bản cam kết có chữ ký của bác sĩ hay đơn vị phối hợp.
