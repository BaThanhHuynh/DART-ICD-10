# WP4 — Sổ mã pilot v1.0 (ĐÃ KHOÁ)

- **Ngày khoá:** 2026-10-16 · **Người quyết:** Bá Thành, theo quyết định của hội đồng (DEV-032) · **Dòng sai
  lệch:** DEV-033 · **Người soạn:** trợ lý (Claude)
- **Tệp dữ liệu:** `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.0.csv` — 15 dòng. Mười trường bắt buộc của mục 3.6
  theo đúng thứ tự, cộng `committee_notes` (nguyên văn ghi chú hội đồng) và `review_status`.
- 🔴 **Trạng thái duyệt:** hội đồng chọn mã ngày 16/10. Chữ các trường lấy từ sổ mã bác sĩ v1.3 (nháp AI từ v0.4,
  ba bác sĩ đã dùng ở buổi thử), cộng các câu gắn `[Hội đồng 16/10]`. **Chưa bác sĩ nào duyệt từng chữ.**
- Mọi ca trong dự án là **tổng hợp**. Sổ mã này không phải mã hoá hồ sơ bệnh án.

## 1. Mười lăm mã, ba chương

| Chương | Mã |
|---|---|
| I | A09 |
| XI | K21, K29, K30, K35, K58, K59, K64, K80, K85 |
| XIV | N10, N20, N30, N70, N83 |

## 2. Bỏ và gộp (so với 23 mã ứng viên v0.5)

- **Bỏ 7:** K27, K52, K60, N39, N41, N94, O00. Lý do từng mã: cột `committee_notes` của
  `BaoCao/VanHoang/du_lieu/20261016_WP4_SO_MA_UNG_VIEN_v0.5.csv`.
- **Gộp:** K81 vào K80. Phạm vi K80 nay gồm cả viêm túi mật do sỏi (K80.0/K80.1).

## 3. Chữ đã đổi so với sổ mã bác sĩ v1.3

- **Câu mới, gắn `[Hội đồng 16/10]`:**
  - A09: chỉ viêm dạ dày-ruột thông thường (A02.0, A03, A04, A08), không gồm A00, A01.
  - K59: chỉ K59.0.
  - K80: gồm viêm túi mật do sỏi; K81 gộp vào đây.
  - K21: không dùng mã triệu chứng R thay K21; đau ngực khi gắng sức thì ghi cờ tim mạch.
  - N30 và N10: luật sốt/đau hông thay N39.
  - K35, N70, N83: cờ bắt buộc «Cần loại trừ chửa ngoài tử cung» (mục 4).
- **Mã đã bỏ còn được nhắc trong câu cũ:** 7 chỗ, đánh dấu `[ngoài sổ mã]`, không xoá câu.
- **`confusable_codes`:** bỏ mã đã bỏ; K81 đổi thành K80.

## 4. Cờ «Cần loại trừ chửa ngoài tử cung» (thay O00)

Là **ghi chú bắt buộc** trong sổ mã và hướng dẫn: bác sĩ ghi câu đó vào ô ghi chú của ca. Không phải trường dữ
liệu, nên không có công cụ nào kiểm và phân tích WP8 không dùng tới (Bá Thành chọn 16/10).

## 5. Đã kiểm

`20261013_WP4_WP5_verify_v0.2.py`, chạy trên bản sao trỏ vào sổ mã này và đáp án v0.3: **13 PASS, 2 FAIL đã
biết.**
- «Danh sách ứng viên 20–25 mã» không áp cho bản khoá.
- Hạn mức loại ca `one_supported` 7 > 5: DEV-034.
- Ghi chú: N73 nằm trong mã dễ nhầm nhưng ngoài sổ (hội đồng: gọi chung viêm phần phụ/viêm vùng chậu là N70).

## 6. Việc tiếp theo

Dựng lại tài liệu WP5 theo 15 mã: `BaoCao/VanHoang/file_nop/20261016_WP5_KE_HOACH_DUNG_LAI_15_MA_v1.0.md`.
