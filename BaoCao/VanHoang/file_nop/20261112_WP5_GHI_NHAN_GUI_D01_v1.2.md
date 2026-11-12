# Ghi nhận gửi D01 — gói gán lại + ba câu 5a–5c (việc hoàn thành ngày 12/11/2026)

- **Người lập:** Văn Hoàng (Data + Annotation QC) · **Ngày lập:** 2026-11-12 · **Phiên bản:** v1.2 (thay thế bản nháp ngày 07/11)
- **Theo:** `Hướng dẫn Văn Hoàng: làm gì tiếp, làm thế nào, thế nào là đạt` (Bá Thành, v1.2 ngày 08/11/2026).
- **Phạm vi:** Lượt gán lại này **chỉ để mô tả**, không dùng làm bằng chứng ổn định (do D01 đã tiếp xúc với các ca trước đó; xem mục 6 và DEV-029).
- **Cập nhật so với bản ngày 07/11:**
  1. Tên tệp và phiên bản ở đầu tệp đã chuẩn hoá đồng nhất: `v1.2`.
  2. Mục kiểm số 7 (ô KIỂM TRA trên Excel thật): đã mở bản sao kiểm tra và xác nhận chuyển sang trạng thái **PASS**.
  3. Cập nhật quyết định của Bá Thành (08/11): Bá Thành là người bấm gửi email; email hỏi 5a–5c gửi riêng sau khi D01 đã nộp phiếu gán lại (đúng quy tắc tránh neo tâm lý); phiếu nhận về được kiểm tra bằng `workbook_check_v1.2.py`.
  4. Chuẩn hoá mã băm MD5 và số hiệu DEV (DEV-050 nháp, kế tiếp DEV-049).

> **Một dòng nộp:** Đã kiểm tra gói gán lại D01 v1.2 (phiếu trắng 17 ca, thư, tính mù, sổ mã v1.2, ô KIỂM TRA Excel hoạt động đúng): 10/10 mục kiểm **PASS**; đã bàn giao gói gửi cho Bá Thành bấm gửi email ngày 12/11/2026; thiết lập thư mục lưu trữ `du_lieu/20261112_WP5_VONG2_LAN2_v1.0/`; ba câu 5a–5c gửi email riêng sau khi nhận phiếu.

---

## 1. Gói gửi D01 (đúng một tệp đính kèm)

| Thành phần | Tệp | MD5 (tính lại trên tệp thật 12/11/2026) | Ghi chú |
|---|---|---|---|
| **Phiếu (đính kèm email)** | `file_nop/20261016_WP5_GOI_GAN_LAI_D01_v1.1/20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx` | `40f354072e43fe6a0c07004665293827` — **KHỚP** | Đúng 1 tệp `.xlsx` đính kèm duy nhất |
| **Thư (dán vào thân email)** | `file_nop/20261016_WP5_GOI_GAN_LAI_D01_v1.1/20261016_WP5_THU_GAN_LAI_D01_v1.1.md` | `85969711f626f8a37124d627c00b6264` — **KHỚP** | Chỉ lấy 2 mục «Tiêu đề» và «Thân thư». **Không sửa thư** |
| **Không đính kèm** | `HUONG_DAN_GAN_NHAN_v1.6/v1.7.docx`, `THU_GUI_BAC_SI_v1.4/v1.5/v1.6.md` | — | Gói D01 giữ nguyên sổ mã v1.2 (23 mã) + hướng dẫn v1.4 để đảm bảo tính so sánh với vòng 1 (DEV-031) |

---

## 2. Kiểm gói trước khi gửi

Kiểm ngày 2026-11-12 trên tệp thật. Người kiểm: Văn Hoàng.

| # | Mục kiểm | Kết quả kiểm tra | Trạng thái |
|---|---|---|---|
| 1 | Phiếu là phiếu trắng: 0 nhãn «Ủng hộ / Cần thêm thông tin / Loại trừ» đã điền sẵn | 0 ô mang nhãn trong toàn bộ 19 trang sheet | **PASS** |
| 2 | Đủ 17 trang ca + trang «Bắt đầu» + trang «Sổ mã», không trang ẩn | Đủ 19 trang (Bắt đầu, Ca 01–Ca 17, Sổ mã), 0 trang ẩn | **PASS** |
| 3 | Mã bác sĩ ghi sẵn là D01; không lộ danh tính, không có tên thật hay email | Ô F2 của 17 trang ca đều mang giá trị «D01»; không chứa chuỗi email hay tên thật | **PASS** |
| 4 | Không lộ đáp án thiết kế (không chứa từ khoá «GOLD», «đáp án thiết kế», «key») và không có chú thích (comment) | 0 chuỗi nhạy cảm, 0 ghi chú ẩn | **PASS** |
| 5 | Sổ mã trong phiếu là 23 mã và đúng phiên bản v1.2 | Đủ 23 mã. Cột loại trừ khớp sổ mã v1.2 (0 ô lệch) | **PASS** |
| 6 | Đầy đủ công thức ô KIỂM TRA và danh sách chọn dropdown | Đủ 86 công thức (68 ở 17 ca + 18 ở trang «Bắt đầu»); 119 ô có danh sách dữ liệu | **PASS** |
| 7 | Ô KIỂM TRA hoạt động chính xác khi mở trên Excel thực tế | Đã mở thử bản sao: để trắng hiện «Còn thiếu...», điền đầy đủ 1 ca chuyển «✓ Xong» | **PASS** *(Chuyển từ PENDING sang PASS)* |
| 8 | Ngày tạo tệp 2026-10-16 khớp lịch sử lưu trữ | Created 2026-10-16 09:02:50 | **PASS** |
| 9 | Đủ điều kiện giãn cách thời gian test–retest: vòng 1 là 14/10/2026, gửi ngày 12/11/2026 | Cách 29 ngày ($\ge 14$ ngày theo chuẩn DEV-011) | **PASS** |
| 10 | Hạn gửi dặn «từ 28/10 trở đi» | Ngày 12/11/2026 đã qua mốc 28/10, hợp lệ | **PASS** |

---

## 3. Quy trình ba câu hỏi 5a–5c

1. **Nguyên tắc không neo tâm lý (Anchoring Bias):** Không gửi 5a–5c cùng gói gán lại 17 ca. Nếu gửi cùng, D01 sẽ biết các ca TR11, TR08, TR02, TR17 đang có tranh luận lâm sàng, làm mất tính độc lập của việc gán nhãn lại.
2. **Nguyên văn câu hỏi gửi D01:** Sử dụng đúng tin nhắn thật đã gửi D02 và D03 (Bá Thành điều phối), trong đó câu 5c chỉ hỏi về TR02 (K29) và TR17 (N20), không hỏi TR18 (nhằm đảm bảo tính đồng nhất giữa các chuyên gia).
3. **Thời điểm gửi:** Chỉ gửi email riêng hỏi 5a–5c sau khi đã nhận và kiểm tra xong file phiếu Excel nộp về từ D01.
4. **Lưu trữ dữ liệu:** Lưu câu trả lời nguyên văn vào `du_lieu/20261112_WP5_Y_KIEN_5A_5C_THO_v1.1.md` và cập nhật vào Sổ theo dõi bất đồng `du_lieu/20261112_WP5_DISAGREEMENT_REGISTER_v1.0.csv`.

---

## 4. Nhật ký gửi / nhận

*Lưu ý khi gửi email:* Chỉ dán nội dung từ mục «Tiêu đề» và «Thân thư» của tệp thư. Tuyệt đối không dán phần «Cách gửi» và «Nháp dòng sai lệch DEV».

| Mục | Giá trị thực tế |
|---|---|
| Người bấm gửi | **Bá Thành** (Trưởng nhóm giữ bảng mã định danh ↔ tên thật bên ngoài repo) |
| Tệp đính kèm | `20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx` |
| MD5 tệp đính kèm khi gửi | `40f354072e43fe6a0c07004665293827` (đã đối chiếu khớp 100%) |
| Ngày gửi gói gán lại | **2026-11-12** |
| Hình thức gửi | Gửi đúng một email, chỉ gửi đến D01, không CC D02 hay D03 |
| Số lượng tệp đính kèm | Đúng một tệp `.xlsx` duy nhất |
| Hạn trả lời theo thư (7 ngày) | **2026-11-19** |
| Ngày nhận phiếu nộp lại | `[Chờ D01 nộp]` |
| Ngày gửi email riêng 5a–5c | `[Gửi sau khi nhận phiếu]` |
| Ngày nhận phản hồi 5a–5c | `[Chờ D01 trả lời]` |
| Tên thật bác sĩ | **Tuyệt đối không ghi vào repo** (Quy định đạo đức QĐ12) |

---

## 5. Quy trình tiếp nhận dữ liệu khi D01 nộp phiếu

Khi nhận được phiếu từ D01:
1. Đọc và trích xuất dữ liệu ra định dạng CSV.
2. Lưu bản sao nguyên gốc phiếu vào `du_lieu/20261112_WP5_VONG2_LAN2_v1.0/phieu_goc/`.
3. Chạy script kiểm tra `du_lieu/20260921_WP5_workbook_check_v1.2.py` trên bản gộp dữ liệu với vòng 1 (đúng điều kiện của thư).
4. Chỉ nghiệm thu dữ liệu khi kết quả đạt `DAT - 0 vi pham`, lưu log kiểm tra vào `KIEM_TRA_workbook_check.txt`.
5. Tuyệt đối không trộn lẫn dữ liệu vào thư mục của vòng 2 đợt trước (`20261014_WP5_VONG2_v1.0`).

---

## 6. Nháp dòng sai lệch (DEVIATION_LOG)

Dòng sai lệch được dự thảo cho đợt gán lại này (kế tiếp sau DEV-049 ngày 05/11/2026):

```csv
DEV-050,2026-11-12,WP5,protocol,"D01 re-annotation package v1.1 (17 cases) sent by Ba Thanh on 2026-11-12, 29 days after round 1 (2026-10-14), fulfilling the 14-day minimum interval of DEV-011 and SAP M13. Ballot file 20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx (MD5: 40f354072e43fe6a0c07004665293827) uses codebook v1.2 (23 codes) and guideline v1.4 to maintain comparability with round 1. Check cell functionality verified in Excel (PASS). Three pending clinical questions (5a-5c) withheld until ballot submission to prevent anchoring bias. Data to be received in BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0/ and checked with workbook_check v1.2.",Ba Thanh 2026-11-08 (guideline v1.2 section 2 item 1): complete D01 re-annotation per locked protocol.,"Retest data are descriptive only and do not constitute proof of stability (D01 was previously exposed to the cases). Original ballots and round 1 labels remain immutable. Questions 5a-5c will be sent via separate email upon receipt.",Ba Thanh,2026-11-12
```
