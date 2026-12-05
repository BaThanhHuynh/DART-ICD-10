# Quyết định và điểm lệch · v1.3 (D01)

- **Ngày:** 2026-11-30 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, theo uỷ quyền trong phiên.
  **Chưa ký.** QĐ26, QĐ27 ghi việc đã kiểm; QĐ28 (hạn mới) chỉ có hiệu lực khi Bá Thành ký.
- **Thay cho:** `20261125_DECISION_AND_DEVIATION_v1.2.md` (giữ nguyên tệp cũ). v1.3 thêm QĐ26–QĐ28, cập nhật trạng
  thái WP, mười tệp nộp và việc của Bá Thành. QĐ1–QĐ25 giữ như v1.2.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.

## 1. Quyết định ngày 30/11

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ26 | **Nhận bốn bài Minh Hiền nộp 28/11 (PR #22).** Việc 2: reader_form v1.1 chặn U02 thiếu `fulltext_needed`, 17 test OK, v1.0 không đổi. Việc 3: logic test v1.2, 29 test OK, 0 skip; T2 = chỉ SỬA PROTOCOL, T6 = THU HẸP. Việc 4: mục CHANGELOG 2026-11-21 trên mục 16/11, mỗi ý có `fa52794`. Việc 5: `pilot_gia_v0.5` sinh lại trên bản sao ra **giống từng byte** bốn CSV; chạy lại `analyze_pilot.py` thoát 0, đầu ra khớp tệp kết quả v0.7 từng dòng («SUA PROTOCOL (dong G3)»). | Commit `91e14ec`, `3a389ee`, `e801405`, `0368782`; kiểm 30/11 ở `60a9952` | — (DEV-058 điểm 4 gồm việc 2; DEV-056 gồm việc 3–5) | **PASS** (Bá Thành kiểm 30/11) |
| QĐ27 | **WP1 — khoanh được dòng làm γ phụ thuộc hash seed.** `dart_icd_v2/simulation.py:146` (`_simulate_annotators`) duyệt `frozenset` theo thứ tự hash rồi rút `rng.random()` cho từng nhãn. Ba họ tập không phụ thuộc hash. Vá bằng `sorted(...)` làm ca và kết quả giống nhau ở mọi hash seed, nhưng **đổi dữ liệu** kể cả dưới seed 0. **Chưa vá mã.** Câu hỏi 4 gửi GVHD kèm phát hiện này (mục 4). | `BaoCao/BaThanh/du_lieu/20261130_WP1_hash_seed_probe_v1.0.py`: 200 ca, hash 0/1/2 → ba mã băm ca khác nhau; có vá → một mã băm. `docs/knowledge/tri_thuc_bay.md` §7.12 | Chưa cấp. Nếu GVHD chọn (b): DEV mới, chạy lại chọn γ + xác nhận như lượt mới | Chờ GVHD |
| QĐ28 | **Hạn mới cho việc quá hạn (đề xuất).** Trí Tâm, Văn Hoàng không nộp bài nào sau 27/11, dù hướng dẫn v1.4 đã lên `origin/main` trước 28/11 (Minh Hiền làm theo được). Hạn mới: Trí Tâm việc 1, 3 → **02/12**; việc 4, 5 → **03/12**. Văn Hoàng việc 0, 1, 2 → **02/12**; việc 3 → **03/12**; việc 4 → **04/12**. Minh Hiền việc 1 → **03/12** (sau Tâm một ngày). B1 cả hai người đọc → **08/12**. Ghi trễ vào báo cáo tuần; không đổi nội dung việc. | Ba tệp `20261130_NHAN_XET_*_v1.5.md`; `git log --since=2026-11-27 -- BaoCao/TriTam BaoCao/VanHoang` ra rỗng | — | **Chờ Bá Thành ký** |

## 2. Cập nhật quyết định của v1.2

| QĐ | v1.2 | Nay |
|---|---|---|
| QĐ12 | Rules v1.1: Minh Hiền ký, Văn Hoàng chưa | Không đổi: Văn Hoàng chưa ký (việc 2, quá hạn 28/11) |
| QĐ12b | DEV-056 xong; logic test v1.1 còn 2 skip | Logic test v1.2: 0 skip (QĐ26) |
| QĐ13b | Baseline v1.7 hạn 30/11 | Chưa nộp; hạn mới 03/12 (QĐ28) |
| QĐ19 | Guideline v2.3 hạn 28/11 | Chưa nộp; hạn mới 02/12. DEV-058 vẫn chờ v2.3 |
| QĐ24 | Văn Hoàng tự revert trước 28/11 | **Chưa revert**: năm tệp 26/11 vẫn ở HEAD `60a9952` |

## 3. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đã khoanh nguyên nhân hash seed | QĐ27; chờ GVHD chọn (a) khai hạn chế hay (b) vá + chạy lại | PENDING |
| WP2 | Chờ guideline v2.3 | reader_form v1.1 sẵn sàng (QĐ26); B1 v1.0 đã duyệt; PRISMA v1.2 chưa nộp | PENDING |
| WP3 | Kết luận đã hiệu đính | Baseline v1.7 chưa nộp (QĐ23 cách kiểm) | PENDING (baseline) |
| WP4 | Khoá v1.1 | `CODEBOOK_REVIEW` v1.1: 3 CAN_SUA, 12 PENDING | PENDING |
| WP5 | Đang làm | Kiểm workbook ở HEAD v1.1 chưa nộp; chưa thử 10–20 ca mới | PENDING |
| WP6 | Phòng khám thay HĐĐĐ (QĐ16) | Hồ sơ v1.2 chưa nộp; chưa có văn bản phòng khám | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3 | Đóng |
| WP8 | Rules v1.1, logic test 0 skip, demo v0.5 chạy | Còn chữ ký Văn Hoàng | PENDING |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 4. Mười tệp nộp (GVHD mục 8)

| Mã | Tệp hiện có | Người | Trạng thái |
|---|---|---|---|
| D01 | tệp này | Bá Thành | v1.3 nháp (v1.2 đã ký 27/11) |
| D02 | `20261113_WP2_MASTER_REGISTRY_v2.2.csv` | Trí Tâm | Khoá (DEV-053) |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | PENDING — sau B1 (08/12) |
| D04 | `BaoCao/TriTam/file_nop/20261126_WP2_PRISMA_v1.1.md` | Trí Tâm | v1.2 hạn 03/12 |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | PENDING |
| D06 | `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Trí Tâm | Duyệt 16/11 |
| D07 | `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` | Văn Hoàng | v1.1 hạn 04/12 |
| D08 | `WP6_ETHICS_AND_CASE_PROVENANCE.md` | Văn Hoàng, Bá Thành | v1.1 hạn 04/12 |
| D09 | `BaoCao/MinhHien/file_nop/20261121_WP8_PREPILOT_VALIDATION_v1.0.md` | Minh Hiền | Nộp 21/11 |
| D10 | `BaoCao/BaThanh/file_nop/20261130_WEEKLY_REPORT_v1.1.md` | Bá Thành | Nháp 30/11 |

## 5. Việc riêng của Bá Thành

Làm trong phiên 30/11: kiểm bài Minh Hiền (QĐ26) · khoanh dòng hash seed (QĐ27) · D10 v1.1 · thư GVHD
`20261130_THU_GVHD_BON_CAU_HOI_v1.0.md` · ba hướng dẫn v1.5.

Còn lại, chỉ Bá Thành làm được (gửi ra ngoài hoặc cần tệp từ hộp thư):

1. Ký tệp này (QĐ28) rồi commit + push D01 v1.3, D10 v1.1, ba hướng dẫn v1.5.
2. Gửi thư GVHD (tệp trên). Lưu email GVHD (QĐ16) vào `BaoCao/BaThanh/du_lieu/`.
3. Gửi thư xin văn bản phòng khám (`20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`); lưu bằng chứng gửi.
4. Zalo: báo ba thành viên có v1.5; trả lời Trí Tâm về ACM; xác nhận với Minh Hiền việc nhận bài Trí Tâm.
5. Khi guideline v2.3 nộp: ghi DEV-058 vào `governance/DEVIATION_LOG.csv` cùng commit (văn bản ở D01 v1.2 mục 1).

Hướng dẫn từng thành viên: `20261130_NHAN_XET_MINH_HIEN_v1.5.md`, `…_TRI_TAM_v1.5.md`, `…_VAN_HOANG_v1.5.md` cùng
thư mục.
