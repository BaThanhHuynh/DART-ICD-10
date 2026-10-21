# WP6 — Hồ sơ dữ liệu, đạo đức và quản trị thông tin · bản nháp v0.6

- **Ngày:** 2026-10-21 (v0.6 — **đính chính**: tới 21/10 chưa có Hội đồng đạo đức nào nhận hồ sơ, chưa có
  Giấy chứng nhận. Dòng «Hội đồng đạo đức đã xác nhận» ở v0.4, v0.5 là sai; Bá Thành đính chính 21/10 (biên bản
  v1.9). Đơn vị của nhóm không có HĐĐĐ phù hợp lĩnh vực; thầy hướng dẫn sẽ trao đổi với HĐĐĐ cấp cơ sở của tổ
  chức khác (Thông tư 43/2024/TT-BYT Điều 4 khoản 4). Sửa: mục 1 hai dòng «Đơn vị chủ trì / HĐĐĐ» và «Cơ sở
  pháp lý», mục 2 dòng «Cổng WP6», mục 7 dòng «Phê duyệt», bảng tổng hợp, «Việc cần làm». Thay v0.5 (giữ
  nguyên), các mục khác giữ nguyên. v0.5 — mục 7, hai dòng «Sổ mã đã khoá» và «Protocol đã sửa sau debrief» theo sổ mã
  `WP4_CODEBOOK_v1.1` (DEV-045), bộ pilot DEV-047 và đáp án v0.5 (DEV-048); thay v0.4 (giữ nguyên), các mục khác
  giữ nguyên. v0.4 — `ADJ01` nhận lời 16/10, mã đã cấp (DEV-041); kênh gửi nhận theo thư `ADJ01`
  v1.0 Q4. Bá Thành báo 16/10: Hội đồng đạo đức đã xác nhận (**sai — đính chính ở v0.6**). Văn bản (số, ngày) chưa vào repo, nên dòng
  «Cổng WP6» mục 2 còn trống và cổng chưa ghi là mở. Bốn thông tin đơn vị vẫn trống. v0.3 — điền mục 2 dòng «Phân xử» và mục 3 danh sách người truy cập theo biên bản
  v1.5 QĐ12–14 ngày 29/09; cập nhật checklist mục 7 và bảng tổng hợp tới 16/10. Các mục khác giữ nguyên
  v0.2 ngày 2026-09-10. Trợ lý soạn, **chờ Văn Hoàng rà**)
- **Người soạn:** trợ lý soạn, chưa bác sĩ nào duyệt, theo yêu cầu của người dùng phiên này. **
  của Văn Hoàng**: Văn Hoàng rà, sửa, nhận trách nhiệm, rồi nâng lên v1.0. Nội dung lâm sàng/
  quy trình giữ nguyên như v0.1; v0.2 chỉ thêm phần tổng hợp trạng thái và người cần điền.
- **Nguồn ràng buộc:** hướng dẫn 31/07 §8 (WP6) và §16.1 · `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.6 V6
  Tài liệu này là hồ sơ để nộp, không phải bằng chứng đã được duyệt.

  **CỔNG CHẶN (mục 8.2 hướng dẫn).** Không nhập ca thật vào workbook nghiên cứu và
> không gửi ca cho bác sĩ **trước khi** trạng thái đạo đức, khử định danh và quyền truy cập
> được xác nhận **bằng văn bản**. 20 ca đào tạo v0.1 là ca **tổng hợp** nên không bị cổng
> này chặn — nhưng vẫn phải được bác sĩ rà (mục 8.1, dòng «ca tổng hợp»).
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
| Đơn vị chủ trì / HĐĐĐ | `[tên đơn vị]` · `[Hội đồng đạo đức trong nghiên cứu y sinh học cấp cơ sở – tên tổ chức]`. 21/10: **chưa có HĐĐĐ nhận hồ sơ.** Đơn vị không có HĐĐĐ phù hợp lĩnh vực, nên thẩm định do HĐĐĐ cấp cơ sở phù hợp lĩnh vực của tổ chức khác thực hiện (Thông tư 43/2024/TT-BYT Điều 4 khoản 4); thầy hướng dẫn trao đổi, thư `BaoCao/BaThanh/file_nop/20261021_WP6_THU_GUI_THAY_HDDD_v1.0.md`. Tên ghi đúng như in trên Giấy chứng nhận |
| Cơ sở pháp lý cần đối chiếu | Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân; Luật Bảo vệ dữ liệu cá nhân 2025 (hiệu lực 01/01/2026); Thông tư 43/2024/TT-BYT về HĐĐĐ trong nghiên cứu y sinh học (hiệu lực 01/02/2025, thay Thông tư 4/2020/TT-BYT): Điều 4 khoản 4 (tổ chức không có HĐĐĐ cấp cơ sở), Điều 16 khoản 6 (thẩm định rút gọn chỉ cho nghiên cứu nguy cơ tối thiểu — rút gọn, không miễn), Điều 17 (mỗi HĐĐĐ ban hành hướng dẫn nộp hồ sơ), Điều 19 (Giấy chứng nhận chấp thuận đề cương, Chủ tịch hội đồng ký), Điều 21 (lưu trữ hồ sơ, không quy định số năm); Thông tư 33/2025/TT-BYT về thời hạn lưu trữ hồ sơ ngành y tế (hiệu lực 01/07/2025, thay Thông tư 53/2017/TT-BYT).  **Trợ lý tra trên web 21/10, chưa đọc được phụ lục Thông tư 33/2025; văn bản nào áp dụng cho nghiên cứu này do HĐĐĐ nhận hồ sơ hoặc bộ phận pháp chế xác nhận** |

### 1.1. Nguồn ca — phân loại theo mục 8.1

| Nguồn | Yêu cầu tối thiểu (mục 8.1) | Đề xuất cho DART |
|---|---|---|
| Bệnh án/hồ sơ thực | Khử định danh; phê duyệt đạo đức/miễn trừ; quyền truy cập; lưu vết | **Không dùng ở pilot** trừ khi có phê duyệt riêng. Chi phí thủ tục lớn nhất |
| Ca do bác sĩ biên soạn | Xác nhận không chứa định danh; ghi tác giả và nguồn chuyên môn | **Nguồn chính đề xuất cho pilot.** Ghi `author_id` ẩn danh và nguồn chuyên môn cho mỗi ca |
| Ca công khai | Kiểm tra giấy phép; trích dẫn; không sao chép vượt quyền | Chỉ dùng khi đã đọc điều khoản trang nguồn và lưu bằng chứng. Xem cảnh báo 1.2 |
| Ca tổng hợp | Gắn cờ synthetic; không chiếm ưu thế trong test chính; chuyên gia rà | 20 ca đào tạo v0.1 thuộc nhóm này (`is_synthetic = true`). **Không** dùng làm dữ liệu pilot chính |

### 1.2.  Cảnh báo từ tiền lệ MedicalGraph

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
| Cổng WP6 | Bá Thành ký | — | Văn bản số `[…]` ngày `[…]` — 21/10: chưa có, chưa HĐĐĐ nào nhận hồ sơ |
| Gán nhãn | D01–D03 | ca mù → nhãn cá nhân | Không thấy nhãn người khác, MedicalGraph, mô hình (H4) |
| validation_status | Văn Hoàng | nhãn → cờ lỗi | Mục 9.3; lỗi nhập > 5 %/batch → dừng, đào tạo lại. **Không sửa nội dung nhãn** |
| Phân xử | `ADJ01` — bác sĩ độc lập thứ tư, ngoài D01–D03 và ngoài nhóm (QĐ13); nhận lời 2026-10-16, chưa ký cam kết | nhãn cá nhân → `A_sup_final`… | Nhãn cá nhân bất biến, phân xử ghi bảng riêng |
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

Danh sách người cụ thể — biên bản v1.5 QĐ14 (29/09):

| Người | Vai trong bảng phân quyền | Cấp quyền | Thu hồi |
|---|---|---|---|
| Bá Thành | Trưởng nhóm | Ngày cổng WP6 mở | Khi nộp bài (WP11) hoặc khi rời nhóm |
| Văn Hoàng | Data + QC | Ngày cổng WP6 mở | Như trên |
| Minh Hiền | Statistics | Ngày cổng WP6 mở | Như trên |
| Trí Tâm | Algorithm — chỉ nhận `pilot_v1.0` sau khi khoá | Ngày khoá `pilot_v1.0` | Như trên |
| D01–D03, `ADJ01` | Bác sĩ, người phân xử | Ngày ký cam kết mục 4 | Khi xong vòng của mình |

Bảng ánh xạ ID bác sĩ ↔ danh tính: Bá Thành giữ (đọc và ghi), Văn Hoàng chỉ đọc, bảng nằm ngoài repo
(QĐ12). Mã D01–D03 đã cấp ngày 14/10 (`ma_an_danh.csv`, DEV-027). `ADJ01` cấp 2026-10-16 khi bác sĩ nhận lời (DEV-041).
Kênh gửi nhận: thư mục chia sẻ cấp quyền theo từng người, đúng bảng quyền trên (Bá Thành chọn 16/10).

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

 **Không đưa ca thật vào git.** Repo này đang theo dõi `BaoCao/` — dữ liệu pilot thật phải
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

## 7. Checklist trước khi mở pilot (mục 16.1 hướng dẫn) — trạng thái 2026-10-21

| Mục | Trạng thái |
|---|---|
| Sổ mã đã khoá và có version | ✅ `WP4_CODEBOOK_v1.0` khoá 16/10: 15 mã hội đồng chọn (DEV-032, DEV-033). Bản dùng hiện hành `WP4_CODEBOOK_v1.1`: N70, N83 thêm vế cắt hai buồng trứng theo D02, D03, hội đồng WP4 duyệt chữ mới 16/10 (DEV-045). Sổ mã bác sĩ v1.5 chép từng ô của v1.1 |
| 20 ca đào tạo đã được thử | ✅ Vòng 1 D01–D03 ngày 14/10; gán lại 7 ca sau buổi trao đổi ngày 15/10 (DEV-030) |
| Protocol đã sửa sau debrief | ✅ Buổi trao đổi 15/10; hướng dẫn v1.5, phiếu v1.3, sổ mã bác sĩ v1.3 khoá 16/10 (DEV-031). Dựng lại theo 15 mã: hướng dẫn v1.7, phiếu v1.5, thư v1.6 khoá 16/10 (DEV-047; Văn Hoàng duyệt câu chữ). Đáp án 5a–5c: 5a sửa đáp án (v0.5, DEV-048), 5b sửa sổ mã (DEV-045, DEV-046), 5c không đổi. Protocol và workbook v1.1 vẫn không có trên đĩa (DEV-016) |
| Workbook không có lỗi validation | ✅ `workbook_check` v1.2 đạt 0 vi phạm ở vòng 1 và ở lần gán lại |
| Danh sách bác sĩ và mã ID | 🟡 D01–D03 cấp 14/10 (DEV-027); `ADJ01` cấp 16/10, nhận lời, chưa ký cam kết (DEV-041) |
| Phê duyệt dữ liệu/đạo đức | ❌ Chưa nộp. 21/10: chưa có HĐĐĐ nhận hồ sơ; thầy hướng dẫn trao đổi (biên bản v1.9). Còn các ô ở bảng tổng hợp dưới |
| 100 ca đã khử định danh và QC | ❌ Chưa có nguồn ca |
| Kế hoạch test–retest và panel mở rộng định trước | ✅ Khoảng cách ≥ 14 ngày đã khoá (DEV-011, SAP v1.0 M13); danh sách sinh bằng `experiments/select_retest.py`. Panel mở rộng: biên bản v1.5 QĐ7 |
| Analysis plan khoá trước khi xem dữ liệu | ✅ SAP v1.0 và go/no-go v1.0 đã khoá |

---

## Tổng hợp trước khi nộp — mọi ô còn thiếu và người cần điền

Cập nhật 21/10. Các ô `[…]` còn trống (không tính nhãn trong sơ đồ mermaid ở mục 2):

| Vị trí trong tài liệu | Ô còn trống | Người cần điền |
|---|---|---|
| Mục 1, bảng đề cương | Tên đơn vị chủ trì | Bá Thành / đơn vị chủ trì |
| Mục 1, bảng đề cương | Tên Hội đồng đạo đức nộp hồ sơ | Bá Thành, sau khi thầy hướng dẫn tìm được HĐĐĐ nhận thẩm định |
| Mục 2, bảng data flow, dòng «Cổng WP6» | Số văn bản và ngày ký cổng WP6 | Bá Thành, chỉ sau khi HĐĐĐ xác nhận bằng văn bản |
| Mục 4, mẫu cam kết | Họ tên, mã ẩn danh D0x, ngày, chữ ký | Từng bác sĩ tự điền khi ký |
| Mục 5 | Số năm lưu trữ (N) sau công bố | Đơn vị / HĐĐĐ. Thông tư 43/2024 Điều 21 không quy định số năm; theo hướng dẫn của HĐĐĐ nhận hồ sơ và Thông tư 33/2025 |
| Mục 5 | Ngày hết nghĩa vụ liên hệ (xoá bảng ánh xạ ID ↔ danh tính) | Bá Thành |
| Mục 5 | Vị trí kho lưu trữ có kiểm soát truy cập cho dữ liệu pilot thật | Bá Thành / đơn vị hạ tầng |

Bốn thông tin của đơn vị (tên đơn vị, tên HĐĐĐ, số năm lưu trữ, nơi lưu trữ) trợ lý không điền thay
(QĐ14).

**Đã điền theo quyết định của Bá Thành, không phải suy đoán:** mục 2 dòng «Phân xử» (`ADJ01`, QĐ13);
mục 3 danh sách người truy cập (QĐ14) và người giữ bảng ánh xạ (QĐ12). Từ v0.2: mục 4 «người phụ trách
data» là Văn Hoàng.

**Đã chọn người:** `ADJ01` nhận lời 16/10 (thư mời v1.0, thư trả lời v1.0).

## Việc cần làm để cổng WP6 mở

1. **Tìm HĐĐĐ nhận thẩm định** (21/10, biên bản v1.9): đơn vị không có HĐĐĐ phù hợp lĩnh vực; thầy hướng dẫn
   trao đổi với HĐĐĐ cấp cơ sở của tổ chức khác (Thông tư 43/2024 Điều 4 khoản 4), thư `BaoCao/BaThanh/file_nop/20261021_WP6_THU_GUI_THAY_HDDD_v1.0.md`.
   Nhận hướng dẫn nộp hồ sơ của HĐĐĐ đó (Điều 17) và đối chiếu hồ sơ này với danh sách tài liệu của họ.
2. Bá Thành/đơn vị chủ trì cung cấp: tên đơn vị, tên HĐĐĐ, thời hạn lưu trữ (N), vị trí kho lưu trữ có
   kiểm soát.
3. ~~Mời `ADJ01`~~ — xong 16/10 (DEV-041). Danh sách người truy cập đã điền theo QĐ14 (mục 3).
4. Nộp hồ sơ đã điền đủ cho HĐĐĐ đó.
5. **Nhận Giấy chứng nhận chấp thuận đề cương** (Điều 19), ghi số và ngày vào dòng «Cổng WP6» — đây là điều kiện thực sự mở cổng WP6, không phải việc nộp hồ
   sơ hay việc tài liệu "trông đầy đủ".
6. Cho tới lúc đó: tiếp tục chỉ dùng 20 ca tổng hợp (WP5) đã được gắn cờ `is_synthetic = true`,
   không đưa bất kỳ ca thật nào vào workbook.
