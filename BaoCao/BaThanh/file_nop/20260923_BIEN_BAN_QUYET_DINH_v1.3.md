# Biên bản quyết định — v1.3

- **Ngày:** 2026-09-23
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260919_BIEN_BAN_QUYET_DINH_v1.2.md`
- **Phạm vi:** ba việc còn treo từ mục "Việc còn treo khi kết phiên" của
  `history/2026-09-21.md` §21.8 và nhắc lại ở `history/2026-09-23.md` §23.7.
- **Căn cứ:**
  - `BaoCao/VanHoang/file_nop/20260921_WP5_TRA_LOI_VH5_VH6_v1.0.md` — đề xuất VH-6 và
    xác nhận đã điền `retest_primary_annotator`
  - `BaoCao/MinhHien/file_nop/20260911_WP8_PHAN_HOI_BA_THANH_v0.1.md` — hash đối chiếu
    của Minh Hiền ngày 11/09
  - `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv` — sổ mã ẩn danh
    định nghĩa D01 là vai, không phải người
  - `history/2026-09-23.md` §23.3 — hai cặp tệp trùng byte tuyệt đối

> 🔴 **Trạng thái dữ liệu khi ra ba quyết định này: vẫn chưa có một ca pilot nào.** Không
> quyết định nào dưới đây đụng tới α, δ, lưới γ hay γ đã khoá.

---

## Quyết định 1 — Đồng ký `retest_primary_annotator = "D01"`

**Chốt: đồng ký.** Biên bản 16/09 (`20260916_WP8_BIEN_BAN_QUYET_DINH_v1.1.md`) từng từ
chối chốt `D01` vì "sổ gán nhãn sinh ra mã, mà sổ chưa tồn tại". Sổ nay đã tồn tại
(`20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv`) và ghi rõ **D01 là ô của vai** (bác sĩ gán
nhãn chính), `trang_thai = chua_cap_cho_ai` — vai có trước người, nên điền ô này trước khi
tuyển bác sĩ không phải là "đặt tên cho một thứ chưa có" nữa, và không cho ai cơ hội thử
lần lượt D01/D02/D03 rồi giữ danh sách vừa ý.

**Đã kiểm tính nhất quán:** `experiments/select_retest.py` chạy trên `pilot_gia_v0.2`
(bản LF) cho `cases_sha256 = 42c7e863…`, khớp đúng con số Minh Hiền tính thủ công ngày
11/09 khi phải sửa tay cấu hình demo thành `D01`. Không có số nào đổi so với lượt kiểm đó.

`configs/pilot_analysis.json` không cần sửa gì thêm — Văn Hoàng đã điền đúng.

---

## Quyết định 2 — Duyệt VH-6, ghi thành **DEV-021**

**Chốt: duyệt phương án (a) — để rỗng `primary_code` khi tập supported của phiếu đó
rỗng.** Đã ghi vào `governance/DEVIATION_LOG.csv`.

**Vì sao (a) thắng (b) và (c).** Hướng dẫn 9.3 và tính hai chiều của schema v0.1 §2
(`insufficient = true ⟺ primary_code rỗng`) không thể cùng đúng cho một phiếu chỉ có mã
`conditional`. Phương án (b) — ghi mã `conditional` khả dĩ nhất — trái hướng dẫn 9.3 vì mã
chính phải nằm trong tập supported. Phương án (c) — bắt buộc `INSUFFICIENT` — lặp lại đúng
sai lầm của VH-5: gộp "chưa đủ điều kiện xác nhận" vào "thiếu thông tin", đẩy `M03` lên vì
lý do sai.

**Hệ quả cho schema.** Tính hai chiều yếu thành một chiều:
`insufficient = true ⟹ primary_code rỗng` (giữ); chiều ngược lại bị bỏ. Không con số đã
khoá nào đổi — `analyze_pilot.py` chưa từng cài phép kiểm `primary_code`. Phiếu không có mã
chính mà không phải `INSUFFICIENT` vẫn nằm ngoài `M02`, vẫn được đếm và in như từ 11/09.

**Đã cài, chưa cài.** Phép kiểm đã chạy ở phía workbook
(`20260921_WP5_workbook_check_v1.2.py::kiem_primary_code`); `analyze_pilot.py::validate`
**chưa** cài phép kiểm tương ứng.

**Phát hiện đi kèm phải xử lý trước khi cài vào `analyze_pilot.py`:** chạy bộ kiểm mới
trên dữ liệu giả `pilot_gia_v0.2` cho ra **74/316 phiếu (23,4%)** có mã chính nằm ngoài
tập supported của chính phiếu đó. Bộ sinh dữ liệu giả có từ trước ràng buộc VH-6, nên nếu
cài phép kiểm vào `analyze_pilot.py::validate` ngay bây giờ, nó sẽ làm đỏ chính bộ dữ liệu
dùng để thử nó. **Việc kế tiếp, không thuộc phiên này:** Minh Hiền sửa bộ sinh dữ liệu giả
cho hợp lệ với VH-6 trước khi vá `analyze_pilot.py::validate`.

---

## Quyết định 3 — Tệp trùng byte `20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0_1.md`

**Chốt: khuyến nghị xoá, KHÔNG tự xoá trong phiên này.** Xoá tệp không do agent tạo ra
thuộc nhóm DESTRUCTIVE, cần lệnh đích danh cho từng lần theo `CLAUDE.md` §9 — cho phép
chung "làm hết phần của Bá Thành" không phải lệnh đích danh cho thao tác xoá cụ thể này.

**Bằng chứng đã đủ để khuyến nghị.** File trùng byte tuyệt đối với
`20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md` (SHA-256 `a824c2bd…3b9`, 15 430 byte). Tên
`v0_1` vừa sai cách ghi phiên bản, vừa không phải bản v0.1 thật — bản v0.1 thật là
`20260910_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.1.md` (12 252 byte, nội dung khác). Đây là một bản
sao lạc của v0.2, không mang byte nào của riêng mình.

**Đã kiểm, không cần sửa thêm:** `governance/MANIFEST.csv` dòng 333 hiện đã trỏ đúng vào
`_v0.2.md` (15 430 byte, hash khớp) — không còn liệt kê bản `v0_1` sai tên. Không có hành
động MANIFEST nào cần làm ở quyết định này.

**Việc còn treo:** chờ người dùng xác nhận đích danh lệnh xoá
`BaoCao/VanHoang/file_nop/20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0_1.md`.

---

## Kiểm chứng

Chạy ngày 2026-09-23 sau khi thêm DEV-021:

```
.venv/Scripts/python.exe -c "import csv; rows=list(csv.reader(open('governance/DEVIATION_LOG.csv', encoding='utf-8'))); print(len(rows), 'dong (ke ca header)'); print(rows[-1][0])"
```

Không tệp mã nguồn nào bị sửa trong kỳ này. Cả ba quyết định trên đều là quyết định quản
trị; quyết định 3 chưa thực thi, chờ lệnh riêng.
