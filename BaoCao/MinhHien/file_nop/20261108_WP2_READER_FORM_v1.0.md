# WP2 — Phiếu đọc mù cho hai người đọc, v1.0

Ngày 08/11/2026 · Minh Hiền · việc A2 theo nhận xét GVHD 05/11 (`GUI_MINH_HIEN v1.2` mục 3.1) · DEV-049

**Một dòng nộp:** dựng phiếu xlsx và script `kiem`/`khoa` chặn bốn lỗi ở mục 3.1 · kiểm bằng 16 test trên bản ghi giả và
7/7 đột biến bị bắt · **PASS** với tiêu chí «phiếu chặn được các lỗi ở 3.1»; **PENDING** để dùng thật (chờ mã E và registry v2).

## 1. Tệp

| Tệp | Vai trò |
|---|---|
| `file_nop/20261108_WP2_READER_FORM_v1.0.xlsx` | Mẫu phiếu trống: sheet `Phieu`, `Ma`, `HuongDan`. SHA-256 `2d181a07632d0ec4ae5ea6d55a750bf5aa1f561c1db1194efc9a7b1345e934d7` |
| `du_lieu/20261108_WP2_reader_form_v1.0.py` | `tao` dựng phiếu từ registry · `kiem` kiểm phiếu đã điền · `khoa` ghi SHA-256 vào nhật ký |
| `du_lieu/20261108_WP2_reader_form_test_v1.0.py` | 16 test `unittest` trên bản ghi giả WP2-T01…T04 |
| `du_lieu/20261108_WP2_MA_LY_DO_v0.1.csv` | Bảng mã lý do: U01–U04 theo GVHD; **chưa có mã E** |

## 2. Cột

Tham chiếu để đọc (không sửa): `record_id`, `title`, `authors`, `year`, `abstract_original`.
Người đọc điền: `reader_id`, `decision` (include / exclude / uncertain), `exclusion_reason`, `uncertainty_reason`,
`unresolved_question`, `supporting_text`, `read_date` (YYYY-MM-DD), `fulltext_needed`, `prior_exposure` (true / false).
Phiếu chỉ chứa bản ghi `screening_eligible = true` của registry; mọi cột `ai_*` của registry bị bỏ khi dựng.

## 3. Lỗi bị chặn (`kiem` thoát mã 1)

| Lỗi theo mục 3.1 | Luật trong script |
|---|---|
| exclude mà thiếu mã E | thiếu mã, hoặc mã không có trong bảng mã |
| uncertain thiếu mã U hoặc thiếu câu hỏi còn treo | mã ngoài U01–U04, hoặc `unresolved_question` trống |
| `record_id` ngoài danh mục chuẩn, hoặc trùng dòng | so với bản ghi đủ điều kiện của registry |
| có cột bắt đầu bằng `ai_` | kiểm tiêu đề cột, không phân biệt hoa thường |

Chặn thêm để kappa đọc được: `decision` ngoài ba giá trị · mã lý do không khớp quyết định (include kèm mã E…) ·
`read_date` sai dạng · cờ true/false sai · nhiều `reader_id` trong một phiếu. **Không có luật nào tự đổi «uncertain»
thành «exclude».** Danh sách thả chọn trong Excel chỉ để tiện; dán đè là vượt qua được, nên `kiem` mới là cổng chặn.

## 4. Khoá phiếu

`khoa` từ chối khi: còn lỗi chặn · còn bản ghi chưa có quyết định (báo đúng số) · bảng mã chưa có mã E · tệp đã khoá
trước đó. Khi khoá: ghi `locked_at, file, sha256, reader_id, n_records, n_include, n_exclude, n_uncertain` vào nhật ký.
Sau khi khoá, `kiem --log` báo lỗi nếu SHA-256 của tệp đổi.

```bash
python du_lieu/20261108_WP2_reader_form_v1.0.py tao --registry <WP2_MASTER_REGISTRY_v2.csv> --reader MinhHien --ma <bang_ma.csv> --output <phieu.xlsx>
python du_lieu/20261108_WP2_reader_form_v1.0.py kiem <phieu.xlsx> --registry <registry.csv> --ma <bang_ma.csv> --log <nhat_ky.csv>
python du_lieu/20261108_WP2_reader_form_v1.0.py khoa <phieu.xlsx> --registry <registry.csv> --ma <bang_ma.csv> --log <nhat_ky.csv>
```

## 5. Kiểm chứng

- `python du_lieu/20261108_WP2_reader_form_test_v1.0.py`: 16 test OK (Python 3.10.6, openpyxl 3.1.5).
- Đột biến: lần lượt tắt 6 luật chặn và luật bỏ cột `ai_` khi dựng phiếu; cả 7/7 đều làm test đỏ. Tệp gốc được khôi phục
  đúng SHA-256 sau đó.
- Mọi kiểm trên đây chạy trên **bản ghi giả**, không phải dữ liệu sàng lọc thật.

## 6. Giới hạn và việc còn treo

1. **Chưa có mã E.** Protocol v1.4 chỉ nêu phạm vi (a)–(d), không có danh sách E01–E0x. Mã E thuộc hướng dẫn sàng lọc v2
   (việc 5.2, hạn 12/11). Tôi không tự đặt mã E. Khi hướng dẫn v2 khoá: lập bảng mã v1.0 (tệp mới), dựng lại phiếu.
2. **Chưa có registry v2** (việc 5.1, hạn 10/11), nên tệp nộp là mẫu trống. Phiếu thật dựng bằng `tao --registry`.
3. Script cần openpyxl, mà `.venv` của repo không có: chạy bằng Python chung của máy, và test không nằm trong `tests/`.
4. `prior_exposure` do người đọc tự ghi. Với tôi: `true` cho 30 bài đọc mù 13/10 và mọi bài có thể đã thấy khi rà PR #16.
