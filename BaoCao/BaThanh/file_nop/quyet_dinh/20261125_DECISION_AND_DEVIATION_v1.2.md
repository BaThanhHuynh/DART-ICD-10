# Quyết định và điểm lệch · v1.2 (D01)

- **Ngày:** 2026-11-25 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, theo uỷ quyền trong phiên.
  **Đã ký: Bá Thành, 2026-11-27** (đọc toàn văn, duyệt trong phiên làm việc 27/11; trợ lý AI ghi thay theo lời Bá Thành). Mọi QĐ dưới đây có hiệu lực từ ngày ký.
- **Thay cho:** `20261116_DECISION_AND_DEVIATION_v1.1.md` (giữ nguyên tệp cũ). v1.2 thêm QĐ17–QĐ25, cập nhật trạng thái
  QĐ10–QĐ16, WP và mười tệp nộp. Mục 5 (bốn câu hỏi GVHD) giữ nguyên như v1.1.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.

## 1. Quyết định ngày 25/11

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ17 | **Pilot dùng sổ mã WP4 v1.1 (15 mã), không đổi** (DEV-033, DEV-045). Dữ liệu WP5 vòng 1 và lượt gán lại của D01 được ghi theo danh sách 23 mã cho bác sĩ (`20260929…SO_MA_CHO_BAC_SI_v1.0` tới `v1.3`), trước khi danh sách bị cắt còn 15 mã ngày 16/10 (v1.4, v1.5 trùng WP4). Không sửa dữ liệu thô. Kiểm ở HEAD ra «KHONG DAT - 78 vi pham» là **đúng thiết kế**: cả 78 là mã plausibility ngoài sổ (N41, O00, K81, K27, N94, K52), không có mã chính nào. Kết quả «DAT» ngày 22/11 chạy ở `722936a`, commit nằm **trước** cổng sổ mã `fa52794`. Trả lời D09 mục 3. | `BaoCao/VanHoang/du_lieu/20261122_WP5_GOP_VONG1_LAN2_v1.0/KIEM_TRA_workbook_check.txt` · chạy lại 25/11 ở `07de449` | — (DEV-056 đã gồm cổng) | Văn Hoàng lưu bản kiểm lại kèm giải thích |
| QĐ18 | **WP8 — hiệu đính lời văn rules v1.1 §2 bước 2 và 6.** Theo DEV-056 (d), G2 chưa xác định chỉ vì G1 chưa xác định thì dừng ở G1, không ở G2. Quyết định không đổi (G1 là dòng duy nhất sau G2). Thêm ghi chú có ngày, không xoá câu gốc, theo tiền lệ QĐ13. Không đổi ngưỡng. Trả lời D09 mục 1. | `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` (ghi chú dưới bước 8) | — | Đã thêm ghi chú. Văn Hoàng ký sau khi đọc |
| QĐ19 | **WP2 — guideline v2.3 sửa năm điểm FAIL của Minh Hiền** (25/11): (1) uncertain ghi **đúng một** mã U; (2) câu ngừng dùng `MA_LY_DO v0.1` ở dòng 33 **giữ nguyên**, tiêu chí rà đổi thành «grep ra đúng một dòng, là câu ngừng dùng»; (3) survey liên quan mà chưa truy được bài gốc B → **uncertain + U02**, `unresolved_question` «chưa truy được bài gốc B»; (4) **U02 ⇒ `fulltext_needed = true`**; (5) ghi đủ lệnh `kiem`, `khoa` có đường dẫn. B1 chỉ bắt đầu khi Minh Hiền rà v2.3 ghi PASS. | `BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md` dòng 15, 33, 41, 45, 47, 51 | **DEV-058** (giữ số; ghi vào CSV khi v2.3 nộp) | Giao Trí Tâm |
| QĐ20 | **WP4/WP5/WP6 — nhận phần Văn Hoàng nộp 22/11.** Duyệt BD017 (đóng: K35 `conditional(0)`, nguồn `plausibility.csv` dòng 31). Nhận `CODEBOOK_REVIEW` v1.1 (3 CAN_SUA có nguồn, 12 PENDING). Thêm cột ngoài sổ vào hai thư mục dữ liệu đã có DEV-042, DEV-051 che, **không cần DEV mới**. **Trả lại hồ sơ WP6 v1.1:** các chữ «ĐÃ XÁC NHẬN» dẫn hai tệp không có trong repo (`governance/DECISION_MINUTES_v1.5.md`, `docs/ANNOTATION_PROTOCOL_v1.8.md`); mục 3/4/5 của protocol v1.8 thật nói chuyện khác; đề cương 05/09 không có đường dẫn; luật chỉ ghi «vbpl.vn / chinhphu.vn», chưa có URL từng văn bản. | `BaoCao/VanHoang/du_lieu/20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` · `20261122_WP4_CODEBOOK_REVIEW_v1.1.csv` · `BaoCao/VanHoang/file_nop/20261122_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md` | — | BD017 đóng. WP6 trả sửa → v1.2 |
| QĐ21 | **WP2 — danh sách B1 (tập huấn, DEV-049).** 50 bài: 30 bài đọc mù 13/10 (ánh xạ theo tiêu đề vào registry v2.2; bài trùng nhóm `dup-WP2-589` lấy bản ghi chính `WP2-589`) + 20 bài mới rút seed `20261125` từ 668 bản ghi còn lại (eligible, không phải `legacy_seed`, không phải bản ghi phụ của nhóm trùng, không thuộc 30 bài cũ). Giữ mọi cột registry, dùng làm `--registry` cho `tao`, `kiem`, `khoa`. Phát hiện kèm: **12 nhóm trùng còn hai bản ghi cùng `eligible=true`** (vd. `dup-WP2-145`: WP2-145, WP2-715) — Trí Tâm ghi vào PRISMA, không sửa registry đã khoá. | `BaoCao/BaThanh/du_lieu/20261125_WP2_B1_REGISTRY_v0.1.csv` (SHA-256 `fbeed630…3ac539`, tính trên bản git lưu, xuống dòng LF theo `.gitattributes`) · `20261125_WP2_tao_B1_registry_v0.1.py` (chạy hai lần ra cùng tệp; `tao` → `kiem` → `khoa` thử trên bản sao: PASS, khoá 50 bản ghi) | — (DEV-049 đã gồm) | **Bá Thành duyệt 27/11.** Bản duyệt `BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv`, giống từng byte v0.1 (cùng SHA-256 `fbeed630…3ac539`); script chạy lại 27/11 ra cùng nội dung (script ghi xuống dòng CRLF, git đổi về LF). v0.1 giữ làm bản nháp |

**Văn bản DEV-058 đề xuất** (Bá Thành ghi vào `governance/DEVIATION_LOG.csv` cùng commit với guideline v2.3; `impact`
đóng băng lúc duyệt):

> DEV-058, WP2, protocol — Screening guideline v2.3 closes the five form-review findings of 2026-11-25: uncertain carries
> exactly one U code; a related survey whose source paper B cannot be traced is uncertain with U02; U02 requires
> fulltext_needed = true; the kiem and khoa commands are written with their paths; the retirement line for MA_LY_DO v0.1
> stays. Reason: reader B form review FAIL on v2.2. Impact: B1 starts on v2.3; no label is reassigned.

## 1b. Bổ sung ngày 26/11 (sau bài nộp 25–26/11 của Trí Tâm)

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ22 | **WP2 — 12 nhóm trùng: không sửa registry.** Cả 12 nhóm là một bài đăng hai nơi (arXiv + IEEE Xplore), tiêu đề trùng nguyên văn. Đếm theo nhóm: 707 công trình đủ điều kiện (698 cơ sở dữ liệu + 9 nguồn khác), không phải 719 bản ghi. | PRISMA v1.1 của Trí Tâm (`BaoCao/TriTam/file_nop/20261126_WP2_PRISMA_v1.1.md`), chạy lại khớp; lệnh so tiêu đề 12/12 `CUNG_TIEU_DE` | không cần | **Bá Thành duyệt 27/11** (ký D01) |
| QĐ23 | **WP3 — baseline v1.7 đổi cách làm: kiểm nguồn gốc thay chạy lại.** Chạy lại khối xác nhận tốn khoảng 29 giờ (1750 phút theo `elapsed_seconds`). Kiểm 26/11: 24/24 ô có `source_sha256` (264 mã băm) và `config_sha256` khớp git ở commit đã ghi, dù `git_dirty=true`. Hai khối giống config sinh dữ liệu, chỉ khác `simulation.py` và `run_v2.py`. Diff `simulation.py` (`d222013`→`e08bdbe`) chỉ chạm phần rút U của APS/RAPS (DEV-018). Trí Tâm viết kết luận (d). Hạn chế còn lại: khối xác nhận không ghi `PYTHONHASHSEED` (WP1). | Hướng dẫn Trí Tâm v1.3 việc 4 | không cần (đổi cách kiểm, không đổi kết quả) | **Bá Thành duyệt 26/11** |

## 1c. Bổ sung ngày 27/11 (sau bài nộp 26/11 của Văn Hoàng)

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ24 | **Không nhận năm tệp Văn Hoàng nộp 26/11 (commit `3785169`, `dd4b0de`, `e7a3ba3`, `0410421`).** Hai CSV mới trái hai sổ thật ngày 22/11: sổ mã review ghi 15/15 `DONG_Y` ngày 25/11 nhưng chỉ có 8 mã (7 dòng «duplicate»), bản v1.1 là 3 `CAN_SUA`, 12 `PENDING`; sổ bất đồng 2 dòng so với 17. D07, D08 ghi «bác sĩ ký 25/11» mà repo không có phiếu hay thư. Văn Hoàng tự revert (lịch sử giữ nguyên); D07, D08 làm lại bản v1.1. Có bằng chứng bác sĩ duyệt thật thì xét lại. | `20261127_NHAN_XET_VAN_HOANG_v1.4.md` mục «Nhận xét bài nộp 26/11»; revert thử trên bản sao: 5 tệp, 72 dòng xoá | — (bài nộp, không phải điểm lệch protocol) | **Bá Thành duyệt 27/11** |
| QĐ25 | **Hướng dẫn v1.4 thay v1.3.** v1.3 (26/11) chưa đẩy lên git, thành viên chưa nhận. v1.4 giữ nội dung v1.3, dời hạn các việc gấp thêm một ngày: Trí Tâm việc 1 → 28/11; Văn Hoàng việc 1–2 → 28/11 (thêm việc 0 revert, hạn 28/11); Minh Hiền việc 1 → 29/11. Hạn khác giữ nguyên. | Ba tệp `20261127_NHAN_XET_*_v1.4.md` | — | **Bá Thành duyệt 27/11** |

## 2. Cập nhật quyết định của v1.1

| QĐ | v1.1 | Nay |
|---|---|---|
| QĐ10 | Guideline v2.2, chờ rà hình thức | Rà 25/11: FAIL năm điểm → QĐ19 |
| QĐ11 | Registry v2.2 khoá | Không đổi. Abstract 9 `legacy_seed` nộp 25/11 (trễ 5 ngày), **PASS** (`BaoCao/TriTam/du_lieu/20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv`). 12 nhóm trùng: QĐ22 |
| QĐ12 | Rules v1.1, chờ hai chữ ký | Minh Hiền ký 25/11. Văn Hoàng chưa ký. Hiệu đính QĐ18 |
| QĐ12b | DEV-056 giao Minh Hiền | **Xong** ở `fa52794` (21/11). Logic test v1.1: 29 test, 2 skip (T2, T6 — Q-A, Q-B đã có luật 16/11, mã đã khớp) |
| QĐ13b | Baseline v1.6 trả sửa → v1.7 | Chưa có v1.7 — **quá hạn 20/11**; đổi cách làm (QĐ23, đã duyệt 26/11), hạn 30/11 |
| QĐ14 | Phần sửa Văn Hoàng PENDING | Register, sổ mã review v1.1 xong (22/11); WP6 trả sửa lần hai (QĐ20); bài 26/11 không nhận (QĐ24) |
| QĐ16 | Cổng WP6 đóng | Không đổi: email GVHD và văn bản phòng khám vẫn chưa vào repo |

## 3. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đang hiệu đính | γ phụ thuộc hash seed chưa xử (mục 5 câu 4 v1.1) | PENDING |
| WP2 | Chờ guideline v2.3 rồi vào B1 | Danh sách B1 v1.0 đã duyệt 27/11 (QĐ21); guideline FAIL rà hình thức; PRISMA v1.1 phần registry PASS, còn số thô trước registry | PENDING |
| WP3 | Kết luận đã hiệu đính | Baseline v1.7 chưa có; kiểm nguồn gốc 26/11 cho thấy đóng được (d) không cần chạy lại (QĐ23) | PENDING (baseline) |
| WP4 | Khoá v1.1 | `CODEBOOK_REVIEW` v1.1: 3 CAN_SUA, 12 PENDING duyệt lâm sàng | PENDING |
| WP5 | Đang làm | Dữ liệu gộp có; kiểm ở HEAD «KHONG DAT» do mã ngoài sổ 23-mã (QĐ17); chưa thử 10–20 ca mới | PENDING |
| WP6 | Phòng khám thay HĐĐĐ (QĐ16) | Hồ sơ v1.1 trả sửa; chưa có văn bản phòng khám | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3 | Đóng |
| WP8 | Rules v1.1 + DEV-056 xong | D09 nộp 21/11; còn chữ ký Văn Hoàng, T2/T6, demo sinh lại | PENDING |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 4. Mười tệp nộp (GVHD mục 8)

| Mã | Tệp hiện có | Người | Trạng thái |
|---|---|---|---|
| D01 | tệp này | Bá Thành | v1.2 nháp |
| D02 | `20261113_WP2_MASTER_REGISTRY_v2.2.csv` | Trí Tâm | Khoá (DEV-053) |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | PENDING — sau B1 |
| D04 | `BaoCao/TriTam/file_nop/20261126_WP2_PRISMA_v1.1.md` | Trí Tâm | Phần registry PASS 26/11; v1.2 (số thô, 12 nhóm) hạn 30/11 |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | PENDING |
| D06 | `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Trí Tâm | Duyệt 16/11 |
| D07 | `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` | Văn Hoàng | PENDING — bản v1.0 26/11 không nhận (QĐ24); làm lại v1.1, hạn 30/11 |
| D08 | `WP6_ETHICS_AND_CASE_PROVENANCE.md` (đang có: hồ sơ v1.1, trả sửa) | Văn Hoàng, Bá Thành | PENDING — bản v1.0 26/11 không nhận (QĐ24); làm lại v1.1, hạn 30/11 |
| D09 | `BaoCao/MinhHien/file_nop/20261121_WP8_PREPILOT_VALIDATION_v1.0.md` | Minh Hiền | Nộp 21/11; mục 1, 3 trả lời ở QĐ17, QĐ18 |
| D10 | `20261116_WEEKLY_REPORT_v1.0.md` | Bá Thành | Bản .md 16/11; chưa có bản mới |

## 5. Việc riêng của Bá Thành (chưa xong)

0. **Ngay 27/11:** commit và đẩy D01 v1.2, ba hướng dẫn v1.4, WP8 v1.1 (bản hiệu đính dòng 120). Chưa đẩy thì thành viên không làm được việc nào (cả ba hướng dẫn đều kiểm bản mới ở bước «Trước khi bắt đầu»).
1. Lưu email GVHD (QĐ16) vào `BaoCao/BaThanh/du_lieu/`.
2. Gửi thư xin văn bản đồng ý của phòng khám (`20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`).
3. Gửi bốn câu hỏi GVHD (mục 5 v1.1).
4. ~~Duyệt danh sách B1 (QĐ21) và ký tệp này.~~ Xong 27/11.
5. ACM (QĐ7): Trí Tâm báo 25/11 chưa nhận phản hồi thư viện UTH. Trả lời Tâm qua Zalo: thư viện đã trả lời chưa.
6. Xác nhận với Minh Hiền việc nhận bài Trí Tâm (DEV-020; Minh Hiền v1.4 việc 7).
7. Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP: đã tra 27/11, có thật, hiệu lực 01/01/2026. Văn Hoàng vẫn phải tự ghi URL và ngày truy cập vào hồ sơ WP6 v1.2.

Hướng dẫn từng thành viên: `20261127_NHAN_XET_MINH_HIEN_v1.4.md`, `…_TRI_TAM_v1.4.md`, `…_VAN_HOANG_v1.4.md` cùng thư mục (thay các bản v1.3 26/11, chưa gửi).
