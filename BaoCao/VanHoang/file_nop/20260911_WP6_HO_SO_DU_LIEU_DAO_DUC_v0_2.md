# WP6 — Hồ sơ dữ liệu, đạo đức và quản trị thông tin · bản nháp v0.2

- **Ngày:** 2026-09-11 (v0.2 — tổ chức lại bố cục + tổng hợp ô còn thiếu từ bản v0.1 ngày 2026-09-10)
- **Người soạn:** trợ lý AI, theo yêu cầu của người dùng phiên này. **Chưa phải sản phẩm
  của Văn Hoàng**: Văn Hoàng rà, sửa, nhận trách nhiệm, rồi nâng lên v1.0. Nội dung lâm sàng/
  quy trình giữ nguyên như v0.1; v0.2 chỉ thêm phần tổng hợp trạng thái và người cần điền.
- **Nguồn ràng buộc:** hướng dẫn 31/07 §8 (WP6) và §16.1 · `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.6 V6
- **Trạng thái pháp lý:** 🔴 **chưa nộp hội đồng đạo đức, chưa có văn bản xác nhận nào.**
  Tài liệu này là hồ sơ để nộp, không phải bằng chứng đã được duyệt.

> 🔴 **CỔNG CHẶN (mục 8.2 hướng dẫn).** Không nhập ca thật vào workbook nghiên cứu và
> không gửi ca cho bác sĩ **trước khi** trạng thái đạo đức, khử định danh và quyền truy cập
> được xác nhận **bằng văn bản**. 20 ca đào tạo v0.1 là ca **tổng hợp** nên không bị cổng
> này chặn — nhưng vẫn phải được bác sĩ rà (mục 8.1, dòng «ca tổng hợp»).

Mọi chỗ `[…]` là thông tin nhóm phải điền; trợ lý không tự bịa.

---

## Trạng thái đạt điều kiện nộp

**CHƯA ĐỦ ĐIỀU KIỆN NỘP CHO HỘI ĐỒNG ĐẠO ĐỨC, và không thể trở nên đủ điều kiện chỉ bằng cách
trình bày lại.** Mình đã tổ chức lại bố cục, đánh số, làm rõ ai-làm-gì cho chuyên nghiệp hơn —
nhưng **không tự điền bất kỳ ô `[…]` nào bằng dữ liệu không có thật**, vì làm vậy sẽ khiến hồ sơ
trông "đủ" trong khi thực chất vẫn thiếu thông tin chỉ đơn vị/HĐĐĐ mới cung cấp được. Một hồ sơ
đạo đức có ô trống bị lấp bằng suy đoán còn nguy hiểm hơn một hồ sơ có ô trống được đánh dấu rõ.

Theo checklist ở mục 7 (giữ nguyên, không sửa): **7/9 mục đang ⛔, 2/9 mục 🔄 dở dang, 0/9 mục
✅.** Cổng WP6 (mục 8.2 hướng dẫn) vẫn đóng.

Việc có thể làm ngay trong phiên này: chuẩn hoá trình bày + tổng hợp chính xác danh sách các ô
còn thiếu kèm người cần điền (mục "Tổng hợp trước khi nộp" ở cuối tài liệu), để bạn/Bá Thành đi
thu thập đúng thông tin cần, thay vì phải tự dò lại từng mục.

---

## 1. Đề cương nghiên cứu và mục tiêu sử dụng dữ liệu

| Mục | Nội dung |
|---|---|
| Tên | DART-ICD — dự đoán tập có kiểm soát rủi ro, nhận biết bất đồng chuyên gia, trên cây phân loại kiểu ICD-10, cho chẩn đoán phân biệt từ mô tả triệu chứng tiếng Việt |
| Bản chất | Nghiên cứu **phương pháp và xây benchmark**. **Không** chẩn đoán, **không** thay bác sĩ, **không** mã hoá hồ sơ bệnh án |
| Dữ liệu cần | Mô tả triệu chứng dạng văn bản (không định danh) + nhãn độc lập của bác sĩ: `A_sup`, `A_cond`, `q_vote`, `q_sup`, cờ `INSUFFICIENT_INFORMATION`, thời gian gán |
| Dữ liệu **không** thu | Họ tên, ngày sinh, địa chỉ, số điện thoại, mã bệnh nhân, ảnh, kết quả xét nghiệm gắn danh tính, nhãn cũ hoặc gợi ý từ MedicalGraph (làm mù) |
| Quy mô | Đào tạo 20 ca (WP5) · pilot 100 ca × 3 bác sĩ + panel 5–7 người cho 30–40 ca mơ hồ + test–retest 20–30 ca (WP7) |
| Mục tiêu dùng | (1) đo mức bất đồng thực chất giữa bác sĩ; (2) quyết định go/no-go theo `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md`; (3) nếu GO: làm benchmark công bố |
| Đơn vị chủ trì / HĐĐĐ | `[tên đơn vị]` · `[Hội đồng đạo đức trong nghiên cứu y sinh học nộp hồ sơ]` |
| Cơ sở pháp lý cần đối chiếu | Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân; Luật Bảo vệ dữ liệu cá nhân 2025 (hiệu lực 01/01/2026); quy định hiện hành của Bộ Y tế về đạo đức nghiên cứu y sinh học. 🔴 **Trợ lý không xác nhận được văn bản nào đang áp dụng cho đơn vị — cần bộ phận pháp chế/HĐĐĐ xác nhận** |

### 1.1. Nguồn ca — phân loại theo mục 8.1

| Nguồn | Yêu cầu tối thiểu (mục 8.1) | Đề xuất cho DART |
|---|---|---|
| Bệnh án/hồ sơ thực | Khử định danh; phê duyệt đạo đức/miễn trừ; quyền truy cập; lưu vết | **Không dùng ở pilot** trừ khi có phê duyệt riêng. Chi phí thủ tục lớn nhất |
| Ca do bác sĩ biên soạn | Xác nhận không chứa định danh; ghi tác giả và nguồn chuyên môn | **Nguồn chính đề xuất cho pilot.** Ghi `author_id` ẩn danh và nguồn chuyên môn cho mỗi ca |
| Ca công khai | Kiểm tra giấy phép; trích dẫn; không sao chép vượt quyền | Chỉ dùng khi đã đọc điều khoản trang nguồn và lưu bằng chứng. Xem cảnh báo 1.2 |
| Ca tổng hợp | Gắn cờ synthetic; không chiếm ưu thế trong test chính; chuyên gia rà | 20 ca đào tạo v0.1 thuộc nhóm này (`is_synthetic = true`). **Không** dùng làm dữ liệu pilot chính |

### 1.2. ⚠️ Cảnh báo từ tiền lệ MedicalGraph

Tập độc lập 200 ca của MedicalGraph (`solieu_yte_new/tham_dinh_chuyen_gia/tap_doc_lap/PROTOCOL_tap_doc_lap.md`)
lấy **nguyên văn** câu hỏi người bệnh từ alobacsi.com (131), medlatec.vn (60), edoctor.io (9),
chỉ khử định danh. Protocol đó **không ghi** đã kiểm điều khoản sử dụng của các trang. Vì
vậy: **không tái sử dụng bộ đó cho pilot DART** trước khi có bằng chứng giấy phép. Muốn dùng
thì ghi deviation và lưu bản chụp điều khoản vào hồ sơ.

---

## 2. Data flow diagram

```mermaid
flowchart LR
    S["Nguồn ca<br/>(bác sĩ biên soạn / công khai có phép)"] --> D["Khử định danh<br/>+ quét PII"]
    D --> Q["QC ca theo tiêu chí nhận"]
    Q --> G{"CỔNG WP6<br/>văn bản đạo đức +<br/>khử định danh + phân quyền"}
    G -- chưa đủ --> X["DỪNG"]
    G -- đủ --> W["Workbook nghiên cứu<br/>(chỉ ca đã khử định danh)"]
    W --> A["Gán nhãn mù<br/>D01 · D02 · D03"]
    A --> V["validation_status<br/>sau mỗi batch 20–25 ca"]
    V --> J["Phân xử<br/>(giữ nguyên nhãn cá nhân)"]
    J --> L["Khoá pilot_v1.0<br/>+ data dictionary"]
    L --> P["Phân tích bằng script<br/>đã khoá trước (WP8)"]
    L --> R["Lưu trữ → xoá theo lịch"]
```

| Bước | Ai làm | Dữ liệu vào → ra | Kiểm soát |
|---|---|---|---|
| Khử định danh | Văn Hoàng (+ người cấp nguồn nếu là hồ sơ thật) | văn bản gốc → văn bản không định danh | Quét PII tự động (SĐT, email, URL, tên riêng) + đọc tay 100 % |
| QC ca | Văn Hoàng | → danh sách ca đạt tiêu chí | Tiêu chí viết và khoá **trước** khi chọn ca |
| Cổng WP6 | Bá Thành ký | — | Văn bản số `[…]` ngày `[…]` |
| Gán nhãn | D01–D03 | ca mù → nhãn cá nhân | Không thấy nhãn người khác, MedicalGraph, mô hình (H4) |
| validation_status | Văn Hoàng | nhãn → cờ lỗi | Mục 9.3; lỗi nhập > 5 %/batch → dừng, đào tạo lại. **Không sửa nội dung nhãn** |
| Phân xử | Người phân xử `[…]` | nhãn cá nhân → `A_sup_final`… | Nhãn cá nhân bất biến, phân xử ghi bảng riêng |
| Khoá | Bá Thành | → `pilot_v1.0` + SHA-256 vào `governance/MANIFEST.csv` | Sau khoá mọi sửa là tệp mới + deviation |
| Phân tích | Minh Hiền | → báo cáo pilot | Script chạy được trên dữ liệu giả trước (H3) |

---

## 3. Danh sách người được truy cập và nguyên tắc phân quyền

Nguyên tắc: **tối thiểu cần thiết**; bác sĩ không bao giờ thấy nhãn của nhau hay bản khoá;
không ai trong nhóm cầm dữ liệu gốc có định danh.

| Lớp dữ liệu | Trưởng nhóm | Data + QC | Statistics | Algorithm | Bác sĩ D01–D03 | Panel mở rộng | Người phân xử |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Dữ liệu gốc có định danh (nếu có) | — | — | — | — | — | — | — |
| Ca đã khử định danh (bản mù) | R | R/W | R | — ¹ | R | R (ca được giao) | R |
| Bản khoá thiết kế / manifest nguồn (`*_RESEARCHER_ONLY_*`) | R | R/W | — ² | — | — | — | — |
| Nhãn cá nhân thô (bất biến) | R | R | R sau khoá batch | — ¹ | W (của mình) | W (của mình) | R |
| Bảng phân xử | R | R | R sau khoá | — ¹ | — | — | W |
| Bảng ánh xạ ID bác sĩ ↔ danh tính | R/W | R | — | — | — | — | — |

¹ Algorithm chỉ nhận `pilot_v1.0` **sau khi khoá** — mục 11.2: test chỉ mở sau khi protocol,
code và analysis plan đã khoá. ² Statistics không cần biết nguồn từng ca để tính agreement.

Danh sách người cụ thể: `[điền tên, vai trò, ngày cấp quyền, ngày thu hồi]`.

---

## 4. Cam kết bảo mật của người gán nhãn — mẫu

> Tôi, `[họ tên]`, tham gia gán nhãn nghiên cứu DART-ICD với mã ẩn danh `[D0x]`, cam kết:
>
> 1. Chỉ dùng tài liệu được giao cho mục đích gán nhãn nghiên cứu này.
> 2. Không sao chép, chụp, chia sẻ ca bệnh hay nhãn của tôi ra ngoài kênh nhóm nghiên cứu chỉ định.
> 3. Không tìm cách xác định danh tính người được mô tả trong ca; nếu nhận ra dấu hiệu định
>    danh còn sót, dừng lại và báo ngay cho `[người phụ trách data]` (Văn Hoàng, Data + Annotation QC, theo phân công repo — điền sẵn vì đây là vai trò đã xác định, không phải suy đoán).
> 4. Gán nhãn **độc lập**: không trao đổi với bác sĩ khác về ca cho đến buổi debrief.
> 5. Hiểu rằng nhiệm vụ **không phải** chẩn đoán xác định hay mã hoá hồ sơ bệnh án.
> 6. Xoá các bản sao cục bộ khi kết thúc đợt gán, theo hướng dẫn của nhóm.
>
> Ngày `[…]` · Chữ ký `[…]`

---

## 5. Data retention và quy trình xoá

| Dữ liệu | Giữ đến | Xoá thế nào | Ai ghi biên bản |
|---|---|---|---|
| Dữ liệu gốc có định danh | Không đưa vào kho nghiên cứu | — | — |
| Ca khử định danh + nhãn thô + phân xử | `[N]` năm sau công bố, theo quy định đơn vị/HĐĐĐ | Xoá khỏi mọi bản sao; giữ hash trong `MANIFEST.csv` làm bằng chứng tồn tại | Trưởng nhóm |
| Bảng ánh xạ ID ↔ danh tính | Đến khi hết nghĩa vụ liên hệ (thanh toán, trích dẫn) — `[ngày]` | Xoá, ghi ngày xoá | Trưởng nhóm |
| Bản sao cục bộ của bác sĩ | Kết thúc đợt gán | Bác sĩ tự xoá, xác nhận bằng văn bản | Data + QC |
| Workbook trung gian, log QC | Cùng thời hạn với nhãn thô | Như trên | Data + QC |

🔴 **Không đưa ca thật vào git.** Repo này đang theo dõi `BaoCao/` — dữ liệu pilot thật phải
nằm ở kho có kiểm soát truy cập `[vị trí]`; repo chỉ giữ hash và script.

---

## 6. Kế hoạch công bố: trường nào chia sẻ được

| Trường | Chia sẻ công khai | Ghi chú |
|---|---|---|
| `case_id` | Có | ID nghiên cứu, không suy ra được nguồn |
| Lời kể ca (`narrative`) | **Tuỳ nguồn** | Bác sĩ biên soạn: có, nếu tác giả đồng ý. Ca công khai: chỉ khi giấy phép cho phép. Hồ sơ thật: **không** |
| `source_channel` (loại nguồn) | Có, dạng nhóm | Cần cho phân hoạch ID/OOD |
| `A_sup`, `A_cond`, `q_vote`, `q_sup`, cờ insufficient | Có | Đây là đóng góp benchmark |
| Nhãn từng bác sĩ | Có, với ID ẩn danh | Cần để người khác tái lập agreement |
| Danh tính bác sĩ | **Không** | Chỉ ghi tên trong lời cảm ơn nếu họ đồng ý |
| Ngày gán | Chỉ độ lệch ngày | Đủ cho kiểm tra khoảng test–retest |
| `time_spent_sec` | Thống kê gộp | |
| `notes` tự do | **Không** | Có thể chứa chi tiết nhạy cảm |
| Phân loại nguyên nhân debrief | Có | |
| Bản khoá thiết kế 20 ca đào tạo | Có, trong supplement | Là tài liệu đào tạo, không phải nhãn vàng |

---

## 7. Checklist trước khi mở pilot (mục 16.1 hướng dẫn) — trạng thái 2026-09-10

| Mục | Trạng thái |
|---|---|
| Sổ mã đã khoá và có version | ⛔ Mới có bản nháp `20260910_WP4_CODEBOOK_DRAFT_v0.1.csv`; hội đồng chưa chọn 12–15 mã |
| 20 ca đào tạo đã được thử | ⛔ Mới có bản nháp tổng hợp; chưa bác sĩ nào rà hay gán |
| Protocol đã sửa sau debrief | ⛔ Chưa có debrief. **Annotation protocol v1.1 và workbook v1.1 không tìm thấy trên đĩa** — xem báo cáo |
| Workbook không có lỗi validation | ⛔ Workbook chưa tìm thấy |
| Danh sách bác sĩ và mã ID | ⛔ Chưa có |
| Phê duyệt dữ liệu/đạo đức | ⛔ Chưa nộp |
| 100 ca đã khử định danh và QC | ⛔ Chưa có nguồn ca |
| Kế hoạch test–retest và panel mở rộng định trước | 🔄 Có trong go/no-go v1.0; còn mâu thuẫn khoảng cách ≥ 7 ngày so với ≥ 2 tuần của hướng dẫn |
| Analysis plan khoá trước khi xem dữ liệu | 🔄 SAP v0.1 của Minh Hiền, chưa khoá |

---

## Tổng hợp trước khi nộp — mọi ô còn thiếu và người cần điền

Danh sách dưới đây liệt kê **đúng** các ô `[…]` còn trống trong tài liệu (không tính nhãn trong
sơ đồ mermaid ở mục 2, đó là tên bước quy trình, không phải ô cần điền), suy ra người phụ trách
từ chính vai trò đã ghi trong bảng phân quyền (mục 3) và bảng data flow (mục 2) của tài liệu này:

| Vị trí trong tài liệu | Ô còn trống | Người cần điền (suy từ vai trò đã ghi trong chính tài liệu) |
|---|---|---|
| Mục 1, bảng đề cương | Tên đơn vị chủ trì | Bá Thành / đơn vị chủ trì |
| Mục 1, bảng đề cương | Tên Hội đồng đạo đức nộp hồ sơ | Bá Thành / đơn vị chủ trì |
| Mục 2, bảng data flow, dòng "Cổng WP6" | Số văn bản và ngày ký cổng WP6 | Bá Thành (người ký cổng theo bảng) |
| Mục 2, bảng data flow, dòng "Phân xử" | Tên người phân xử | Chưa xác định trong tài liệu — cần nhóm chỉ định |
| Mục 3 | Danh sách người cụ thể (tên, vai trò, ngày cấp/thu hồi quyền) | Trưởng nhóm (Bá Thành, có quyền R/W ở hầu hết lớp dữ liệu theo bảng) |
| Mục 4, mẫu cam kết | Họ tên, mã ẩn danh D0x, ngày, chữ ký | Từng bác sĩ D01–D03 tự điền khi ký, không phải nhóm điền trước |
| Mục 5 | Số năm lưu trữ (N) sau công bố | Đơn vị/HĐĐĐ quy định — chưa có trong tài liệu gốc |
| Mục 5 | Ngày hết nghĩa vụ liên hệ (xoá bảng ánh xạ ID↔danh tính) | Trưởng nhóm, phụ thuộc lịch thanh toán/trích dẫn thực tế |
| Mục 5 | Vị trí kho lưu trữ có kiểm soát truy cập cho dữ liệu pilot thật | Trưởng nhóm / đơn vị hạ tầng — chưa chọn |

**Mình đã tự điền một ô duy nhất** (mục 4, "người phụ trách data" trong quy trình báo cáo dấu
hiệu định danh còn sót) bằng Văn Hoàng — vì đây là vai trò Data + Annotation QC đã xác định sẵn
trong phân công repo (README), không phải dữ liệu suy đoán. Tất cả ô còn lại giữ nguyên `[…]`.

## Việc cần làm để cổng WP6 mở

1. Bá Thành/đơn vị chủ trì cung cấp: tên đơn vị, tên HĐĐĐ, số văn bản cổng, thời hạn lưu trữ (N),
   vị trí kho lưu trữ có kiểm soát.
2. Nhóm chỉ định người phân xử và điền danh sách người truy cập đầy đủ (mục 3).
3. Nộp hồ sơ đã điền đủ cho hội đồng đạo đức.
4. **Nhận xác nhận bằng văn bản** — đây là điều kiện thực sự mở cổng WP6, không phải việc nộp hồ
   sơ hay việc tài liệu "trông đầy đủ".
5. Cho tới lúc đó: tiếp tục chỉ dùng 20 ca tổng hợp (WP5) đã được gắn cờ `is_synthetic = true`,
   không đưa bất kỳ ca thật nào vào workbook.
