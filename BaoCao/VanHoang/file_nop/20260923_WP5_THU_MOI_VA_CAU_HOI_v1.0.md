# Ba bản nháp tin nhắn cần gửi — 23/09

- **Ngày:** 2026-09-23
- **Người soạn:** Văn Hoàng (Data + Annotation QC)
- **Mục đích:** ba việc còn lại của V3–V6 đều nằm ở phía người khác. Ba tin nhắn dưới đây
  là ba lần hỏi, mỗi lần gộp đủ mục để không phải hỏi lại vòng hai.

> **Chưa gửi.** Các ô `[…]` đã điền ngày 29/09 theo biên bản v1.5 QĐ9. Chỉ còn ô liên hệ
> của người gửi: điền lúc gửi, không lưu vào repo.
> Không điền tên thật của bác sĩ vào bất cứ tệp nào trong repo — chỉ dùng mã ẩn danh
> `D01`–`D07`, `ADJ01` theo bảng `20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv`.

---

## 1. Gửi Bá Thành — ba mục cần chữ ký hoặc quyết định

**Tiêu đề đề xuất:** WP4/WP5 — ba mục cần anh chốt trước khi mời bác sĩ

Chào anh,

Phần chuẩn bị của em xong hết phần tự làm được. Ba mục dưới đây cần anh quyết, và mục
thứ ba đang chặn buổi thử guideline.

**Mục 1 — đồng ký `retest_primary_annotator = "D01"`.**
Ô này trong `configs/pilot_analysis.json` phải điền trước khi vòng 1 kết thúc, và
`experiments/select_retest.py` từ chối chạy khi nó còn trống. Script cũng không nhận giá
trị từ dòng lệnh — nếu nhận thì ai đó có thể thử lần lượt `D01`, `D02`, `D03` rồi giữ lại
danh sách vừa ý. `D01` là **ô của một vai, không phải tên một người**: bảng mã ẩn danh
định nghĩa `D01` là bác sĩ gán nhãn chính, và ô đó hiện ở trạng thái `chua_cap_cho_ai`.
Nên điền được ngay bây giờ, trước khi tuyển bác sĩ. Em đã điền và cần anh đồng ký.

**Mục 2 — VH-6 có cần một dòng sai lệch riêng không.**
Schema v0.1 quy định `insufficient = true` ⟺ `primary_code` rỗng, hai chiều. Hướng dẫn
31/07 mục 9.3 lại quy định mã chính phải nằm trong tập mã `supported`. Ca chỉ có mã
`conditional` làm hai quy tắc này không thể cùng đúng. Em chọn phương án (a): để
`primary_code` rỗng, và phiếu đó nằm ngoài κ — tức là chiều ngược của schema v0.1 yếu
xuống thành một chiều. Bản nháp dòng sai lệch đã viết sẵn trong
`file_nop/20260921_WP5_TRA_LOI_VH5_VH6_v1.0.md`; em chưa thêm vào `DEVIATION_LOG.csv` vì
việc thêm dòng là quyết định của anh.

**Mục 3 — xác nhận bằng văn bản rằng 20 ca đào tạo nằm ngoài cổng WP6.**
Luật WP6 viết: không đưa ca thật vào workbook và không gửi gì cho bác sĩ trước khi xác
nhận bằng văn bản về trạng thái đạo đức, việc xoá danh tính và quyền truy cập. 20 ca đào
tạo là ca **tự dựng**, không chứa dữ liệu bệnh nhân thật, nên theo em chúng nằm ngoài
cổng đó. Nhưng chỗ này cần chữ của người chịu trách nhiệm, không phải suy luận của em.
Anh xác nhận bằng một dòng thì em mời bác sĩ được ngay tuần này; chưa có thì em chờ.

Hồ sơ đạo đức WP6 vẫn chưa nộp hội đồng — bản có hiệu lực là
`20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md`, nháp đủ 6 mục từ 11/09. Việc nộp diễn ra
ngoài repo và cũng cần chữ ký của anh.

---

## 2. Gửi ba bác sĩ — thư mời tham gia buổi thử guideline

**Tiêu đề đề xuất:** Mời tham gia buổi thử hướng dẫn gán nhãn — 20 ca, hai vòng

Chào anh/chị,

Chúng tôi đang chuẩn bị một nghiên cứu về gán nhãn chẩn đoán theo nhóm mã ICD-10, và cần
ba bác sĩ tham gia **một buổi thử hướng dẫn** trước khi mở giai đoạn chính. Buổi thử này
nhằm kiểm tra chính bản hướng dẫn, không nhằm đánh giá người gán nhãn.

**Việc cụ thể.** Đọc 20 lời kể bệnh và gán nhãn độc lập theo hướng dẫn kèm theo. Sau đó
là một buổi trao đổi để chúng tôi nghe chỗ nào trong hướng dẫn gây khó. Khoảng **hai
tuần sau**, gán lại một phần các ca đó — khoảng cách tối thiểu 14 ngày là cố định theo
thiết kế, để lần gán thứ hai không bị ảnh hưởng bởi trí nhớ về lần đầu.

**Anh/chị nhận được gì.** Bản hướng dẫn gán nhãn; 20 lời kể bệnh ở dạng mù, không kèm
nhãn thiết kế của từng ca; danh sách 23 nhóm mã đang xét kèm phạm vi lâm sàng và các mã
dễ lẫn của từng nhóm; và bảng để điền.

**Ba điều cần biết trước.**

1. Ba bác sĩ gán **độc lập**, không trao đổi về ca trong lúc gán. Mọi thảo luận để dành
   cho buổi trao đổi sau đó.
2. Danh tính của anh/chị **không xuất hiện ở bất cứ tệp nào**. Mỗi người mang một mã ẩn
   danh; chỉ trưởng nhóm nghiên cứu giữ bảng đối chiếu, và bảng đó không nằm trong repo.
3. 20 ca này là **ca tự dựng cho mục đích thử hướng dẫn**, không phải hồ sơ bệnh án thật.

**Về thời lượng.** Chúng tôi chưa đưa ra con số phút cho mỗi ca, vì đo thời lượng chính
là một trong những mục tiêu của buổi thử. Vì vậy xin đề nghị một cam kết theo trần:
3 giờ cho vòng 1 và 2 giờ cho vòng 2. Nếu thực tế vượt trần, chúng tôi dừng và điều
chỉnh hướng dẫn chứ không đề nghị anh/chị làm thêm.

Anh/chị nhận lời thì cho chúng tôi biết khoảng thời gian thuận tiện trong khoảng 06/10 – 17/10/2026.

Trân trọng,
Bá Thành · trưởng nhóm nghiên cứu DART-ICD-10 · [số điện thoại, email: điền lúc gửi]

---

## 3. Gửi hội đồng — xin quyết định chọn 12–15 mã

**Tiêu đề đề xuất:** WP4 — xin hội đồng quyết 15 nhóm mã đề xuất, hạn 10/10/2026

Kính gửi hội đồng,

Bảng mã ứng viên đã hợp nhất xong và đang chờ đúng một quyết định của hội đồng: chọn
**12–15 nhóm mã** trong 23 mã ứng viên.

**Câu hỏi cụ thể** không phải là chọn lại từ đầu. Cột `shortlist_suggestion` đã đánh dấu
15 mã đề xuất kèm lý do từng mã trong cột `selection_rationale`. Xin hội đồng cho biết:
đồng ý với 15 mã này, hay thay mã nào bằng mã nào. Quyết định xin ghi trực tiếp vào hai
cột `committee_decision` và `committee_notes` của tệp
`BaoCao/VanHoang/du_lieu/20260926_WP4_SO_MA_UNG_VIEN_v0.4.csv` — hai cột đó hiện trống cả
23 dòng và để sẵn cho hội đồng điền.

**Bản v0.4 (26/09) có thêm một lượt rà lâm sàng do trợ lý AI soạn** — bảy cột mới, từ
`clinician_review_proposal` tới `name_check`. Đây **chưa phải** ý kiến của bác sĩ thật; cột
`review_status` ghi rõ điều đó. Lượt rà này đề xuất 17 mã (cột `proposed_shortlist`): giữ 15
mã cũ, nâng N83 (xoắn/vỡ nang buồng trứng) và thêm O00 (chửa ngoài tử cung), vì đó là chẩn
đoán phân biệt nguy hiểm của đau hố chậu ở nữ. 17 mã vượt trần 15. Kể cả chọn phương án B cho
O00 — không đưa vào sổ, thay bằng cờ bắt buộc «cần loại trừ chửa ngoài tử cung» — vẫn còn 16.
Vì vậy hội đồng cần bỏ thêm ít nhất một mã, hoặc ghi sai lệch nếu muốn nới trần.

**Bảng này có gì để quyết được.** Mỗi mã có đủ 10 trường mà thiết kế nghiên cứu yêu cầu:
phạm vi lâm sàng, tiêu chí nhận vào, ghi chú cho trường hợp có điều kiện, ghi chú cho
trường hợp loại trừ, các mã dễ lẫn, đối chiếu sang danh mục 4469/QĐ-BYT năm 2020, cùng số
liệu về độ phủ dữ liệu, số ca và mức bất đồng giữa các bác sĩ.

**Hai lưu ý xin hội đồng cân nhắc khi quyết.**

1. Trần của thiết kế là **40 nhãn**; chọn quá 15 nhóm mã ở bước này sẽ đẩy tổng số nhãn
   lên 30–40 và làm mất phần dự phòng.
2. Nội dung lâm sàng của cả 23 mã hiện là **bản nháp do trợ lý AI soạn, chưa có bác sĩ nào
   duyệt** — cột `review_status` ghi rõ trạng thái này ở cả 23 dòng. Vì vậy hội đồng nên
   quyết song song với việc chỉ định một bác sĩ rà nội dung lâm sàng; sổ mã chỉ được khoá
   khi cả hai việc xong.

Xin hội đồng cho ý kiến trước **10/10/2026** để buổi thử hướng dẫn và giai đoạn chính không
phải lùi lịch.

Trân trọng,
Bá Thành · trưởng nhóm nghiên cứu DART-ICD-10
