# D08 — Đạo đức nghiên cứu và nguồn gốc ca WP6 · v1.4

- **Thay thế:** Thay v1.3 (10/12) theo nhận xét v2.0 (`20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md`, `20261207_WP6_ETHICS_AND_CASE_PROVENANCE_v1.2.md` và `20261202_WP6_ETHICS_AND_CASE_PROVENANCE_v1.1.md` giữ nguyên; bản v1.0 ngày 2026-11-26 đã rút theo QĐ24 tại commit `c0a9282`, lịch sử `dd4b0de`, không còn ở HEAD).
- **Ngày lập:** 2026-12-16 · **Phiên bản:** v1.4 · **Người lập:** Văn Hoàng (Data + Annotation QC).
- **Căn cứ quyết định:** D01 v1.1 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261116_DECISION_AND_DEVIATION_v1.1.md`, ngày 2026-11-16, cập nhật 2026-11-18) QĐ16 (dòng 30); D01 v1.2 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261125_DECISION_AND_DEVIATION_v1.2.md`, ngày 2026-11-25, Bá Thành ký 2026-11-27) QĐ20 (dòng 16), QĐ24 (dòng 38), QĐ25 (dòng 39), mục 3–5 (dòng 62, 78, 85–86, 91); `governance/DEVIATION_LOG.csv` DEV-057 (dòng 58).

---

## 1. Hồ sơ dữ liệu và đạo đức WP6 hiện hành (v1.5)

- **Tài liệu hiện hành:** `BaoCao/VanHoang/file_nop/20261216_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.5.md` (phiên bản v1.5, ngày 2026-12-16; v1.5 chỉ đổi đường dẫn, nội dung như v1.4 ngày 2026-12-10; các bản `v1.4`, `v1.3`, `v1.2` và `v1.1` giữ nguyên).
- **Nội dung đã rà soát trong bản v1.5:**
  - Tiếp tục sử dụng hệ thống dẫn chiếu có thật tại HEAD từ `v1.2`–`v1.3` (`20260929_BIEN_BAN_QUYET_DINH_v1.5.md`, `20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`, `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`, `20260926_BIEN_BAN_QUYET_DINH_v1.4.md`).
  - Giữ nguyên kết quả đã rà ở `v1.3` về loại bỏ câu tường thuật thao tác công cụ và thay `$\ge 14$` thành `≥ 14`.
  - Giữ nguyên ô tên đề tài ở trạng thái **CHƯA CÓ NGUỒN** (chỉ có mô tả dự án ở `AGENTS_example.md` dòng 30–31; không có tệp đề cương nghiên cứu v1.0 ngày 05/09/2026 hay văn bản chính thức xác nhận tên đề tài trong `docs/`, `BaoCao/BaThanh/`, `BaoCao/MinhHien/`, `BaoCao/TriTam/`).
  - Giữ nguyên phần thông tin đơn vị sau khi đối chiếu QĐ14 (dòng 241–243) với QĐ16: chỉ còn **hai thông tin lưu trữ đơn vị** cần xác nhận là **số năm lưu trữ sau công bố** và **nơi lưu trữ có kiểm soát truy cập**.
  - **Kết quả kiểm URL pháp lý & các điểm còn chờ trong v1.5:** **ĐÃ ĐỐI CHIẾU HAI URL** — tôi đã tự mở trực tiếp hai URL của Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP ở §2.1 trên trình duyệt ngày 10/12/2026 và xác nhận hiển thị đúng số hiệu, tên văn bản; vẫn **còn chờ** phụ lục Thông tư 33/2025/TT-BYT, số năm lưu trữ sau công bố, nơi lưu trữ có kiểm soát truy cập và bản cam kết bảo mật đã ký của `D01`–`D03` và `ADJ01`.

---

## 2. Nguồn gốc ca vignette tổng hợp / khử định danh

- **Phân quyền và truy cập nguồn ca theo QĐ14:** `BaoCao/BaThanh/file_nop/quyet_dinh/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` QĐ14 (ngày 2026-09-29, dòng 227–244) quy định thời điểm cấp/thu hồi quyền theo các vai trong hồ sơ WP6 mục 3 (Trưởng nhóm, Data + QC, Statistics cấp quyền ngày cổng WP6 mở; Algorithm chỉ nhận `pilot_v1.0` sau khi khoá; `D01`–`D03`, `ADJ01` cấp quyền ngày ký cam kết mục 4). Sau đối chiếu với QĐ16, còn hai thông tin lưu trữ đơn vị cần lấy từ đơn vị phối hợp (số năm lưu trữ sau công bố, nơi lưu trữ có kiểm soát truy cập).
- **20 ca đào tạo WP5 hiện có trong repo:** `BaoCao/VanHoang/du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv` là 20 ca tổng hợp tự dựng, không chứa dữ liệu bệnh nhân thật và nằm ngoài phạm vi chặn của cổng WP6 theo `BaoCao/BaThanh/file_nop/quyet_dinh/20260926_BIEN_BAN_QUYET_DINH_v1.4.md` QĐ2 (ngày 2026-09-26, dòng 64–78) và `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (ngày 2026-11-12, dòng 10).
- **Nguyên tắc đối với pilot 100 ca (WP7):** Theo `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (ngày 2026-09-05, dòng 9–11 và mục 3.6 V6 dòng 368–380), đề tài không mã hoá hồ sơ bệnh án; mọi ca bệnh nhân thật hoặc ca pilot ngoài 20 ca tổng hợp bị chặn bởi cổng WP6 và hiện **chưa thu thập ca thật nào**.

---

## 3. Trạng thái cổng WP6 và bằng chứng ngoài repo (QĐ16 / DEV-057)

- **Trạng thái cổng WP6:** **ĐÓNG**.
- **Căn cứ đối chiếu mới nhất trong repo:**
  - Theo QĐ16 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261116_DECISION_AND_DEVIATION_v1.1.md`, dòng 30) và `governance/DEVIATION_LOG.csv` DEV-057 (ngày 2026-11-18, dòng 58), nhóm đã huỷ gửi thư hỏi Hội đồng Đạo đức (`BaoCao/BaThanh/file_nop/thu_ben_ngoai/20261116_WP6_THU_HOI_HDDD_v1.2.md` dòng 3–4) theo định hướng GVHD và chuyển sang cơ chế văn bản đồng ý của Phòng khám Đa khoa Saigon Healthcare.
  - Theo D01 v1.2 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261125_DECISION_AND_DEVIATION_v1.2.md`, dòng 51, 62, 85–86) và `docs/KNOWN_LIMITATIONS.md` mục 12 (dòng 46–55): đến ngày 2026-12-10, **văn bản đồng ý có số, ngày, chữ ký, đóng dấu của Phòng khám Đa khoa Saigon Healthcare** (dự thảo tại `BaoCao/BaThanh/file_nop/thu_ben_ngoai/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`) và **email hướng dẫn của GVHD** vẫn chưa có trong `BaoCao/BaThanh/du_lieu/`.
  - **Không tuyên bố thẩm định HĐĐĐ và không ghi chữ ký chưa có:** Nghiên cứu chưa được Hội đồng Đạo đức nào thẩm định, chấp thuận hay miễn trừ; trong repo hiện cũng chưa có phiếu trả về hay bản cam kết có chữ ký của bác sĩ hay đơn vị phối hợp.
