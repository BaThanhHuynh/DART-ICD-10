# Báo cáo Văn Hoàng — 2026-09-21

Một câu: **hai tệp đang chặn cứng WP5 đã có thật** (workbook và annotation protocol, DEV-016),
**VH-6 và bước 2 của VH-5 đã trả lời**, và **ô `retest_primary_annotator` đã điền** nên
`select_retest.py` chạy được. Sổ mã WP4 và cổng đạo đức WP6 **vẫn chưa xong** — cả hai cần
người ngoài mảng này, xem mục 3.

## 1. Đã làm

| Việc | Sản phẩm |
|---|---|
| Dựng workbook gán nhãn (thay tệp v1.1 không tồn tại) | `du_lieu/20260921_WP5_WORKBOOK_v1.2/` — 4 bảng chính + bảng mã ẩn danh + tệp riêng của buổi thử + từ điển dữ liệu + danh sách giá trị hợp lệ |
| Dựng hướng dẫn gán nhãn cho bác sĩ | `file_nop/20260921_WP5_ANNOTATION_PROTOCOL_v1.2.md` |
| Script kiểm workbook, dùng lại bộ luật của phần phân tích | `du_lieu/20260921_WP5_workbook_check_v1.2.py` |
| Trả lời VH-6 (`primary_code` của ca chỉ có mã conditional) | `file_nop/20260921_WP5_TRA_LOI_VH5_VH6_v1.0.md` §1 |
| Trả lời bước 2 của VH-5 (cột ngoài sổ mã) | cùng tệp, §2 |
| Điền `retest_primary_annotator = "D01"` | `configs/pilot_analysis.json` · lý lẽ ở §3 tệp trên |

**Vì sao là v1.2, không phải v1.1.** `DART_ICD_Pilot_Workbook_v1.1.xlsx` và
`annotation protocol v1.1` không tồn tại ở bất cứ đâu (DEV-016, quét 10/09 và 16/09). Đặt
tên v1.1 cho tệp mới là viết lại lịch sử: người đọc sau sẽ tưởng tệp cũ đã được tìm lại.

**Vì sao là CSV, không phải Excel.** Phần phân tích đọc CSV. Dựng bằng Excel rồi xuất CSV
thêm một bước dịch và một lớp lỗi (ngày, số, CRLF). Bốn tệp CSV **là** workbook; phần thay
cho dropdown là `gia_tri_hop_le.json` cộng script từ chối dữ liệu sai — mạnh hơn dropdown,
vì dropdown chỉ gợi ý còn script thì chặn.

**Script kiểm không viết lại luật schema.** Chế độ `--du-lieu` gọi
`experiments/analyze_pilot.py::validate`, đúng bộ luật mà phần phân tích dùng. Nó chỉ thêm
những gì `analyze_pilot` không biết: cột đúng tên, mẫu còn rỗng, mã ẩn danh có thực, và quy
tắc `primary_code` của VH-6.

## 2. Cách kiểm chứng

**Bộ kiểm của chính script (6 bài), và kiểm mẫu workbook:**

```
DAT - 0 vi pham - D:\codevstdio\repo\DART-ICD-10\BaoCao\VanHoang\du_lieu\20260921_WP5_WORKBOOK_v1.2
TU KIEM DAT - 6 bai
```

**`select_retest.py` — trước hôm nay từ chối chạy, nay chạy:**

```
Da ghi ...\retest_list_thu.json
  20/20 ca, bac si chinh D01, 98 ca hop le
  cases_sha256 = 42c7e8635eb0090d93224e121e9762b8bf2b25840ad0c64b178f35ad3fb102f7
```

`42c7e863…` **khớp đúng** con số Minh Hiền ghi ngày 11/09 khi cô ấy phải sửa tay cấu hình
demo thành `D01` mới chạy thử được. Nghĩa là ô cấu hình đã điền cho ra đúng danh sách mà
luật đã khoá sinh ra, không phải một danh sách mới.

**Toàn bộ test của repo, sau khi sửa cấu hình:**

```
Ran 207 tests in 19.123s
OK
```

Chạy bằng `.venv/Scripts/python.exe -m unittest discover -s tests`. Dữ liệu giả của Minh
Hiền chỉ được **đọc**, bản chuẩn hoá LF đặt ở scratchpad của phiên, không vào repo.

## 3. Chưa làm được

| Việc | Vướng ở đâu |
|---|---|
| **Khoá sổ mã WP4** | `committee_decision` trống cả 23 dòng. Cần hội đồng quyết, và cần bác sĩ rà nội dung lâm sàng. Tôi không thay được cả hai vai đó |
| **Sổ mã đủ 10 trường** như V3 yêu cầu | Tệp hiện có 14 cột nhưng **thiếu 6 trường lâm sàng**: `clinical_scope`, `inclusion_notes`, `conditional_notes`, `contradiction_notes`, `confusable_codes`, và trạng thái split/merge/rename của `taxonomy mapping`. Viết sáu trường này cần ICD-10 quyển gốc + danh mục 4469/QĐ-BYT 2020; repo không có hai nguồn đó. Dựng khung rỗng thì không mở khoá được gì nên tôi **không dựng** |
| **Thử guideline với 3 bác sĩ** | Công cụ đã có từ hôm nay. Còn thiếu đúng một thứ: **3 bác sĩ**. Việc hẹn người thuộc điều phối nhóm |
| **Nộp hồ sơ WP6 cho hội đồng đạo đức** | Hồ sơ nháp đủ 6 mục từ 11/09. Nộp là việc ngoài repo, cần chữ ký người chịu trách nhiệm |
| **Ghi dòng sai lệch cho VH-6** | Bản nháp đã viết sẵn trong tệp trả lời. Ghi vào `DEVIATION_LOG.csv` là việc của người duyệt, không phải của tôi |

## 4. Giả định đã dùng

1. **`D01` là ô của vai, không phải tên một người.** Bảng mã ẩn danh định nghĩa
   `D01 = bac_si_gan_nhan_chinh`, `trang_thai = chua_cap_cho_ai`. Nhờ vậy điền ô cấu hình
   không phụ thuộc vào việc ai được tuyển. Quy ước này Minh Hiền đã đề xuất ở schema v0.3 §6.
2. **Buổi thử WP5 không đi qua cổng chặn WP6**, vì 20 ca là ca tổng hợp, không có dữ liệu
   người thật. Cổng WP6 vẫn đóng với mọi ca thật.
3. **Buổi thử WP5 chạy được với sổ mã *ứng viên*, không cần sổ mã đã khoá.** Kiểm tra sổ mã
   có đủ phủ hay không chính là một trong những việc buổi thử làm.
4. **Ngưỡng bật `out_of_codebook_flag`: ≥ 2 trong 20 ca** của buổi thử bị đa số bác sĩ đánh
   ngoài sổ mã. Con số này tôi tự đề xuất, tài liệu gốc không cho ngưỡng nào — Bá Thành sửa
   được trước khi buổi thử bắt đầu, sau đó thì không.

## 5. Kết quả âm / điều không như mong đợi

1. 🔴 **74 trên 316 phiếu (23,4 %) trong dữ liệu giả `pilot_gia_v0.2` ghi mã chính không nằm
   trong tập supported của chính phiếu đó.** Bộ sinh dữ liệu giả chưa bao giờ bị ràng buộc
   này, vì phép kiểm `primary_code` chưa được cài — đúng lý do Minh Hiền nêu ở schema v0.3
   §4. Không đổi kết quả nào đã báo cáo, nhưng khi VH-6 đã chốt thì bộ sinh phải sinh dữ
   liệu hợp lệ, không thì lần đầu cài phép kiểm vào `validate` sẽ làm đỏ chính bộ dữ liệu
   dùng để thử nó. Đã chuyển cho Minh Hiền, có lệnh tái lập.
2. **Điền ô cấu hình làm đỏ một test.** `tests/test_analyze_pilot.py` dùng ô trống trong
   cấu hình đã giao để chứng minh `select_retest.py` biết từ chối; điền ô đó xong thì phép
   kiểm mất hiệu lực (không phải sai, mà là **không còn kiểm gì**). Đã sửa một dòng cho nó
   đặt `None` tường minh, nên phép kiểm vẫn còn và không còn phụ thuộc vào trạng thái ô kia.
   Đây là sửa tệp của Minh Hiền, một dòng, có báo.
3. **Phương án (a) của VH-6 có cái mất.** Phiếu không có mã chính nằm ngoài `M02`. Loại ca
   này nhiều thì κ tính trên mẫu hẹp hơn mẫu người đọc tưởng. Không có phương án nào tránh
   được cái mất đó; hai phương án kia mất nhiều hơn.
4. **Repo có 207 test, không phải 181 như `AGENTS.md` §4 ghi.** Con số đó đã cũ.

## 6. Đề xuất việc tiếp theo

1. **Hẹn 3 bác sĩ.** Đây là việc duy nhất còn lại của WP5 và nó không còn vướng công cụ nữa.
   Chặn đường tới hạn: không thử guideline → không pilot → không benchmark.
2. **Bá Thành đồng ký hai việc:** ô `retest_primary_annotator = D01`, và quyết có cần dòng
   sai lệch cho VH-6 hay không.
3. **Đưa sổ mã ra hội đồng với đúng cái đang có.** 23 mã ứng viên + bảng kiểm độ phủ đủ để
   hội đồng chọn 12–15 mã. Sáu trường lâm sàng viết **sau** khi biết mã nào được chọn thì đỡ
   được phần viết cho 8–11 mã bị loại.
4. **Đổi tên `WP4_CODEBOOK_v1.0`.** Tên v1.0 nói rằng sổ mã đã khoá, trong khi
   `committee_decision` trống cả 23 dòng. Đổi tên là thao tác trên tệp đã lên git nên tôi
   để Bá Thành quyết cách làm.
5. **Minh Hiền:** sửa bộ sinh dữ liệu giả theo mục 5.1, rồi cài phép kiểm `primary_code` vào
   `analyze_pilot.py::validate` — nay VH-6 đã chốt nên không còn gì chặn việc cài nó.
