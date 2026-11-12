# Hướng dẫn gán nhãn DART-ICD — v1.8

- **Soạn:** 2026-11-12, nâng cấp từ v1.7 (`20261016_WP5_ANNOTATION_PROTOCOL_v1.7.md`): cập nhật mục 10 dòng `out_of_codebook_flag` từ trạng thái chờ sang trạng thái đã bật (true) từ 16/10 theo quyết định của Bá Thành (DEV-042). Đi kèm dòng nháp DEV-051.
- **Người soạn:** Văn Hoàng (Data + Annotation QC) cho v1.2; v1.3 đến v1.7 sửa theo quyết định của Bá Thành, trợ lý AI soạn câu chữ, Văn Hoàng duyệt câu chữ v1.8 ngày 12/11/2026.
- **Dùng cho:** 20 ca đào tạo **tổng hợp**, gán độc lập theo sổ mã pilot 15 mã. Gói gán lại D01 từ 28/10 (thực hiện 12/11) vẫn dùng v1.5 và phiếu 23 mã, để chỉ đo độ ổn định (biên bản v1.7 QĐ6).
- **Thay cho:** v1.7 (`20261016_WP5_ANNOTATION_PROTOCOL_v1.7.md`, khoá DEV-047, giữ nguyên, không sửa).
- **Căn cứ:** hướng dẫn 31/07 mục 7 và 9 · schema pilot v0.3 của Minh Hiền · trả lời VH-2, VH-3, VH-6 · DEV-011 (khoảng cách 14 ngày) · DEV-013 & DEV-042 (ca ngoài sổ mã, out_of_codebook_flag = true) · báo cáo diễn tập AI01 · DEV-024 đến DEV-026 · DEV-031 đến DEV-034 · DEV-045 đến DEV-048 · DEV-051 (nháp).
- **Cặp với:** `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/` và `du_lieu/WP4_CODEBOOK_v1.1.csv`

🔴 **20 ca của buổi thử này là ca tổng hợp, không phải bệnh nhân thật.** Không có ca thật nào được nhập vào workbook, và sẽ không có, cho tới khi trạng thái đạo đức · khử định danh · quyền truy cập được xác nhận **bằng văn bản** (cổng chặn WP6). Buổi thử WP5 **không** đi qua cổng đó, vì nó không chạm dữ liệu người thật.

**Thay đổi so với v1.7** (ngoài phần đầu tệp, chỉ những chỗ dưới đây; mọi luật khác giữ nguyên từng chữ):

- Mục 10: Dòng `out_of_codebook_flag` không còn là việc đang chờ. Cờ đã chính thức **bật** (`true`) trong `configs/pilot_analysis.json` từ 16/10/2026 theo DEV-042 (bước 2 của DEV-013). Cột `out_of_codebook` đã được thêm vào `annotations.csv` và `out_of_codebook_final` vào `adjudication.csv`. Phiếu ngoài sổ mã được tính vào Fleiss kappa M02 như một hạng mục riêng (không bị coi là nằm ngoài mẫu số).
- Mục 5: Cập nhật hướng dẫn ghi nhận ca ngoài sổ mã phù hợp với cấu hình pilot chính thức (`out_of_codebook = true`).

---

## 1. Bác sĩ nhận những gì

| Nhận | Không nhận |
|---|---|
| 20 lời kể bệnh, bản mù (`20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv`) | Nhãn thiết kế của từng ca |
| Sổ mã pilot (15 mã, `20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv` — chín cột lấy nguyên từ `WP4_CODEBOOK_v1.1.csv`, hội đồng chọn 16/10, DEV-032, DEV-033; câu đánh dấu [Hội đồng 16/10] là của hội đồng; đã được tổng hợp rà soát lâm sàng tại `20261112_WP4_CODEBOOK_REVIEW_v1.0.csv`) | Nhãn của hai bác sĩ còn lại |
| Tài liệu này | Kết quả gán của chính mình ở vòng trước, khi làm vòng 2 |

Ba bác sĩ gán **độc lập**. Không trao đổi về ca trong lúc gán. Mọi thảo luận để dành cho buổi debrief sau khi cả ba đã nộp.

## 2. Bốn hạng mục cho mỗi mã

| Hạng mục | Nghĩa |
|---|---|
| `supported` | Lời kể có dấu hiệu dương cho mã này. **Không đòi** kết quả xét nghiệm, nội soi hay hình ảnh, vì lời kể không bao giờ có các kết quả đó. Cột «Khi nào cần thêm thông tin» của sổ mã không lấn được định nghĩa này. |
| `conditional` | Lời kể gợi tới mã này nhưng thiếu dấu hiệu dương chủ chốt; phải hỏi thêm, khám hoặc xét nghiệm mới nói được |
| `contradicted` | Chỉ khi **chắc chắn**: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói rõ điều làm mã này không thể có. **Vắng** một triệu chứng chính (ví dụ «không sốt») chưa đủ — để trống. Mã gộp nhiều vị trí (ví dụ K80 gồm sỏi túi mật và sỏi ống mật chủ) chỉ «Loại trừ» khi loại được mọi vị trí. |
| `insufficient` | Thuộc tính của **cả phiếu**, không phải của một mã: lời kể không đủ để gán mã nào |

**Ghi mã nào.** Chỉ ghi một mã khi lời kể có ít nhất một dữ kiện về **chính** mã đó:
- dữ kiện ở cột «Gợi ý «Ủng hộ» khi» hoặc «Gợi ý «Cần thêm thông tin» khi» của mã → «Ủng hộ» hoặc «Cần thêm thông tin»;
- dữ kiện ở cột «Gợi ý «Loại trừ» khi» → «Loại trừ».

Mã chỉ «có thể nghĩ tới» (cùng vùng đau, hoặc nằm ở cột «Dễ nhầm với» của mã khác) mà lời kể không có dữ kiện nào như thế: để trống, **không** chọn «Cần thêm thông tin».

Ví dụ (cách điền, không phải đáp án của ca nào):
1. Lời kể nói đã mổ cắt bỏ cơ quan của mã X → mã X «Loại trừ».
2. Lời kể có dấu hiệu ở cột «Gợi ý «Ủng hộ» khi» của mã Y. Mã Z nằm ở cột «Dễ nhầm với» của Y, nhưng lời kể không có dữ kiện nào ở các cột của Z → Y «Ủng hộ»; Z để trống, không chọn «Cần thêm thông tin».

Ca «Không đủ thông tin» cũng theo luật này. Mã không thể mắc vì giới hoặc tuổi mà lời kể không gợi tới thì để trống. Không cần ghi 15 dòng cho 15 mã.

**Luật của hội đồng 16/10.** Bốn luật đi kèm sổ mã 15 mã:
- **Cờ bắt buộc.** Ca nữ tuổi sinh đẻ có đau bụng dưới hoặc hố chậu, kèm chậm kinh hoặc ra máu bất thường: ghi «Cần loại trừ chửa ngoài tử cung» vào ô «Câu hỏi hoặc chỗ khó» của ca. Sổ mã không có mã chửa ngoài tử cung (O00 đã bỏ); cờ này là ghi chú, không phải một nhận định.
- **K21 và mã triệu chứng R.** Không dùng mã triệu chứng R (R06, R07, R10, R12) thay cho K21. Đau ngực khi gắng sức: ghi cờ tim mạch vào ô «Câu hỏi hoặc chỗ khó».
- **Nhiễm khuẩn tiết niệu không rõ vị trí (N39 đã bỏ).** Không sốt, không đau hông → N30 «Cần thêm thông tin»; có sốt hoặc đau hông → N10 «Cần thêm thông tin».
- **N70 và N73.** Viêm phần phụ hay viêm vùng chậu nói chung đều ghi N70. N73 không có trong sổ mã. Dòng N70 của sổ mã còn nhắc N73 (cột «Phạm vi», «Gợi ý «Cần thêm thông tin» khi», «Dễ nhầm với»): đọc theo luật này.

**Hai mã cùng một bệnh cảnh.** Hai mã là hai tầng của một bệnh (viêm bàng quang lan lên thận) hoặc là nguyên nhân và hậu quả (sỏi mật gây viêm tụy): mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia điểm theo mức tin (mục 3, quy tắc 1).

## 3. Ba quy tắc chấm điểm — chỗ dễ sai nhất

1. **100 điểm plausibility chia *chỉ* giữa các mã `supported`**, tổng đúng 100 trong một phiếu. Nguồn: hướng dẫn 7.3. Hai mã supported ngang nhau thì 50–50; ba mã thì 34–33–33. Không có tỷ lệ cố định giữa nguyên nhân và biến chứng, hay giữa hai tầng của một bệnh: chia theo mức tin vào từng mã.
2. **Mã `conditional` và `contradicted` luôn 0 điểm.** Điểm không phải thang «mức độ nghi ngờ» cho mọi mã; nó là cách chia niềm tin **trong** tập supported.
3. **Phiếu `insufficient = true` thì không có mã `supported` nào.** Có thể vẫn có mã `conditional` — «chưa đủ thông tin» và «có hướng nghĩ tới» không loại nhau.

## 4. Mã chính (`primary_code`)

**Mã chính phải nằm trong tập `supported` của chính phiếu đó** (hướng dẫn 9.3).

- Nhiều mã supported → chọn mã có điểm plausibility cao nhất làm mã chính.
- **Tập supported rỗng → để mã chính RỖNG.** Kể cả khi ca đó *không* phải `insufficient`, ví dụ ca chỉ có mã `conditional`. Đây là trả lời VH-6, phương án (a).
- Không bao giờ điền một mã `conditional` hay `contradicted` vào ô mã chính.

Hệ quả phải biết trước: phiếu không có mã chính ma không phải `insufficient` và không phải ngoài sổ mã sẽ **nằm ngoài** phép tính đồng thuận `M02`. Bộ kiểm phiếu `workbook_check_v1.4` đếm và in riêng con số này.

## 5. Ca có chẩn đoán khả dĩ nằm ngoài sổ mã

Ví dụ: đau ngực khi gắng sức lan tay trái kèm vã mồ hôi — nghiêng bệnh tim mạch, không thuộc 15 mã của sổ. Ghi thêm cờ tim mạch vào ô «Câu hỏi hoặc chỗ khó» (luật K21, mục 2).

**Đừng dồn loại ca này vào `insufficient`.** Lời kể không thiếu thông tin; sổ mã không phủ tới. Gộp hai thứ đó lại làm tỷ lệ `insufficient` bị thổi phồng và kích hoạt sai tiêu chí go/no-go `G6`.

Quy trình chuẩn hoá:
1. Đánh dấu `out_of_codebook = true` trên phiếu gán nhãn (cột tuỳ chọn đã bật từ 16/10 theo DEV-042).
2. Nếu không có mã nào trong 15 mã đạt `supported`, để mã chính rỗng và ghi rõ chẩn đoán khả dĩ nghĩ tới vào ô ghi chú.
3. Trong phân tích thống kê (WP8), các phiếu ngoài sổ mã được tính vào Fleiss kappa `M02` như một hạng mục riêng (như `INSUFFICIENT_INFORMATION`) và được xử lý mẫu số theo trạng thái phân xử `out_of_codebook_final`.

## 6. Đo thời gian và ghi câu hỏi

- `time_spent_sec`: thời gian **cho riêng ca đó**, tính bằng giây. Nghỉ giữa các ca thì không tính vào.
- Câu hỏi phát sinh trong lúc gán: ghi ngay vào cột `notes` của phiếu, đừng để tới debrief mới nhớ lại. Chính các câu này phân loại được nguyên nhân bất đồng ở mục 7.

## 7. Buổi debrief — và điều tuyệt đối không làm

Sau khi cả ba bác sĩ nộp, họp debrief. Với mỗi ca có bất đồng, gán **đúng một nguyên nhân chính** trong ba nhóm:

| Nguyên nhân | Nghĩa | Sửa được bằng |
|---|---|---|
| `guideline_error` | Tài liệu này nói không rõ hoặc nói sai | Sửa hướng dẫn |
| `taxonomy_error` | Sổ mã thiếu mã, gộp mã, hoặc mô tả mã sai | Sửa sổ mã (WP4) |
| `substantive_clinical_disagreement` | Hai bác sĩ đọc cùng lời kể, thật sự nghĩ khác nhau | **Không sửa được bằng tài liệu** — đây chính là thứ dự án nghiên cứu |

`cause_secondary` chỉ để mô tả thêm; phần phân tích không đọc nó (VH-3).

🔴 **Không sửa nhãn gốc.** Nhãn của từng bác sĩ là bất biến, kể cả khi debrief cho thấy một người nhầm. Muốn ghi nhận cái nhầm thì ghi ở bảng phân xử (`adjudication.csv`) hoặc ở vòng gán lại — **không** ghi đè lên dòng cũ. Mọi bản sửa tạo tệp mới.

Sau debrief: ghi nhận toàn bộ vào `WP5_DISAGREEMENT_REGISTER` để phục vụ phân tích.

## 8. Gán lại (test–retest)

- Cùng bác sĩ gán lại, **cách lần đầu ít nhất 14 ngày** (DEV-011).
- Thứ tự ca ngẫu nhiên, và bác sĩ **không** được xem lại phiếu vòng 1 của mình.
- Danh sách ca gán lại do `experiments/select_retest.py` sinh theo luật đã khoá trước. **Không ai chọn tay.**

## 9. Mã ẩn danh

Bác sĩ được cấp mã `D01`…`D07`; người phân xử là `ADJ01`. Tên thật **không bao giờ** vào repo — bảng ghép mã ↔ tên do Bá Thành (trưởng nhóm) giữ ngoài repo, Văn Hoàng chỉ đọc, theo mục 3 và 5 hồ sơ WP6 (biên bản v1.5 QĐ12).

Theo quy ước: **`D01` luôn là ô của bác sĩ gán nhãn chính** (`retest_primary_annotator` trong `configs/pilot_analysis.json`).

## 10. Còn chờ ai cái gì

| Chờ gì | Trạng thái hiện tại |
|---|---|
| ~~Sổ mã khoá~~ | Xong 16/10: `WP4_CODEBOOK_v1.0`, 15 mã (DEV-033). Bản cập nhật `WP4_CODEBOOK_v1.1` (DEV-045). Bác sĩ duyệt từng mã đã lập tại `20261112_WP4_CODEBOOK_REVIEW_v1.0.csv` |
| ~~Bật `out_of_codebook_flag` cho pilot~~ | **ĐÃ BẬT (true)** từ 16/10/2026 theo quyết định của Bá Thành (DEV-042). annotations.csv có thêm cột out_of_codebook, adjudication.csv có out_of_codebook_final; tính vào Fleiss kappa M02 như một hạng mục riêng |
| ~~Panel mở rộng có vào `M02` hay không~~ | Đã chốt: **không**. Q1 chốt 10/09, xác nhận 29/09 (biên bản v1.5) |
| 3 bác sĩ cho buổi thử | D01–D03 đã tham gia buổi thử 20 ca đào tạo |
| Phê duyệt đạo đức WP6 | Hồ sơ v1.0 đã hoàn thành (`20261112_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.0.md`); chờ văn bản chấp thuận chính thức từ Hội đồng đạo đức |
