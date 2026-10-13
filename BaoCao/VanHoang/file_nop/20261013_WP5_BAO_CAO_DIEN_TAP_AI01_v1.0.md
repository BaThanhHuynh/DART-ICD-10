# Báo cáo diễn tập 20 ca WP5 do AI gán (AI01) — v1.0

- **Ngày:** 2026-10-13 · **Người chốt quyết định:** Bá Thành · **Soạn:** trợ lý (Claude)
- **Dữ liệu:** `BaoCao/VanHoang/du_lieu/20261013_WP5_DIEN_TAP_AI01_v1.1/` — thay bản nháp `_v1.0/`
- **Khoá thiết kế so sánh:** `BaoCao/VanHoang/du_lieu/20260910_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.1.csv`
- **Hướng dẫn và sổ mã bị soi:** `BaoCao/VanHoang/file_nop/20260921_WP5_ANNOTATION_PROTOCOL_v1.2.md` ·
  `BaoCao/VanHoang/du_lieu/20260929_WP5_SO_MA_CHO_BAC_SI_v1.0.csv`

🔴 **ĐÂY LÀ DỮ LIỆU GIẢ.** Nhãn do AI gán (mã `AI01`), không phải nhãn bác sĩ. Nó chỉ dùng để tìm
chỗ hướng dẫn còn mơ hồ trước khi gửi bác sĩ. Nó không đo được bất đồng chuyên gia, không mở được
cổng «thử 20 ca với bác sĩ trước khi gán 100 ca», và không bao giờ được trộn vào dữ liệu thật.

## 1. Kết quả trước

- Bản người dùng gửi lại (`csv.zip` và phiếu Excel, 13/10) **trùng nhãn AI01 ở cả 20 ca và 41 dòng
  điểm**. Chỉ phần ghi chú khác. Vì vậy đây vẫn là diễn tập AI, không phải lượt gán mới.
- So với khoá thiết kế, nhóm «Ủng hộ» khớp **15/17** ca có chẩn đoán. Có **3 ca lệch**: TR11, TR20,
  TR17. Hai trong ba ca lệch là do khoá sai, không phải AI01 sai.
- AI01 ghi thêm **14 mã** «Cần thêm thông tin» hoặc «Loại trừ» mà khoá không có. Lý do: mục 2 hướng
  dẫn v1.2 không nói phải xét rộng tới đâu.
- Có 7 quyết định đã chốt (mục 5). Chúng sinh ra hướng dẫn v1.3, sổ mã v1.1, khoá v0.2 và DEV-024.

## 2. Nguồn dữ liệu và cách kiểm

| Bước | Kết quả |
|---|---|
| Phiếu Excel `20261012_WP5_PHIEU_GAN_NHAN.xlsx` (13/10 18:31) | 20 trang ca đều «✓ Xong». Cột ẩn F (mã ca `F1`, mã người gán `F2`) **bị mất**, nên `doc` đọc ra mã ca rỗng. Ghi chú trùng bản v1.0. |
| `csv.zip` (13/10 18:43) | Mã ca ghi `Ca 01`…`Ca 20` thay vì `TR01`…`TR20`. `annotator_id` rỗng. Nhãn và điểm trùng phiếu Excel từng dòng. |
| Ghi chú zip so với v1.0 | 9 ca bị xoá ghi chú (TR02, 06, 08, 10, 12, 13, 16, 18, 20). TR03, TR04 được viết lại. 9 ca giữ nguyên. Ghi chú còn lại chính là các chỗ mơ hồ ở mục 4. |
| Dựng v1.1 | Đổi `Ca NN` → `TRNN`, theo ô `F1` của phiếu v1.0. Điền `annotator_id = AI01`. Kiểm máy: mọi cột trừ `notes` trùng v1.0. |
| `20260921_WP5_workbook_check_v1.2.py --du-lieu` | KHÔNG ĐẠT, 2 vi phạm: `AI01` không có trong `ma_an_danh.csv`. **Đúng ý:** cổng này chặn dữ liệu giả. Bản v1.0 cho đúng kết quả đó. |

Bản nháp v1.0 đã bị xoá ngày 13/10 theo lệnh đích danh của Bá Thành (đưa vào Thùng rác Windows,
chưa từng lên git). Nhãn và điểm của nó còn nguyên trong v1.1. Chỉ mất ghi chú gốc của 9 ca và phiếu
Excel AI01 còn đủ cột ẩn F.

## 3. So với khoá thiết kế

| Ca | Khoá v0.1 | AI01 | Nguyên nhân | Xử lý |
|---|---|---|---|---|
| TR17 | `insufficient` | ngoài sổ mã («đau thắt lưng cơ học»), không đánh `insufficient` | Hướng dẫn v1.2 mục 5 (DEV-013, DEV-021) cấm dồn ca ngoài sổ mã vào `insufficient`. **Khoá 10/09 lỗi thời.** | Sửa khoá: loại ca `out_of_codebook` |
| TR20 | K58 + K59 cùng «Ủng hộ» | K58 «Ủng hộ», K59 «Cần thêm TT» | Sổ mã định nghĩa K59 là «không có đau bụng nổi bật liên quan đại tiện». Lời kể lại có đau đỡ sau đi cầu. Theo Rome IV thì xếp K58. **Khoá mâu thuẫn sổ mã.** | Sửa khoá: K59 → `conditional` (QĐ-B) |
| TR11 | K35 + N70 «Ủng hộ» | N70 «Ủng hộ», K35 «Cần thêm TT» | Sổ mã K35 ghi «tùy dữ kiện». Đây là chỗ cần phán đoán lâm sàng. | Không sửa khoá. Câu chữ K35 được làm rõ ở sổ mã v1.1; để bác sĩ quyết. |

14 mã AI01 ghi thêm: TR01 N20 · TR02 K29 · TR03 N83, O00 · TR05 K81 · TR06 O00 · TR08 N83, O00 (Loại
trừ) · TR10 K52 (Loại trừ) · TR11 K35 · TR14 K27 · TR15 K21, K27 · TR20 K59. Riêng TR11 và TR20 nằm ở
bảng trên. Theo QĐ-C và QĐ-E, phần lớn mã thêm này sẽ để trống. Ví dụ TR10 K52 «Loại trừ» chỉ dựa trên
yếu tố dịch tễ, chưa phải điều chắc chắn.

## 4. Chỗ hướng dẫn và sổ mã còn mơ hồ (từ ghi chú AI01 người dùng giữ lại)

| # | Ca | Chỗ mơ hồ | Quyết định |
|---|---|---|---|
| M1 | TR15, TR19, TR05 | Định nghĩa «Ủng hộ = lời kể có dấu hiệu dương» mâu thuẫn với sổ mã K30, K80, K85 («chưa nội soi / hình ảnh / men tụy thì chỉ conditional»). Bác sĩ sẽ tách đôi ở đây vì câu chữ, không vì chuyên môn. | QĐ-D |
| M2 | TR07, TR17, TR11, TR14 | Vắng triệu chứng chính («không sốt, không đau lưng», «kinh đúng ngày») có đủ để «Loại trừ» không. Cột «Khi nào loại trừ» của N83 trộn chữ «nghiêng N70». K80 gộp sỏi túi mật với sỏi ống mật chủ, nên «Loại trừ» K80 khó dùng. | QĐ-E |
| M3 | TR01, TR05 | Hai mã là hai tầng của một bệnh (N30 lan lên N10), hoặc là nguyên nhân và hậu quả (K80 gây K85). | QĐ-F |
| M4 | TR03 | Sổ mã K35: «K35 và mã phụ khoa cùng conditional hoặc supported tùy dữ kiện». «Tùy dữ kiện» không đủ cụ thể. | Làm rõ theo QĐ-C, QĐ-D |
| M5 | TR06, TR08, TR13 | Phải xét rộng tới đâu: mã không thể có vì giới tính, mã đã cắt bỏ cơ quan. | QĐ-C, QĐ-E |
| M6 | TR04 | Trẻ 5 tuổi, trong khi sổ mã soạn cho người lớn. | Không đổi luật: QĐ-C đã phủ (mã không hợp tuổi thì để trống). Khoá giữ `insufficient`, AI01 khớp. |
| M7 | TR09 | Ghi nhận tốt: sổ mã N10 nêu đúng tình huống «ớn lạnh, chưa đo sốt», nên dễ gán. | Giữ kiểu ví dụ cụ thể này |

## 5. Quyết định đã chốt (Bá Thành, 13/10/2026)

| Mã | Quyết định | Phiên |
|---|---|---|
| QĐ-A | Phạm vi: sửa tài liệu và dựng lại gói bác sĩ. **Không gửi gì đi.** | `75f5d56c` |
| QĐ-B | TR20: sửa khoá, K59 → «Cần thêm TT». Giữ nguyên định nghĩa K59 trong sổ mã. | `75f5d56c` |
| QĐ-C | Chỉ ghi «Cần thêm TT» hoặc «Loại trừ» cho mã mà lời kể có dữ kiện cụ thể gợi tới. Không rà cả cột «dễ nhầm». | `75f5d56c` |
| QĐ-D | Định nghĩa «Ủng hộ» thắng. Sổ mã K30, K80, K85, N83 bỏ điều kiện cận lâm sàng. | `45285acd` |
| QĐ-E | «Loại trừ» chỉ khi chắc chắn: đã cắt bỏ cơ quan, giới tính không thể mắc, hoặc lời kể nói rõ điều làm mã đó không thể có. Vắng triệu chứng thì để trống. Mã gộp nhiều vị trí chỉ loại trừ khi loại được mọi vị trí. | `45285acd` |
| QĐ-F | Hai tầng hoặc nguyên nhân–hậu quả: mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia điểm. | `45285acd` |
| QĐ-G | Sửa khoá làm lệch bảng 7.1 (tài liệu 31/07): ghi DEV-024, script kiểm v0.2 thêm loại ca `out_of_codebook`. Lời kể không đổi. | `45285acd` |

## 6. Câu chữ cho hướng dẫn v1.3 và sổ mã v1.1

### 6.1. Hướng dẫn v1.3, mục 2 — thay bảng và câu cuối của v1.2

| Hạng mục | Nghĩa |
|---|---|
| `supported` | Lời kể có dấu hiệu dương cho mã này. **Không đòi** kết quả xét nghiệm, nội soi hay hình ảnh, vì lời kể không bao giờ có các kết quả đó. Cột «Khi nào cần thêm thông tin» của sổ mã không lấn được định nghĩa này. |
| `conditional` | Lời kể gợi tới mã này nhưng thiếu dấu hiệu dương chủ chốt; phải hỏi thêm, khám hoặc xét nghiệm mới nói được |
| `contradicted` | Chỉ khi **chắc chắn**: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói rõ điều làm mã này không thể có. **Vắng** một triệu chứng chính (ví dụ «không sốt») chưa đủ — để trống. Mã gộp nhiều vị trí (ví dụ K80 gồm sỏi túi mật và sỏi ống mật chủ) chỉ «Loại trừ» khi loại được mọi vị trí. |
| `insufficient` | (giữ nguyên v1.2) |

**Ghi mã nào.** Chỉ ghi mã mà lời kể có dữ kiện cụ thể làm mã đó đáng xét (ví dụ: đã cắt buồng
trứng → ghi N83 «Loại trừ»). Không rà cả cột «dễ nhầm» của sổ mã. Mã không thể mắc vì giới hoặc
tuổi mà lời kể không gợi tới thì để trống. Không cần ghi 23 dòng cho 23 mã.

**Hai mã cùng một bệnh cảnh.** Hai mã là hai tầng của một bệnh (viêm bàng quang lan lên thận) hoặc
là nguyên nhân và hậu quả (sỏi mật gây viêm tụy): mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia
điểm theo mức tin (mục 3, quy tắc 1).

### 6.2. Sổ mã v1.1 — chỉ sửa 5 mã, các cột khác giữ nguyên

| Mã | Cột | Câu mới |
|---|---|---|
| K30 | `conditional_notes` | Triệu chứng thượng vị kiểu khó tiêu nhưng lời kể chưa rõ thời gian kéo dài hoặc chưa rõ có dấu hiệu báo động → conditional. Đủ tiêu chuẩn triệu chứng, không dấu hiệu báo động → supported, dù chưa nội soi (hướng dẫn v1.3 mục 2) |
| K35 | `conditional_notes` | Nữ tuổi sinh đẻ đau hố chậu phải, thiếu thông tin kinh nguyệt, khí hư, quan hệ: K35 supported nếu có dấu hiệu dương của K35 (đau di chuyển xuống hố chậu phải, tăng khi đi lại hoặc ho); mã phụ khoa (N70, N83, O00) conditional nếu lời kể không có dấu hiệu phụ khoa, supported nếu có |
| K80 | `conditional_notes` | Đau hạ sườn phải hoặc thượng vị nhưng không ra cơn đau quặn mật điển hình → conditional. Cơn đau quặn mật điển hình → supported, dù chưa có hình ảnh (hướng dẫn v1.3 mục 2). Kèm vàng da, sốt → cân nhắc sỏi ống mật chủ hoặc viêm đường mật |
| K80 | `contradiction_notes` | Đã cắt túi mật chưa đủ để «Loại trừ» K80, vì K80 gồm cả sỏi ống mật chủ (K80.3–K80.5): để trống hoặc conditional. Đau nóng rát thượng vị đỡ khi ăn, không có cơn đau quặn: nghiêng K29 hoặc K27; để trống K80, vì vắng triệu chứng chưa đủ để «Loại trừ» |
| K85 | `conditional_notes` | Đau thượng vị vừa phải sau rượu, không lan sau lưng, không nôn nhiều → K85 conditional, K29 supported. Đau thượng vị dữ dội đột ngột lan ra sau lưng, nôn nhiều → supported, dù chưa có men tụy hay hình ảnh (hướng dẫn v1.3 mục 2) |
| N83 | `conditional_notes` | Đau hố chậu một bên nhưng thiếu đặc điểm đột ngột dữ dội hoặc tức nặng kéo dài → conditional. Có đặc điểm đó → supported, dù chưa siêu âm (hướng dẫn v1.3 mục 2). Sốt cao kèm khí hư hôi: nghiêng N70, N83 để trống hoặc conditional |
| N83 | `contradiction_notes` | Nam giới |

🟡 **Chưa rà:** cột `contradiction_notes` của 18 mã còn lại có thể vẫn ghi «vắng triệu chứng» như
một lý do loại trừ (ví dụ K35 «đau tái diễn nhiều tháng không sốt»). Hướng dẫn v1.3 mục 2 thắng cột
đó. Việc rà cả 23 dòng là việc lâm sàng, giao Văn Hoàng hoặc hội đồng, không do trợ lý làm.

## 7. Khoá v0.2 và DEV-024

| Ca | v0.1 | v0.2 |
|---|---|---|
| TR17 | `insufficient`, `design_insufficient = true` | `out_of_codebook`, `design_insufficient = false`, không mã nào |
| TR20 | `two_supported`, K58;K59 | `has_conditional`, A_sup = K58, A_cond = K59 |

Phân bổ loại ca đổi từ 5·5·4·3·3 thành: một mã ủng hộ 5 · hai mã ủng hộ 4 · có mã điều kiện 5 · có
mã loại trừ 3 · thiếu thông tin 2 · ngoài sổ mã 1. Bảng 7.1 của tài liệu 31/07 đòi «hai mã ủng hộ»
đúng 5 và «có mã điều kiện» 3–4. Độ lệch này ghi ở DEV-024. Script kiểm v0.2 nới hai khoảng đó và
thêm loại `out_of_codebook`. Lời kể của 20 ca không đổi.

## 8. Việc tiếp theo

1. Dựng các bản mới: hướng dẫn v1.3, sổ mã v1.1, khoá v0.2, script kiểm v0.2, script phiếu v1.1, gói
   bác sĩ v1.1 (phiếu D01–D03 và thư). Thêm DEV-024 và các dòng CHANGELOG.
2. Văn Hoàng duyệt câu chữ sổ mã v1.1 (mục 6.2) và rà 18 dòng «Khi nào loại trừ» còn lại.
3. Chỉ gửi bác sĩ sau bước 2. Gửi đi là việc của Bá Thành.
