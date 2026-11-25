# WP8 — Kiểm script phân tích pilot trước khi có dữ liệu thật (D09), v1.0

Lập 21/11/2026, cập nhật 25/11/2026 (mục 5, điểm 3) (hạn 26/11) · Minh Hiền · việc 5 theo hướng dẫn Bá Thành 18/11 (v1.2)

**Một dòng nộp:** gom bằng chứng `experiments/analyze_pilot.py` đã được kiểm logic và đã sửa các chỗ tìm thấy, trước khi
có ca pilot nào · kiểm bằng logic test v1.1 và bộ test repo, chạy lại ở commit dưới đây · **PASS** (0 FAIL, 0 ERROR).
Mọi số trong tệp này đến từ dữ liệu **giả** (`make_fake_pilot.py`) hoặc ví dụ dựng tay, không phải kết quả thực nghiệm.

## 1. Đã kiểm gì

Báo cáo logic `BaoCao/MinhHien/file_nop/20261112_WP8_LOGIC_TEST_REPORT_v1.0.md`: thuật toán go/no-go của thầy viết thành
hàm tham chiếu, so với mã bằng 29 test và phép so vét cạn 3⁶ tổ hợp đọc dòng. Báo cáo nêu năm phát hiện (mục 4) và bốn
câu hỏi Q-A..Q-D (mục 5). Bá Thành trả lời bốn câu hỏi ở go/no-go v1.1 §2
(`BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`).

## 2. Đã sửa gì

- **DEV-055** (Bá Thành, 16/11): G1b đọc trên khoảng tin cậy bootstrap theo ca thay cho Wilson trên tổng số mã (phát
  hiện 1). Test M10-c chuyển PASS, nên số FAIL của logic test v1.0 giảm từ 9 (12/11) xuống 8 (18/11).
- **DEV-056** (Minh Hiền, commit `fa52794`, `applied_on` 2026-11-21), năm chỗ:
  - **(a)** Ca bất đồng thiếu dòng debrief thì `analyse()` dừng với `SchemaError`.
  - **(b)** Ca vòng 1 thiếu dòng phân xử thì dừng; mẫu số `N_ca` không còn tự co lại.
  - **(c)** `validate()` chặn mã plausibility và `primary_code` không có trong cột `current_code` của
    `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv`. `make_fake_pilot.py` chỉ sinh mã trong sổ, không còn `YY*`/`ZZ*`.
  - **(d)** G1 chưa xác định thì đường đọc dừng ở G1, không ghi «dừng ở G2» (T4).
  - **(e)** Hai báo cáo in M09 trên cả hai mẫu số: mẫu số G1a đọc (`N_ca` trừ ca ngoài sổ, DEV-013) và toàn bộ `N_ca`
    (Q-D). Có test mới trong `tests/test_analyze_pilot.py`, đã thấy FAIL trước khi sửa.
- **Logic test v1.1** (`BaoCao/MinhHien/du_lieu/20261121_WP8_logic_test_v1.1.py`): v1.0 lấy mã ngoài sổ từ chính dữ liệu
  giả, mà (c) đã bỏ các mã đó, nên v1.0 dừng ở `setUpClass`. v1.1 chèn một mã ngoài sổ (`J10`) vào bản sao dữ liệu; bốn
  test «mã ngoài sổ» giữ nguyên điều kiện. Chạy v1.1 trên mã trước DEV-056 (`722936a`) ra đúng 8 FAIL như v1.0.
- Không đổi ngưỡng nào: `git diff governance/WP8_THRESHOLDS.json` rỗng.

## 3. Kết quả

Chạy từ gốc repo, Python 3.10, ở commit mục 4:

```
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261121_WP8_logic_test_v1.1.py
Ran 29 tests
OK (skipped=2)
```

```
PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe -m unittest discover -s tests
Ran 267 tests
OK (skipped=1)
```

| Bộ test | Trước DEV-056 (18/11) | Sau DEV-056 |
|---|---|---|
| Logic test | v1.0: 29 test, 8 FAIL, 2 skip | v1.1: 29 test, 0 FAIL, 2 skip |
| Bộ test repo | 266 OK, 1 skip | 267 OK, 1 skip (thêm test của (e)) |

Hai skip của logic test là T2 (Q-A) và T6 (Q-B), ghi «CẦN QUYẾT» từ 12/11.

## 4. Commit đã chạy

`git rev-parse HEAD` → `fa527940dfb7b0c60d7defb8372ba51a20c6a949`

## 5. Còn mở

1. **Lời văn §2 go/no-go v1.1 và mã lệch nhau ở nhãn dòng dừng.** Bước 2 và 6 đọc ra «G1 chưa xác định → G2 chưa xác
   định → dừng ở G2». Mã sau (d) dừng ở G1 theo DEV-056. Quyết định không đổi: cả hai đều dừng và trưởng nhóm quyết.
2. **T2 và T6 vẫn skip.** v1.1 §2 đã chốt Q-A và Q-B, mã đã làm đúng câu trả lời (T2: chỉ SỬA PROTOCOL; T6: THU HẸP), nhưng
   logic test chưa đổi hai test này thành kiểm tra có điều kiện đạt.
3. **Cổng sổ mã so khớp nguyên mã.** Sổ WP4 v1.1 chỉ có 15 mã 3 ký tự (ví dụ `K35`). Dữ liệu buổi thử WP5 Văn Hoàng đẩy
   lên ngày 22/11 (`origin/main`, `20261122_WP5_GOP_VONG1_LAN2_v1.0`, `20261122_WP5_VONG2_LAN2_v1.1`) cũng chỉ ghi mã 3 ký
   tự, nên rủi ro mã chi tiết kiểu `K35.8` thấp. Nhưng các tệp đó có 6 mã ngoài WP4 v1.1 (`N41`, `O00`, `K81`, `K27`, `N94`,
   `K52`), vì WP5 dùng sổ mã riêng cho bác sĩ. Nếu workbook pilot dùng sổ mã WP5 thay cho WP4 v1.1, `validate()` sẽ dừng.
   Cần Bá Thành và Văn Hoàng xác nhận pilot ghi theo sổ mã nào.
4. **Đường dẫn sổ mã là hằng số trong mã**, không nằm trong `configs/pilot_analysis.json`. Đổi phiên bản sổ mã phải sửa mã
   và cần dòng DEV mới.
5. **Kết quả demo cũ chưa sinh lại.** Các tệp `pilot_gia_v0.*` và `KET_QUA_PILOT_GIA_v0.6` trong
   `BaoCao/MinhHien/du_lieu/` được sinh bằng mã `YY*`/`ZZ*`. Chúng không bị ghi đè; bộ test repo vẫn xanh với chúng.
6. **Logic test v1.0 không còn chạy** trên mã hiện tại (`setUpClass` lỗi). Giữ làm hồ sơ của báo cáo 12/11.
