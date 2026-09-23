# WP5 — 20 ca đào tạo + thử guideline với 3 bác sĩ

Ngày: 10/09/2026. Người phụ trách: Văn Hoàng (Data + Annotation QC); soạn hỗ trợ bởi trợ lý, dữ liệu lấy nguyên từ `du_lieu/20260910_WP5_*.csv`.

**Tiêu chí nhiệm vụ:** 20 ca đào tạo **+** thử guideline với 3 bác sĩ (hai vế, không phải một trong hai).

**Trạng thái đạt tiêu chí: CHƯA ĐẠT — mới xong một nửa.** 20 ca đã soạn xong, đúng phân bổ bảng 7.1, đã qua kiểm định dạng (15 PASS · 0 FAIL). Nhưng **"thử guideline với 3 bác sĩ" hoàn toàn chưa làm được** — không phải làm dở, mà chưa có công cụ để bắt đầu (xem mục 2). Cả 20/20 ca vẫn ở trạng thái `chưa duyệt`.

---

## 1. 20 ca đào tạo

Bản mù (gửi bác sĩ, không lộ nhãn thiết kế) và bản khoá (RESEARCHER ONLY, có đáp án thiết kế — **không được gửi bác sĩ**, sẽ hỏng việc làm mù). Nguồn: `du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv`, `du_lieu/20260910_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.1.csv`. Script kiểm: `du_lieu/20260910_WP4_WP5_verify_v0.1.py` (15 PASS · 0 FAIL).

| Ca | Loại ca | Supported | Conditional | Contradicted | Phủ định | Đời thường | Duyệt lâm sàng | Lời kể |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TR01 | two_supported | N30;N10 | — | — | false | true | chưa duyệt | Em nữ, 31 tuổi. Ba ngày nay em tiểu buốt, tiểu rắt. Từ hôm qua em thấy ớn lạnh, đo nhiệt độ 38 độ, âm ỉ đau ở vùng lưng bên phải, hơi buồn nôn. Em chưa đi khám. |
| TR02 | one_supported | K21 | — | — | true | true | chưa duyệt | Mấy tháng nay cứ ăn xong nằm xuống là tôi bị ợ chua, nóng rát từ ngực lên tận cổ, có hôm trớ cả nước chua lên miệng. Đêm hay ho khan, sáng dậy khàn tiếng. Tôi không đau bụng dưới, đi ngoài bình thường. |
| TR03 | has_conditional | K35 | N70 | — | false | false | chưa duyệt | Em nữ 20 tuổi. Từ sáng em đau bụng dưới bên phải, đau tăng dần, đi lại thấy nhói, người hơi sốt, chán ăn. |
| TR04 | insufficient | — | — | — | true | true | chưa duyệt | Con tôi 5 tuổi, hôm nay kêu đau bụng mấy lần, hỏi đau chỗ nào thì cháu chỉ lung tung, vẫn chơi được, chưa thấy sốt hay nôn. |
| TR05 | two_supported | K80;K85 | — | — | false | true | chưa duyệt | Tôi 52 tuổi, trước đây đi siêu âm có nói túi mật có sỏi nhưng chưa mổ. Tối qua sau khi ăn cỗ nhiều đồ béo thì đau dữ dội vùng trên rốn lệch sang phải, đau xuyên ra sau lưng, nôn rất nhiều, phải nằm cong người mới đỡ. Sáng nay vẫn còn đau. |
| TR06 | has_contradicted | N70 | — | K35 | false | true | chưa duyệt | Em 28 tuổi, nữ, cách đây 5 năm đã mổ ruột thừa. Tuần này em đau âm ỉ bụng dưới cả hai bên, lệch phải nhiều hơn, sốt nhẹ về chiều, khí hư vàng có mùi hôi, đau khi quan hệ. |
| TR07 | one_supported | N30 | — | — | true | true | chưa duyệt | Chào bác sĩ, em là nữ 26 tuổi. Hai hôm nay em đi tiểu buốt, rát lắm, cứ mắc tiểu liên tục mà mỗi lần đi chỉ ra một chút. Bụng dưới tức tức. Nước tiểu hơi đục. Em không sốt, không đau lưng, cũng không ra khí hư gì lạ. |
| TR08 | has_contradicted | K35 | — | N70 | false | true | chưa duyệt | Tôi nữ, 55 tuổi, cách đây 4 năm đã mổ cắt bỏ tử cung và cả hai buồng trứng. Từ tối qua tôi đau quanh rốn rồi chuyển xuống bụng dưới bên phải, đau liên tục, đi lại thấy nhói, sốt 38 độ, buồn nôn, không muốn ăn. |
| TR09 | has_conditional | N30 | N10 | — | true | true | chưa duyệt | Chị 45 tuổi, mấy hôm nay đi tiểu buốt, tiểu nhiều lần, nước tiểu có mùi khai nồng. Hôm nay chị thấy người gai gai lạnh nhưng chưa đo nhiệt độ, lưng thì không đau. |
| TR10 | one_supported | A09 | — | — | true | true | chưa duyệt | Trưa hôm qua cả phòng tôi ăn bún ở quán gần công ty, đến tối thì tôi đau quặn bụng, đi ngoài phân toàn nước 7–8 lần, nôn 2 lần, người sốt nhẹ, mệt lả. Hai đồng nghiệp ăn cùng cũng bị y như vậy. Phân không có máu. |
| TR11 | two_supported | K35;N70 | — | — | true | true | chưa duyệt | Em nữ 24 tuổi, đã lập gia đình. Từ hôm qua em đau bụng dưới lệch bên phải, đau liên tục, sốt 38,5 độ. Mấy ngày nay khí hư ra nhiều, có mùi hôi, lúc quan hệ thấy đau. Em không chậm kinh, kỳ kinh vừa rồi đúng ngày. |
| TR12 | insufficient | — | — | — | false | true | chưa duyệt | Dạo này tôi hay mệt, thỉnh thoảng đau bụng lâm râm, ăn uống không ngon miệng. Tôi nên khám gì ạ? |
| TR13 | one_supported | K35 | — | — | false | true | chưa duyệt | Tối qua tôi thấy đau lâm râm quanh rốn, sáng nay cơn đau chuyển hẳn xuống bụng dưới bên phải, đau liên tục, đi lại hay ho là đau nhói. Tôi buồn nôn, nôn một lần, không muốn ăn gì, người hâm hấp sốt. Tôi là nam, 22 tuổi. |
| TR14 | has_contradicted | K29 | — | K81 | true | false | chưa duyệt | Tôi đã mổ cắt túi mật được 3 năm. Gần đây tôi hay bị đau rát vùng trên rốn, buồn nôn, đầy hơi sau ăn, nhất là mấy hôm uống thuốc giảm đau xương khớp. Tôi không sốt, da không vàng. |
| TR15 | two_supported | K29;K30 | — | — | true | true | chưa duyệt | Khoảng nửa năm nay tôi hay bị đầy bụng, ăn một chút đã thấy no, chỗ mỏ ác lúc nào cũng khó chịu, thỉnh thoảng nóng rát, nhất là sau khi uống cà phê hoặc ăn cay. Tôi không sụt cân, không đi ngoài phân đen, không nôn ra máu. Tôi chưa nội soi lần nào. |
| TR16 | has_conditional | K29 | K85 | — | true | true | chưa duyệt | Tối qua tôi đi nhậu về, sáng nay đau âm ỉ vùng trên rốn, cồn cào, buồn nôn nhưng không nôn, thỉnh thoảng thấy đau lan nhẹ ra sau lưng. Tôi vẫn ăn được cháo. Trước giờ thỉnh thoảng uống rượu xong tôi cũng hay đau như vậy. |
| TR17 | insufficient | — | — | — | false | true | chưa duyệt | Tôi bị đau lưng mấy tuần nay, ngồi lâu là đau, không biết có phải bị bệnh thận không. Đi tiểu vẫn bình thường. |
| TR18 | one_supported | N20 | — | — | true | true | chưa duyệt | Chiều nay tôi đột ngột đau quặn ở hông lưng bên trái, đau từng cơn dữ dội lan xuống bụng dưới và bẹn, đau đến mức không nằm yên được, vã mồ hôi. Đi tiểu thấy nước tiểu hồng hồng. Tôi không sốt. |
| TR19 | has_conditional | K80 | K81 | — | true | false | chưa duyệt | Tôi 40 tuổi, nữ. Mấy tháng nay cứ sau bữa ăn nhiều dầu mỡ là đau quặn ở dưới sườn phải, đau lan lên vai phải, kéo dài chừng 1–2 tiếng rồi tự hết. Tôi không sốt, không vàng da, lúc hết cơn thì bình thường. |
| TR20 | two_supported | K58;K59 | — | — | true | true | chưa duyệt | Hơn một năm nay tôi hay bị táo bón, 3–4 ngày mới đi cầu một lần, phân cứng. Kèm theo đó bụng hay đau quặn, căng chướng, đi cầu xong thì đỡ đau hẳn. Có đợt lại đi phân lỏng vài ngày rồi lại táo. Tôi không sụt cân, không thấy máu trong phân. |

Phân bổ đúng bảng 7.1: {'two_supported': 5, 'one_supported': 5, 'has_conditional': 4, 'insufficient': 3, 'has_contradicted': 3}. Phủ định 12/20 ca. Đời thường 17/20 ca. **20/20 ca chưa duyệt lâm sàng.**

Ca cần chú ý: **TR15** (K29;K30 cùng supported — bất đồng lâm sàng thực chất được thiết kế sẵn, liên quan ngoại lệ K30 ở WP4). **TR17** (chẩn đoán khả dĩ nằm ngoài 23 mã — câu hỏi VH-5 chưa chốt, xem mục 3).

## 2. Thử guideline với 3 bác sĩ

**Không có dữ liệu — chưa làm được, chặn thật.** `governance/ARTIFACT_STATUS.csv` ghi workbook `DART_ICD_Pilot_Workbook_v1.1.xlsx` và annotation protocol v1.1 là `complete`, nhưng quét repo/ổ đĩa ngày 10/09/2026 không tìm thấy tệp nào. Không có công cụ gán nhãn thì không thể hẹn 3 bác sĩ gán 20 ca ở bản mù.

Cần một trong hai, thuộc thẩm quyền ngoài Data + Annotation QC:
1. Bá Thành / nhóm quản lý tài liệu 31/07 tìm lại workbook và protocol v1.1, hoặc
2. Chính thức chốt dùng schema 4 bảng của Minh Hiền làm data dictionary cho workbook v1.2.

## 3. Hai câu hỏi mở chưa chốt (ảnh hưởng trực tiếp tới bước thử với bác sĩ)

**VH-3 — debrief gán 1 hay nhiều nguyên nhân bất đồng?** Tài liệu gốc không nói. Đề xuất: đúng một nguyên nhân chính (lỗi guideline · lỗi taxonomy · bất đồng lâm sàng thực chất) + `cause_secondary` mô tả. Phải chốt trước buổi debrief đầu tiên.

**VH-5 — ca có chẩn đoán khả dĩ nằm ngoài sổ mã gán gì?** Minh hoạ ở TR17 (đau lưng cơ học, tiểu bình thường). Protocol hiện chỉ có SUPPORTED · CONDITIONAL · CONTRADICTED · INSUFFICIENT_INFORMATION. Nếu bác sĩ dồn loại ca này vào INSUFFICIENT thì tỷ lệ insufficient bị thổi phồng, có thể kích hoạt sai tiêu chí go/no-go G6 (>10%). Đề xuất: thêm cờ `OUT_OF_CODEBOOK` riêng (không tính vào M03), hoặc loại ca dạng này khỏi bước chọn ca. Cần chốt trước khi thử guideline với bác sĩ.

---

## Còn thiếu để đạt tiêu chí "20 ca + thử guideline với 3 bác sĩ"

1. Tìm lại workbook/protocol v1.1, hoặc chốt dùng schema Minh Hiền thay thế.
2. Chốt VH-3 và VH-5 trước buổi debrief/thử đầu tiên.
3. Hẹn 3 bác sĩ, chạy thử guideline trên 20 ca bản mù — **chưa bắt đầu được bước nào ở mục này.**
4. Bác sĩ duyệt lâm sàng cho từng ca (hiện 0/20 đã duyệt).

**Kết luận: chưa thể nộp WP5 với tư cách "đã hoàn thành" — phần thử với 3 bác sĩ là điều kiện tiêu chí ghi rõ, và phần đó bằng 0%, không phải một phần.**