# Tái lập lượt xác nhận WP3 — gói v1.0 (05/11/2026)

**Kết quả trước.** Chạy lại trên bản mã sạch cho kết quả khớp *từng bit* với lượt chạy `PYTHONHASHSEED=0` của nhóm
(`results/wp3b_confirmatory_20260911`), và khớp *về thống kê* với kết quả of-record. Với of-record thì không thể
khớp từng bit: hash seed lúc đó không được ghi (KNOWN_LIMITATIONS #11, DEV-012). Việc chạy cùng máy với nhóm,
nên chưa phải kiểm tra trên «máy khác».

## 1. Mốc đóng băng
- Tag dự kiến: `v1.0-wp3-confirmatory` → commit `6a230b7` (`6a230b78347c4d5cf36ada65a0cf789834543903`), phiên bản gói `2.1.1`.
- Commit sinh kết quả of-record `results/confirmatory/`: `8473730` (01/09/2026). Mã sau đó đổi (DEV-018: cách rút U của APS/RAPS
  ngẫu nhiên, 29/09); HNCS, flat, CRSVP-3 không đổi hành vi.
- γ khoá: commit `8c26976` (`governance/LOCKED_PARAMETERS.json`).

## 2. Môi trường
Xem `ENVIRONMENT.txt`. Chuẩn đã chốt: Python 3.13 + numpy 2.5.3, `PYTHONHASHSEED=0` (biên bản v1.5 QD2).
Lần chạy này dùng Python 3.14.7 + numpy 2.5.3 (máy không có 3.13) — **lệch chuẩn về Python**.

## 3. Seed và tham số
validation: `seed_offset` 900000, 40 lần lặp, lưới γ `0 · 0,25 · 0,5 · 0,75 · 1 · 1,5 · 2 · 3 · 4 · 6`.
Xác nhận: seed 0..199 (200 lần lặp), n_calibration 150, n_test 300, α 0,10, δ 0,20, 12 ô.
`RANDOMIZE_SEED` = 20260901 (cố định trong `make_confirmatory_configs.py`). `PYTHONHASHSEED=0` bắt buộc.

## 4. Dung sai
**Chưa có dung sai số học được công bố.** Quy tắc đã công bố là F-01 v1.1 (`governance/ARTIFACT_STATUS.csv`): so SHA-256 byte,
SHA-256 sau chuẩn hoá LF, rồi so từng khoá CSV; cấm dùng dung sai để xoá chênh lệch giá trị. Kết luận WP3 chỉ đòi
«không quyết định nào đảo» (KNOWN_LIMITATIONS #11). Gói này vì thế báo chênh lệch tuyệt đối lớn nhất và số MCSE.

## 5. Lệnh và đầu ra kỳ vọng
`sh release/v1.0/reproduce.sh` (4 bước §3 `AGENTS.md`, đúng thứ tự: validation → `select_gamma.py` →
`make_confirmatory_configs.py` → 12 ô → `decision_report.py`). Thời gian: validation ~39 phút, 12 ô ~7–10 phút/ô, tổng ~2 giờ.
Băm SHA-256 của tệp of-record: `OUTPUT_SHA256.csv` (tệp trong git, đã là LF; 28 tệp, khớp bản làm việc).
Kỳ vọng khi `PYTHONHASHSEED=0`:
- `decision_table.csv` mới: cùng giá trị từng ô với `20260911/primary_decision`; so với of-record khác **5 giá trị / 2 ô**
  (`unbalanced_30/high_ambiguity` 1 giá trị, `unbalanced_40/overconfident_shift` 4 giá trị), chỉ đổi giữa `negligible` và `indistinguishable`.
  G2 vẫn 2/12.
- `hncs_minus_flat`, `hncs_minus_crsvp_r3`, `crsvp_r3_minus_flat`: khớp từng bit với lượt 0911.
- `aps_rand_minus_aps`: khác of-record (DEV-018), kể cả lượt 0911.

## 6. Kết quả lần chạy này (bản sạch)
| So với | Phạm vi | Kết quả |
|---|---|---|
| lượt 0911 (`PYTHONHASHSEED=0`) | summary 12 ô, mọi số hữu hạn (không tính APS/RAPS ngẫu nhiên) | chênh lệch tuyệt đối lớn nhất **0**; MCSE chênh **0** |
| lượt 0911 | paired HNCS/flat/CRSVP-3 (252 dòng) | chênh **0**, verdict trùng 252/252 |
| of-record | summary, 12 ô | chênh lớn nhất 0,197 (chỉ số tập), tối đa **3,68 MCSE** (`unbalanced_30/q_mismatch`) |
| of-record | paired | verdict trùng: HNCS-flat 79/84, HNCS-CRSVP3 80/84, CRSVP3-flat 84/84, APS_rand-APS 80/84; chênh lớn nhất 3,82 MCSE (HNCS-flat) |
| of-record | `decision_table.csv` | 10/12 ô khớp tuyệt đối; 2 ô lệch 5 giá trị như mục 5 |
| γ khoá của of-record | chọn lại từ validation chạy mới | **5/12 ô khác**: 30/high_ambiguity 0,75→0,5 · 30/long_tail 0→0,75 · 30/overconfident_shift 0,75→3 · 40/ood_cross_chapter 0,75→3 · 40/overconfident_shift 1,5→0 |

12 ô xác nhận được chạy với γ **của of-record** (không dùng γ chọn lại) để tách hai việc. Hai ô đầu (`30__q_mismatch`, `30__ood_cross_chapter`)
có γ chọn lại trùng γ khoá.

## 7. Test
`PYTHONHASHSEED=0 python -m unittest discover -s tests`: 264 test, 262 đạt, 1 bỏ qua, 1 lỗi môi trường — `test_generate_manifest.GitIgnoredTest`
cần thư mục `.git`, mà `git archive` không có. Log của nhóm ghi «264 đạt, 1 bỏ qua» (265 test) còn bản sạch chạy 264 test: chênh 1 chưa giải thích; chưa chạy trong checkout đầy đủ có `.git`.

## 8. Giới hạn
- Cùng một máy và cùng người với nhóm; chưa chạy trên máy khác, chưa chạy Python 3.13.
- Kết quả of-record không tái lập từng bit (hash seed không rõ); chỉ tái lập thống kê. Việc chọn γ trên validation cũng đổi theo hash seed.
- Lưới rộng 12/30/40 nhãn × 9 kịch bản chưa chạy (xem `docs/KNOWN_LIMITATIONS.md`). Mọi nhãn và cây là tổng hợp.
- Tag và `OUTPUT_SHA256.csv` chỉ có giá trị nếu tag trỏ đúng `6a230b7`.
