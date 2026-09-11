# Schema dữ liệu pilot — đề xuất v0.2

- **Ngày:** 2026-09-11
- **Người đề xuất:** Minh Hiền (Statistics)
- **Thay thế:** `20260909_WP8_PILOT_SCHEMA_v0.1.md` (giữ nguyên, không ghi đè)
- **Căn cứ cập nhật:** `BaoCao/VanHoang/du_lieu/20260910_WP5_TRA_LOI_SCHEMA_VH1-VH5_v0.1.md`

> ⚠️ **Bản trả lời VH của Văn Hoàng là bản nháp do trợ lý AI soạn, Văn Hoàng chưa xác nhận**
> (chính tệp đó ghi vậy). Nên v0.2 chỉ áp những câu trả lời **có căn cứ trong tài liệu gốc**, và
> tôi đã **tự đối chiếu** căn cứ đó với
> `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx`. Câu nào chỉ là đề
> xuất thì giữ ở trạng thái chờ.
>
> Như v0.1: **workbook thắng.** Nếu workbook thật có hình dạng khác, sửa phân tích — không phải
> ngược lại.

---

## 0. Có gì đổi so với v0.1

| Mã | Câu hỏi | Trạng thái | Căn cứ đã đối chiếu | Đổi gì trong schema |
|---|---|---|---|---|
| **VH-1** | Workbook thật có hình dạng nào? | ⏳ **mở** | Workbook v1.1 không tìm thấy trong repo | Không đổi. Bản nháp của Hoàng đề xuất dùng schema này làm data dictionary cho workbook v1.2 — quyết định của Hoàng và Bá Thành |
| **VH-2** | Điểm plausibility có cho `conditional`/`contradicted` không? | ✅ **Không** | Hướng dẫn 31/07 dòng 293: *«Tổng plausibility bằng 100, không phân bổ cho mã conditional.»* | **Thêm ràng buộc** ở §3 |
| **VH-3** | Debrief một hay nhiều nguyên nhân? | ⏳ đề xuất | Tài liệu gốc không nói | Không đổi. Đề xuất «một nguyên nhân chính» **khớp** giả định SAP v1.0 §5.2 |
| **VH-4** | Có bước phân xử không? | ✅ **Có** | Hướng dẫn 31/07 dòng 347: *«Tổ chức adjudication; giữ nguyên toàn bộ nhãn cá nhân.»* | Bảng `adjudication` **giữ nguyên, thành bắt buộc**. Giả định A1/A8 của SAP đứng vững |
| **VH-5** 🆕 | Ca có chẩn đoán **ngoài sổ mã** thì gán gì? | ⏳ **mở — ảnh hưởng thẳng G6** | — | Chưa đổi. Phân tích tác động ở §6 |

Hai điểm mới lộ ra khi đối chiếu, **chờ Bá Thành**: khoảng cách test–retest (§2.1) và panel mở rộng (§7).

---

## 1. Bốn bảng — không đổi

```
annotations   một dòng cho mỗi (ca × bác sĩ × lượt)   <- dữ liệu gốc, BẤT BIẾN
plausibility  một dòng cho mỗi (ca × bác sĩ × lượt × mã)
adjudication  một dòng cho mỗi ca                      <- BẮT BUỘC (VH-4)
debrief       một dòng cho mỗi ca bất đồng
```

Định nghĩa trường giữ nguyên v0.1. Dưới đây chỉ ghi phần đổi.

---

## 2. Bảng `annotations` — một ràng buộc đang chờ

### 2.1. ⏳ Khoảng cách test–retest: 7 hay 14 ngày

| Tài liệu | Khoảng cách |
|---|---|
| Hướng dẫn 31/07 **dòng 345** | *«sau ít nhất **hai tuần**»* |
| `WP8_GO_NOGO_RULES_v1.0.md` (khoá 05/09) | ≥ **7 ngày** |
| SAP v1.0 `M13` và schema v0.1 | ≥ 7 ngày — **chép từ go/no-go, không đối chiếu hướng dẫn** |

Lệch này **có thật** — đã đối chiếu. Go/no-go khoá lệch hướng dẫn mà chưa có dòng deviation.
Chưa có dữ liệu pilot nên sửa lúc này **không** gây rò rỉ.

Ràng buộc trong schema tạm giữ:

```
annotated_at(round 2) − annotated_at(round 1) ≥ K ngày,   K = 14   (chốt 2026-09-11, DEV-011)
```

**Đã chốt 2026-09-11:** Bá Thành chọn 14 ngày theo hướng dẫn. Go/no-go và SAP v1.0 `M13` đã sửa
qua DEV-011.

---

## 3. Bảng `plausibility` — thêm một ràng buộc (VH-2)

Ràng buộc v0.1 giữ nguyên, **thêm**:

```
class ∈ {conditional, contradicted}   ⟹   points = 0
Σ points trên các mã class = supported  =  100    (hoặc 0 nếu ca INSUFFICIENT)
```

**Căn cứ:** hướng dẫn 31/07 dòng 293. Bản nháp của Hoàng dẫn thêm báo cáo 31/07 §6, §21 và test
`test_plausibility_outside_supported_rejected` của prototype — tôi **chưa** đối chiếu hai nguồn đó,
chỉ đối chiếu hướng dẫn.

**Hệ quả cho phân tích: không có.** `analyze_pilot.py::_q_sup` vốn đã chuẩn hoá `q_sup` **chỉ trên
các mã `supported`** và bỏ qua điểm của mã khác. Ràng buộc mới chỉ biến giả định ngầm đó thành
luật kiểm được — một dòng vi phạm là **lỗi dữ liệu**, phải dừng, không được lặng lẽ bỏ qua.

---

## 4. Bảng `adjudication` — thành bắt buộc (VH-4)

v0.1 ghi: «bảng này chỉ tồn tại nếu quy trình có bước phân xử». Hướng dẫn dòng 347 đã quyết là
**có**. Nên:

- Bảng `adjudication` **bắt buộc**; thiếu bảng là lỗi dữ liệu.
- `configs/pilot_analysis.json` → `adjudication_present: true` — **giá trị không đổi**, chỉ cập
  nhật chú thích ghi căn cứ.
- Nhánh «không phân xử» trong `analyze_pilot.py` **vẫn giữ** — không chạy, nhưng xoá đi rồi cần
  lại là phải viết lại.

---

## 5. Bảng `debrief` — không đổi (VH-3 còn là đề xuất)

Đề xuất trong bản nháp của Hoàng — **một** nguyên nhân chính, `cause_secondary` chỉ để mô tả,
`M01` và `M09` chỉ đọc nguyên nhân chính — **trùng khớp** giả định SAP v1.0 §5.2. Chờ Hoàng xác
nhận; phải chốt **trước buổi debrief đầu tiên**.

---

## 6. ⏳ VH-5 — ca ngoài sổ mã, và vì sao nó đụng thẳng G6

**Vấn đề** (bản nháp của Hoàng, lộ ra khi soạn 20 ca đào tạo): protocol chỉ có
`SUPPORTED` · `CONDITIONAL` · `CONTRADICTED` · `INSUFFICIENT_INFORMATION`. Ca mà chẩn đoán khả dĩ
nằm **ngoài sổ mã** không có chỗ nào để đặt, và rất dễ bị dồn vào `INSUFFICIENT`.

**Vì sao đây là chuyện của phần thống kê:** `M03` đếm ca `INSUFFICIENT`, và G6 kích hoạt khi
`M03 > 10 %`. Nếu ca ngoài sổ mã bị gộp vào, G6 có thể kích hoạt vì **phạm vi sổ mã**, không phải vì
thiếu thông tin — và hệ quả của G6 là **thêm hẳn một tầng bài toán con** vào thiết kế.

Mức nghiêm trọng, dùng bảng G6 đã tính sẵn (`20260909_WP8_POWER_OUTPUT_v0.1.txt`, mục [3]):

| Kịch bản | Tỷ lệ `INSUFFICIENT` đo được | P(G6 kích hoạt) |
|---|---:|---:|
| Chỉ ca thiếu thông tin thật | 0,05 | **1,1 %** |
| Cộng thêm 7 % ca ngoài sổ mã | 0,12 | **66,6 %** |

Một quy ước gán nhãn chưa rõ có thể đẩy xác suất ra một quyết định thiết kế lớn từ **~1 %** lên
**~2/3**.

**Nếu nhóm chốt thêm cờ `OUT_OF_CODEBOOK`**, phần của tôi cần:

- Thêm trường `out_of_codebook: bool` vào `annotations` và `adjudication`.
- `M03` loại ca `out_of_codebook` khỏi **tử số**. Còn **mẫu số** (`N_ca` hay `N_ca − số ca ngoài sổ
  mã`) là một quyết định phải chốt riêng.
- 🔴 **SAP v1.0 đã khoá**, nên sửa `M03` phải có dòng `DEVIATION_LOG` **trước** khi dùng.

**Quyết định protocol thuộc Văn Hoàng và Bá Thành.** Tôi chưa thêm gì vào schema — chờ.

---

## 7. ⏳ Panel mở rộng — chưa có trong schema lẫn SAP

Hướng dẫn 31/07 dòng 330–331 và 346: *«Panel mở rộng 5–7 người cho 30–40 ca mơ hồ»*, chọn theo
tiêu chí khoá trước. Schema v0.1 và SAP v1.0 **không mô hình hoá tầng này** — `M02` tính trên 3 bác sĩ
lõi, đúng theo trả lời Q1 của Bá Thành.

Nếu dữ liệu panel mở rộng được thu, cần tối thiểu một trường `panel ∈ {core, extended}` trong
`annotations`. Còn **dữ liệu đó có thuộc SAP không** — hay chỉ là phân tích mô tả riêng, không dẫn
tới quyết định — là câu hỏi cho Bá Thành.

---

## 8. Tóm tắt điều đang chờ

| Chờ gì | Chờ ai | Chặn gì |
|---|---|---|
| Xác nhận bản nháp trả lời VH-1…VH-5 | **Văn Hoàng** | Toàn bộ các câu «đề xuất» |
| VH-1 — tìm workbook v1.1 hoặc chốt v1.2 | Văn Hoàng · Bá Thành | Hình dạng cuối của schema |
| VH-3 — một hay nhiều nguyên nhân | Văn Hoàng | Chốt trước buổi debrief đầu tiên |
| VH-5 — cờ `OUT_OF_CODEBOOK` | Văn Hoàng · Bá Thành | `M03`, G6 — cần deviation vì SAP đã khoá |
| Khoảng cách test–retest 7 hay 14 ngày | **Bá Thành** | `M13` — cần deviation nếu đổi |
| Panel mở rộng có thuộc SAP không | **Bá Thành** | Trường `panel` trong `annotations` |
