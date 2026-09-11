# Schema dữ liệu pilot — đề xuất v0.3

- **Ngày:** 2026-09-11
- **Người đề xuất:** Minh Hiền (Statistics)
- **Thay thế:** `20260911_WP8_PILOT_SCHEMA_v0.2.md` (giữ nguyên, không ghi đè)
- **Căn cứ:** nhận xét của Bá Thành ngày 11/09 · DEV-011 · bản nháp VH-5 của Văn Hoàng

Định nghĩa trường vẫn như v0.1, và các thay đổi của v0.2 vẫn còn hiệu lực. Tệp này chỉ ghi
phần đổi thêm. Như hai bản trước: **workbook thắng** — nếu workbook thật có hình dạng khác thì
sửa phần phân tích, không sửa ngược lại.

---

## 0. Có gì đổi so với v0.2

| # | Mục | Đổi gì |
|---|---|---|
| 1 | Khoảng cách test–retest | ✅ **Chốt 14 ngày** (DEV-011). Tôi xác nhận chỗ Bá Thành sửa ở §2.1 của v0.2 — §1 |
| 2 | Ràng buộc script kiểm | `analyze_pilot.py::validate` kiểm, dữ liệu vi phạm thì **dừng** — §2 |
| 3 | VH-5 | Hai cột **tuỳ chọn**, cài sẵn nhưng đang tắt — §3 |
| 4 | Mâu thuẫn mới lộ ra | Quy tắc `primary_code` của v0.1 ngược với hướng dẫn 9.3 — §4, hỏi Văn Hoàng (**VH-6**) |
| 5 | Xuống dòng | CSV phải là UTF-8, xuống dòng **LF** — §5 |
| 6 | Bác sĩ chính | Mã ẩn danh của bác sĩ chính phải chốt **trước khi vòng 1 kết thúc** — §6 |

---

## 1. Xác nhận khoảng cách 14 ngày

Bá Thành đã sửa §2.1 của v0.2 thành `K = 14` theo DEV-011. Tôi đã đọc lại và xác nhận là
đúng. Vì sửa tại chỗ nên v0.2 còn sót hai chỗ chưa cập nhật: câu dẫn «Ràng buộc trong schema
**tạm giữ**», và dòng «Khoảng cách test–retest 7 hay 14 ngày» ở bảng §8 vẫn ghi là đang chờ.
Tôi không sửa v0.2. Bản có hiệu lực là v0.3, và theo v0.3 thì việc này **đã chốt**:

```
annotated_at(i, r, 2) − annotated_at(i, r, 1)  ≥  14 ngày      (retest_min_days, DEV-011)
```

---

## 2. Ràng buộc script kiểm — vi phạm thì dừng, không bỏ qua

Chạy trước khi tính bất kỳ đại lượng nào. Script in **mọi** vi phạm trong một lượt (không chỉ
lỗi đầu tiên), thoát với mã 1 và không tính gì. Ba dòng đánh dấu **[BT]** là ba ràng buộc Bá
Thành yêu cầu ngày 11/09.

| Bảng | Ràng buộc | Nguồn |
|---|---|---|
| `annotations` | `(case_id, annotator_id, round)` duy nhất | v0.1 §2 · hướng dẫn 9.3 «Dòng trùng» |
| | `round ∈ {1, 2}` · `annotated_at` là ngày ISO 8601 | v0.1 §2 · 9.3 «Thiếu timestamp» |
| | **[BT]** vòng 2 cách vòng 1 ≥ 14 ngày, cùng bác sĩ; có vòng 2 thì phải có vòng 1 | v0.2 §2.1 · DEV-011 |
| `plausibility` | `(case_id, annotator_id, round, code)` duy nhất | v0.1 §3 |
| | `class ∈ {supported, conditional, contradicted}` · `points` là số nguyên 0..100 | v0.1 §3 |
| | **[BT]** mã `conditional` và `contradicted` có **0** điểm | v0.2 §3 · hướng dẫn dòng 293 |
| | **[BT]** tổng điểm các mã `supported` của một phiếu = **100** | v0.2 §3 · 9.3 |
| | phiếu `INSUFFICIENT` **không** có mã `supported` nào | v0.2 §3 · 9.3 |
| `adjudication` | bắt buộc có khi `adjudication_present = true` | v0.2 §4 |
| cột VH-5 | có mặt **đúng khi** cờ bật — xem §3 | v0.3 |

**Vì sao phải dừng, không được lặng lẽ bỏ qua.** Mỗi dòng bị bỏ qua đều làm đổi một con số
mà quyết định dựa vào. Ví dụ đã xảy ra thật: dữ liệu giả v0.1 (nộp 09/09) có mã `ZZ1.2` vừa
`supported` vừa `conditional` trong cùng một phiếu. `m10_class_label_retest` đã âm thầm lấy
dòng sau đè lên dòng trước. Bộ kiểm mới bắt được lỗi này ngay lần chạy đầu.

**Hai ràng buộc chưa kiểm, và lý do:**

- *Mã thuộc sổ mã WP4* (v0.1 §3): sổ mã chưa khoá (A7). Khi Văn Hoàng khoá v1.0, sẽ thêm
  đường dẫn sổ mã vào cấu hình rồi bật phép kiểm này.
- *Quy tắc `primary_code`*: xem §4.

---

## 3. VH-5 — hai cột tuỳ chọn, cài sẵn, đang tắt

| Bảng | Cột | Kiểu | Chỉ có khi |
|---|---|---|---|
| `annotations` | `out_of_codebook` | bool | `out_of_codebook_flag = true` |
| `adjudication` | `out_of_codebook_final` | bool | như trên |

- Cờ **tắt** mà dữ liệu vẫn có cột → **dừng**, vì nếu chạy tiếp thì cột đó bị bỏ qua lặng lẽ.
- Cờ **bật** mà thiếu cột → **dừng**.
- Khi bật: `M03` loại ca ngoài sổ mã khỏi tử số; trong `M02`, `OUT_OF_CODEBOOK` là hạng mục riêng
  ở bản chính và bị loại ở bản nhạy cảm (theo đúng quy tắc Q3); mẫu số của `M03`, `M05`, `M09`
  lấy theo `out_of_codebook_denominator` — **chờ Bá Thành chốt**. Chưa chốt mà bật cờ thì
  script từ chối chạy.
- Nếu nhóm chọn phương án kia trong đề xuất của Văn Hoàng — **loại ca ngoài sổ mã ngay ở bước
  chọn ca** — thì cờ để tắt và schema không đổi gì.

---

## 4. Mâu thuẫn mới: quy tắc `primary_code` — VH-6

| Nguồn | Nói gì |
|---|---|
| Schema v0.1 §2 | `insufficient = true` ⟺ `primary_code` rỗng — **hai chiều** |
| Hướng dẫn 31/07 §9.3 | «Primary code phải nằm trong supported codes» |

Xét một ca **chỉ có mã `conditional`**: `A_sup = ∅` nhưng không phải `INSUFFICIENT` — chính là
giả định 1 trong báo cáo WP4 của Văn Hoàng. Theo 9.3, không có mã chính nào hợp lệ, nên
`primary_code` phải để rỗng. Nhưng theo chiều ngược của v0.1, `primary_code` rỗng thì ca phải
là `INSUFFICIENT`. Hai quy tắc không thể cùng đúng.

Vì vậy tôi **chưa** cài phép kiểm `primary_code`. Thay vào đó, script đếm và in số phiếu vòng 1
**không có mã chính mà không phải `INSUFFICIENT`** — những phiếu này nằm ngoài κ (`M02`).
Đây là con số in ra cho người đọc thấy, không phải lỗi dừng.

**VH-6 — câu hỏi cho Văn Hoàng:** ca chỉ có mã `conditional` thì `primary_code` ghi gì? Có ba
lựa chọn: (a) để rỗng, và phiếu nằm ngoài κ; (b) ghi mã `conditional` có khả năng nhất; (c) bắt
buộc ghi `INSUFFICIENT`. Lựa chọn (b) trái với 9.3. Lựa chọn (c) đẩy tỷ lệ `M03` lên — tức là
lặp lại đúng vấn đề VH-5, chỉ ở một loại ca khác.

---

## 5. CSV: UTF-8, xuống dòng LF

`.gitattributes` đặt `eol=lf`. Mã băm đầu vào mà `select_retest.py` và khung báo cáo ghi lại
được tính trên **byte thô**. Nếu một tệp CRLF vừa xuất từ workbook được băm ngay, thì mã băm sẽ
khác với bản trong repo sau khi commit. Vì vậy phải chạy `select_retest.py` trên bản **đã commit
hoặc đã chuẩn hoá về LF**. Chính bộ sinh dữ liệu giả đã vấp chỗ này và được sửa ngày 11/09.

Danh sách ca thì **không** bị ảnh hưởng. `cases_sha256` chỉ phụ thuộc vào nội dung, và đã được
kiểm: trước và sau khi đổi sang LF đều ra `42c7e863…`.

---

## 6. Bác sĩ chính phải chốt trước khi vòng 1 kết thúc

`retest_primary_annotator` trong `configs/pilot_analysis.json` hiện là `null`.
`select_retest.py` từ chối chạy khi giá trị này còn `null`, và **không** nhận giá trị từ dòng
lệnh — vì nếu cho nhận thì ai đó có thể thử lần lượt `D01`, `D02`, `D03` rồi giữ lại danh sách
vừa ý.

**Đề xuất quy ước:** bác sĩ chính mang mã ẩn danh `D01`. Văn Hoàng là người cấp mã ẩn danh
(hướng dẫn 9.2), nên việc chốt thuộc Văn Hoàng và Bá Thành.

---

## 7. Tóm tắt điều đang chờ

| Chờ gì | Chờ ai | Hạn |
|---|---|---|
| VH-5 — có cờ `OUT_OF_CODEBOOK` hay loại ca ở bước chọn | Văn Hoàng · Bá Thành | trước khi thử guideline với bác sĩ |
| VH-5 — mẫu số (`all_cases` / `in_codebook`) | **Bá Thành** | cùng lúc với cờ |
| **VH-6** — `primary_code` của ca chỉ có mã `conditional` | **Văn Hoàng** | trước vòng 1 |
| Mã ẩn danh của bác sĩ chính | Văn Hoàng · Bá Thành | **trước khi vòng 1 kết thúc** |
| VH-1 (workbook), VH-3 (debrief) | Văn Hoàng | không đổi so với v0.2 |
| Panel mở rộng có thuộc SAP không | Bá Thành | không đổi so với v0.2 |
