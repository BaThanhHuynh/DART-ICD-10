# WP3 — Kiểm toán kết luận HNCS so với CRSVP-3 · v1.0

- **Ngày:** 2026-11-05 · **Người kiểm toán:** Bá Thành (trợ lý AI soạn và tính lại; Bá Thành ký).
- **Căn cứ:** hướng dẫn GVHD nhận 05/11, mục 5.1–5.3 · `results/confirmatory/paired_comparisons.csv` (336 dòng) ·
  `results/confirmatory/decision_table.csv` · `experiments/decision_report.py` tại `HEAD` (= `6a230b7` về mã).
- **Dùng để làm gì:** đây là **đáp án kiểm** cho `DECISION_WP3_v2` và D06 do Trí Tâm soạn. Bá Thành duyệt bản
  của Trí Tâm bằng cách so với bảng ở mục 2 và danh sách ở mục 4.

## 1. Kết luận

**Nhận xét của GVHD đúng.** Câu «HNCS Pareto-dominates CRSVP-3» ở `docs/DECISION_WP3.md:64` **sai** nếu tính đủ
bảy chỉ số. Số GVHD dẫn khớp từng chữ số với CSV. Kết luận chính của WP3 (giữ HNCS là biến thể có điều kiện)
**không đổi**, vì nó dựa trên so sánh HNCS–flat, không dựa trên CRSVP-3.

## 2. Số đã tính lại từ CSV

| Kiểm | Kết quả | Khớp GVHD |
|---|---|---|
| `decision_table.csv`, HNCS–flat | 2 beneficial · 0 harmful · 10 neutral; hai ô beneficial đều là `q_mismatch` | ✅ |
| `hncs_minus_flat`, 84 dòng | 10 better · 46 indistinguishable · 28 negligible · **0 worse** | — |
| `hncs_minus_crsvp_r3`, 84 dòng | 21 better · 40 indistinguishable · 17 negligible · **6 worse** | ✅ |
| u30 `q_mismatch`, missed_expert_mass | +0,081718 (MCSE 0,002187), **+97,2445 %** | ✅ |
| u40 `q_mismatch`, missed_expert_mass | +0,078754 (MCSE 0,001985), **+92,7132 %** | ✅ |
| u30 `high_ambiguity` | tree_complexity +1,118267 (+40,04 %) · missed_expert_mass +0,052953 (+45,54 %) | GVHD chưa nêu |
| u40 `high_ambiguity` | tree_complexity +1,905033 (+68,66 %) · missed_expert_mass +0,049218 (+38,92 %) | GVHD chưa nêu |
| `q_mismatch`, intersection_coverage | u30 −0,004617 · u40 −0,005433 — **negligible**, vẫn phải ghi | ✅ |
| `ood_cross_chapter`, coverage | HNCS, CRSVP-3 cùng quanh **0,52–0,53**, mục tiêu 0,90 | ✅ |

Sáu dòng `worse` = bốn dòng ở `high_ambiguity` (hai cây × complexity, missed mass) + hai dòng ở `q_mismatch`.

## 3. Vì sao tài liệu viết sai — gốc nằm ở mã, không ở lời văn

- `experiments/decision_report.py:222` — `DOMINANCE_METRICS` chỉ có **bốn chỉ số hiệu quả**: set size, tree
  complexity, extraneous burden, set precision. Hai chỉ số rủi ro (intersection coverage, missed expert mass) không
  có trong danh sách.
- `experiments/decision_report.py:247` — `_beats_baseline` có docstring «Pareto test». Nó trả «yes» cho u30
  `q_mismatch`, u40 `q_mismatch`, u40 `overconfident_shift`. Câu ở `DECISION_WP3.md:64` chép đúng cột này.
- Vậy cột `hncs_vs_crsvp_r3` thật ra là «trội trên bốn chỉ số hiệu quả, không xấu hơn ở chỉ số nào trong bốn».
  Gọi nó là Pareto là gọi sai tên.
- **Không sửa mã hay bảng.** `decision_table.csv` là kết quả of-record đã khoá. Sửa ở lời văn và thêm bảng đủ bảy
  chỉ số dạng bổ sung. Nếu muốn đổi luật trong mã → cần dòng DEV mới, không được làm lặng lẽ.

**Cách đọc đúng — đây là đánh đổi.** Ở `q_mismatch`, cả ba phương pháp đều thoả ngưỡng rủi ro đã khoá
(α = 0,10; δ = 0,20). Missed expert mass: flat 0,180 · HNCS 0,166 · CRSVP-3 0,084 (cây 30 nhãn). CRSVP-3 dùng ít
«ngân sách» bỏ sót hơn hẳn và trả giá bằng tập lớn hơn khoảng 32 %. HNCS dùng gần hết ngân sách để có tập nhỏ hơn.

## 4. Những câu phải sửa (chưa sửa — đây là danh sách cho Trí Tâm)

| Tệp:dòng | Câu hiện tại | Phải thành |
|---|---|---|
| `docs/DECISION_WP3.md:64–66` | «HNCS Pareto-dominates CRSVP-3 in both `q_mismatch` cells… worse than CRSVP-3 in neither» | Không trội Pareto. Nhỏ hơn, đơn giản hơn, chính xác hơn; bỏ sót khối lượng chuyên gia gần gấp đôi (+97 % / +93 %); coverage giảm không đáng kể. Ở `high_ambiguity` HNCS xấu hơn CRSVP-3 ở complexity và missed mass |
| `docs/DECISION_WP3.md`, mục «May be claimed» | «smaller, structurally simpler and more precise … than both flat and CRSVP-3» | Giữ cho flat. Với CRSVP-3: thêm vế «at the cost of roughly twice the missed expert mass, within the locked δ» |
| `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md:111–112` | «HNCS Pareto-trội ở cả hai ô `q_mismatch`» | Bá Thành sửa ngay (tệp của Bá Thành) — xem mục 6 |
| `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md:45` | Hình 1 «Pareto set size × tree complexity» | Bá Thành sửa ở v0.2 — xem mục 6 |
| Bảng 5.5 (Hướng dẫn 31/07) trong báo cáo | dẫn 5.5 hàng 4 như thể đã thoả | Ghi rõ hàng 4 chỉ thoả trên bốn chỉ số hiệu quả |

## 5. Điều kiện để Bá Thành nghiệm thu `DECISION_WP3_v2` + D06 (`WP3_HNCS_RISK_TRADEOFF_REPRO.md`)

1. Bảng đủ **bảy chỉ số × 12 ô × hai đối chứng** (flat, CRSVP-3): mean difference, MCSE, % thay đổi, verdict.
   Số phải khớp `paired_comparisons.csv` — Bá Thành so bằng script, không đọc mắt.
2. Không còn chữ «Pareto» nào áp cho CRSVP-3, trừ khi ghi rõ «trên bốn chỉ số hiệu quả».
3. Có đủ sáu dòng `worse`, kể cả bốn dòng `high_ambiguity`.
4. Giữ kết quả âm OOD (coverage ≈ 0,53, mục tiêu 0,90) và câu «không có bảo đảm conformal dưới dịch chuyển».
5. Ghi phạm vi: chỉ 2 cây × 6 kịch bản đã chạy; lưới 12/30/40 nhãn × 9 kịch bản × nhiều α, δ **chưa chạy**;
   pilot dùng sổ 15 mã nên kết quả mô phỏng 30/40 nhãn không chuyển thẳng sang được.
6. Bản cũ `DECISION_WP3.md` giữ nguyên làm lịch sử; v2 là tệp mới, có dòng CHANGELOG mục «kết quả» và một dòng DEV.

## 6. Hai chỗ Bá Thành tự sửa trong phiên này

- `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md:111–112`: thay câu Pareto bằng câu đánh đổi.
- `BaoCao/BaThanh/file_nop/20261105_WP11_MANUSCRIPT_OUTLINE_v0.2.md`: Hình 1 thêm trục missed expert mass; v0.1
  giữ nguyên.
