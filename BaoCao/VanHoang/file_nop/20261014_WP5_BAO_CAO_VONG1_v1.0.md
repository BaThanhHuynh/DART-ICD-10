# Báo cáo vòng 1 buổi thử hướng dẫn gán nhãn — D01, D02, D03

- **Ngày:** 2026-10-14 · **Người làm:** Bá Thành, làm luôn phần của Văn Hoàng (DEV-027)
- **Dữ liệu:** `BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0/` — phiếu gốc ở `phieu_goc/`
  (bất biến), CSV đọc bằng `doc` của `20261014_WP5_phieu_bac_si_v1.4.py`, kết quả kiểm ở
  `KIEM_TRA_workbook_check.txt`, danh sách gán lại ở `danh_sach_gan_lai.json`.
- **Theo:** gói gửi bác sĩ v1.2, hướng dẫn v1.4, sổ mã v1.2.
- 🔴 Mọi ca là **tổng hợp**. Đây là buổi thử hướng dẫn, không phải đánh giá bác sĩ, không phải
  kết quả lâm sàng.

## 1. Kết quả

| Kiểm | Kết quả |
|---|---|
| `doc` | 60 phiếu, 176 dòng điểm |
| `workbook_check` v1.2 | **ĐẠT — 0 vi phạm** |
| Trùng mã chính cả 3 bác sĩ | 20/20 ca (TR04, TR12 cả ba chọn «Không đủ»; TR17 cả ba để trống vì ngoài sổ mã) |
| Trùng toàn bộ nhận định từng cặp | D01–D02 13/20 · D01–D03 14/20 · D02–D03 12/20 |
| Thời gian tự ghi | D01 139 phút · D02 115 · D03 114 — dưới trần 3 giờ |
| Ca ngoài sổ mã | TR17, cả ba ghi đau thắt lưng cơ học (M54.5) |

`workbook_check` có một lưu ý phải báo cáo: 3 phiếu (TR17) không có mã chính mà không phải
«Không đủ». Hợp lệ theo VH-6, nhưng nằm ngoài kappa M02.

**Danh sách gán lại** (`experiments/select_retest.py`, luật khoá trước, không chọn tay): **17/20 ca**
của D01. TR04, TR12, TR17 không hợp lệ vì không có mã chính. Theo SAP M13 điều kiện 2, thiếu ca là
**phát hiện phải báo cáo**, không phải lỗi kỹ thuật. `cases_sha256 = 3d1b4300…2ea136`.

## 2. Phát hiện cần sửa

### 2.1. Loại trừ theo giới — cả ba bác sĩ, 12 mục mỗi người

Ngoài 3 mục «Loại trừ» đúng thiết kế (TR06 K35, TR08 N70, TR14 K81), mỗi bác sĩ ghi thêm 14 mục
(D03: 15). Trong đó **12 mục chỉ vì giới tính**: N41 ở 8 ca nữ (TR01, 03, 06, 07, 08, 09, 11, 19);
N70, N83, N94, O00 ở ca nam TR13. Hướng dẫn v1.4 mục 2 bảo **để trống** (QĐ-C). Phiếu không truyền
được luật đó:

- Trang «Bắt đầu» không có câu nào về luật này.
- Trang «Sổ mã», cột «Loại trừ khi» ghi trống trơn «Nam giới» / «Người bệnh là nữ».

Không sửa thì hạng «Loại trừ» phình từ 3 lên 17–18 mục mỗi người, và kappa của hạng này đo việc
đọc phiếu, không đo bất đồng.

Hai mục còn lại (D03: ba) ở TR08 — nữ, đã cắt tử cung và **hai buồng trứng**: cả ba ghi N83, O00
«Loại trừ», D03 thêm N94. Theo luật mã gộp, N83 còn vòi trứng và dây chằng rộng, O00 cần «tử cung
và hai phần phụ», nên chưa «chắc chắn». Cũng theo luật đó, **N70 «Loại trừ» của đáp án thiết kế
TR08 cũng đáng xem lại**: N70 gồm cả vòi trứng.

### 2.2. «Cần thêm thông tin» ngoài thiết kế — cả ba bác sĩ

K29 ở TR02, K81 ở TR05, K52 ở TR10, K27 ở TR14 và TR15, N20 ở TR17, N10 ở TR18. Đều là mã ở cột
«Dễ nhầm với». Luật «chỉ ghi mã mà lời kể có dữ kiện cụ thể» chưa đủ rõ — hoặc đáp án thiết kế quá
chặt. Đưa ra buổi trao đổi, chưa tự quyết.

### 2.3. TR11 — cả ba khác thiết kế

Thiết kế: K35 và N70 cùng «Ủng hộ». Cả ba bác sĩ: N70 «Ủng hộ», K35 «Cần thêm thông tin». Ba người
thống nhất với nhau nên không phải bất đồng giữa bác sĩ; cần xem lại lời kể hoặc đáp án TR11.

### 2.4. Công cụ `doc` bỏ qua ô KIỂM TRA (DEV-028)

D02, D03 điền bằng openpyxl. Tệp lưu ngoài Excel không có giá trị tính sẵn của công thức, nên ô
KIỂM TRA của 40 trang rỗng và `doc` v1.3 bỏ qua bước kiểm «✓ Xong» mà không báo. Thư v1.2 lại hứa
lệnh này «từ chối nếu còn ca chưa ✓ Xong». Bản v1.4 báo rõ số trang và tên tệp; CSV giống hệt v1.3
từng byte. `workbook_check` là bước kiểm bao được 40 trang đó.

## 3. Danh sách cho buổi trao đổi

Nguyên nhân dưới đây là **đề xuất để thảo luận**. Nguyên nhân chính do buổi trao đổi quyết, có bác sĩ
tham gia (hướng dẫn v1.4 mục 7). `debrief.csv` còn trống cho tới buổi đó.

| Ca | Bất đồng giữa ba bác sĩ | Đề xuất |
|---|---|---|
| TR01 | N20: D03 «Cần thêm», D01 D02 trống | `guideline_error` (ghi mã nào) |
| TR02 | K29: D01 D03 «Cần thêm», D02 trống | `guideline_error` (ghi mã nào) |
| TR04 | Ca «Không đủ»: D01 D03 ghi A09, K35; D02 ghi K29 | `guideline_error` (ca «Không đủ» ghi mã nào) |
| TR05 | K85/K80: D01 80/20, D02 D03 70/30 | `guideline_error` — D01 hỏi cách chia điểm nguyên nhân–biến chứng |
| TR06 | N83 (D01 D03) và O00 (D02) «Cần thêm» | `substantive_clinical_disagreement` |
| TR08 | N94 «Loại trừ»: chỉ D03 | `guideline_error` (luật mã gộp, mục 2.1) |
| TR15 | K29: D01 D02 «Ủng hộ» 30, D03 «Cần thêm»; K27: D02 D03 «Cần thêm» | `substantive_clinical_disagreement` |
| TR16 | K27 «Cần thêm»: chỉ D03 | `guideline_error` (ghi mã nào) |
| TR17 | N10 «Cần thêm»: chỉ D01 | `guideline_error` (ghi mã nào) |
| TR18 | N10 «Cần thêm»: D02 D03 | `substantive_clinical_disagreement` |

Thêm hai điểm không phải bất đồng giữa bác sĩ: mục 2.1 (loại trừ theo giới) và TR11 (mục 2.3).

## 4. Đề xuất sửa — phát hành **sau** buổi trao đổi và **sau** vòng 2

🔴 Vòng 2 (D01 gán lại 17 ca, sớm nhất **28/10**, cách vòng 1 ≥ 14 ngày, DEV-011) phải dùng **đúng**
phiếu v1.2 và hướng dẫn v1.4. Đổi tài liệu trước vòng 2 thì con số ổn định đo cả thay đổi tài liệu.

| Ở đâu | Sửa | Vì |
|---|---|---|
| Phiếu, trang «Bắt đầu» | Thêm: «Mã không thể mắc vì giới hoặc tuổi mà lời kể không gợi tới: để trống, không ghi Loại trừ» và câu «Ghi mã nào» của hướng dẫn mục 2 | 2.1, 2.2 |
| Sổ mã, cột «Loại trừ khi» của N41, N70, N83, N94, O00 | Thêm sau vế giới: «(chỉ ghi khi lời kể gợi tới mã này)» | 2.1 |
| Hướng dẫn v1.5 mục 3 | Một câu: không có tỷ lệ cố định giữa nguyên nhân và biến chứng; chia theo mức tin | TR05 |
| Thư v1.3 | Bỏ câu «lệnh thứ nhất từ chối…»; ghi `doc` v1.4 và `workbook_check` là bước kiểm bắt buộc; nêu tệp lưu ngoài Excel thì ô KIỂM TRA không tính | 2.4 |
| Đáp án thiết kế (KEY) | Xem lại TR11, N70 «Loại trừ» của TR08, và phạm vi `design_A_cond` | 2.1, 2.2, 2.3 |

Mỗi mục trên khi làm cần phiên bản mới, ngày khoá và một dòng sai lệch (nguyên tắc 6.1.6).

## 5. Còn treo

- Buổi trao đổi: chưa có lịch. Gán nguyên nhân chính cho 10 ca mục 3, ghi `debrief.csv` vào tệp mới.
- Vòng 2: đã làm ngày 14/10, cùng ngày vòng 1 (DEV-029). Xem
  `20261014_WP5_BAO_CAO_VONG2_v1.0.md`; số ổn định chỉ để mô tả.
- Ngày cấp mã D01–D03 ghi 2026-10-14 (ngày nhận phiếu) — sửa nếu ngày gửi khác.
- Lịch hội đồng và thư hội đồng: chờ Bá Thành.
