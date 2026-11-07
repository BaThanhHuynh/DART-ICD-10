# Ghi nhận gửi D01 — gói gán lại + ba câu 5a–5c (việc hạn 07/11/2026)

- **Người lập:** Văn Hoàng · **Ngày lập:** 2026-11-07 · **Phiên bản:** v1.2 (thay v1.0, v1.1 cùng ngày)
- **Theo:** `20261105_HUONG_DAN_VAN_HOANG_v1.1`, mục 2 (việc trễ, hạn mới 07/11), mục 6 (không ghi «xong» khi chưa có tệp kèm phiên bản, ngày, người kiểm, PASS/FAIL/PENDING) và mục 7 (một dòng nộp).
- **Phạm vi:** lượt gán lại này **chỉ để mô tả**, không phải bằng chứng ổn định (D01 đã thấy các ca nhiều lần; xem mục 6).
- **Thay đổi so với v1.1:** đã có tệp phiếu và thư D01 nên mục 1–2 chạy lại trên **tệp thật** (md5 khớp, các kiểm tra 1–6, 8 tái lập được); đóng mục 2A theo thư; sửa số công thức (86 chứ không phải 68); thêm lưu ý dán email và công cụ kiểm; mục 3 ghi rõ `CAU_HOI_SA_5C_v1.0.md` không tồn tại.

> **Một dòng nộp (mục 7):** Đã kiểm gói gán lại D01 v1.1 (phiếu trắng 17 ca, thư, tính mù, sổ mã v1.2) bằng đọc tệp openpyxl và so mã băm md5 trên tệp thật: các mục 1–6, 8–10 **PASS**; chưa mở bằng Excel · **PENDING** — chưa gửi; còn thiếu bản gốc nguyên văn ba câu 5a–5c, người gửi, số DEV.

---

## 1. Gói gửi D01 (đúng một tệp đính kèm)

| Thành phần | Tệp | MD5 (đã tính lại 2026-11-07) | Ghi chú |
|---|---|---|---|
| Phiếu (đính kèm email) | `20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx` | `40f354072e43fe6a0c07004665293827` — **khớp** | Hai bản nhận được trùng mã băm, chỉ dùng một |
| Thư (dán vào thân email) | `20261016_WP5_THU_GAN_LAI_D01_v1.1.md` | `85969711f626f8a37124d627c00b6264` — **khớp** | Hai bản nhận được trùng mã băm. **Không sửa thư** (xem mục 3) |
| **Không đính kèm** | `HUONG_DAN_GAN_NHAN_v1.6/v1.7.docx`, `THU_GUI_BAC_SI_v1.4/v1.5/v1.6.md` | — | Thuộc gói pilot 15 mã; gói D01 dùng sổ mã v1.2 (23 mã) + hướng dẫn v1.4 (thư, dòng 9–10, DEV-031) |

Khi gửi thật, chạy lại `md5sum` trên đúng tệp đính kèm và dán kết quả vào mục 4.

## 2. Kiểm gói trước khi gửi

Kiểm ngày 2026-11-07 bằng đọc tệp (openpyxl) và `md5sum` trên tệp phiếu và thư nhận được. Người kiểm: Văn Hoàng (chạy cùng trợ lý).

| # | Mục kiểm | Kết quả | Trạng thái |
|---|---|---|---|
| 1 | Phiếu là phiếu trắng: 0 nhãn «Ủng hộ / Cần thêm thông tin / Loại trừ» đã điền | 0 ô mang nhãn trong cả 19 trang | PASS |
| 2 | Đủ 17 trang ca + trang «Bắt đầu» + trang «Sổ mã», không trang ẩn | 19 trang (Bắt đầu, Ca 01–Ca 17, Sổ mã), 0 ẩn | PASS |
| 3 | Mã bác sĩ ghi sẵn là D01; không có tên thật, không có email | ô F2 của 17 trang ca đều «D01»; không tìm thấy chuỗi dạng email | PASS |
| 4 | Không lộ đáp án thiết kế (không có «GOLD», «đáp án thiết kế», «key») và không có chú thích (comment) | 0 chuỗi, 0 comment | PASS |
| 5 | Sổ mã trong phiếu là 23 mã và đúng phiên bản v1.2 | 23 mã. Nội dung cột loại trừ khớp sổ mã v1.2 (0 ô lệch); so với v1.3 lệch 5 ô (N41, N70, N83, N94, O00) | PASS (v1.2) |
| 6 | Có công thức ô KIỂM TRA và danh sách chọn | 86 công thức: 68 ở 17 trang ca (4 ô mỗi ca) + 18 ở trang «Bắt đầu»; 119 ô có danh sách | PASS (có mặt) |
| 7 | Ô KIỂM TRA **chạy đúng** khi mở bằng Excel (hiện «Còn thiếu…» khi trắng, «✓ Xong» khi đủ) | chưa mở bằng Excel | **PENDING** — Văn Hoàng mở thử bằng Excel, bản **sao** của tệp, không lưu đè tệp gửi |
| 8 | Ngày tạo tệp 2026-10-16 khớp thư («giống từng phần trừ `docProps/core.xml`») | created 2026-10-16 09:02:50, creator openpyxl, không có người sửa cuối (chưa qua Excel) | PASS |
| 9 | Đủ điều kiện 14 ngày: vòng 1 là 14/10, gửi 07/11 | cách 24 ngày (≥ 14) | PASS |
| 10 | Thư dặn «gửi từ 28/10 trở đi»: hôm nay 07/11 đã quá mốc | — | PASS |

Giới hạn của kiểm tra: không có phiếu ngày 14/10 trong tay, nên câu «giống từng phần phiếu 14/10» (thư, dòng 8) là lời của thư, chưa tự so được.

Lưu ý dòng 7: tệp tạo bằng openpyxl không có giá trị tính sẵn, chỉ Excel (hoặc phần mềm tính lại công thức) mới hiện kết quả ô KIỂM TRA. Thư đã dặn D01 điền và lưu bằng Excel trên máy tính. Hướng dẫn 4.1 yêu cầu test cả tệp lưu bằng Excel lẫn bằng openpyxl; dòng 7 mới là một nửa yêu cầu.

### 2A. Phiên bản sổ mã (đã đóng, theo thư)

Phiếu dùng **sổ mã v1.2**, đúng như thư (dòng 9, 6): «cùng phiếu vòng 1 (phiếu v1.2)», dùng sổ mã v1.2 và hướng dẫn v1.4, không dùng v1.3/v1.5 đã khoá ngày 16/10 (DEV-031). Sổ mã v1.3 khác v1.2 đúng 5 ô `contradiction_notes` (chữ «chỉ ghi khi lời kể gợi tới mã này»), phiếu không có chữ đó, tức đúng v1.2. Vì thư nói vòng 1 cùng phiếu v1.2, điều kiện test–retest «cùng phiên bản» được giữ. Chỉ còn điều chưa tự kiểm: đối chiếu với phiếu vòng 1 thật.

Văn bản N70/N83 trong v1.2 **chưa có vế «đã cắt hai buồng trứng»** (N83 chỉ «Nam giới»; N70 chỉ «tử cung và hai phần phụ»). Đó là việc rà sổ mã A3 với bác sĩ đúng chuyên khoa, **không sửa trong gói này**.

## 3. Ba câu 5a–5c

**Hiện trạng theo dữ liệu thô** (`20261016_WP5_Y_KIEN_5A_5C_THO_v1.0.md`, bất biến):
- D02 và D03 đã trả lời ngày 2026-10-16 (nguyên văn, ẩn danh). Ba chủ đề: **5a** TR11/K35 (dữ kiện để lên «Ủng hộ»); **5b** TR08/N70, N83 (tiền sử cắt tử cung và hai buồng trứng, đủ để «Loại trừ» chưa); **5c** TR02/K29 và TR17/N20 (có dữ kiện cụ thể không, có đồng ý «Để trống» không).
- **D01 chưa được hỏi.** Tệp thô ghi: hỏi D01 sau khi nộp gói gán lại, để không neo D01.
- Thư D01 v1.1 **không chứa** 5a–5c (đã đọc toàn thư).

**Không chèn 5a–5c vào thư v1.1**, vì:
1. Ba câu nêu đích danh TR11, TR08, TR02, TR17 và quy tắc đang tranh luận; D01 sẽ biết ca nào bị nghi ngờ trước khi gán độc lập. Thư còn dặn D01 không mở lại tài liệu trao đổi và điền «theo phiếu».
2. Chèn làm đổi nội dung thư, nên mã băm ở mục 1 không còn đúng, và bộ tài liệu đã khoá thì mọi sửa phải có dòng DEV.
3. Trả lời của D02/D03 viện dẫn quy tắc hướng dẫn v1.5; gói D01 dùng hướng dẫn v1.4 và không kèm v1.5.

**Đề xuất:** gửi gói gán lại trước, không sửa thư. Khi nhận phiếu D01, gửi **một email riêng** hỏi 5a–5c. **PENDING Bá Thành** xác nhận (hướng dẫn mục 2 ghi «gửi gói gán lại và hỏi ba câu» mà không nói cùng email).

**Còn thiếu:** tệp `20261016_WP5_CAU_HOI_SA_5C_v1.0.md` **không tồn tại**. Nguyên văn ba câu phải lấy từ tin nhắn đã gửi D02/D03 (do Bá Thành gửi) — **PENDING Bá Thành** cung cấp. Phải dùng đúng chữ đó để câu trả lời so sánh được; không dựng lại câu hỏi từ tiêu đề các trả lời, và không tự soạn câu lâm sàng. Nếu nguyên văn nhắc v1.5, hỏi Bá Thành cách xử lý trước khi gửi.

**Lưu trả lời D01:** nguyên văn, không viết lại, ghi ngày nhận, vào sổ A1 (việc A2). Không sửa tệp THO v1.0 (bất biến): chép sang tệp mới (ví dụ `…Y_KIEN_5A_5C_THO_v1.1.md`, thêm phần D01) và ghi rõ D01 đến sau D02/D03.

## 4. Nhật ký gửi / nhận (điền khi thực hiện)

**Khi dán email:** chỉ dán hai mục «Tiêu đề» và «Thân thư» của thư. **Không dán** mục «Cách gửi» và «Nháp dòng sai lệch DEV» (có mã ca TR01… và nhãn của D01).

| Mục | Giá trị |
|---|---|
| Người bấm gửi | `[Bá Thành — đề xuất]` (bảng mã ↔ tên bác sĩ do trưởng nhóm giữ; thư ký tên Bá Thành; tên bác sĩ không vào repo) → **PENDING** xác nhận |
| MD5 phiếu / thư đúng bản đính kèm lúc gửi | `[dán kết quả md5sum]` (so với mục 1) |
| Ngày gửi gói gán lại | `[dd/mm/yyyy]` (dự kiến 07/11/2026) |
| Gửi đúng một email, chỉ D01, không CC D02/D03 | `[Có / Không]` |
| Tệp đính kèm đúng một tệp xlsx (md5 ở mục 1) | `[Có / Không]` |
| Ngày nhận phiếu | `[dd/mm/yyyy]` |
| Hạn trả theo thư (7 ngày từ khi nhận thư) | `[ngày gửi + 7]` |
| Ngày gửi email riêng 5a–5c | `[dd/mm/yyyy]` (sau ngày nhận phiếu) |
| Ngày nhận trả lời 5a–5c | `[dd/mm/yyyy]` |
| Tên bác sĩ | **Không ghi vào repo** (QĐ12) |

Gửi xong, ghi ngày gửi vào nhật ký phiên (`history/`) như thư dặn (bước 4).

## 5. Khi nhận về

Làm đúng thư v1.1, «Cách gửi» bước 5a–5d (đọc ra CSV → chép tệp gốc vào `phieu_goc/` → kiểm trên bản gộp với vòng 1 → chỉ nhận khi «DAT - 0 vi pham»). Mọi dữ liệu để thư mục riêng `<YYYYMMDD>_WP5_VONG2_LAN2_v1.0`, không trộn với `20261014_WP5_VONG2_v1.0`. Kết quả kiểm lưu `KIEM_TRA_workbook_check.txt`.

**Công cụ kiểm:** thư (bước 5c) dùng `20260921_WP5_workbook_check_v1.2.py` và dặn «không sửa công cụ kiểm»; hướng dẫn 4.1 nhắc workbook_check v1.3. Làm theo thư (v1.2) để cùng điều kiện với vòng 1. Muốn chạy thêm v1.3 thì ghi thành kết quả riêng và báo Bá Thành, không thay v1.2. Theo hướng dẫn 4.1, phiếu nhận về phải được kiểm trên mọi ca, mọi sheet, mọi trường; lỗi kiểm chặn nhập dữ liệu. Phiếu gốc nhận về là bất biến, chỉ làm việc trên bản sao.

## 6. Dòng sai lệch (DEV) — nháp

Thư v1.1 có sẵn nháp DEV bằng tiếng Anh, đã nêu sổ mã v1.2, hướng dẫn v1.4 và việc D01 đã tiếp xúc ca nhiều lần. Nhưng nháp ghi «DEV-031 là dòng cuối hiện có». Số đó **lỗi thời**: thư `THU_GUI_BAC_SI_v1.6` đã nhắc DEV-047. Việc cần làm:

1. Mở `governance/DEVIATION_LOG.csv`, lấy số kế tiếp sau dòng cuối thật → **PENDING**. Hướng dẫn v1.8 cũng cần dòng DEV (việc A3): thống nhất thứ tự số với Bá Thành để không trùng.
2. Thay `DEV-xxx`, điền `[date of sending]`, `[YYYYMMDD]`; `approved_by` và `applied_on` do Bá Thành điền.
3. Giữ nguyên ý «chỉ mô tả, không dùng làm bằng chứng ổn định».
4. Nháp ghi «workbook_check v1.2 … reads [DAT, 0 violations]»: chỉ điền khi đã chạy thật (mục 5).
5. Nếu gửi 5a–5c cho D01 bằng email riêng, thêm một câu vào nháp (hoặc dòng DEV riêng, Bá Thành quyết).

## 7. Việc tồn của ngày 07/11 và điều chưa như mong đợi

| Việc | Trạng thái | Cần gì |
|---|---|---|
| Gửi D01 gói gán lại | PENDING | Người gửi; mở thử bằng Excel (mục 2 dòng 7); md5 lúc gửi |
| Hỏi ba câu 5a–5c | PENDING | Nguyên văn câu hỏi từ Bá Thành; xác nhận gửi riêng sau khi nhận phiếu D01 |
| Hướng dẫn v1.8 kèm dòng DEV | Không thuộc hôm nay (gộp vào A3) | — |
| Báo cáo nháp v0.2; câu in «ngoài kappa M02» trong workbook_check v1.3 | Hạn 10/11, chưa làm | — |

**Kết quả âm / điều chưa như mong đợi:** (1) số DEV trong thư đã lỗi thời; (2) hai tệp phiếu và hai bản thư được gửi trùng nhau, dễ nhầm khi đính kèm; (3) chưa kiểm được hành vi ô KIỂM TRA trong Excel thật; (4) v1.0 của tệp này nói 5a–5c «chưa có trong các tệp đã nhận» và đề xuất chèn vào thư; sai, vì D02/D03 đã trả lời và D01 được hỏi sau; (5) v1.0 ghi «68 công thức»; số đúng là 86 (68 ở các ca + 18 ở «Bắt đầu»), 68 chỉ là phần của 17 ca; (6) tệp nguồn câu hỏi `CAU_HOI_SA_5C_v1.0.md` không tồn tại; (7) thư dùng workbook_check v1.2 trong khi hướng dẫn nhắc v1.3.
