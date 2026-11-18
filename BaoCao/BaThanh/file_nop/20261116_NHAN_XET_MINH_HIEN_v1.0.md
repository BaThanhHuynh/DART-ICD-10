# Nhận xét và việc tiếp theo — Minh Hiền · v1.0

- **Ngày:** 2026-11-16 · **Người nhận xét:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ10, QĐ12, QĐ12b.

## 1. Nhận xét

- **A1–A4 đạt.** Báo cáo logic WP8 (`20261112_WP8_LOGIC_TEST_REPORT_v1.0.md`) tìm đúng chỗ yếu. Phát hiện M10-c (mã
  trong một ca không độc lập) đã thành DEV-055: G1b nay đọc trên CI bootstrap theo ca; ngưỡng 0,80 và biên 0,08 giữ nguyên.
- Bốn ca biên Q-A..Q-D đã chốt ở `20261116_WP8_GO_NOGO_RULES_v1.1.md` §2. Em đọc lại xem lời văn có khớp ý em hỏi không.
- Phát hiện 2–5 chưa sửa trong mã; gom vào **DEV-056** (đã ghi, `applied_on` để trống) và giao em.

## 2. Việc làm tiếp

| # | Việc | Xong khi | Hạn |
|---|---|---|---|
| 1 | **Rà hình thức guideline v2.2** (`BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md`): ba quy tắc đọc một nghĩa; ví dụ đúng bảng `MA_LOAI_E v1.0`; không còn chỗ trỏ `MA_LY_DO v0.1`. Không đổi nội dung quy tắc. | Thay dòng «PENDING Hiền rà hình thức» bằng tên, ngày, PASS/FAIL. FAIL thì ghi chỗ sai, báo Bá Thành | 18/11 |
| 2 | **DEV-056 — sửa `experiments/analyze_pilot.py`** theo phát hiện 2–5: (a) validate dừng khi ca thiếu debrief; (b) báo khi mẫu số co lại; (c) cổng sổ mã WP4 v1.1 — docstring quanh dòng 522 còn ghi «not locked yet», `make_fake_pilot.py` còn dùng mã `YY*`/`ZZ*`; (d) nhãn T4; (e) in cả hai mẫu số M09 (Q-D). | 8 test đang FAIL trong `20261112_WP8_logic_test_v1.0.py` chuyển PASS: `test_m01_ca_thieu_debrief`, `test_m01_ma_ngoai_so`, `test_m09_ca_thieu_phan_xu`, `test_m09_ma_ngoai_so`, `test_m09_toan_bo_thieu_debrief`, `test_m10_ma_ngoai_so`, `test_m13_ma_ngoai_so`, `test_g2_khi_chua_co_g1`; bộ test repo vẫn xanh | 23/11 |
| 3 | Ghi ngày vào cột `applied_on` của DEV-056 khi xong. Dòng DEV-056 cũ **không sửa cột `impact`** (đóng băng); đổi hướng thì thêm dòng mới. | Một commit gồm mã + test + `DEVIATION_LOG.csv` | cùng việc 2 |
| 4 | **Ký WP8 v1.1** (§5 của tệp rules) sau khi việc 2 xong. | Hàng «Minh Hiền» có ngày | 23/11 |
| 5 | **D09** `WP8_PREPILOT_VALIDATION.md`: tổng hợp báo cáo logic + kết quả sau DEV-056. | Có tệp, dẫn commit và lệnh chạy | 26/11 |
| 6 | Đợt B: đọc kép B1 (người đọc B) theo guideline v2.2. | Phiếu khoá SHA-256 trước khi so | theo lịch B1 |

## 3. Cách kiểm

```bash
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m unittest discover -s tests
```

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py
```

## 4. Lưu ý

- **Không đổi ngưỡng nào.** Ngưỡng chỉ ở `governance/WP8_THRESHOLDS.json`; sửa thì phải sửa cả rules và DEVIATION_LOG
  trong cùng một commit.
- Viết test trước, thấy FAIL đúng lý do, rồi mới sửa mã.
- Tên tệp mới theo `YYYYMMDD_<WP>_<artifact>_vX.Y`.
