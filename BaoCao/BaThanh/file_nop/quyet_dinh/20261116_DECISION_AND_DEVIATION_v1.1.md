# Quyết định và điểm lệch · v1.1 (D01)

- **Ngày:** 2026-11-16 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, quyết thay theo uỷ quyền
  trong phiên; Bá Thành đọc và ký trước khi commit. **Cập nhật 2026-11-18:** thêm QĐ16 (WP6, DEV-057), mục 1b.
- **Thay cho:** `20261105_DECISION_AND_DEVIATION_v1.0.md` (giữ nguyên tệp cũ). v1.1 thêm QĐ10–QĐ15, cập nhật QĐ1–QĐ9,
  trạng thái WP và mười tệp nộp.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.
  Còn PENDING thì không nâng lên DONE.

## 1. Quyết định ngày 16/11

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ10 | **WP2 — chốt ba quy tắc sàng lọc và một bảng mã.** (1) Nghiên cứu hồi quy / hiệu ứng điều trị: chưa đủ để xếp (a); xét (b)–(d); dùng E02 hoặc U01/U02. (2) Nằm ngoài ma trận chính: chưa đủ để loại. (3) Survey liên quan: include, `supporting_text` bắt đầu bằng `[survey]` và nêu bài gốc B; B chưa có trong registry thì vào «nguồn khác» của PRISMA. Bảng mã duy nhất: `MA_LOAI_E v1.0`; `MA_LY_DO v0.1` ngừng dùng, giữ tệp. | `BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md` | DEV-054 | Bản tập huấn B1. PENDING Minh Hiền rà hình thức trước khi phát phiếu |
| QĐ11 | **WP2 — khoá registry v2.2:** 726 bản ghi, 719 eligible, SHA-256 `6916916c…165adf`. Bản ghi không rõ ngày giữ `eligible=false`, báo trong PRISMA. 9 `legacy_seed` giữ lại, tính vào «nguồn khác»; Trí Tâm lập tệp bổ sung abstract riêng, không sửa registry. ACM đi qua thư thư viện UTH, hạn 23/11; quá hạn thì khai là hạn chế truy cập, không chạy truy vấn thay thế ở gói Basic. | `BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv` | DEV-053 | Khoá. B1 rút từ tệp này |
| QĐ12 | **WP8 — v1.1, không đổi ngưỡng.** G1b đọc trên CI bootstrap theo ca (mã trong một ca không độc lập). Thuật toán đọc 8 bước thay câu «dòng đầu khớp là quyết định». Q-A (G3 và G6 cùng khớp): chỉ SỬA PROTOCOL. Q-B (G4 và G5 cùng khớp): THU HẸP là quyết định chính. Q-C: G6 xét theo tiêu chí riêng, không đợi G1. Q-D: mẫu số M09 giữ DEV-013, in cả hai mẫu số. | `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` · `governance/WP8_THRESHOLDS.json` · `experiments/analyze_pilot.py` · 2 test mới | DEV-055 | Xong phần Bá Thành. Minh Hiền, Văn Hoàng chưa ký |
| QĐ12b | **WP8 — phần còn lại giao Minh Hiền:** validate dừng khi thiếu debrief và khi mẫu số co lại không báo; cổng sổ mã WP4 v1.1; nhãn T4; in hai mẫu số cho Q-D. | `BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py` (8 test còn FAIL) | DEV-056 | PENDING |
| QĐ13 | **WP3 — duyệt `DECISION_WP3` v2.1 và D06 v1.1.** Thêm ghi chú hiệu đính có ngày dưới bảng CRSVP-3 trong `docs/DECISION_WP3.md`, không xoá câu gốc. Mã, kết quả khoá và kết luận WP3 không đổi. Tag `v1.0-wp3-confirmatory` (trỏ `6a230b7`) đã đẩy lên remote. | `BaoCao/TriTam/file_nop/20261113_DECISION_WP3_v2.1.md` · `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` · `git ls-remote --tags origin` | DEV-052 | Xong |
| QĐ13b | **Baseline v1.6 trả lại.** Hai metadata ghi `git_dirty=true`; không có fingerprint dataset; kiểm tra (d) «cùng input» vẫn PENDING. Trí Tâm chạy lại trên cây git sạch, `PYTHONHASHSEED=0`, ghi fingerprint → v1.7. | `BaoCao/TriTam/file_nop/20261109_WP3B_BASELINE_REPORT_v1.6.md` | — | Trả sửa |
| QĐ14 | **WP5 — cấp số DEV-050** (workbook_check v1.4 tách hai bộ đếm) **và DEV-051** (protocol v1.8 ghi cờ ngoài sổ bật từ 16/10). Văn Hoàng sửa `CODEBOOK_REVIEW` (chỉ N70, N83, K35 có nguồn 5a–5c; dòng khác PENDING), hồ sơ WP6 (bỏ chữ «đã xác nhận» / «đã gửi» khi chưa có bằng chứng; kiểm căn cứ pháp lý đang hiệu lực), register (BD017 còn mở). | `BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py` · `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md` | DEV-050, DEV-051 | Số đã cấp. Phần sửa PENDING |
| QĐ15 | **Báo cáo:** tệp này và D10. | `20261116_WEEKLY_REPORT_v1.0.md` | — | Xong bản .md |

**Việc 1** (thư thư viện UTH, gói gán lại D01) đang làm ở phiên riêng. Trạng thái PENDING cho tới khi có bằng chứng
gửi (ngày, người nhận, ảnh chụp hoặc thư trả lời). Thư hỏi HĐĐĐ đã huỷ 18/11 (QĐ16).

## 1b. Quyết định ngày 18/11

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ16 | **WP6 — bỏ thư hỏi Hội đồng Đạo đức; Phòng khám Đa khoa Saigon Healthcare thay vai.** Theo hướng dẫn GVHD, không gửi thư hỏi ba nơi (một bệnh viện, ĐH Y Dược TP.HCM, ĐH Y khoa Phạm Ngọc Thạch; `20261116_WP6_THU_HOI_HDDD_v1.2.md`). Phòng khám đồng ý ba điểm: cho bác sĩ tham gia gán nhãn; làm đơn vị phối hợp; thay cho thẩm định của Hội đồng Đạo đức. Điều kiện mở cổng WP6 đổi thành: **văn bản đồng ý của phòng khám có số, ngày, chữ ký, nêu đủ ba điểm trên**. Báo cáo, bài viết không được ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận». | Email GVHD — chưa lưu vào repo (không có trong Gmail cá nhân của Bá Thành, kiểm 18/11) · phòng khám mới **đồng ý miệng**; thư xin văn bản + giấy xác nhận soạn sẵn, chưa gửi: `20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`, `20261118_WP6_GIAY_XAC_NHAN_SAIGON_HEALTHCARE_v1.0.docx` · cấm tuyên bố: `docs/KNOWN_LIMITATIONS.md` mục 12 | DEV-057 | Thư huỷ. Cổng WP6 **đóng** tới khi email GVHD và văn bản phòng khám vào `BaoCao/BaThanh/du_lieu/` |

## 2. Cập nhật quyết định của v1.0

| QĐ | v1.0 | Nay |
|---|---|---|
| QĐ1 | WP7 NO-GO / pending | Không đổi |
| QĐ2 | Sàng lọc lại WP2, DEV-049 | Mở B1 khi QĐ10 có chữ ký rà hình thức của Minh Hiền |
| QĐ3 | Chờ `DECISION_WP3_v2` + D06 | Xong qua QĐ13 |
| QĐ4 | v1.5 trả sửa → v1.6 | v1.6 trả sửa lần hai (QĐ13b) |
| QĐ5 | Tag cục bộ, chưa đẩy | Đã đẩy 16/11. Phát hiện γ phụ thuộc hash seed vẫn chờ GVHD (mục 5 câu 4) |
| QĐ6 | Chờ Bá Thành gửi thư HĐĐĐ | Huỷ 18/11, thay bằng QĐ16 |
| QĐ7 | Chờ Bá Thành gửi thư thư viện UTH | Việc 1, phiên riêng — PENDING |
| QĐ8 | WP8 giữ ngưỡng, chờ thuật toán | QĐ12, QĐ12b |
| QĐ9 | Gán lại 7 ca chỉ mô tả | Không đổi |

## 3. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đang hiệu đính | Tag đã đẩy; γ phụ thuộc hash seed chưa xử | PENDING |
| WP2 | Đang làm — sắp vào B1 | Registry v2.2 khoá; guideline v2.2 bản tập huấn; chưa có đọc kép, PRISMA mới | PENDING |
| WP3 | Kết luận đã hiệu đính | v2.1 + D06 duyệt; baseline v1.6 trả sửa | PENDING (baseline) |
| WP4 | Khoá v1.1, chờ duyệt lâm sàng | `CODEBOOK_REVIEW` v1.0 có, cần sửa nguồn | PENDING |
| WP5 | Đang làm | Protocol v1.8, workbook_check v1.4, register v1.0; chưa thử 10–20 ca mới | PENDING |
| WP6 | Đổi hướng: Phòng khám Đa khoa Saigon Healthcare thay Hội đồng Đạo đức (QĐ16) | Phòng khám mới đồng ý miệng; email GVHD chưa lưu; hồ sơ v1.0 cần sửa (cổng ở mục 4, 9 còn gắn với HĐĐĐ) | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3 | Đóng |
| WP8 | Đang làm | Rules v1.1 + DEV-055 xong; DEV-056 chờ Minh Hiền | PENDING |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 4. Mười tệp nộp (GVHD mục 8)

| Mã | Tệp hiện có | Người | Trạng thái |
|---|---|---|---|
| D01 | tệp này | Bá Thành | v1.1 |
| D02 | `20261113_WP2_MASTER_REGISTRY_v2.2.csv` | Trí Tâm | Khoá (DEV-053) |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | PENDING — sau B1 |
| D04 | `20261109_WP2_SEARCH_LOG_v1.0.csv` (chưa có PRISMA v2) | Trí Tâm | PENDING |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | PENDING |
| D06 | `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Trí Tâm | Duyệt 16/11 |
| D07 | `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` (đang có: CODEBOOK_REVIEW, register, protocol v1.8) | Văn Hoàng | PENDING |
| D08 | `WP6_ETHICS_AND_CASE_PROVENANCE.md` (đang có: hồ sơ v1.0) | Văn Hoàng, Bá Thành | PENDING |
| D09 | `WP8_PREPILOT_VALIDATION.md` (đang có: báo cáo logic v1.0) | Minh Hiền | PENDING — sau DEV-056 |
| D10 | `20261116_WEEKLY_REPORT_v1.0.md` | Bá Thành | Bản .md xong |

## 5. Cần GVHD quyết (giữ từ v1.0, chưa có văn bản trả lời trong repo)

1. Người phân xử WP2: chấp nhận Bá Thành (có cờ `prior_exposure`) hay chỉ định người ngoài?
2. Dùng 30 bài đã đọc mù 13/10 làm tập huấn (loại khỏi kappa chính) có được không?
3. Nếu thư viện UTH xác nhận không có Scopus/WoS: duyệt protocol amendment dùng OpenAlex/Semantic Scholar + truy
   trích dẫn?
4. γ chọn lại phụ thuộc hash seed: (a) chỉ khai giới hạn, hay (b) sửa mã rồi chạy lại chọn γ + xác nhận như lượt mới
   có dòng DEV?

Nhận xét và hướng dẫn cho từng thành viên: `20261116_NHAN_XET_TRI_TAM_v1.0.md`, `…_MINH_HIEN_v1.0.md`,
`…_VAN_HOANG_v1.0.md` cùng thư mục.
