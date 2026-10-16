# Kế hoạch dựng lại WP5 theo sổ mã pilot 15 mã

- **Ngày:** 2026-10-16 · **Người soạn:** trợ lý (Claude) theo lệnh Bá Thành · **Theo:** `WP4_CODEBOOK_v1.0` (DEV-033),
  đáp án v0.3 (DEV-034)
- 🟡 **Kế hoạch, chưa làm** (trừ mục 4). Mỗi tệp mới có dòng sai lệch riêng và dòng CHANGELOG.
- Mọi ca là **tổng hợp**.

## 1. Từng tệp phải sửa

| # | Tệp mới | Thay cho | Sửa gì | Kiểm bằng |
|---|---|---|---|---|
| 1 | `du_lieu/<ngày>_WP5_SO_MA_CHO_BAC_SI_v1.4.csv` | v1.3 | 15 dòng, đúng 9 cột của sổ mã bác sĩ, lấy từ `WP4_CODEBOOK_v1.0.csv`. Sửa luôn 17 chỗ «hướng dẫn v1.3» thành v1.6 | So từng ô với bản khoá |
| 2 | `du_lieu/<ngày>_WP5_phieu_bac_si_v1.7.py` (phiếu v1.4) | `…_v1.6.py` | Bảng mã 23 → 15 dòng (`R_FIRST`…`R_LAST`, mọi câu «23 mã»). Trang «Bắt đầu»: thêm cờ chửa ngoài tử cung, luật K21; viết lại câu «ghi mã nào» nếu nhóm chọn B1(a) | Dựng 3 phiếu, điền thử, `doc`, `workbook_check` ĐẠT |
| 3 | `file_nop/<ngày>_WP5_ANNOTATION_PROTOCOL_v1.6.md` và bản Word | v1.5 | Mục 1 trỏ sổ mã v1.4; «23 mã» → «15 mã»; thêm cờ chửa ngoài tử cung, luật K21, luật thay N39; đổi ví dụ ca ngoài sổ mã (đang là TR17, nhật ký 15.9) | Đọc diff; so số từ bản Word |
| 4 | `du_lieu/20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.3.csv` | v0.2 | **Đã làm 16/10:** TR14, TR19 thành `one_supported` (DEV-034) | verify: 13 PASS, 2 FAIL đã biết |
| 5 | `du_lieu/<ngày>_WP4_WP5_verify_v0.3.py` | v0.2 | Trỏ bản khoá và đáp án v0.3; bỏ kiểm «20–25 ứng viên» cho bản khoá; hạn mức theo DEV-034 | Chạy: 0 FAIL |
| 6 | Thư gửi bác sĩ v1.4 | thư v1.3 | Trỏ phiếu v1.4, hướng dẫn v1.6 | Đọc diff |

**Không phải sửa** (đã kiểm bằng tìm chuỗi): `20260921_WP5_workbook_check_v1.2.py` không đọc sổ mã;
`governance/WP8_THRESHOLDS.json` không có ngưỡng theo số mã. `experiments/analyze_pilot.py` nên kiểm lại khi có
dữ liệu pilot.

## 2. Cần quyết trước khi làm mục 2–3

- **B1:** viết lại câu «ghi mã nào» (đề xuất ở biên bản v1.7).
- **B2:** đáp án 5a–5c. Một phần 5b (O00 ở TR08) không còn nữa vì O00 đã bỏ.
- **N73:** mã dễ nhầm của N70 nằm ngoài sổ; hội đồng gọi chung viêm phần phụ/viêm vùng chậu là N70.

## 3. Không đổi

- Gói gán lại D01 từ 28/10 vẫn dùng phiếu v1.2 (23 mã), để chỉ đo độ ổn định (biên bản v1.7 QĐ6).
- Dữ liệu buổi thử (vòng 1, gán lại 15/10) giữ nguyên, không chấm lại theo 15 mã.
