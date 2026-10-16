# WP4 — Sổ mã pilot v1.1 (ĐÃ KHOÁ)

- **Ngày khoá:** 2026-10-16 · **Người quyết:** Bá Thành, quyết định 5b ngày 16/10 (sửa sổ mã khoá sau ý kiến D02,
  D03) · **Dòng sai lệch:** DEV-045 (v1.0: DEV-033) · **Người soạn:** trợ lý (Claude)
- **Tệp dữ liệu:** `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv` — 15 dòng, cùng cột với v1.0. **Chỉ hai ô khác
  v1.0**, đều ở cột `contradiction_notes` («Gợi ý «Loại trừ» khi»): N70 và N83 (mục 0).
- **Thay cho:** `WP4_CODEBOOK_v1.0.csv` và `WP4_CODEBOOK_v1.0.md` (giữ nguyên, không sửa) cho mọi lần dùng sau.
- 🔴 **Trạng thái duyệt:** hội đồng chọn mã ngày 16/10. Chữ các trường lấy từ sổ mã bác sĩ v1.3 (nháp AI từ v0.4,
  ba bác sĩ đã dùng ở buổi thử), cộng các câu gắn `[Hội đồng 16/10]`. **Chưa bác sĩ nào duyệt từng chữ.** Hai ô
  sửa ở v1.1 là chữ do hai bác sĩ (D02, D03) đề xuất, Bá Thành duyệt 16/10; **hội đồng WP4 duyệt chữ mới 16/10**
  (Bá Thành báo trong phiên; văn bản duyệt không có trong repo). Cột `review_status` của tệp CSV không đổi.
- Mọi ca trong dự án là **tổng hợp**. Sổ mã này không phải mã hoá hồ sơ bệnh án.

## 0. Thay đổi so với v1.0

Lỗi sổ mã (`taxonomy_error`): ca đào tạo TR08 kể «đã mổ cắt bỏ tử cung và cả hai buồng trứng». Sổ mã v1.0 chỉ cho
N70 «Loại trừ» khi cắt «hai phần phụ», và N83 không có vế cắt bỏ. D02, D03 cùng trả lời: lời kể đó đủ để «Loại
trừ» cả N70 và N83; sổ mã thiếu vế (tổng hợp `20261016_WP5_Y_KIEN_5A_5C_TONG_HOP_v1.0.md` mục 1).

| Mã | v1.0 | v1.1 |
|---|---|---|
| N70 | Nam giới (chỉ ghi khi lời kể gợi tới mã này); đã cắt bỏ tử cung và hai phần phụ | Nam giới (chỉ ghi khi lời kể gợi tới mã này); đã cắt bỏ tử cung và hai phần phụ (hoặc đã cắt tử cung và hai buồng trứng) |
| N83 | Nam giới (chỉ ghi khi lời kể gợi tới mã này) | Nam giới (chỉ ghi khi lời kể gợi tới mã này); đã cắt bỏ cả hai buồng trứng (hoặc đã cắt tử cung và hai buồng trứng / hai phần phụ) |

Câu chữ lấy từ đâu (nguyên văn ở `BaoCao/VanHoang/du_lieu/20261016_WP5_Y_KIEN_5A_5C_THO_v1.0.md`):
- **N70:** vế cũ giữ nguyên chữ v1.0. Vế thêm «(hoặc đã cắt tử cung và hai buồng trứng)» là nguyên văn D02 (dòng
  47–48). D03 viết «(hoặc đã cắt tử cung và cả hai buồng trứng)» (dòng 118–119): cùng nghĩa, chọn chữ của D02.
- **N83:** nguyên văn D02 (dòng 50–51), kể cả «(chỉ ghi khi lời kể gợi tới mã này)» vốn có ở v1.0. D03 viết cùng
  câu nhưng không có «/ hai phần phụ» và rút vế đầu còn «Nam giới» (dòng 120).
- Hai bác sĩ trả lời cùng khuôn; Bá Thành xác nhận 16/10 là hai ý kiến độc lập (nhật ký 16.31).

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

## 3. Chữ của v1.0 đã đổi so với sổ mã bác sĩ v1.3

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

`BaoCao/VanHoang/du_lieu/20261016_WP4_WP5_verify_v0.4.py` (đọc sổ mã này, sổ mã bác sĩ v1.5, đáp án v0.4):
**16 PASS, 0 FAIL.** Trên bản sao trong scratchpad, đưa một ô N83 của sổ mã bác sĩ về chữ cũ: 15 PASS, 1 FAIL đúng
ô đó; đặt N83 vừa «Ủng hộ» vừa «Loại trừ» ở TR08 của đáp án: 15 PASS, 1 FAIL đúng ca đó.

## 6. Kéo theo

- Sổ mã bác sĩ v1.5 (`20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv`): cùng hai ô (DEV-045).
- Đáp án đào tạo v0.4: TR08 thêm N83 «Loại trừ», loại ca vẫn `has_contradicted` (DEV-046).
- Bộ pilot: script phiếu v1.9 (phiếu v1.5), hướng dẫn v1.7 kèm Word, thư bác sĩ v1.6 (DEV-047).
