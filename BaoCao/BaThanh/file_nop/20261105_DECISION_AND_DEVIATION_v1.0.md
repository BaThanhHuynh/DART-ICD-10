# Quyết định và điểm lệch sau hướng dẫn GVHD ngày 05/11/2026 · v1.0 (D01)

- **Ngày:** 2026-11-05 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI; Bá Thành đọc và ký.
- **Căn cứ:** `Huong_dan_DART_ICD10.md` của GVHD (nhận 05/11, chưa đưa vào repo) · báo cáo tuần 1
  `BaoCaoTuan_01_DART-ICD-10_20261021.docx` · nhật ký `history/2026-10-22.md` mục 22.14.
- **Quy tắc của tệp này** (GVHD mục 8): mỗi dòng «xong» phải dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL /
  PENDING. Còn PENDING thì không nâng lên DONE.

## 1. Đối chiếu nhận xét của GVHD với repo

| # | GVHD nói | Kiểm bằng | Kết quả |
|---|---|---|---|
| 1 | HNCS–flat: 2 beneficial · 0 harmful · 10 neutral; hai ô beneficial là `q_mismatch` | `results/confirmatory/decision_table.csv` | ✅ Đúng |
| 2 | 84 so sánh HNCS–CRSVP-3, 6 dòng worse; MEM +0,081718 (+97,2445 %) và +0,078754 (+92,7132 %) | `paired_comparisons.csv` | ✅ Đúng từng chữ số. Thêm: 4/6 dòng worse nằm ở `high_ambiguity`, GVHD chưa nêu |
| 3 | Câu «HNCS Pareto-dominates CRSVP-3» sai | `docs/DECISION_WP3.md:64`; `experiments/decision_report.py:222,247` | ✅ Sai. Gốc: hàm «Pareto test» chỉ xét 4 chỉ số hiệu quả |
| 4 | OOD coverage ≈ 0,53 | `paired_comparisons.csv` | ✅ 0,52–0,53 |
| 5 | Baseline v1.5 chờ Bá Thành nghiệm thu; «768 giá trị khớp» là số nhóm tự kiểm | `20261105_WP3B_NGHIEM_THU_BAO_CAO_V1.5_v1.0.md` | ✅ Đã kiểm độc lập hôm nay — mục 3, QĐ4 |
| 6 | Commit đã khai `6a230b7`; 264 pass, 1 skip | `git show --stat 85a78bb`; chạy lại bản sạch | ✅ Sau `6a230b7` mã không đổi. Nhưng of-record sinh từ `8473730` (01/09), không phải `6a230b7` — mục 3.1 |
| 7 | WP8 mâu thuẫn «dòng đầu khớp là quyết định» với G6 «không chặn G1» | `WP8_GO_NOGO_RULES_v1.0.md:87` và `:94` | ✅ Có mâu thuẫn |
| 8 | Tài liệu bỏ qua kiểm tra phiếu lưu bằng openpyxl | `BaoCao/VanHoang/file_nop/20261014_WP5_BAO_CAO_VONG1_v1.0.md:62` | ✅ Có |
| 9 | Gán lại 7 ca «ngày 15–16/10, sau debrief một ngày» | DEV-030 | ⚠️ Lệch nhỏ: repo ghi gán lại **15/10, cùng ngày** buổi trao đổi, một ngày sau vòng 1. Kết luận «chỉ mô tả» không đổi |
| 10 | Ba con số 670 / 668 (191–477) / v0.14 (580–11–79) thuộc ba snapshot | — | PENDING: Trí Tâm đối soát (`COUNT_RECONCILIATION`) |
| 11 | Chưa hội đồng nào cam kết tiếp nhận | `docs/knowledge/trang_thai_wp.md` dòng WP6 ghi 16/10 «Bá Thành báo HĐĐĐ đã xác nhận» | ⚠️ Ghi chú 16/10 **không có văn bản** → rút lại; cổng WP6 đóng |

## 2. Đề xuất tinh chỉnh so với hướng dẫn

1. **WP3 — sửa đúng gốc, không sửa bảng khoá.** Cột `hncs_vs_crsvp_r3` là «trội trên 4 chỉ số hiệu quả». Lời văn mới
   nói đây là **đánh đổi trong ngân sách rủi ro**: ở `q_mismatch` cả ba phương pháp đều dưới δ = 0,20; MEM flat 0,180
   · HNCS 0,166 · CRSVP-3 0,084; CRSVP-3 trả bằng tập lớn hơn ~32 %. Đổi luật trong mã chỉ khi có dòng DEV.
2. **WP2 — tập huấn dùng 30 bài đã đọc mù 13/10** (vốn đã bị tiếp xúc) cộng tới 20 bài mới; loại khỏi kappa chính.
   Ba bất đồng cũ (WP2-610, -141, -589) giải trong tập huấn, không cần họp riêng.
3. **WP2 — người phân xử cũng có `prior_exposure`.** Bá Thành đã thấy đầu ra AI. Đề nghị GVHD chọn: chấp nhận Bá
   Thành có gắn cờ, hay chỉ định người ngoài (mục 8).
4. **WP2 — khối lượng.** ~670 bản ghi × 2 người trong Đợt B ≈ 50 bản ghi/người/ngày. Nếu trễ, báo số thật.
5. **WP5 — 10–20 ca thử mới soạn theo mẫu siêu dữ liệu nguồn ca của pilot** (GVHD 4.2.4), để lượt thử đồng thời là
   chạy thử quy trình nguồn ca.
6. **WP8 — thứ tự xét G3 → G1 → G2 → G4/G5 → G6 (cộng thêm)**, viết thành mã giả và test trước; ngưỡng giữ nguyên.
7. **Trạng thái WP1, WP3 hạ từ «Xong» xuống «Đang hiệu đính»** cho tới khi tag được đẩy lên, tái lập PASS và
   `DECISION_WP3_v2` được nghiệm thu — theo quy tắc PENDING ≠ DONE của GVHD.

## 3. Quyết định

| QĐ | Nội dung | Bằng chứng | Trạng thái |
|---|---|---|---|
| QĐ1 | **WP7 NO-GO / pending.** Chỉ mở khi đủ 7 điều kiện GVHD 4.3 và có biên bản GO TO PILOT. | — | PENDING |
| QĐ2 | **WP2 sàng lọc lại toàn bộ** bằng hai người độc lập (Trí Tâm A, Minh Hiền B); AI không khuyến nghị; tập huấn tách khỏi kappa chính. | `governance/DEVIATION_LOG.csv` DEV-049 | Đã ghi DEV |
| QĐ3 | **WP3 giữ kết luận** «HNCS là biến thể có điều kiện». Rút câu Pareto. Trí Tâm soạn `DECISION_WP3_v2` + D06; đáp án kiểm là tệp kiểm toán. | `20261105_WP3_KIEM_TOAN_KET_LUAN_HNCS_v1.0.md` | PENDING (chờ v2) |
| QĐ3b | Hai chỗ Bá Thành tự sửa: câu Pareto trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md:111`; dàn ý bài v0.2. | `20261105_WP11_MANUSCRIPT_OUTLINE_v0.2.md` | Xong |
| QĐ4 | **Baseline v1.5:** số liệu nghiệm thu (894/896 khớp, a–c PASS); trả Trí Tâm sửa S1 (log dẫn sai ngày/phiên bản), S2 (hash biên nhận lệch) → v1.6. Điểm «cùng input» PENDING, ghi vào giới hạn. | `20261105_WP3B_NGHIEM_THU_BAO_CAO_V1.5_v1.0.md` + script + log ở `du_lieu/` | Trả sửa |
| QĐ5 | **Đóng băng `6a230b7`:** tag cục bộ `v1.0-wp3-confirmatory` (chưa đẩy lên remote); gói `release/v1.0/`. | `git tag -l -n1` · `release/v1.0/REPRODUCE.md` | Xem mục 3.1 |
| QĐ6 | **WP6:** nhóm tự hỏi 2–3 hội đồng; thay cách «nhờ thầy» ngày 21/10. Cổng WP6 mở chỉ khi có văn bản quyết định có số, ngày. | `20261105_WP6_THU_HOI_HDDD_v1.0.md` | Chờ Bá Thành gửi |
| QĐ7 | **WP2 nguồn:** hỏi thư viện UTH về Scopus, WoS, toàn văn IEEE/ACM bằng văn bản. | `20261105_WP2_THU_THU_VIEN_UTH_v1.0.md` | Chờ Bá Thành gửi |
| QĐ8 | **WP8:** giữ ngưỡng; Minh Hiền viết thuật toán + test. Đổi hành vi mã → dòng DEV + `WP8_GO_NOGO_RULES` v1.1. | — | PENDING |
| QĐ9 | **WP5:** lượt gán lại 7 ca chỉ mô tả (DEV-029, DEV-030 giữ nguyên); thử mới 10–20 ca sau khi bác sĩ duyệt hướng dẫn. | — | PENDING |

### 3.1. Kết quả chạy lại trên môi trường sạch (QĐ5)

**PENDING** — `20261105_WP3_TAI_LAP_MOI_TRUONG_SACH_v1.0.md`, gói `release/v1.0/` (ENVIRONMENT, reproduce.sh,
OUTPUT_SHA256 28 tệp, REPRODUCE).

- Bản sạch `git archive 6a230b7`, venv mới, Python 3.14.7 + numpy 2.5.3. Máy **không có Python 3.13** — lệch môi trường
  chuẩn (biên bản v1.5); `.venv` của repo cũng là 3.14.7. Test: 262 đạt, 1 bỏ qua, 1 lỗi môi trường
  (`GitIgnoredTest` cần thư mục `.git`). Chạy đủ bốn bước §3 đúng thứ tự, đủ 12 ô (~2 giờ).
- Khớp **từng bit** với lượt `results/wp3b_confirmatory_20260911` (`PYTHONHASHSEED=0`): verdict 252/252,
  `decision_table` giống hệt.
- Với of-record (commit `8473730`, 01/09; hash seed không được ghi — DEV-012): chỉ khớp thống kê. Mean lệch tối đa
  3,68 MCSE; verdict ghép cặp HNCS–flat 79/84, HNCS–CRSVP-3 80/84; `decision_table` khớp 10/12 ô, 2 ô lệch 5 giá trị
  (`negligible` ↔ `indistinguishable`). **Kết luận G2 (2/12 ô có lợi) không đổi.**
- 🔴 **Phát hiện mới:** chạy lại bước validation (hash seed 0) chọn γ khác γ đã khoá ở **5/12 ô** (ví dụ u30
  `high_ambiguity` 0,75 → 0,5; u30 `long_tail` 0 → 0,75; u30 `overconfident_shift` 0,75 → 3 — Bá Thành đã so trực tiếp
  hai tệp khoá). Thủ tục chọn γ không tái lập được từ mã khi không biết hash seed. γ đã khoá vẫn hợp lệ vì khoá trước
  lượt xác nhận, nhưng phải khai là giới hạn. Nguyên nhân gốc đã tìm ra (nhật ký 5.6): `dart_icd_v2/simulation.py:146` duyệt một `frozenset` nhãn trong lúc rút
  `rng.random()`, nên thứ tự rút số đổi theo hash seed. Đề xuất: ghi `PYTHONHASHSEED` vào tệp khoá; sửa dòng 146
  (duyệt theo thứ tự đã sắp xếp) chỉ khi GVHD chọn hướng (b) — đổi mã cần DEV và chạy lại. Trình GVHD ở mục 8 câu 4.
- Chưa kiểm: máy khác, Python 3.13, lưới rộng 12/30/40 nhãn × 9 kịch bản.

## 4. Trạng thái từng WP

| WP | Trạng thái mới | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đang hiệu đính | Tag cục bộ có, chưa đẩy · tái lập khớp bit với lượt hash seed 0, of-record chỉ khớp thống kê · γ phụ thuộc hash seed (mục 3.1) | PENDING |
| WP2 | Đang làm — sàng lọc lại | DEV-049; registry v2, hướng dẫn v2, đọc kép, PRISMA mới chưa có | PENDING |
| WP3 | Đang hiệu đính | Kiểm toán xong; chờ `DECISION_WP3_v2`, D06, v1.6 | PENDING |
| WP4 | Khoá v1.1, chờ bác sĩ duyệt lâm sàng từng mã | `CODEBOOK_REVIEW` chưa có | PENDING |
| WP5 | Đang làm | Sổ bất đồng, phản hồi D01, thử 10–20 ca mới chưa có | PENDING |
| WP6 | Đang làm — chưa có hội đồng tiếp nhận | Thư hỏi đã soạn, chưa gửi | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3 | Đóng |
| WP8 | Đang làm | Test logic G1–G6, M10 chưa có | PENDING |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 5. Đối chiếu việc hẹn 24/10–28/10 trong báo cáo tuần 1

Repo không có commit nào từ 24/10 đến 04/11. Việc đã làm ngoài repo thì người phụ trách nộp bằng chứng.

| # | Việc hẹn | Hạn | Người | Bằng chứng | Trạng thái → xử lý |
|---|---|---|---|---|---|
| 1 | Gửi thầy báo cáo + zip | 22/10 | Bá Thành | GVHD đã phản hồi | Xong |
| 2 | Thống nhất 3 bài bất đồng WP2 | 24/10 | Minh Hiền, Trí Tâm | Không có | Quá hạn → gộp vào tập huấn (đề xuất 2) |
| 3 | Rà commit `4815ab0`, sửa dòng «chờ sổ mã» (`analyze_pilot.py:1721`) | 28/10 | Minh Hiền | Không có | Quá hạn → hạn mới 07/11 |
| 4 | Rà baseline v1.5 | 28/10 | Bá Thành | Tệp nghiệm thu 05/11 | Trễ 8 ngày → xong, trả sửa S1, S2 |
| 5 | Gửi D01 gói gán lại + ba câu 5a–5c; hướng dẫn v1.8 | từ 28/10 | Văn Hoàng | Không có | Quá hạn → hạn mới 07/11 |
| 6 | Hồ sơ WP6 sau phản hồi của thầy | sau phản hồi | Bá Thành, Văn Hoàng | Thư hỏi 05/11 | Đang làm |
| 7 | 15 truy vấn IEEE, ACM; hỏi thư viện UTH | 28/10 | Trí Tâm, Bá Thành | Thư thư viện 05/11; truy vấn không có | Quá hạn → truy vấn hạn 12/11 |
| 8 | Sàng lọc lại WP2 theo phương án thầy chọn | sau phản hồi | Trí Tâm, Minh Hiền | DEV-049 | Đợt B |

## 6. Lịch cập nhật

| Đợt | Thời gian | Bá Thành | Minh Hiền | Trí Tâm | Văn Hoàng |
|---|---|---|---|---|---|
| A | 05/11–12/11 | D01 · kiểm toán WP3 · nghiệm thu v1.5 · tag + gói tái lập · gửi 2 thư, lưu bằng chứng · phát Word giao việc | Việc trễ `4815ab0` (07/11) · phiếu đọc mù (08/11) · test logic WP8 (12/11) · rà kappa | Sao lưu + registry v2 + đối soát (10/11) · hướng dẫn v2 (12/11) · `DECISION_WP3_v2` + D06 (12/11) · baseline v1.6 (08/11) · IEEE/ACM (12/11) | Gửi D01 (07/11) · sổ bất đồng · `CODEBOOK_REVIEW` · `WP6_DOSSIER_v1` |
| B | 13/11–26/11 | Theo dõi hội đồng · phân xử WP2 · cùng Minh Hiền kiểm WP3 · duyệt WP8 | Tập huấn · đọc kép · conflicts · kappa mới · D09 | Tập huấn · đọc kép · PRISMA mới · ma trận tính mới | Sửa phiếu/hướng dẫn · thử 10–20 ca mới · D07 · D08 |
| C | Sau khi WP2/WP5/WP6 đạt cổng | Biên bản GO/NO-GO cùng GVHD | Chạy WP8 nếu GO | Viết WP11 | Pilot nếu GO |

Thời hạn đạo đức phụ thuộc văn bản của hội đồng; không có ngày tự động mở pilot.

## 7. Mười tệp nộp kèm báo cáo tiếp theo (GVHD mục 8)

| Mã | Tệp | Người | Hạn | Trạng thái |
|---|---|---|---|---|
| D01 | tệp này | Bá Thành | 05/11 | v1.0 |
| D02 | `WP2_MASTER_REGISTRY_v2.csv` | Trí Tâm | 10/11 | PENDING |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | 26/11 | PENDING |
| D04 | `WP2_PRISMA_SEARCH_LOG_v2` | Trí Tâm | 26/11 | PENDING |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | sau Đợt B | PENDING |
| D06 | `WP3_HNCS_RISK_TRADEOFF_REPRO.md` | Trí Tâm (Bá Thành duyệt) | 12/11 | PENDING |
| D07 | `WP5_CLINICAL_REVIEW_AND_NEW_TRIAL.md` | Văn Hoàng | 26/11 | PENDING |
| D08 | `WP6_ETHICS_AND_CASE_PROVENANCE.md` | Văn Hoàng, Bá Thành | 26/11 | PENDING |
| D09 | `WP8_PREPILOT_VALIDATION.md` | Minh Hiền | 26/11 | PENDING |
| D10 | `WEEKLY_REPORT_202611XX.docx` | Bá Thành | cuối Đợt A | PENDING |

## 8. Cần GVHD quyết

1. Người phân xử WP2: chấp nhận Bá Thành (có cờ `prior_exposure`) hay chỉ định người ngoài?
2. Dùng 30 bài đã đọc mù 13/10 làm tập huấn (loại khỏi kappa chính) có được không?
3. Nếu thư viện UTH xác nhận không có Scopus/WoS: thầy duyệt protocol amendment dùng OpenAlex/Semantic Scholar +
   truy trích dẫn?
4. γ chọn lại phụ thuộc hash seed (mục 3.1): thầy muốn (a) chỉ khai giới hạn, hay (b) sửa mã bỏ phụ thuộc thứ tự
   hash rồi chạy lại chọn γ + xác nhận như một lượt mới có dòng DEV?
