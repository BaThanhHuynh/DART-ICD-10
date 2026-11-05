# Nghiệm thu độc lập báo cáo WP3B v1.5 của Trí Tâm

Ngày 05/11/2026. Đối tượng: `BaoCao/TriTam/file_nop/20261019_WP3B_BASELINE_REPORT_v1.5.md` (164 dòng, commit `109bd96`).
Trợ lý AI kiểm thay Bá Thành; Bá Thành ký. Phiếu này chưa có hiệu lực cho tới khi Bá Thành đọc và ký.
Không sửa báo cáo của Trí Tâm hay tệp nào khác của nhóm.

## 1. Kết luận

**Số liệu đúng; gửi lại hai chỗ sửa về hồ sơ kiểm chứng, và một điểm còn chờ.**

- 894/896 mục khớp. Toàn bộ 624 số trong ba bảng và 23 mục trong lời văn khớp số tính lại từ raw.
- Hai sai lệch đều nằm ở phần mô tả cách kiểm của Trí Tâm (mục 4), không phải ở số.
- Điểm (d) «cùng input» chỉ đạt ở mức cấu hình; chưa chứng minh được dữ liệu giống từng byte (PENDING).

## 2. Bốn điểm GVHD nêu

| Điểm | Kết luận | Bằng chứng |
|---|---|---|
| (a) Số R4/R5 | **PASS** | Báo cáo dòng 11, 13, 117, 127, 131, 133. MM tăng +0.043153 … +0.069842 ở cả 8 cặp; IC +0.006033 … +0.011417; MCSE lớn nhất 0.003108. Tỉ số nhỏ nhất ΔMM/MCSE = 15.09, nên «hơn 13 MCSE» đúng. High_ambiguity và q_mismatch: APS size −24.3 … −21.1 %, precision +34.5 … +64.1 %; RAPS −20.4 … −11.2 %, +31.3 … +36.0 %. Log dòng 5–24 |
| (b) Lỗi vectơ U (DEV-018) | **PASS** (mã + metadata) | `git show e08bdbe:dart_icd_v2/simulation.py` dòng 320: `default_rng([method.seed, dataset_seed, stream])`. Bản cũ `1bd2026` là `default_rng([method.seed, stream])`, tức một U cho mọi seed. `experiments/run_v2.py@e08bdbe` truyền `dataset_seed=task["seed"]`. 12/12 `run_metadata.json` ghi `u_scheme = method_dataset_split_v1`, commit `e08bdbe`, hash `simulation.py` khớp bản git. Raw: 12 ô đều `randomize=True`, `method_seed=20260901`. Tính lại: 200 vectơ U theo seed 0–199 khác nhau |
| (c) Seed độc lập | **PASS** | Cả 24 cặp (ô × họ) có đủ seed 0–199, không trùng, hai khối cùng cây, kịch bản, n, α, δ. Luồng U là `[20260901, seed, 1 hoặc 2]`; luồng sinh dữ liệu là `default_rng(task["seed"])` (`run_v2.py` dòng 98). Hai luồng khác entropy. Tương quan U–luồng dữ liệu cùng seed: |r| lớn nhất 0.222 (n=150), giữa các seed 0.369: không có quan hệ rõ |
| (d) Cùng input | **PENDING** | Đạt phần cấu hình: `config_snapshot` (cây, kịch bản, 200 lần lặp, n_cal, n_test, α, δ), tham số APS/RAPS và hash mọi tệp nguồn giống nhau ở 12 ô, trừ đúng hai tệp của bản vá DEV-018 (`simulation.py`, `run_v2.py`). 48 hash LF của IMPACT và 24 hash của `SUPPLEMENTARY_RUN.json` tính lại đều khớp. Chưa đạt phần byte: raw không có dấu vân tay dữ liệu; hai khối đều `git_dirty=true`; khối gốc không ghi `PYTHONHASHSEED`; commit gốc khác nhau (`1bd2026` cho 2 ô, `d222013` cho 10 ô). Gián tiếp: tương quan size gốc–DEV018 cùng seed ≥ 0.207 (trung vị 0.379), dịch một seed thì |r| ≤ 0.089, nên ghép theo seed là đúng cặp |

## 3. Số giá trị khớp

| Nhóm | Khớp / tổng |
|---|---|
| Bảng khối (48 dòng × 4 chỉ số × mean, MCSE) | 384/384 |
| Bảng hiệu ghép cặp (24 dòng × 4 × 2) | 192/192 |
| Bảng phần trăm tương đối (24 dòng × 2) | 48/48 |
| Số dòng bảng 48/24/24 | 1/1 |
| Lời văn: khoảng min–max, MM/IC, MCSE, «13 MCSE», chiều OOD/overconfident, 4.800 | 23/23 |
| Nguồn U, metadata, cấu hình, hash, seed | 246/248 |
| **Tổng** | **894/896** |

Dung sai: nửa đơn vị chữ số cuối báo cáo in (6 chữ số ở bảng; 3 chữ số ở phần trăm trong §1; 1 chữ số ở các khoảng).

## 4. Sai lệch

| Mã | Vị trí | Nội dung | Mức |
|---|---|---|---|
| S1 | Báo cáo dòng 99 (và dòng 101) | Ghi «Ngày 19/10 chạy lại … Python 3.13.0 / NumPy 2.5.3». Log được dẫn (`20261014_WP3B_NUMPY_CHECK_v1.0.txt`, dòng 1–4) ghi chạy 14/10, Python 3.12.14, NumPy 2.3.5. Không có log 19/10 nào trong `BaoCao/TriTam/du_lieu/`. Dòng 101 lại nói «Log ghi Python và NumPy thực tế» | Phải sửa |
| S2 | `20261019_WP3B_V1_5_CHECK_v1.0.json`, trường `new_sha256` | Ghi `9575c20f…`; hash LF của báo cáo hiện tại là `8ec9397c…`. Biên nhận không trỏ đúng bản đang nộp | Phải sửa |

Cách sửa gợi ý: S1 nêu đúng ngày, Python và NumPy của log đã có, hoặc đính kèm log mới của lần chạy 19/10. S2 sinh lại biên nhận trên bản cuối.

## 5. Giới hạn của lần kiểm này

- Không chạy lại mô phỏng. Chỉ tính lại từ raw `simulation_v2_runs.csv` của hai khối.
- Môi trường của tôi: Python 3.14.7, NumPy 2.5.3 (không phải môi trường chuẩn của nhóm). Việc tính chỉ đọc CSV nên không phụ thuộc.
- Raw không lưu vectơ U và không có dấu vân tay dataset. (b) dựa trên mã tại commit và metadata, không phải trên giá trị U đã dùng. Hai khối đều chạy ở cây làm việc «dirty».
- Lượt chạy lại một ô (`unbalanced_30__id_moderate`, 400/400 dòng trùng) là của phiếu 15/10 (R3), không lặp lại ở đây.
- Log «768 giá trị khớp» của Trí Tâm không được dùng làm bằng chứng. Script này tự tính và không import script của Trí Tâm.
- Không xét lại DEV-012, không nâng supplementary thành of-record, không kiểm các tiêu đề «Randomization quan trọng hơn…» (thuộc quyền Bá Thành).

## 6. Việc tiếp theo

1. Gửi S1, S2 cho Trí Tâm (qua Minh Hiền) để ra bản v1.6 hoặc bản đính chính.
2. Điểm (d): quyết định có chạy lại thêm ô nào ngoài `unbalanced_30__id_moderate` (để (d) chuyển thành PASS), hay chấp nhận ghi «PENDING, có giới hạn» khi nộp GVHD.
3. Bá Thành đọc, ký.

Tệp: script `BaoCao/BaThanh/du_lieu/20261105_WP3B_nghiem_thu_v1.5.py`; log `BaoCao/BaThanh/du_lieu/20261105_WP3B_NGHIEM_THU_LOG_v1.0.txt` (Python 3.14.7, NumPy 2.5.3, 05/11/2026 11:49 +07).
