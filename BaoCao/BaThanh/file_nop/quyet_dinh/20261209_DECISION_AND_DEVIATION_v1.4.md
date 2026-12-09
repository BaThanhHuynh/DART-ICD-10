# Quyết định và điểm lệch · v1.4 (D01)

- **Ngày:** 2026-12-09 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, theo uỷ quyền trong phiên.
  **Bá Thành ký ngày 09/12.** QĐ29–QĐ32 có hiệu lực từ ngày ký.
- **Thay cho:** `20261130_DECISION_AND_DEVIATION_v1.3.md` (giữ nguyên tệp cũ; v1.3 chưa ký, QĐ28 coi như được thay
  bằng QĐ32). v1.4 thêm QĐ29–QĐ32, ghi DEV-058 vào `governance/DEVIATION_LOG.csv`, cập nhật trạng thái WP.
  QĐ1–QĐ27 giữ như v1.3.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.

## 1. Quyết định ngày 09/12

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ29 | **Nhận bài Trí Tâm 01–05/12 và phần rà của Minh Hiền.** Guideline v2.3 PASS (năm điểm QĐ19); CHANGELOG mục 16/11 PASS; PRISMA v1.2 PASS; nhật ký gửi v1.3 PASS (v1.2 FAIL, đã thay). Baseline v1.7: phần kiểm nguồn gốc PASS (Minh Hiền chạy lại ra 37 dòng, khớp); **Bá Thành duyệt (d) PASS** theo cách kiểm QĐ23. Trễ hạn ghi vào báo cáo tuần, tính theo hạn của hướng dẫn v1.4 (v1.5 với hạn mới 02/12, 03/12 chỉ lên git 05/12 và QĐ28 chưa ký): việc 1, 3 trễ 3 ngày; việc 4, 5 trễ 1 ngày; BS2 trễ 1 ngày. | `513eb32`, `30363a6`, `9c572ab`, `893fbe7`, `3812287`; rà của Minh Hiền `BaoCao/MinhHien/file_nop/20261208_RA_BAI_TRI_TAM_v1.1.md` | **DEV-058** ghi vào CSV hôm nay (văn bản D01 v1.2 mục 1; `applied_on` 2026-12-01) | PASS; (d) **Bá Thành ký ngày 09/12** |
| QĐ30 | **B1 — không nhận phiếu người đọc A làm ngày 05/12.** Nhật ký v1.3 dòng 88 ghi Trí Tâm «chốt các đề xuất trong bản review riêng có AI hỗ trợ». Guideline v2.3 dòng 46 và DEV-049 cấm hỏi AI để có nhãn hoặc lý do. Trí Tâm đã nhìn nhãn AI đề xuất làm tham khảo. Phiếu đó **khoá vào log riêng `…KHOA_LOG_PHIEU_AI…`** để giữ làm bằng chứng, **không dùng để so B1**. Trí Tâm tạo phiếu mới v1.1, đọc lại và gán lại cả 50 bài, không nhìn nhãn AI hay phiếu cũ; ghi riêng mọi lần dùng AI để dịch (nếu có) đúng dòng 46. | `BaoCao/TriTam/file_nop/20261205_NHAT_KY_GUI_TUAN08_v1.3.md` dòng 88; `BaoCao/TriTam/file_nop/20261201_WP2_SCREENING_GUIDELINE_v2.3.md` dòng 46; rà Minh Hiền v1.1 mục «Cần anh Thành quyết» ý 2 | — (DEV-049 đã gồm) | **Bá Thành ký ngày 09/12** |
| QĐ31 | **B1 — phiếu người đọc B lên git trước khi A khoá.** Commit `2c51bba` (08/12 21:49) đẩy cả phiếu `20261202_WP2_B1_PHIEU_DOC_B_v1.0.xlsx` lẫn log có số đếm nhãn (22 include, 23 exclude, 5 uncertain). Hướng dẫn v1.5 của Bá Thành chỉ ghi «nộp phiếu và log trong `du_lieu/`», không cấm đẩy sớm: **lỗi của hướng dẫn, không phải của Minh Hiền.** Xử lý: B1 là tập huấn, không vào kappa chính (DEV-049), nên **giữ B1**; Trí Tâm cam kết không mở phiếu và log của B; báo cáo B1 ghi rõ phiếu B lên main từ 08/12 22:20 (PR #24, `626b11c`; commit 21:49), số đồng thuận B1 chỉ để mô tả. **Lượt chính:** không ai đẩy phiếu hay log khoá lên git trước khi **cả hai** đã khoá; chỉ gửi SHA-256 qua Zalo. | `git show --stat 2c51bba`; `BaoCao/MinhHien/du_lieu/20261202_WP2_B1_KHOA_LOG_v1.0.csv` | — | **Bá Thành ký ngày 09/12** |
| QĐ32 | **Hạn mới.** Trí Tâm: nhật ký dùng AI ngày 05/12 **10/12**; phiếu A mới khoá **13/12**. Minh Hiền: nhận sha256 phiếu A **13/12**; so B1 **15/12** (sau khi A khoá). Văn Hoàng: ký WP8 (quá hạn 08/12) → **10/12**; hồ sơ WP6 v1.4 + D08 v1.3 (hai URL) **10/12**, giữ hạn cũ; D07 v1.3 (dòng 57) **10/12**; kế hoạch thử ca mới v0.1 **đã đạt**, không phải sửa. Thay QĐ28 (chưa ký). | Ba tệp `20261209_NHAN_XET_*` | — | **Bá Thành ký ngày 09/12** |

## 2. Nhận bài Văn Hoàng 07/12 (theo hướng dẫn v1.6)

| Việc v1.6 | Tệp (commit) | Kết quả | Còn thiếu |
|---|---|---|---|
| 1 — ký WP8 v1.1 | — | **Chưa làm** (hạn 08/12) | `20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 192 vẫn `*(chờ)*`; không có tin nêu lý do |
| 2 — hồ sơ WP6 v1.3 | `BaoCao/VanHoang/file_nop/20261207_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.3.md` (`2b41daf`) | **Đạt 4/5 ô** | Lệnh grep ra `0`; tên đề tài «CHƯA CÓ NGUỒN»; hai thông tin đơn vị; cổng «ĐÓNG». **Hai URL luật vẫn PENDING** (dòng 36–38), chưa có ngày truy cập |
| 3 — D07, D08 v1.2 | `…/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md`, `…/20261207_WP6_ETHICS_AND_CASE_PROVENANCE_v1.2.md` (`6ceeb98`, `2b41daf`) | **Đạt phần lớn** | BD017 đúng QĐ20 (D07 dòng 38); lệnh grep ra `0` cả hai; D08 dẫn WP6 v1.3. Còn: D07 dòng 57 chưa ký mà không có lý do; D08 dòng 17 còn «đang chờ Văn Hoàng đối chiếu» (lời công cụ AI) |
| 4 — kế hoạch nháp thử ca mới | `BaoCao/VanHoang/file_nop/20261207_WP5_KE_HOACH_THU_CA_MOI_v0.1.md` (`2b41daf`) | **Đạt** | 7 mục `##`; lệnh `comm` không in mã nào; 0 câu «đã đồng ý / đã gửi»; lệnh kiểm mục 6 đúng tham số `--du-lieu` của script v1.4 |

Cả hai commit 07/12 vẫn tải qua trang GitHub (committer `GitHub`), lời commit không theo lời giao.

## 3. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đã khoanh nguyên nhân hash seed | QĐ27; chờ GVHD chọn (a) hay (b) | PENDING |
| WP2 | Guideline v2.3 PASS, DEV-058 đã ghi | B1: phiếu B khoá 08/12; phiếu A làm lại (QĐ30); PRISMA v1.2 PASS | PENDING (B1) |
| WP3 | Kết luận đã hiệu đính | Baseline v1.7 kiểm nguồn gốc PASS; (d) PASS, Bá Thành ký ngày 09/12 (QĐ29) | PASS (baseline) |
| WP4 | Khoá v1.1 | 3 CAN_SUA, 12 PENDING; chờ hỏi thầy | PENDING |
| WP5 | Kế hoạch thử 10–20 ca mới v0.1 (nháp) | Chờ Bá Thành, GVHD quyết bốn câu ở mục 7 của kế hoạch | PENDING |
| WP6 | Phòng khám thay HĐĐĐ (QĐ16) | Hồ sơ v1.3; hai URL luật chưa có ngày truy cập; chưa có văn bản phòng khám | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3 | Đóng |
| WP8 | Rules v1.1, logic test 0 skip | Còn chữ ký Văn Hoàng (quá hạn) | PENDING |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 4. Mười tệp nộp (GVHD mục 8)

| Mã | Tệp hiện có | Người | Trạng thái |
|---|---|---|---|
| D01 | tệp này | Bá Thành | v1.4, Bá Thành ký ngày 09/12 |
| D02 | `20261113_WP2_MASTER_REGISTRY_v2.2.csv` | Trí Tâm | Khoá (DEV-053) |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | PENDING — sau B1 |
| D04 | `BaoCao/TriTam/file_nop/20261201_WP2_PRISMA_v1.2.md` | Trí Tâm | PASS 02/12 (Minh Hiền) |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | PENDING |
| D06 | `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Trí Tâm | Duyệt 16/11 |
| D07 | `BaoCao/VanHoang/file_nop/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md` | Văn Hoàng | v1.2; sửa dòng 57 khi ký WP8 |
| D08 | `BaoCao/VanHoang/file_nop/20261207_WP6_ETHICS_AND_CASE_PROVENANCE_v1.2.md` | Văn Hoàng, Bá Thành | v1.2; v1.3 khi có hai URL |
| D09 | `BaoCao/MinhHien/file_nop/20261121_WP8_PREPILOT_VALIDATION_v1.0.md` | Minh Hiền | Nộp 21/11 |
| D10 | `BaoCao/BaThanh/file_nop/20261130_WEEKLY_REPORT_v1.1.md` | Bá Thành | Nháp 30/11 |

## 5. Việc riêng của Bá Thành

Làm trong phiên 09/12: rà bài 01–08/12 của ba người · ghi DEV-058 · tệp này · ba hướng dẫn `20261209_NHAN_XET_*`.

Còn lại, chỉ Bá Thành làm được:

1. Đã ký tệp này (Bá Thành ký ngày 09/12). Commit + push cùng `governance/DEVIATION_LOG.csv` và ba hướng dẫn.
2. Zalo: báo Trí Tâm QĐ30 (khoá phiếu cũ làm bằng chứng, đọc lại và gán lại 50 bài); báo ba người có hướng dẫn mới.
3. Vẫn treo từ v1.3: gửi thư GVHD (`20261130_THU_GVHD_BON_CAU_HOI_v1.0.md`, câu 4 hash seed), lưu email GVHD (QĐ16),
   hỏi thầy về 12 mã WP4 PENDING và bước tiếp với thư phòng khám.
4. Đọc kế hoạch thử ca mới của Văn Hoàng, trả lời bốn câu ở mục 7 (hoặc chuyển thầy).
