# Hướng dẫn gán nhãn DART-ICD — v1.5

- 🟡 **NHÁP — chưa khoá.** Soạn 14/10 theo báo cáo vòng 1 mục 4 (`20261014_WP5_BAO_CAO_VONG1_v1.0.md`).
  Khoá sau buổi trao đổi, khi các điểm sửa được xác nhận là `guideline_error`; lúc khoá ghi ngày khoá
  và một dòng sai lệch. Chưa khoá thì bác sĩ vẫn dùng v1.4.
- **Người soạn:** Văn Hoàng (Data + Annotation QC) cho v1.2; v1.3 đến v1.5 sửa theo quyết định của Bá
  Thành, trợ lý (Claude) soạn câu chữ, **chờ Văn Hoàng duyệt** (báo cáo AI01 mục 8)
- **Dùng cho:** buổi thử guideline WP5 — 3 bác sĩ gán độc lập 20 ca đào tạo **tổng hợp**
- **Thay cho:** v1.4 (`20261013_WP5_ANNOTATION_PROTOCOL_v1.4.md`, giữ nguyên, không sửa); thay đổi
  từ v1.2 sang v1.3 và từ v1.3 sang v1.4 ghi ở hai bản đó. Bản v1.2 vốn thay cho một «v1.1» không tồn tại ở đâu cả (DEV-016).
- **Căn cứ:** hướng dẫn 31/07 mục 7 và 9 · schema pilot v0.3 của Minh Hiền · trả lời
  VH-2, VH-3, VH-6 · DEV-011 (khoảng cách 14 ngày) · DEV-013 (ca ngoài sổ mã) · báo cáo diễn tập AI01
  (`20261013_WP5_BAO_CAO_DIEN_TAP_AI01_v1.0.md`, quyết định QĐ-C đến QĐ-F) · DEV-024 · đề xuất sổ mã v1.2
  (`20261013_WP5_DE_XUAT_SO_MA_v1.2.md` mục 4.3) · DEV-025 · DEV-026 · báo cáo vòng 1
  (`20261014_WP5_BAO_CAO_VONG1_v1.0.md` mục 4)
- **Cặp với:** `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/`

🔴 **20 ca của buổi thử này là ca tổng hợp, không phải bệnh nhân thật.** Không có ca thật nào
được nhập vào workbook, và sẽ không có, cho tới khi trạng thái đạo đức · khử định danh ·
quyền truy cập được xác nhận **bằng văn bản** (cổng chặn WP6). Buổi thử WP5 **không** đi qua
cổng đó, vì nó không chạm dữ liệu người thật.

**Thay đổi so với v1.4** (ngoài phần đầu tệp, chỉ ba chỗ; mọi luật khác giữ nguyên từng chữ)

- Mục 3, quy tắc 1: thêm một câu. Không có tỷ lệ cố định giữa nguyên nhân và biến chứng, hay giữa
  hai tầng của một bệnh. Vì vòng 1, D01 hỏi cách chia điểm K85–K80 ở TR05; ba bác sĩ chia 80/20 và
  70/30 (báo cáo vòng 1 mục 3).
- Mục 1 trỏ tới sổ mã v1.3: cột «Loại trừ khi» của N41, N70, N83, N94, O00 thêm «(chỉ ghi khi lời kể
  gợi tới mã này)». Vì vòng 1, mỗi bác sĩ ghi 12 «Loại trừ» chỉ vì giới (báo cáo vòng 1 mục 2.1).
  Luật ở mục 2 không đổi; nó đã đúng nhưng phiếu và sổ mã không truyền được nó. Phiếu v1.3 (dựng
  bằng `20261014_WP5_phieu_bac_si_v1.6.py`) đưa luật này và câu «Ghi mã nào» lên trang «Bắt đầu».
- Mục 7 hẹn bản sau là v1.6.

---

## 1. Bác sĩ nhận những gì

| Nhận | Không nhận |
|---|---|
| 20 lời kể bệnh, bản mù (`20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv`) | Nhãn thiết kế của từng ca |
| Sổ mã ứng viên đang xét (23 mã, `20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv` — cột định nghĩa của v0.3, đổi 29/09 theo biên bản v1.5 QĐ11; sửa câu chữ ngày 13/10: 5 mã ở v1.1, DEV-024; cột «Loại trừ» của 23 mã ở v1.2, DEV-025; cột «Loại trừ khi» của 5 mã theo giới ở v1.3) | Nhãn của hai bác sĩ còn lại |
| Tài liệu này | Kết quả gán của chính mình ở vòng trước, khi làm vòng 2 |

Ba bác sĩ gán **độc lập**. Không trao đổi về ca trong lúc gán. Mọi thảo luận để dành cho buổi
debrief sau khi cả ba đã nộp.

## 2. Bốn hạng mục cho mỗi mã

| Hạng mục | Nghĩa |
|---|---|
| `supported` | Lời kể có dấu hiệu dương cho mã này. **Không đòi** kết quả xét nghiệm, nội soi hay hình ảnh, vì lời kể không bao giờ có các kết quả đó. Cột «Khi nào cần thêm thông tin» của sổ mã không lấn được định nghĩa này. |
| `conditional` | Lời kể gợi tới mã này nhưng thiếu dấu hiệu dương chủ chốt; phải hỏi thêm, khám hoặc xét nghiệm mới nói được |
| `contradicted` | Chỉ khi **chắc chắn**: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói rõ điều làm mã này không thể có. **Vắng** một triệu chứng chính (ví dụ «không sốt») chưa đủ — để trống. Mã gộp nhiều vị trí (ví dụ K80 gồm sỏi túi mật và sỏi ống mật chủ) chỉ «Loại trừ» khi loại được mọi vị trí. |
| `insufficient` | Thuộc tính của **cả phiếu**, không phải của một mã: lời kể không đủ để gán mã nào |

**Ghi mã nào.** Chỉ ghi mã mà lời kể có dữ kiện cụ thể làm mã đó đáng xét (ví dụ: đã mổ cắt
ruột thừa → ghi K35 «Loại trừ»). Không rà cả cột «dễ nhầm» của sổ mã. Mã không thể mắc vì giới hoặc
tuổi mà lời kể không gợi tới thì để trống. Không cần ghi 23 dòng cho 23 mã.

**Hai mã cùng một bệnh cảnh.** Hai mã là hai tầng của một bệnh (viêm bàng quang lan lên thận) hoặc
là nguyên nhân và hậu quả (sỏi mật gây viêm tụy): mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia
điểm theo mức tin (mục 3, quy tắc 1).

## 3. Ba quy tắc chấm điểm — chỗ dễ sai nhất

1. **100 điểm plausibility chia *chỉ* giữa các mã `supported`**, tổng đúng 100 trong một
   phiếu. Nguồn: hướng dẫn 7.3. Hai mã supported ngang nhau thì 50–50; ba mã thì 34–33–33.
   Không có tỷ lệ cố định giữa nguyên nhân và biến chứng, hay giữa hai tầng của một bệnh: chia
   theo mức tin vào từng mã.
2. **Mã `conditional` và `contradicted` luôn 0 điểm.** Điểm không phải thang «mức độ nghi
   ngờ» cho mọi mã; nó là cách chia niềm tin **trong** tập supported.
3. **Phiếu `insufficient = true` thì không có mã `supported` nào.** Có thể vẫn có mã
   `conditional` — «chưa đủ thông tin» và «có hướng nghĩ tới» không loại nhau.

## 4. Mã chính (`primary_code`)

**Mã chính phải nằm trong tập `supported` của chính phiếu đó** (hướng dẫn 9.3).

- Nhiều mã supported → chọn mã có điểm plausibility cao nhất làm mã chính.
- **Tập supported rỗng → để mã chính RỖNG.** Kể cả khi ca đó *không* phải `insufficient`,
  ví dụ ca chỉ có mã `conditional`. Đây là trả lời VH-6, phương án (a).
- Không bao giờ điền một mã `conditional` hay `contradicted` vào ô mã chính.

Hệ quả phải biết trước: phiếu không có mã chính mà không phải `insufficient` sẽ **nằm ngoài**
phép tính đồng thuận `M02`. Script đếm và in số phiếu loại này ra. Đó là con số phải báo cáo,
không phải lỗi.

## 5. Ca có chẩn đoán khả dĩ nằm ngoài sổ mã

Ví dụ TR17: đau lưng cơ học, đi tiểu bình thường — chẩn đoán khả dĩ không thuộc 23 mã đang xét.

**Đừng dồn loại ca này vào `insufficient`.** Lời kể không thiếu thông tin; sổ mã không phủ
tới. Gộp hai thứ đó lại làm tỷ lệ `insufficient` bị thổi phồng và có thể kích hoạt tiêu chí
go/no-go `G6` vì lý do sai.

Cách ghi trong buổi thử WP5:

1. Trong bốn bảng chính: ghi đúng những gì quan sát được. Nếu không có mã nào trong sổ đạt
   `supported`, để mã chính rỗng và **không** đánh `insufficient` (trừ khi lời kể thật sự
   thiếu thông tin).
2. Thêm một dòng vào `wp5_ngoai_so_ma.csv`: `la_ngoai_so_ma = true`, kèm mô tả ngắn hướng
   chẩn đoán mình nghĩ tới.

Tệp đó **chỉ có ở buổi thử WP5**, phần phân tích pilot không đọc. Nó tồn tại để đo tần số
thật của loại ca này, làm đầu vào cho quyết định bật `out_of_codebook_flag` của pilot
(bước 2 của DEV-013, thuộc Bá Thành).

## 6. Đo thời gian và ghi câu hỏi

- `time_spent_sec`: thời gian **cho riêng ca đó**, tính bằng giây. Nghỉ giữa các ca thì
  không tính vào.
- Câu hỏi phát sinh trong lúc gán: ghi ngay vào cột `notes` của phiếu, đừng để tới debrief
  mới nhớ lại. Chính các câu này phân loại được nguyên nhân bất đồng ở mục 7.

## 7. Buổi debrief — và điều tuyệt đối không làm

Sau khi cả ba bác sĩ nộp, họp debrief. Với mỗi ca có bất đồng, gán **đúng một nguyên nhân
chính** trong ba nhóm:

| Nguyên nhân | Nghĩa | Sửa được bằng |
|---|---|---|
| `guideline_error` | Tài liệu này nói không rõ hoặc nói sai | Sửa hướng dẫn |
| `taxonomy_error` | Sổ mã thiếu mã, gộp mã, hoặc mô tả mã sai | Sửa sổ mã (WP4) |
| `substantive_clinical_disagreement` | Hai bác sĩ đọc cùng lời kể, thật sự nghĩ khác nhau | **Không sửa được bằng tài liệu** — đây chính là thứ dự án nghiên cứu |

`cause_secondary` chỉ để mô tả thêm; phần phân tích không đọc nó (VH-3).

🔴 **Không sửa nhãn gốc.** Nhãn của từng bác sĩ là bất biến, kể cả khi debrief cho thấy một
người nhầm. Muốn ghi nhận cái nhầm thì ghi ở bảng phân xử (`adjudication.csv`) hoặc ở vòng
gán lại — **không** ghi đè lên dòng cũ. Mọi bản sửa tạo tệp mới.

Sau debrief: phát hành hướng dẫn v1.5 cho những điểm thuộc nhóm `guideline_error`, rồi gán
lại 5–10 ca khó để xác nhận lỗi đã giảm. Lần sửa sau nữa là v1.6.

## 8. Gán lại (test–retest)

- Cùng bác sĩ gán lại, **cách lần đầu ít nhất 14 ngày** (DEV-011).
- Thứ tự ca ngẫu nhiên, và bác sĩ **không** được xem lại phiếu vòng 1 của mình.
- Danh sách ca gán lại do `experiments/select_retest.py` sinh theo luật đã khoá trước.
  **Không ai chọn tay.** Chọn tay thì con số ổn định thu được là con số của người chọn.

## 9. Mã ẩn danh

Bác sĩ được cấp mã `D01`…`D07`; người phân xử là `ADJ01`. Tên thật **không bao giờ** vào
repo — bảng ghép mã ↔ tên do Bá Thành (trưởng nhóm) giữ ngoài repo, Văn Hoàng chỉ đọc, theo
mục 3 và 5 hồ sơ WP6 (biên bản v1.5 QĐ12).

Theo quy ước: **`D01` luôn là ô của bác sĩ gán nhãn chính** (`retest_primary_annotator` trong
`configs/pilot_analysis.json`). Vai được định nghĩa trước khi có người, để việc chọn danh
sách gán lại không phụ thuộc vào việc ai được tuyển.

## 10. Còn chờ ai cái gì

| Chờ gì | Chờ ai |
|---|---|
| Sổ mã khoá (`committee_decision` của 23 dòng hiện đang trống) | Hội đồng + rà soát lâm sàng |
| Bật `out_of_codebook_flag` cho pilot | Bá Thành, sau khi có số liệu buổi thử |
| ~~Panel mở rộng có vào `M02` hay không~~ | Đã chốt: **không**. Q1 chốt 10/09, xác nhận 29/09 (biên bản v1.5) |
| 3 bác sĩ cho buổi thử | Điều phối nhóm |

Bốn dòng này **không** chặn buổi thử WP5. Buổi thử chạy được với sổ mã ứng viên hiện tại —
đó chính là một trong những thứ nó dùng để kiểm tra.
