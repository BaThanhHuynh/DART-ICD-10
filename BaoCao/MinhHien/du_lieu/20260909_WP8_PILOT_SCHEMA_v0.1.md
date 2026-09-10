# Schema dữ liệu pilot — đề xuất v0.1 (chờ Văn Hoàng xác nhận)

- **Ngày:** 2026-09-09
- **Người đề xuất:** Minh Hiền (Statistics)
- **Gửi:** Văn Hoàng (Data + Annotation QC), cc Bá Thành
- **Mục đích:** đầu vào cho H3 — `experiments/analyze_pilot.py` phải chạy được **trên dữ
  liệu giả đúng schema này trước khi có dữ liệu thật**.
- **Nguồn ràng buộc:** `BaoCao/MinhHien/file_nop/20260909_WP8_STATISTICAL_ANALYSIS_PLAN_v0.1.md` §5

> **Đây là đề xuất, không phải yêu cầu.** Schema phải khớp với workbook mà bác sĩ thật sự
> điền. Nếu workbook của WP5 đã có hình dạng khác thì **workbook thắng** và tôi sửa lại
> phần phân tích — không phải ngược lại. Điều duy nhất tôi cần là biết hình dạng đó
> **trước** khi viết script, vì sửa script sau khi thấy dữ liệu thật là một dạng rò rỉ.

---

## 0. Vì sao cần chốt schema sớm

Nhiệm vụ H3 quy định: script phân tích phải chạy end-to-end trên **dữ liệu giả** trước.
Lý do không phải thủ tục — mà là: script sửa sau khi nhìn thấy dữ liệu thật cho phép điều
chỉnh phân tích theo kết quả. Muốn sinh được dữ liệu giả thì phải biết dữ liệu thật sẽ có
hình dạng nào.

---

## 1. Bốn bảng

```
annotations   một dòng cho mỗi (ca × bác sĩ × lượt)   <- dữ liệu gốc, BẤT BIẾN
plausibility  một dòng cho mỗi (ca × bác sĩ × lượt × mã)
adjudication  một dòng cho mỗi ca                      <- kết quả phân xử
debrief       một dòng cho mỗi ca bất đồng             <- đầu ra WP5
```

Tách `plausibility` khỏi `annotations` vì nó là quan hệ một–nhiều: mỗi lượt gán có nhiều mã
kèm điểm. Nhét vào một bảng phẳng sẽ phải dùng cột dạng danh sách, và cột danh sách trong
CSV là nguồn lỗi phân tích cú pháp.

---

## 2. Bảng `annotations`

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|:---:|---|
| `case_id` | string | ✅ | khoá ca, ổn định suốt pilot |
| `annotator_id` | string | ✅ | ẩn danh, ví dụ `D01`, `D02`, `D03` |
| `round` | int ∈ {1, 2} | ✅ | 2 chỉ có ở 20 ca test–retest |
| `annotated_at` | date (ISO 8601) | ✅ | cần để kiểm ràng buộc ≥ 7 ngày của `M13` |
| `primary_code` | string \| null | ✅ | mã chính `y(i,r)`. `null` khi `insufficient = true` |
| `insufficient` | bool | ✅ | ca `INSUFFICIENT_INFORMATION` |
| `time_spent_sec` | int | ➖ | WP5 yêu cầu đo thời gian mỗi ca |
| `notes` | string | ➖ | 🔴 **không** đưa vào phân tích, không đưa vào commit |

**Dùng vào đâu:** `M02` (κ, qua `primary_code`) · `M03` (qua `insufficient`) · `M13` (qua
`annotated_at`) · chỉ số mô tả test–retest mã chính.

**Ràng buộc phải kiểm được bằng script:**

- `(case_id, annotator_id, round)` là khoá duy nhất.
- `insufficient = true` ⟹ `primary_code IS NULL`, và ngược lại.
- Với mỗi `case_id` có `round = 2`: tồn tại `round = 1` cùng `annotator_id`, và
  `annotated_at(2) − annotated_at(1) ≥ 7 ngày`.

---

## 3. Bảng `plausibility`

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|:---:|---|
| `case_id` | string | ✅ | |
| `annotator_id` | string | ✅ | |
| `round` | int ∈ {1, 2} | ✅ | |
| `code` | string | ✅ | phải thuộc sổ mã WP4 |
| `class` | enum | ✅ | `supported` · `conditional` · `contradicted` |
| `points` | int | ✅ | phân bổ 100 điểm theo WP5 |

**Dùng vào đâu:** `M05`, `M06`, `M07`, `M09`, `M10` — tức là **năm** trong sáu đại lượng
dẫn tới quyết định. Đây là bảng quan trọng nhất.

**Ràng buộc:**

- `(case_id, annotator_id, round, code)` duy nhất.
- Với mỗi `(case_id, annotator_id, round)`: `Σ points = 100`, **hoặc** = 0 nếu
  `insufficient = true`.
- Mọi `code` thuộc sổ mã đã khoá của WP4. Mã ngoài sổ ⟹ lỗi dữ liệu, dừng phân tích.

❓ **Câu hỏi cho Văn Hoàng:** điểm plausibility có được phân bổ cho mã `conditional` và
`contradicted` không, hay chỉ cho `supported`? Điều này quyết định `q_sup` chuẩn hoá trên
tập nào, và ảnh hưởng thẳng `M06` cùng `M07`.

---

## 4. Bảng `adjudication`

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|:---:|---|
| `case_id` | string | ✅ | |
| `A_sup_final` | string | ✅ | danh sách mã, phân cách `;`, có thể rỗng |
| `A_cond_final` | string | ✅ | danh sách mã, phân cách `;` |
| `contradicted_final` | string | ➖ | danh sách mã |
| `insufficient_final` | bool | ✅ | |
| `adjudicated_at` | date | ✅ | |
| `adjudicator_id` | string | ✅ | |

**Dùng vào đâu:** `M03`, `M05`, `M09` — mọi đại lượng mà giả định **A1** nói là lấy «sau
phân xử».

🔴 **Bảng này chỉ tồn tại nếu quy trình có bước phân xử.** Nếu Q1 trả lời là «không phân xử,
`A_sup` là hợp của 3 bác sĩ» thì bỏ bảng này, và `M03`, `M05`, `M09` phải viết lại — cùng
với giả định A1 của SAP.

---

## 5. Bảng `debrief`

| Trường | Kiểu | Bắt buộc | Ghi chú |
|---|---|:---:|---|
| `case_id` | string | ✅ | chỉ ca thuộc tập bất đồng `D` |
| `cause` | enum | ✅ | `guideline_error` · `taxonomy_error` · `genuine_clinical` |
| `cause_secondary` | enum \| null | ➖ | chỉ cần nếu debrief cho phép nhiều nguyên nhân |
| `debriefed_at` | date | ✅ | |

**Dùng vào đâu:** `M01` (G3) và `M09` (G1) — **hai** đại lượng dẫn tới quyết định, và chúng
dùng chung nguồn phân loại này nhưng **khác mẫu số**.

❓ **Câu hỏi cho Văn Hoàng:** debrief gán **đúng một** nguyên nhân mỗi ca, hay được phép gán
nhiều? SAP §5.2 hiện giả định **đúng một**. Nếu nhiều thì cần cột `cause_secondary` và một
quy tắc cộng dồn — quy tắc đó phải chốt trước pilot, không phải sau.

---

## 6. Điều schema này **cố ý không** chứa

| Không có | Vì sao |
|---|---|
| Bất kỳ trường định danh bệnh nhân nào | WP6 chưa xong. Cổng chặn cứng của Văn Hoàng |
| Văn bản mô tả ca | Không cần cho phân tích thống kê. Ít dữ liệu nhạy cảm hơn thì ít rủi ro hơn |
| Nhãn cũ hoặc gợi ý từ MedicalGraph | H4 của thiết kế: bác sĩ gán **mù**. Có trường đó là mở đường cho đánh giá vòng tròn |
| Cột «kết quả tính sẵn» (κ, JSD…) | Mọi đại lượng phải tính lại được từ dữ liệu gốc. Cột tính sẵn là nguồn sự thật thứ hai |

---

## 7. Dữ liệu giả cho H3

Script sinh dữ liệu giả phải tạo được đủ các ca biên, vì đó là chỗ phân tích dễ vỡ nhất:

| Ca biên | Vì sao phải có |
|---|---|
| `insufficient = true` | kiểm `M03`, và kiểm nhánh `primary_code IS NULL` |
| `\|A_sup\| > 1` | kiểm `M05`, `M09` |
| `A_sup = ∅` sau phân xử | ca chỉ có `conditional` — `M06` phải xử được `q_sup` rỗng |
| Hai lượt dùng mã **hoàn toàn khác nhau** | kiểm `M10` — đây đúng là ca mà đơn vị sai sẽ cho 0,867 thay vì 0 |
| Hai lượt **trùng khít** | `JSD = 0`, `M06` phải cho đúng 0, không phải NaN |
| Một ca có **1 mã duy nhất** cả hai lượt | `M07` — Spearman trên vector độ dài 1 |
| `N_bd = 0` (không ca nào bất đồng) | `M01` chia cho 0 — phải trả về «không xác định», không phải crash |

🔴 Ba dòng cuối là các ca mà **hàm phân loại sẽ vỡ nếu không test riêng** — cùng bài học với
bẫy B3 của dự án (chênh lệch đúng bằng 0 từng bị xếp nhầm thành «xấu đi»).

---

## 8. Tóm tắt điều cần từ Văn Hoàng

1. Workbook thật sự có hình dạng nào — schema này khớp hay phải sửa?
2. Điểm plausibility có phân bổ cho `conditional` / `contradicted` không? *(§3)*
3. Debrief gán một nguyên nhân hay nhiều? *(§5)*
4. Có bước phân xử không? *(§4 — cũng là Q1 của SAP)*

Bốn câu này chặn H3. Không có chúng thì script viết ra sẽ phải sửa khi có dữ liệu thật —
đúng điều H3 sinh ra để tránh.
