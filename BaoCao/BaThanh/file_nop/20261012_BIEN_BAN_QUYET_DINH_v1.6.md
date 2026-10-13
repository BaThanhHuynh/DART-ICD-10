# Biên bản quyết định — v1.6

- **Ngày:** 2026-10-12
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260929_BIEN_BAN_QUYET_DINH_v1.5.md`
- **Phạm vi:** ký DEV-023 (QĐ1); nghiệm thu bản áp DEV-018 của Trí Tâm (QĐ2); nghiệm thu khoa học
  kết quả chạy bổ sung DEV-018 (QĐ3); ba câu sửa tài liệu Trí Tâm đề xuất (QĐ4).
- **Căn cứ:**
  - `history/2026-10-04.md` mục 4.2, 4.3 — rà kỹ thuật PR #11 và PR #12
  - `BaoCao/TriTam/file_nop/20261005_DEV018_GHI_CHU_AP_v1.0.md` — ghi chú áp, hai chỗ ngoài QĐ1–2
  - `BaoCao/TriTam/file_nop/20261005_DEV018_LF_REVIEW_v1.0.md` — biên nhận hash LF
  - `BaoCao/TriTam/file_nop/20261006_WP3B_BASELINE_REPORT_v1.3.md` — tác động DEV-018, ba câu đề xuất
  - `results/wp3b_dev018_supplementary_20260929/` (`SUPPLEMENTARY_RUN.json`,
    `20261005_SUPPLEMENTARY_RUN_LF_v1.0.json`)
- **Cách làm:** Bá Thành ra lệnh trong phiên 12/10: «ký luôn DEV-023, rà luôn DEV-018». Lượt rà
  độc lập WP3B (DEV-020) do trợ lý AI làm thay Bá Thành, độc lập với tác giả (Trí Tâm). Trợ lý
  không dùng lại kết luận của Trí Tâm: các con số được tính lại bằng mã riêng, và một ô được chạy
  lại từ đầu. Bá Thành ký theo kết quả rà dưới đây.

> 🔴 Không quyết định nào dưới đây đụng tới α, δ, lưới γ, γ đã khoá, ngưỡng go/no-go hay kết quả
> of-record. Vẫn chưa có một ca pilot nào.

## Quyết định 1 — Ký DEV-023

**Ký.** Rà kỹ thuật 04/10 (`history/2026-10-04.md` mục 4.3) không thấy lỗi. Từ `331b3bb` đến
nay, `experiments/analyze_pilot.py`, `experiments/make_fake_pilot.py` và
`tests/test_analyze_pilot.py` không đổi dòng nào. Bộ test chạy lại 12/10 trên môi trường chuẩn QĐ2
(xem QĐ3) vẫn xanh: 263 test, 1 bỏ qua (`test_6`, xem ghi chú QĐ2).

## Quyết định 2 — Nghiệm thu bản áp DEV-018, kể cả hai chỗ ngoài QĐ1–2

**Nghiệm thu.** Trí Tâm xin chấp thuận riêng hai chỗ:

- **Dấu `*,` ở `build_case_sequences`** (buộc truyền `dataset_seed` theo tên): chấp thuận. Cả
  bốn chỗ gọi trong mã (`dart_icd_v2/simulation.py` hai chỗ, `experiments/run_v2.py` hai chỗ)
  đã truyền theo tên, nên hành vi không đổi. Lời gọi thiếu seed bị chặn sớm hơn, đúng ý QĐ1.
- **Trường `u_scheme = "method_dataset_split_v1"` trong `run_metadata.json`**: chấp thuận. Đây là
  nhãn nguồn gốc, không phải công tắc thuật toán.

Từ commit đã chạy (`e08bdbe`) đến nay, `dart_icd_v2/`, `experiments/run_v2.py` và `configs/`
không đổi dòng nào.

Ghi chú không chặn: điều kiện bỏ qua của `test_6` (`history/2026-10-04.md` mục 4.2, ý 1) vẫn đòi
đúng Python 3.13.0. Lần chạy 05/10 của Trí Tâm dùng 3.13.0 nên mốc đóng băng đã thật sự được
kiểm ở đó (263 test, không bỏ qua). Nên sửa cho kiểm chỉ so `3.13` để `.venv313` (3.13.15) cũng
chạy được kiểm này.

## Quyết định 3 — Nghiệm thu khoa học kết quả bổ sung DEV-018

**Nghiệm thu.** Đổi dòng `results/wp3b_dev018_supplementary_20260929` trong
`governance/ARTIFACT_STATUS.csv` sang `complete_scientifically_accepted`. Giới hạn sử dụng giữ
nguyên: không thay raw of-record (DEV-012 phương án A), không vào G2 (DEV-008).

Bằng chứng, đều chạy ngày 12/10 trên `.venv313` (Python 3.13.15, numpy 2.5.3, `PYTHONHASHSEED=0`):

1. **Toàn vẹn tệp:** `20261005_DEV018_summarize_supplement_v0.2.py` kiểm biên nhận hash LF:
   đạt, 12 ô, 4.800 dòng.
2. **Tái lập phân tích tác động:** `20261006_WP3B_DEV018_impact_v1.0.py` chạy lại cho JSON trùng
   nội dung với `20261006_WP3B_DEV018_IMPACT_v1.0.json` (chỉ khác ký tự xuống dòng).
3. **Tính lại bằng mã riêng:** APS ngẫu nhiên (U mới) so với APS không ngẫu nhiên. Kích thước tập
   −63,8 % đến −68,7 %, độ chính xác +143,3 % đến +173,9 % ở `id_moderate` và `long_tail` hai cây.
   Kích thước tăng +45,6 % đến +50,2 % dưới `overconfident_shift`. Cả ba khoảng khớp báo cáo v1.3.
4. **Chạy lại từ đầu một ô** (`unbalanced_30__id_moderate`, 200 seed, APS và RAPS): 400/400 dòng
   trùng từng giá trị với bản đã lưu. Thứ tự dòng khác vì chạy song song 4 tiến trình. Bảng tóm
   tắt lệch tối đa 2,8·10⁻¹⁶ (tương đối), do cộng số thực theo thứ tự khác.
5. **Không lật ô nào của bảng quyết định:** `results/confirmatory/decision_table.csv` không đổi
   từ `8473730`; APS/RAPS nằm ngoài G2 (DEV-008).

**Phát hiện thêm khi rà — DEV-018 dời cả giá trị trung bình, không chỉ độ dao động.** So APS/RAPS
ngẫu nhiên giữa U cũ (`results/wp3b_confirmatory_20260911`) và U mới, ghép theo seed: 89/96 cặp
(ô × họ × chỉ số) dời quá 3 MCSE ghép cặp, và cùng chiều ở mọi ô. Ví dụ ở `id_moderate` và
`long_tail`: intersection coverage từ 0,886–0,899 lên 0,912–0,917; kích thước tập tăng 12–16 %.
Lý do cùng chiều: U cũ là **một** vectơ dùng chung cho mọi ô, mọi cây và mọi seed. Vì vậy mọi số
APS/RAPS ngẫu nhiên tính trên lưới cũ đều là số của một lần rút U. Phát hiện này không đổi kết
luận WP3 (`AGENTS.md` mục 5.2), vì APS/RAPS không vào G2.

## Quyết định 4 — Ba câu sửa tài liệu Trí Tâm đề xuất

Ba chỗ: `docs/DECISION_WP3.md` dòng 96–100, `docs/knowledge/tri_thuc_bay.md` dòng 46–47,
`BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md` dòng 66. Số trong đề xuất đúng (QĐ3 ý 3).
**Chưa áp**, chờ Bá Thành ra lệnh. Khi áp, sửa hai điểm so với đề xuất:

1. Câu cho `DECISION_WP3.md` phải giữ kết quả âm ở OOD: độ chính xác **giảm** −24,1 % đến −30,8 %
   dưới `ood_cross_chapter` (bản cũ ghi −31 % đến −37 %). Đề xuất của Trí Tâm bỏ con số này,
   trái nguyên tắc 6.1.5 (phải báo kết quả âm).
2. Thêm một câu: số cũ là số của một lần rút U dùng chung cho mọi ô (QĐ3, phát hiện thêm), nên
   được thay bằng số bổ sung. Số cũ vẫn giữ trong lịch sử, không xoá.

## Việc tiếp theo

- Trí Tâm (qua Minh Hiền, DEV-020): sửa điều kiện bỏ qua của `test_6` (QĐ2, ghi chú).
- Bá Thành: ra lệnh áp QĐ4; commit và push các thay đổi governance của phiên 12/10.
