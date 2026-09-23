# Trả lời VH-6 và bước 2 của VH-5 — v1.0

- **Ngày:** 2026-09-21 · **Người trả lời:** Văn Hoàng (Data + Annotation QC)
- **Trả lời cho:** `BaoCao/MinhHien/du_lieu/20260911_WP8_PILOT_SCHEMA_v0.3.md` §4 và §6 ·
  `governance/DEVIATION_LOG.csv` DEV-013 bước 2
- **Cần Bá Thành:** đồng ký mục 1 (nếu thấy cần dòng sai lệch) và quyết mục 2

---

## 1. VH-6 — ca chỉ có mã `conditional` thì `primary_code` ghi gì

**Chọn phương án (a): để rỗng. Phiếu đó nằm ngoài κ và phải được đếm, in ra.**

Ba phương án và vì sao hai cái còn lại thua:

| | Phương án | Vì sao không chọn |
|---|---|---|
| (b) | Ghi mã `conditional` có khả năng nhất | Trái hướng dẫn 9.3 «mã chính phải nằm trong supported». Nó cũng làm một mã chưa được xác nhận trông như đã được xác nhận trong mọi bảng đọc về sau |
| (c) | Bắt buộc ghi `INSUFFICIENT` | Lặp lại đúng sai lầm của VH-5, chỉ ở loại ca khác: gộp «chưa đủ điều kiện xác nhận» vào «thiếu thông tin», đẩy `M03` lên và có thể kích hoạt `G6` vì lý do sai |
| **(a)** | **Để rỗng** | Giữ được cả hai nguồn: hướng dẫn 9.3 đứng nguyên, và không con số nào bị thổi phồng |

**Cái mất của phương án (a), nói thẳng:** phiếu không có mã chính thì nằm ngoài `M02`. Nếu
loại ca này nhiều thì κ tính trên một mẫu hẹp hơn mẫu người đọc tưởng. Vì vậy số phiếu loại
này là **con số phải báo cáo**, không phải con số bỏ qua — `analyze_pilot.py` đã đếm và in
từ 11/09, giữ nguyên như vậy.

**Hệ quả cho schema.** Quy tắc hai chiều của schema v0.1 §2 phải yếu đi thành một chiều:

```
insufficient = true   ⟹  primary_code rỗng          (giữ)
primary_code rỗng     ⟹  insufficient = true        (BỎ — đây là chỗ sai)
```

Không con số nào đã khoá bị đổi, vì phép kiểm `primary_code` chưa từng được cài trong
`analyze_pilot.py`. Nay đã cài **ở phía workbook** —
`20260921_WP5_workbook_check_v1.2.py::kiem_primary_code` — nên dữ liệu vào đúng từ đầu.

**Bản nháp dòng sai lệch, chờ Bá Thành quyết có cần hay không** (chưa ghi vào
`DEVIATION_LOG.csv` — ghi dòng là việc của người duyệt):

```
DEV-0xx,2026-09-21,WP5,protocol,"VH-6 resolved as option (a): primary_code is left empty when the
supported set of that same ballot is empty, including for a case that is not INSUFFICIENT. The
biconditional of pilot schema v0.1 section 2 (insufficient = true <=> primary_code empty) is
weakened to the forward implication only; guidance 9.3 (primary code must be inside the supported
set) stands unchanged","Guidance 9.3 and schema v0.1 cannot both hold for a conditional-only case.
Option (b) contradicts 9.3; option (c) repeats the VH-5 error by pushing codebook-scope cases into
M03. Fixed before any pilot data exists","No locked number changes: analyze_pilot.py never installed
a primary_code check. Ballots with no primary code that are not INSUFFICIENT fall outside M02 and
are counted and printed, as they have been since 2026-09-11. The check now runs at data entry
(20260921_WP5_workbook_check_v1.2.py)",pending,-
```

### 1.1 Phát hiện phải chuyển cho Minh Hiền

Chạy bộ kiểm mới trên **dữ liệu giả** `pilot_gia_v0.2` (bản đã chuẩn hoá LF, chỉ đọc):
**74 trên 316 phiếu có mã chính (23,4 %) ghi một mã không nằm trong tập supported của chính
phiếu đó.** Bộ sinh dữ liệu giả chưa bao giờ bị ràng buộc này, vì phép kiểm chưa được cài —
đúng lý do Minh Hiền nêu ở schema v0.3 §4.

Đây **không** phải lỗi của phần phân tích và không đổi kết quả nào đã báo cáo. Nhưng khi
VH-6 đã chốt thì bộ sinh dữ liệu giả phải sinh dữ liệu **hợp lệ**, nếu không thì lần đầu
tiên cài phép kiểm `primary_code` vào `analyze_pilot.py::validate` sẽ làm đỏ chính bộ dữ
liệu dùng để thử nghiệm nó.

Lệnh tái lập:

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu <thư mục bản LF>
```

---

## 2. VH-5 bước 2 — workbook có thêm cột `out_of_codebook` hay không

**Trả lời: có, nhưng ở buổi thử WP5 trước, trong một tệp riêng — và cờ của pilot giữ `false`
cho tới khi có số liệu buổi thử.**

Vì sao không trả lời thẳng «có, bật cờ đi»: bật `out_of_codebook_flag` đổi mẫu số của `M03`,
`M05`, `M09`, tức là đổi `P(G6)`, `P(G4)`, `P(G1)` — đổi kế hoạch phân tích đã khoá. Đổi nó
dựa trên **một ca duy nhất** (TR17, do chính tôi soạn) là chọn cấu hình theo phỏng đoán.
Chưa ai biết loại ca này chiếm bao nhiêu phần trăm trong thực tế.

Cách làm thay thế, rẻ hơn và đo được:

| Nơi | Có cột ngoài sổ mã? | Ai đọc |
|---|---|---|
| `wp5_ngoai_so_ma.csv` (workbook v1.2, **chỉ buổi thử WP5**) | **Có** | Văn Hoàng, để đếm tần số |
| `annotations` / `adjudication` của pilot | **Không** — cờ đang `false` | `analyze_pilot.py` |

Buổi thử 20 ca cho ra một con số: bao nhiêu ca / bao nhiêu phiếu bị đánh `la_ngoai_so_ma`.
Bá Thành quyết bật cờ bằng con số đó. Bốn bảng chính của pilot **không đổi một cột nào** ở
bước này, nên `analyze_pilot.py`, bộ 207 test và bộ dữ liệu giả của Minh Hiền không bị động
tới.

**Ngưỡng đề xuất để bật cờ:** buổi thử có **≥ 2 trong 20 ca** (≥ 10 %) bị cả ba bác sĩ hoặc
đa số bác sĩ đánh ngoài sổ mã. Dưới ngưỡng đó thì loại ca này loại ở bước chọn ca của pilot —
đúng phương án thứ hai trong đề xuất VH-5 gốc — và cờ giữ `false` vĩnh viễn.

Hai điều kiện còn lại của DEV-013 đã sẵn sàng: mẫu số đã chốt `in_codebook` (16/09), và hai
nhánh mã đã cài + đã có test (`tests/test_analyze_pilot.py::OutOfCodebookTests`). Nên bật cờ
về sau là **một dòng cấu hình**, không phải một đợt sửa mã.

---

## 3. Bác sĩ gán nhãn chính — đã điền

`configs/pilot_analysis.json` → `retest_primary_annotator: "D01"`.

Chỗ bế tắc cũ: mã ẩn danh do sổ gán nhãn sinh ra, mà sổ chưa tồn tại, nên «chốt D01 bây giờ
là đặt tên cho một thứ chưa có» (biên bản 16/09). Nay sổ đã tồn tại và nó định nghĩa
**D01 là ô của vai**, không phải tên một người:
`20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv` ghi `D01 = bac_si_gan_nhan_chinh`,
`trang_thai = chua_cap_cho_ai`. Vai có trước người, nên điền ô này không phụ thuộc vào việc
ai được tuyển — và cũng không cho ai cơ hội thử lần lượt D01, D02, D03 rồi giữ danh sách
vừa ý, vì mã đã khoá trước khi có người.

**Đã kiểm:** `experiments/select_retest.py` chạy được trên bản LF của `pilot_gia_v0.2` và
cho `cases_sha256 = 42c7e863…`, **khớp đúng** con số Minh Hiền ghi ngày 11/09 khi cô ấy phải
sửa tay cấu hình demo thành `D01` mới chạy được. Từ nay không cần bản demo đó nữa.

Cần **Bá Thành đồng ký** mục này — biên bản 16/09 ghi việc chốt thuộc cả hai người.
