# D07 — Rà soát lâm sàng WP4/WP5 và trạng thái thử nghiệm mới · v1.3

- **Thay thế:** Thay v1.2 (07/12) theo nhận xét v2.0; giữ nguyên `20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md` và `20261202_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.1.md`; bản v1.0 ngày 2026-11-26 đã rút theo QĐ24 tại commit `c0a9282`, lịch sử `3785169`, không còn ở HEAD.
- **Ngày lập:** 2026-12-16 · **Phiên bản:** v1.3 · **Người lập:** Văn Hoàng (Data + Annotation QC).
- **Căn cứ quyết định:** D01 v1.2 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261125_DECISION_AND_DEVIATION_v1.2.md`, ngày 2026-11-25, Bá Thành ký 2026-11-27) QĐ17 (dòng 13), QĐ20 (dòng 16), QĐ24 (dòng 38), QĐ25 (dòng 39); D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`, ngày 2026-11-16) QĐ14 (dòng 20); D01 v1.3 nháp (`20261130_DECISION_AND_DEVIATION_v1.3.md`).

---

## 1. Sổ mã review WP4 (`CODEBOOK_REVIEW` v1.1)

- **Nguồn dữ liệu:** `BaoCao/VanHoang/du_lieu/20261122_WP4_CODEBOOK_REVIEW_v1.1.csv` (lập ngày 2026-11-22, đối chiếu sổ mã khoá `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv` gồm 15 mã theo DEV-045 ngày 2026-10-16).
- **Đầu ra đếm thực chạy** (bằng Python `csv.DictReader`, encoding `utf-8-sig`, kiểm trên dữ liệu gốc ngày 2026-12-02 tại HEAD `c0a9282`, dữ liệu CSV giữ bất biến):

```text
15 {'PENDING': 12, 'CAN_SUA': 3}
```

- **Chi tiết trạng thái:**
  - **3 mã `CAN_SUA` (`K35`, `N70`, `N83`):** có nguồn từ phản hồi 5a–5b ngày 2026-10-16 của bác sĩ D02 và D03 (`BaoCao/VanHoang/du_lieu/20261112_WP5_Y_KIEN_5A_5C_THO_v1.1.md`, dòng 19–51 và phần D03; tổng hợp tại `BaoCao/VanHoang/file_nop/20261016_WP5_Y_KIEN_5A_5C_TONG_HOP_v1.0.md`). Phần sửa `N70`, `N83` đã cập nhật vào `WP4_CODEBOOK_v1.1.csv` (DEV-045); phần sửa đáp án `K35` ca TR11 đã cập nhật vào `20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.5.csv` (DEV-048).
  - **12 mã `PENDING` (`A09`, `K21`, `K29`, `K30`, `K58`, `K59`, `K64`, `K80`, `K85`, `N10`, `N20`, `N30`):** chưa có văn bản, thư hoặc phiếu phản hồi của bác sĩ trong repo. Không có bản `CODEBOOK_REVIEW` mới nào được duyệt thêm sau ngày 2026-11-22.

---

## 2. Sổ bất đồng WP5 (`DISAGREEMENT_REGISTER` v1.1)

- **Nguồn dữ liệu:** `BaoCao/VanHoang/du_lieu/20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` (lập ngày 2026-11-22).
- **Đầu ra đếm thực chạy** (bằng Python `csv.DictReader`, encoding `utf-8-sig`, kiểm trên dữ liệu gốc ngày 2026-12-02 tại HEAD `c0a9282`, dữ liệu CSV giữ bất biến):

```text
17 {'guideline_error': 10, 'substantive_clinical_disagreement': 3, 'taxonomy_error': 3, 'unresolved': 1}
```

- **Chi tiết trạng thái:**
  - Tổng cộng **17 dòng bất đồng** (`BD001`–`BD017`), phân theo cột `cause`:
    - `guideline_error`: **10** (`BD001`–`BD004`, `BD008`, `BD010`, `BD012`–`BD015`).
    - `substantive_clinical_disagreement`: **3** (`BD005`, `BD009`, `BD011`).
    - `taxonomy_error`: **3** (`BD006`, `BD007`, `BD016`).
    - `unresolved`: **1** (`BD017` — ca `TR11`): sổ `BaoCao/VanHoang/du_lieu/20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` dòng 18 lưu cột `cause = unresolved` (dữ liệu đã nộp, giữ nguyên không sửa). Theo QĐ20 (`BaoCao/BaThanh/file_nop/quyet_dinh/20261125_DECISION_AND_DEVIATION_v1.2.md` dòng 16), `BD017` đã được duyệt **đóng**: ở lượt gán lại ngày 2026-11-12, `D01` chọn `K35` `conditional(0)`, trùng `D02`, `D03` và đáp án (`label_key` v0.5), nguồn tại `BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0/plausibility.csv` dòng 31.

---

## 3. Protocol hiện hành và kiểm tra workbook tại HEAD (QĐ17)

- **Protocol gán nhãn hiện hành:** `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` (phiên bản v1.8, ngày 2026-11-12, DEV-051 — ghi nhận `out_of_codebook_flag = true` từ 2026-10-16 theo DEV-042).
- **Nhật ký kiểm workbook v1.1:** `BaoCao/VanHoang/du_lieu/20261122_WP5_GOP_VONG1_LAN2_v1.0/KIEM_TRA_workbook_check_v1.1.txt` (đã nghiệm thu theo nhận xét v1.6: chạy trên HEAD `c0a9282` bằng `.venv/Scripts/python.exe` và script `BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py` ngày 2026-11-12, DEV-050).
- **Kết quả thực chạy & đối chiếu QĐ17 / DEV-056(c):**
  - Mã thoát thực tế: **exit `1`** (81 dòng stdout).
  - Dòng cuối: `KHONG DAT - 78 vi pham - BaoCao\VanHoang\du_lieu\20261122_WP5_GOP_VONG1_LAN2_v1.0`.
  - Toàn bộ 78 dòng vi phạm: **78/78 dòng** là mã trong `plausibility.csv` ngoài sổ 15 mã `WP4_CODEBOOK_v1.1.csv` (`N41`: 32, `O00`: 17, `K81`: 12, `K27`: 7, `N94`: 6, `K52`: 4), **0 vi phạm `primary_code`**, 0 phiếu thiếu mã chính không phải `insufficient`, 3 phiếu ngoài sổ (`TR17`, hợp lệ theo DEV-042).
  - Theo **QĐ17** (`20261125_DECISION_AND_DEVIATION_v1.2.md` dòng 13): kết quả `KHONG DAT - 78 vi pham` tại HEAD sau `fa52794` (`DEV-056(c)`) là **đúng thiết kế**, do dữ liệu vòng 1 và lượt gán lại D01 sử dụng danh sách 23 mã (`20260929_WP5_SO_MA_CHO_BAC_SI_v1.0`–`v1.3`) trước khi cắt còn 15 mã ngày 16/10; **không sửa dữ liệu thô**. Tệp `KIEM_TRA_workbook_check.txt` cũ (chạy ở `722936a` trước `DEV-056`) được giữ nguyên làm hồ sơ lịch sử, không dùng làm kết quả kiểm hiện hành.

---

## 4. Thử nghiệm 10–20 ca mới và ghi chú liên quan

- **Thử nghiệm 10–20 ca mới:** **Chưa bắt đầu** (chưa có quyết định mở vòng thử của Bá Thành/GVHD, chưa sinh ca, chưa gửi bác sĩ; đã lập bản kế hoạch nháp `BaoCao/VanHoang/file_nop/20261207_WP5_KE_HOACH_THU_CA_MOI_v0.1.md`).
- **Ghi chú WP8 v1.1:** **ĐÃ KÝ** — Văn Hoàng ký ngày 10/12/2026 (lần đầu trên bản sao, commit `488900d`); chữ ký ở dòng 192 tệp gốc `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` từ commit `7a515a7`.
