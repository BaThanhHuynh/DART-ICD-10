# Báo cáo Minh Hiền — 2026-09-16

- **Kỳ:** 11/09 → 16/09
- **Nộp muộn:** viết ngày 20/09. Kỳ 16/09 tôi không nộp đúng hạn — Bá Thành nêu trong nhận
  xét 19/09, mục 3 việc (4). Nội dung dưới đây là việc **đã làm trong kỳ**, không phải việc
  của 20/09; việc 20/09 nằm ở báo cáo kỳ 19/09.

## 1. Đã làm

| Việc | Sản phẩm |
|---|---|
| **H4 — rà độc lập lưới 200 seed của Trí Tâm** (việc 6 Bá Thành giao 11/09). Checklist F4 10 ô, tính lại độc lập, không đọc lại từ bảng của Tâm | `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` |
| Script rà và output thô (chỉ đọc; không sửa tệp nào của Tâm, không ghi `governance/`) | `du_lieu/20260915_WP8_h4_confirmatory_check_v0.1.py` · `du_lieu/20260915_WP8_H4_CONFIRMATORY_CHECK_OUTPUT_v0.1.txt` |
| **Trả lời F-01** cho Trí Tâm: chạy lại trên Python 3.10.6, xác nhận cơ chế và **đồng thuận quy tắc so ba tầng** | §5 của tài liệu trên |
| **Sửa một lỗi cùng loại DEV-012 trong mã của chính tôi**: `js_divergence` cộng số thực khi duyệt một `set` → kết quả phụ thuộc `PYTHONHASHSEED` | `experiments/analyze_pilot.py` (`sorted(support)`) + test `HashSeedInvarianceTests` |
| **Đính chính mã sai lệch** DEV-012 → **DEV-013** cho nhánh VH-5, vì Tâm đã dùng DEV-012 từ 12/09 | `20260911_WP8_PHAN_HOI_BA_THANH_v0.1.md` §4.2 + `configs/pilot_analysis.json` |

## 2. Cách kiểm chứng

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260915_WP8_h4_confirmatory_check_v0.1.py
.venv/Scripts/python.exe -m unittest discover -s tests
```

Kết quả thật, dán từ output:

- **Checklist F4: 10/10.** Bảng primary **672/672** giá trị (`mean_difference` + `mcse` của
  336 dòng) khớp khi tính lại độc lập bằng `math.fsum`; bảng bổ sung 0/1 512 dòng lệch.
- **Ghép cặp thật:** MCSE ghép cặp bằng **0,016** lần SE không ghép cặp (trung vị,
  hncs–flat). Cả 12 ô dùng cùng một tập seed cho mọi phương pháp.
- **γ khoá:** 0/7 200 dòng `hncs` lệch khỏi γ đã khoá.
- **G2:** cả lượt of-record lẫn lưới 200 seed đều **2/12** ô có lợi, cùng hai ô
  `q_mismatch` → G2 **không khớp** ở cả hai lượt.
- **F-01:** trên Python 3.10.6 lệch **đúng 2 trường** `baseline_mean`, đúng như cơ chế
  `sum()` trước Python 3.12. Không trường nào dẫn tới quyết định.
- **Hash seed trong mã của tôi:** trước khi sửa, 6 seed cho **5** digest khác nhau; sau khi
  sửa **6/6 giống hệt**. Bộ test khi đó: **181 pass**; mutation check 1/1 — bỏ `sorted()`
  thì test đỏ.

## 3. Chưa làm được

| Việc | Vướng ở đâu |
|---|---|
| Ô 7 của F4 lúc đầu báo «lệch 12/12» | Sai từ phía tôi: script chỉ so hash một chiều. Tâm băm tệp ở dạng CRLF; đổi sang CRLF thì khớp **12/12**. Đã sửa script và ghi lại bài học |
| Nghiệm thu khoa học DEV-008 / quyết DEV-012 | Thuộc Bá Thành, tôi chỉ cung cấp bằng chứng |
| VH-5 bật cờ `out_of_codebook` | Chờ Văn Hoàng trả lời workbook có cột đó không |
| Hai việc mã DEV-014 và DEV-015 | Bá Thành khoá luật ngày 16/09 — **nằm đúng cuối kỳ này**, tôi chưa làm trong kỳ. Đã làm ngày 20/09, xem báo cáo kỳ 19/09 |

## 4. Giả định đã dùng

- Dữ liệu of-record của WP3B là bản trong `results/confirmatory/`, không phải bản chạy lại.
- Ba tầng so sánh (raw bytes → LF bytes → CSV theo khoá) là cách so hợp lệ; tôi **xác nhận**
  chứ không tự đặt ra — luật do Tâm đề xuất, Bá Thành ký thành F-01 v1.1 ngày 19/09.
- `sum()` của Python < 3.12 là phép cộng trái đơn thuần; ≥ 3.12 có bù sai số. Đây là căn cứ
  cơ chế của F-01.

## 5. Kết quả âm / điều không như mong đợi

- **Mã của tôi có đúng lỗi mà tôi vừa đi rà người khác.** Đi tìm DEV-012 trong phần của Tâm
  thì phát hiện `js_divergence` của tôi cũng phụ thuộc `PYTHONHASHSEED`. Lỗi bị che vì báo
  cáo in số đã làm tròn tới 4 chữ số — không lệch ở mức nhìn thấy, chỉ lệch ở bit cuối.
- **Báo động giả ở ô 7.** Tôi suýt báo «12/12 lệch» khi nguyên nhân là kết thúc dòng. Bài
  học đã ghi vào sổ: thử cả hai chiều trước khi tuyên bố lệch.
- **Trùng mã sai lệch lần thứ hai** (sau DEV-008): bản nháp của tôi giữ chỗ DEV-012 trong
  khi Tâm đã dùng mã đó. Quy tắc mới trong sổ: bản nháp ghi «DEV-xxx», không ghi mã cụ thể.

## 6. Đề xuất việc tiếp theo

1. Làm hai việc mã Bá Thành khoá ngày 16/09: đọc ngưỡng từ `governance/WP8_THRESHOLDS.json`
   (DEV-015) và đọc bốn vế theo CI (DEV-014). **Không phụ thuộc ai** → làm ngay kỳ sau.
2. Nâng `WP8_POWER` lên v1.0, vì luật đọc đổi thì con số độ mạnh phải tính lại.
3. Đề nghị Trí Tâm ghi hash **sau khi chuẩn hoá LF**, để ai cũng kiểm lại được từ repo.

---

**Dữ liệu nộp kèm** (§4.1): SAP `20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` ·
`experiments/analyze_pilot.py` · kết quả chạy trên dữ liệu giả
`du_lieu/20260911_WP8_KET_QUA_PILOT_GIA_v0.2.txt` · output rà H4
`du_lieu/20260915_WP8_H4_CONFIRMATORY_CHECK_OUTPUT_v0.1.txt`.
