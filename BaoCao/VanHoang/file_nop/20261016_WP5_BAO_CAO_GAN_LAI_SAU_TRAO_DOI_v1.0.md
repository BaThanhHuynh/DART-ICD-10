# Báo cáo gán lại sau buổi trao đổi — 7 ca, D01, D02, D03

- **Ngày:** 2026-10-16 · **Người soạn:** trợ lý (Claude) theo lệnh Bá Thành
- **Dữ liệu vòng 1:** `BaoCao/VanHoang/du_lieu/20261015_WP5_DEBRIEF_v1.0/` (CSV vòng 1 chép nguyên).
- **Dữ liệu gán lại:** `BaoCao/VanHoang/du_lieu/20261015_WP5_GAN_LAI_SAU_TRAO_DOI_v1.0/`. Phiếu gốc ở
  `phieu_goc/` (bất biến). CSV đọc bằng `doc` của `20261014_WP5_phieu_bac_si_v1.6.py`: 21 phiếu, 51 dòng
  điểm, `round = 1`. Kết quả kiểm ở `KIEM_TRA_workbook_check.txt`.
- **Theo:** hướng dẫn v1.4 mục 7; phiếu chủ trì mục 6 bước 5; DEV-030. Bác sĩ dùng phiếu v1.3, sổ mã
  v1.3 và hướng dẫn v1.5 (bản Word), cả ba còn là nháp lúc gán.
- 🔴 Mọi ca là **tổng hợp**. 7 ca, 3 người: chỉ mô tả, không kiểm định. Đây không phải đánh giá bác sĩ,
  không phải kết quả lâm sàng.

## 1. Kết quả

**Chỗ khác nhau giữa ba bác sĩ không giảm.** Cả 7 bất đồng mà buổi trao đổi xếp `guideline_error` đều
lặp lại y nguyên: cùng người, cùng mã, cùng nhận định. Thay đổi duy nhất là luật giới tính (quy tắc 5 của
phiếu): 5 trong 6 ô N41 «Loại trừ» đã bỏ. Ô còn lại (D02, TR01) sinh thêm một bất đồng mới.

| Đo trên 7 ca | Vòng 1 | Gán lại |
|---|---|---|
| `workbook_check` v1.2 | ĐẠT — 0 vi phạm | **ĐẠT — 0 vi phạm** |
| Trùng mã chính cả ba (kể cả «Không đủ», ngoài sổ mã) | 7/7 | 7/7 |
| Mã có nhận định khác nhau giữa ba người, cộng 7 ca | 8 | **9** |
| Cặp bác sĩ trùng toàn bộ nhận định (7 ca × 3 cặp) | 9/21 | **8/21** |
| Mã cùng nhận định nhưng khác điểm | 2 (TR05) | 2 (TR05, giống vòng 1) |
| Thời gian tự ghi, phút | D01 48 · D02 42 · D03 40 | D01 42 · D02 38 · D03 40 |

«Nhận định» là nhãn từng mã: «Ủng hộ», «Cần thêm thông tin», «Loại trừ», hoặc để trống. «Trùng toàn bộ
nhận định» là hai người cho cùng nhãn ở mọi mã, không xét điểm. Định nghĩa này cho đúng số của báo cáo vòng
1 mục 1 (13/14/12 trên 20 ca). Mọi số trong bảng đếm tay lại được từ bảng mục 2.

`workbook_check` có một lưu ý phải báo cáo, giống vòng 1: 3 phiếu TR17 không có mã chính mà không phải
«Không đủ». Hợp lệ theo VH-6, nhưng nằm ngoài kappa M02.

## 2. Từng ca

| Ca | Bất đồng vòng 1 (đưa ra buổi trao đổi) | Gán lại | Sửa nhắm vào |
|---|---|---|---|
| TR01 | N20: D03 «Cần thêm», D01 D02 trống | Y nguyên. Thêm: N41 «Loại trừ» D01 D03 bỏ, D02 giữ, thành bất đồng mới | Bước 3 «ghi mã nào»; quy tắc 5 |
| TR02 | K29: D01 D03 «Cần thêm», D02 trống | Y nguyên | Bước 3 |
| TR04 | Ca «Không đủ»: D01 D03 ghi A09, K35; D02 ghi K29 | Y nguyên | Bước 3 |
| TR05 | K85/K80: D01 80/20, D02 D03 70/30 | Y nguyên | Quy tắc 1 «không có tỷ lệ cố định» |
| TR08 | N94 «Loại trừ»: chỉ D03 | Y nguyên. N41 «Loại trừ»: cả ba bỏ (vòng 1 cả ba ghi) | Quy tắc 4 (mã gộp); quy tắc 5 |
| TR16 | K27 «Cần thêm»: chỉ D03 | Y nguyên | Bước 3 |
| TR17 | N10 «Cần thêm»: chỉ D01 | Y nguyên. Cả ba vẫn ghi ngoài sổ mã M54.5 | Bước 3 |

Ở TR05, buổi trao đổi chọn «không có tỷ lệ cố định». Vậy 80/20 và 70/30 nay đều đúng hướng dẫn: đây
không còn là lỗi tài liệu, nhưng vẫn là khác nhau về điểm.

## 3. Đọc kết quả — năm lưu ý

1. **Nhớ lại.** Bác sĩ xem nhãn vòng 1 của chính các ca này trong tài liệu buổi trao đổi, cùng ngày, và gán
   lại 1 ngày sau vòng 1 (DEV-030, dưới mức 14 ngày của DEV-011). Câu trả lời giống y nguyên có thể chỉ là
   nhớ lại. Số này không chứng minh bất đồng là do chuyên môn.
2. **Câu «ghi mã nào» chưa đổi được gì.** Đây là sửa nhắm vào 5 ca (TR01, TR02, TR04, TR16, TR17). Không ca
   nào đổi, dù bác sĩ vừa dự buổi trao đổi. Có hai cách hiểu: câu đó chưa đủ rõ, hoặc khác biệt ở các ca này
   là thói quen ghi chép hay chuyên môn chứ không do tài liệu. Nhóm quyết. Báo cáo này không sửa
   `debrief.csv`.
3. **Luật giới tính có tác dụng, nhưng chưa đủ.** 5/6 ô N41 đã bỏ đúng luật. D02 vẫn ghi N41 «Loại trừ» ở
   TR01 (nữ), dù đã bỏ ở TR08.
4. **TR17 không đo được tác dụng.** TR17 là ví dụ ca ngoài sổ mã ở hướng dẫn mục 5 (có từ v1.2, nhật ký
   15.9). Bác sĩ đã có ví dụ này ở cả hai lần.
5. **Cách điền phiếu.** Theo Bá Thành (16/10), ba bác sĩ tự điền trên máy của nhóm. Phiếu dựng lúc 17:50
   ngày 15/10, ba tệp lưu lúc 18:00–18:02. Thời gian tự ghi là 38–42 phút mỗi người. D03 lưu bằng openpyxl,
   không phải Excel, nên 7 ô KIỂM TRA để trống và bước kiểm «✓ Xong» không chạy (giống DEV-028).
   `workbook_check` vẫn đạt.

## 4. Không làm trong báo cáo này

- Không tính kappa: 7 ca, mã chính trùng 7/7.
- Không đổi `debrief.csv`, không đổi đáp án (5a–5c nhóm quyết sau).
- Khoá phiếu v1.3, sổ mã v1.3, hướng dẫn v1.5: nháp riêng ở
  `20261016_WP5_DE_XUAT_KHOA_SUA_DOI_v1.0.md`; đã duyệt và khoá 16/10 (DEV-031).
