# WP4 — Sổ mã nháp (10 trường bắt buộc / mã)

Ngày: 11/09/2026. Người phụ trách: Văn Hoàng (Data + Annotation QC); trích xuất/tổng hợp hỗ
trợ bởi trợ lý.

**DRAFT v0.1 — trợ lý AI soạn nội dung lâm sàng, chưa bác sĩ nào duyệt, chưa hội đồng chọn
mã.** Không dùng nội dung lâm sàng dưới đây để tư vấn hay huấn luyện mô hình trước khi bác sĩ
ký duyệt. Nguồn: `du_lieu/20260910_WP4_CODEBOOK_DRAFT_v0.1.csv`.

10 trường bắt buộc mỗi mã: mã + tên (tiêu đề mục), `chapter_block`, `clinical_scope`,
`inclusion_notes`, `conditional_notes`, `contradiction_notes`, `confusable_codes`,
`medicalgraph_coverage`, `taxonomy_mapping`.

---

### K21 — Bệnh trào ngược dạ dày - thực quản  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng
- **clinical_scope:** Trào ngược dạ dày–thực quản, có hoặc không viêm thực quản (K21.0, K21.9)
- **inclusion_notes:** Ợ nóng hoặc nóng rát sau xương ức, ợ chua hoặc trớ dịch chua, nặng hơn sau ăn hoặc khi nằm; có thể kèm ho khan về đêm, khàn tiếng
- **conditional_notes:** Chỉ có đau/khó chịu ngực không điển hình hoặc chỉ ho kéo dài, chưa có ợ nóng/ợ chua → K21 là conditional; nuốt khó/nuốt nghẹn cần nội soi mới xác định
- **contradiction_notes:** Đau khu trú hạ vị/hố chậu, không có triệu chứng thượng vị–ngực; đau ngực khi gắng sức lan tay trái kèm vã mồ hôi (hướng tim mạch, ngoài sổ)
- **confusable_codes:** K29;K30;K27
- **medicalgraph_coverage:** 3 bệnh sau sửa ánh xạ (3 như đang neo); 35 triệu chứng dương, 1 triệu chứng âm; 15 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K21 (2 mã con). MedicalGraph: same

### K27 — Loét dạ dày-tá tràng, vị trí không xác định  _(shortlist: dự phòng)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng
- **clinical_scope:** Loét dạ dày–tá tràng khi không xác định được vị trí (K27); sổ pilot có thể gộp K25/K26 vào đây
- **inclusion_notes:** Đau thượng vị có tính chu kỳ, liên quan bữa ăn (đau lúc đói, đỡ sau ăn gợi ý tá tràng), tái đi tái lại nhiều năm; tiền sử dùng thuốc giảm đau chống viêm
- **conditional_notes:** Xác định có ổ loét cần nội soi → phần lớn ca chỉ có triệu chứng là conditional so với K29/K30
- **contradiction_notes:** Đau khu trú hố chậu phải; sốt rét run kèm vàng da
- **confusable_codes:** K29;K30;K21;K85
- **medicalgraph_coverage:** 4 bệnh sau sửa ánh xạ (0 như đang neo); 60 triệu chứng dương, 8 triệu chứng âm; 39 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại; 4 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/4 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K27 (9 mã con). MedicalGraph: merge (gom về) — gom về: viêm loét dạ dày (K28), viêm loét dạ dày tá tràng (K29), loét dạ dày tá tràng (K29), loét hành tá tràng (K22.1)

### K29 — Viêm dạ dày và tá tràng  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng
- **clinical_scope:** Viêm dạ dày và tá tràng cấp/mạn (K29.0–K29.9)
- **inclusion_notes:** Đau hoặc nóng rát thượng vị, cồn cào, buồn nôn, đầy bụng; khởi phát hoặc nặng lên sau rượu, thuốc giảm đau chống viêm, thức ăn cay
- **conditional_notes:** Phân biệt với loét (K27) cần nội soi; triệu chứng mơ hồ chỉ 'đau bụng' không định vị → conditional
- **contradiction_notes:** Đau quặn thắt lưng lan xuống bẹn kèm tiểu máu; đau khu trú hố chậu phải
- **confusable_codes:** K27;K30;K21;K85;K80
- **medicalgraph_coverage:** 7 bệnh sau sửa ánh xạ (11 như đang neo); 73 triệu chứng dương, 17 triệu chứng âm; 46 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 4 bệnh neo nhầm VÀO mã này; 2/7 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K29 (10 mã con). MedicalGraph: split (tách ra) — tách ra: viêm đại tràng (K29.8), viêm loét dạ dày tá tràng (K29), viêm trực tràng (K29.8), loét dạ dày tá tràng (K29)

### K30 — Khó tiêu chức năng  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K20–K31 Bệnh thực quản, dạ dày và tá tràng
- **clinical_scope:** Khó tiêu chức năng: triệu chứng thượng vị tái diễn không có tổn thương thực thể giải thích
- **inclusion_notes:** Đầy bụng sau ăn, no sớm, đau/khó chịu thượng vị tái diễn nhiều tháng, không có dấu hiệu báo động
- **conditional_notes:** Là chẩn đoán loại trừ: khi chưa nội soi/loại trừ nguyên nhân thực thể thì thường chỉ conditional
- **contradiction_notes:** Có dấu hiệu báo động: sụt cân không rõ lý do, nôn ra máu, đi ngoài phân đen, nuốt khó tăng dần; sốt; vàng da
- **confusable_codes:** K29;K21;K27;K58
- **medicalgraph_coverage:** 0 bệnh sau sửa ánh xạ (0 như đang neo); 0 triệu chứng dương, 0 triệu chứng âm; 0 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: thiếu; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K30 (0 mã con). MedicalGraph: same

### K35 — Viêm ruột thừa cấp  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K35–K38 Bệnh ruột thừa
- **clinical_scope:** Viêm ruột thừa cấp (K35.x); thể mạn/khác (K36) ngoài sổ
- **inclusion_notes:** Đau quanh rốn rồi khu trú hố chậu phải, đau tăng khi đi lại/ho; buồn nôn/nôn, chán ăn, sốt nhẹ
- **conditional_notes:** Nữ tuổi sinh đẻ đau hố chậu phải nhưng thiếu thông tin kinh nguyệt, khí hư, quan hệ → K35 và mã phụ khoa cùng conditional hoặc supported tùy dữ kiện
- **contradiction_notes:** Đã mổ cắt ruột thừa; đau tái diễn nhiều tháng không sốt
- **confusable_codes:** N70;N83;N20;A09;K52
- **medicalgraph_coverage:** 3 bệnh sau sửa ánh xạ (1 như đang neo); 28 triệu chứng dương, 2 triệu chứng âm; 25 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/3 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K35 (6 mã con). MedicalGraph: merge (gom về) — gom về: đau ruột thừa (K57), viêm ruột thừa (K36)

### K52 — Viêm dạ dày-ruột và viêm đại tràng khác không nhiễm trùng khác  _(shortlist: không)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K50–K52 Viêm ruột và viêm đại tràng không nhiễm trùng
- **clinical_scope:** Viêm dạ dày–ruột và viêm đại tràng không nhiễm trùng (dị ứng, thuốc, hóa chất, không xác định)
- **inclusion_notes:** Tiêu chảy/đau bụng sau thức ăn gây dị ứng hoặc thuốc mới dùng, không sốt, không có yếu tố dịch tễ
- **conditional_notes:** Phân biệt với A09 thường cần xét nghiệm phân hoặc bối cảnh → đa số ca là conditional
- **contradiction_notes:** Sốt cao; nhiều người cùng ăn cùng bị (hướng A09)
- **confusable_codes:** A09;K58;K59
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (0 như đang neo); 10 triệu chứng dương, 0 triệu chứng âm; 9 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: chấp nhận được; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại; 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K52 (6 mã con). MedicalGraph: merge (gom về) — gom về: viêm đại tràng (K29.8)

### K58 — Hội chứng ruột kích thích  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột
- **clinical_scope:** Hội chứng ruột kích thích (K58.0, K58.9)
- **inclusion_notes:** Đau bụng tái diễn kéo dài nhiều tháng, liên quan đại tiện (đỡ sau đi ngoài), thay đổi số lần hoặc tính chất phân (táo/lỏng xen kẽ), không có dấu hiệu báo động
- **conditional_notes:** Mô tả thời gian ngắn (dưới khoảng 3 tháng) hoặc chưa loại trừ nguyên nhân thực thể → conditional
- **contradiction_notes:** Sụt cân, phân lẫn máu, sốt, triệu chứng đánh thức về đêm, khởi phát mới ở người trên 50 tuổi (hướng nguyên nhân thực thể)
- **confusable_codes:** K59;K30;A09;K52
- **medicalgraph_coverage:** 4 bệnh sau sửa ánh xạ (1 như đang neo); 50 triệu chứng dương, 0 triệu chứng âm; 33 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 3 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính; 3/4 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K58 (2 mã con). MedicalGraph: merge (gom về) — gom về: co thắt đại tràng (J38.5), đau đại tràng (K50.1), viêm đại tràng co thắt (J38.5)

### K59 — Rối loạn chức năng khác của ruột  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột
- **clinical_scope:** Rối loạn chức năng khác của ruột, chủ yếu táo bón chức năng (K59.0)
- **inclusion_notes:** Đi ngoài khó, phân cứng, dưới 3 lần/tuần, không có đau bụng nổi bật liên quan đại tiện
- **conditional_notes:** Nếu đau bụng liên quan đại tiện nổi bật → K58 cùng được cân nhắc
- **contradiction_notes:** Tiêu chảy cấp kèm sốt
- **confusable_codes:** K58;K64;K60
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (3 như đang neo); 28 triệu chứng dương, 1 triệu chứng âm; 19 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 1 bệnh neo nhầm VÀO mã này; 1/2 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K59 (7 mã con). MedicalGraph: split (tách ra) — tách ra: hẹp hậu môn ở trẻ em (K59.4)

### K60 — rò vùng hậu môn và trực tràng  _(shortlist: dự phòng)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột
- **clinical_scope:** Nứt và rò vùng hậu môn–trực tràng (K60.x)
- **inclusion_notes:** Đau rát dữ dội khi và sau đại tiện, máu đỏ tươi ít dính giấy (nứt); chảy dịch/mủ dai dẳng cạnh hậu môn (rò)
- **conditional_notes:** Chỉ có 'đi ngoài ra máu' không mô tả đau hay búi lồi → conditional cùng K64
- **contradiction_notes:** Phân đen, máu trộn lẫn phân kèm sụt cân (ngoài bệnh hậu môn đơn thuần)
- **confusable_codes:** K64;K59
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (1 như đang neo); 3 triệu chứng dương, 0 triệu chứng âm; 12 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: thiếu; khoảng trống: không có triệu chứng âm tính; tên cần đối chiếu 4469
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K60 (6 mã con). MedicalGraph: same. Lưu ý tên: tên trong ICD10_Reference.csv của MedicalGraph là 'rò vùng hậu môn và trực tràng' (chữ thường, thiếu 'Nứt và') — đối chiếu văn bản 4469 gốc

### K64 — Trĩ và huyết khối tĩnh mạch qua hậu môn  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K55–K64 Bệnh khác của ruột
- **clinical_scope:** Trĩ và huyết khối tĩnh mạch quanh hậu môn (K64.x); I84 là mã cũ, không dùng
- **inclusion_notes:** Máu đỏ tươi nhỏ giọt hoặc thành tia sau đại tiện, ít đau; có búi lồi ra hậu môn khi rặn
- **conditional_notes:** Chỉ có 'đi ngoài ra máu' không có đặc điểm → conditional cùng K60
- **contradiction_notes:** Phân đen hoặc máu trộn lẫn phân, sụt cân
- **confusable_codes:** K60;K59
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (1 như đang neo); 8 triệu chứng dương, 3 triệu chứng âm; 8 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: chấp nhận được; khoảng trống: 1/1 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6; tên cần đối chiếu 4469
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K64 (8 mã con). MedicalGraph: same. Lưu ý tên: tệp tham chiếu ghi 'qua hậu môn'; ICD-10 WHO là 'quanh hậu môn' (perianal) — đối chiếu 4469

### K80 — Sỏi mật  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy
- **clinical_scope:** Sỏi mật: túi mật và đường mật (K80.x)
- **inclusion_notes:** Cơn đau quặn hạ sườn phải/thượng vị sau bữa nhiều mỡ, lan lên vai phải, kéo dài vài giờ rồi hết; buồn nôn; tiền sử siêu âm có sỏi
- **conditional_notes:** Chưa có hình ảnh xác nhận sỏi → conditional; kèm vàng da, sốt → cân nhắc sỏi ống mật chủ/viêm đường mật
- **contradiction_notes:** Đau nóng rát thượng vị đỡ khi ăn, không có cơn đau quặn. Lưu ý: đã cắt túi mật chỉ loại trừ sỏi túi mật, không loại trừ sỏi ống mật chủ (K80.3–K80.5)
- **confusable_codes:** K81;K85;K29;K27
- **medicalgraph_coverage:** 5 bệnh sau sửa ánh xạ (5 như đang neo); 35 triệu chứng dương, 1 triệu chứng âm; 44 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K80 (9 mã con). MedicalGraph: same

### K81 — Viêm túi mật  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy
- **clinical_scope:** Viêm túi mật cấp/mạn (K81.x)
- **inclusion_notes:** Đau hạ sườn phải liên tục trên khoảng 6 giờ kèm sốt, buồn nôn, ấn đau hạ sườn phải
- **conditional_notes:** Đau ngắn tự hết, không sốt → K81 chỉ conditional (nghiêng K80)
- **contradiction_notes:** Đã mổ cắt túi mật
- **confusable_codes:** K80;K85;N10
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (1 như đang neo); 13 triệu chứng dương, 1 triệu chứng âm; 10 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: chấp nhận được
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K81 (4 mã con). MedicalGraph: same

### K85 — Viêm tụy cấp  _(shortlist: có)_
- **chapter_block:** Chương XI — Bệnh hệ tiêu hóa (K00–K93) / K80–K87 Bệnh túi mật, đường mật và tụy
- **clinical_scope:** Viêm tụy cấp (K85.x)
- **inclusion_notes:** Đau thượng vị dữ dội đột ngột lan ra sau lưng, nôn nhiều, sau uống nhiều rượu hoặc bữa ăn nhiều mỡ, tiền sử sỏi mật
- **conditional_notes:** Chẩn đoán cần men tụy/hình ảnh; đau thượng vị vừa phải sau rượu → K85 conditional, K29 supported
- **contradiction_notes:** Đau âm ỉ kéo dài nhiều năm, đỡ khi ăn
- **confusable_codes:** K80;K81;K29;K27
- **medicalgraph_coverage:** 3 bệnh sau sửa ánh xạ (3 như đang neo); 14 triệu chứng dương, 1 triệu chứng âm; 13 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã K85 (6 mã con). MedicalGraph: same

### N10 — Viêm mô kẽ ống thận cấp  _(shortlist: có)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N10–N16 Bệnh ống thận – mô kẽ
- **clinical_scope:** Viêm thận–bể thận cấp (tên 4469: Viêm mô kẽ ống thận cấp)
- **inclusion_notes:** Sốt cao rét run, đau hông/thắt lưng một bên, kèm hoặc không tiểu buốt, tiểu rắt, buồn nôn
- **conditional_notes:** Tiểu buốt kèm ớn lạnh nhưng chưa có sốt đo được hay đau hông → N10 conditional, N30 supported
- **contradiction_notes:** Đau quặn từng cơn lan xuống bẹn, không sốt (nghiêng N20)
- **confusable_codes:** N30;N20;N39;K81
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (0 như đang neo); 36 triệu chứng dương, 0 triệu chứng âm; 17 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại; 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; không có triệu chứng âm tính; 1/2 bệnh chưa nạp vào Neo4j; tên cần đối chiếu 4469
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N10 (0 mã con). MedicalGraph: merge (gom về) — gom về: viêm bể thận (N11.1), viêm đài bể thận (N11.1). Lưu ý tên: tên 4469 'Viêm mô kẽ ống thận cấp' ứng với viêm thận–bể thận cấp — ghi rõ phạm vi cho bác sĩ

### N20 — Sỏi thận và niệu quản  _(shortlist: có)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N20–N23 Sỏi tiết niệu
- **clinical_scope:** Sỏi thận và niệu quản (N20.x)
- **inclusion_notes:** Đau quặn thắt lưng dữ dội từng cơn lan xuống bụng dưới/bẹn/bộ phận sinh dục, bứt rứt không nằm yên, tiểu máu, buồn nôn
- **conditional_notes:** Chưa có hình ảnh xác nhận; đau hông âm ỉ không điển hình → conditional
- **contradiction_notes:** Triệu chứng hoàn toàn liên quan bữa ăn (ợ chua, đầy bụng), không có dấu hiệu tiết niệu
- **confusable_codes:** N10;K35;N30;K80
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (3 như đang neo); 29 triệu chứng dương, 2 triệu chứng âm; 15 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 1 bệnh neo nhầm VÀO mã này
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N20 (4 mã con). MedicalGraph: split (tách ra) — tách ra: sỏi tụy (N20.0)

### N30 — Viêm bàng quang  _(shortlist: có)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N30–N39 Bệnh khác của hệ tiết niệu
- **clinical_scope:** Viêm bàng quang cấp/mạn (N30.x)
- **inclusion_notes:** Tiểu buốt, tiểu rắt, tiểu gấp, đau tức hạ vị, nước tiểu đục hoặc có máu, không sốt cao
- **conditional_notes:** Nam giới kèm đau tầng sinh môn → cân nhắc N41; có sốt hoặc đau hông → N10
- **contradiction_notes:** Sốt cao rét run kèm đau hông lưng rõ (nghiêng N10 hơn là N30 đơn thuần)
- **confusable_codes:** N39;N10;N41;N70
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (2 như đang neo); 19 triệu chứng dương, 6 triệu chứng âm; 16 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N30 (7 mã con). MedicalGraph: same

### N39 — Biến đổi khác của hệ tiết niệu  _(shortlist: không)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N30–N39 Bệnh khác của hệ tiết niệu
- **clinical_scope:** Nếu giữ: chỉ N39.0 — nhiễm khuẩn tiết niệu không xác định vị trí
- **inclusion_notes:** Triệu chứng nhiễm khuẩn tiết niệu nhưng không định vị được bàng quang hay thận
- **conditional_notes:** Không áp dụng — cần quy tắc ưu tiên mã vị trí cụ thể
- **contradiction_notes:** Có dữ kiện định vị rõ (hướng N30 hoặc N10)
- **confusable_codes:** N30;N10
- **medicalgraph_coverage:** 3 bệnh sau sửa ánh xạ (1 như đang neo); 39 triệu chứng dương, 5 triệu chứng âm; 23 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 2 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1/3 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N39 (7 mã con). MedicalGraph: merge (gom về) — gom về: nhiễm khuẩn đường tiết niệu (N19.1), viêm đường tiết niệu (N34.2)

### N41 — Các bệnh viêm tuyến tiền liệt  _(shortlist: dự phòng)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N40–N51 Bệnh cơ quan sinh dục nam
- **clinical_scope:** Viêm tuyến tiền liệt cấp/mạn (N41.x)
- **inclusion_notes:** Nam giới: đau tầng sinh môn/bụng dưới/vùng bìu, tiểu buốt, tiểu khó, có thể sốt
- **conditional_notes:** Cần thăm khám trực tràng/xét nghiệm → nhiều ca conditional
- **contradiction_notes:** Người bệnh là nữ
- **confusable_codes:** N30;N39;N20
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (1 như đang neo); 17 triệu chứng dương, 0 triệu chứng âm; 9 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: chấp nhận được; khoảng trống: không có triệu chứng âm tính
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N41 (6 mã con). MedicalGraph: same

### N70 — Viêm vòi và viêm buồng trứng  _(shortlist: có)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N70–N77 Bệnh viêm cơ quan vùng chậu nữ
- **clinical_scope:** Viêm vòi trứng và buồng trứng (viêm phần phụ) (N70.x); N73 là mã anh em, cần quy tắc sổ mã
- **inclusion_notes:** Nữ: đau bụng dưới hai bên hoặc một bên, sốt, khí hư nhiều/hôi, đau khi quan hệ
- **conditional_notes:** Thiếu thông tin khí hư, quan hệ, khám phụ khoa → conditional; phân biệt với N73 cần quy tắc sổ mã
- **contradiction_notes:** Nam giới; đã cắt bỏ tử cung và hai phần phụ
- **confusable_codes:** N73;N83;K35;N30
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (2 như đang neo); 31 triệu chứng dương, 0 triệu chứng âm; 9 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: không có triệu chứng âm tính; 1/2 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N70 (3 mã con). MedicalGraph: same

### N83 — Các biến đổi không do viêm của buồng trứng, vòi trứng và dây chằng rộng  _(shortlist: dự phòng)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N80–N98 Bệnh không viêm của đường sinh dục nữ
- **clinical_scope:** Rối loạn không viêm của buồng trứng, vòi trứng, dây chằng rộng — chủ yếu nang (N83.2), xoắn (N83.5)
- **inclusion_notes:** Nữ: đau hố chậu một bên đột ngột dữ dội kèm nôn (xoắn/vỡ nang) hoặc tức nặng bụng dưới một bên kéo dài
- **conditional_notes:** Xác nhận cần siêu âm → hầu hết ca là conditional
- **contradiction_notes:** Nam giới; sốt cao kèm khí hư hôi (nghiêng N70)
- **confusable_codes:** K35;N70;N94;O00
- **medicalgraph_coverage:** 3 bệnh sau sửa ánh xạ (3 như đang neo); 23 triệu chứng dương, 3 triệu chứng âm; 18 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1 bệnh neo nhầm VÀO mã này
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N83 (10 mã con). MedicalGraph: split+merge — gom về: u nang buồng trứng (Q50.1) — tách ra: giãn dây chằng (N83.7)

### N94 — Đau và tình trạng khác liên quan đến cơ quan sinh dục nữ và chu kỳ kinh nguyệt  _(shortlist: dự phòng)_
- **chapter_block:** Chương XIV — Bệnh hệ sinh dục–tiết niệu (N00–N99) / N80–N98 Bệnh không viêm của đường sinh dục nữ
- **clinical_scope:** Đau và tình trạng liên quan cơ quan sinh dục nữ và chu kỳ kinh — chủ yếu thống kinh (N94.4–N94.6)
- **inclusion_notes:** Nữ: đau quặn bụng dưới theo chu kỳ, bắt đầu trước hoặc khi hành kinh, hết sau vài ngày
- **conditional_notes:** Đau kinh thứ phát cần loại trừ lạc nội mạc tử cung (N80, ngoài sổ)
- **contradiction_notes:** Đau không liên quan chu kỳ kinh, kèm sốt
- **confusable_codes:** N83;N70;K58
- **medicalgraph_coverage:** 1 bệnh sau sửa ánh xạ (1 như đang neo); 9 triệu chứng dương, 4 triệu chứng âm; 6 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: chấp nhận được; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại; 1 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 1 bệnh neo nhầm VÀO mã này; 1/1 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã N94 (9 mã con). MedicalGraph: split+merge — gom về: thống kinh (G40) — tách ra: co thắt tâm vị (N94.2)

### A09 — Viêm dạ dày - ruột và đại tràng do nguyên nhân nhiễm trùng và chưa xác định được nguồn gốc nhiễm trùng  _(shortlist: có)_
- **chapter_block:** Chương I — Bệnh nhiễm trùng và ký sinh trùng (A00–B99) / A00–A09 Bệnh nhiễm trùng đường ruột
- **clinical_scope:** Viêm dạ dày–ruột và đại tràng do nhiễm trùng hoặc không rõ nguồn gốc (A09.0, A09.9); sổ pilot gộp tác nhân cụ thể A00–A08 vào đây
- **inclusion_notes:** Tiêu chảy cấp nhiều lần/ngày, có thể nôn, sốt, đau quặn bụng, sau thức ăn nghi nhiễm bẩn, người ăn cùng cũng bị
- **conditional_notes:** Không đủ dữ kiện phân biệt nhiễm trùng với không nhiễm trùng → A09 và K52 cùng conditional
- **contradiction_notes:** Tiêu chảy kéo dài nhiều tháng, không sốt, đỡ đau sau đại tiện (nghiêng K58)
- **confusable_codes:** K52;K58;K35;K29
- **medicalgraph_coverage:** 4 bệnh sau sửa ánh xạ (0 như đang neo); 44 triệu chứng dương, 17 triệu chứng âm; 38 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 0 bệnh neo đúng mã trong KG hiện tại; 4 bệnh đang neo SAI sang mã khác, cần sửa ánh xạ; 3/4 bệnh chưa nạp vào Neo4j; có ánh xạ confidence < 0,6
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã A09 (2 mã con). MedicalGraph: merge (gom về) — gom về: tiêu chảy (Y53.6), viêm dạ dày ruột (A02.0), tiêu chảy cấp (K90.1), tiêu chảy nhiễm trùng (A08.5)

### O00 — Chửa ngoài tử cung  _(shortlist: không)_
- **chapter_block:** Chương XV — Chửa, đẻ và sau đẻ (O00–O99) / O00–O08 Chửa kết thúc bằng sẩy thai
- **clinical_scope:** Chửa ngoài tử cung (O00.x)
- **inclusion_notes:** Nữ tuổi sinh đẻ: chậm kinh, đau bụng dưới một bên, ra huyết âm đạo bất thường
- **conditional_notes:** Xác nhận cần thử thai/siêu âm; mô tả thiếu thông tin kinh nguyệt → conditional
- **contradiction_notes:** Nam giới; đã cắt tử cung
- **confusable_codes:** N83;N70;K35
- **medicalgraph_coverage:** 2 bệnh sau sửa ánh xạ (2 như đang neo); 12 triệu chứng dương, 3 triệu chứng âm; 9 đoạn văn bản (nguồn tamanhhospital.vn/vinmec.com theo ASSETS_MANIFEST, không có URL cấp bản ghi); mức: tốt; khoảng trống: 1/2 bệnh chưa nạp vào Neo4j
- **taxonomy_mapping:** 4469/QĐ-BYT 2020: dùng nguyên mã O00 (5 mã con). MedicalGraph: same

---

## Còn thiếu để đạt tiêu chí "sổ mã 12–15 mã, 2–3 chương"

1. **Hội đồng chọn 12–15 mã cuối cùng** trong 15 mã shortlist đề xuất, kèm 4 quyết định mở:
   - Loại chương R (triệu chứng) và Z (lý do tiếp xúc) khỏi sổ mã hay không
   - Ngoại lệ **K30** (độ phủ MedicalGraph = 0, giữ vì lý do thiết kế ca đào tạo TR15) — giữ
     như ngoại lệ có ghi lý do, hay thay bằng K27
   - Giữ hay bỏ **N39** (bất đồng N30–N39 là bất đồng mức mã, không phải lâm sàng)
   - Quy tắc phân biệt N70 với **N73** (mã dễ nhầm hiện nằm ngoài 23 mã ứng viên)
2. **Bác sĩ duyệt nội dung lâm sàng** của từng mã trong sổ mã nháp — chưa mã nào được duyệt.
3. **Đối chiếu tên mã với văn bản 4469/QĐ-BYT gốc** — hiện lấy gián tiếp qua
   `ICD10_Reference.csv` của MedicalGraph. 3 mã bị gắn cờ: K60, K64, N10.
4. **29 đề xuất sửa ánh xạ MedicalGraph** cần người mã hoá/bác sĩ duyệt, tách phần trong
   phạm vi DART khỏi phần cần báo repo MedicalGraph.

**Kết luận: chưa thể nộp WP4 với tư cách "đã hoàn thành" — chỉ có thể nộp với tư cách "bản
chuẩn bị để hội đồng chọn", và phải nói rõ như vậy khi nộp.**
