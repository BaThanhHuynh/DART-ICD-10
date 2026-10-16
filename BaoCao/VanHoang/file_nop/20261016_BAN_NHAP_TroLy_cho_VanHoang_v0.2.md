# Bản nháp WP4 · WP5 · WP6 cho Văn Hoàng — 2026-10-16

- **Người soạn:** trợ lý AI, theo lệnh Bá Thành (biên bản v1.7 QĐ5: hẹn Văn Hoàng nộp báo cáo khung sáu mục).
- 🔴 **Đây KHÔNG phải báo cáo của Văn Hoàng.** Nhiều việc dưới đây do trợ lý làm theo lệnh Bá Thành (nhật ký ghi
  rõ từng phiên). Văn Hoàng giữ phần mình đã làm hoặc đã duyệt, xoá phần còn lại, sửa mục 4–6 theo ý mình, rồi
  mới nộp dưới tên `BAOCAO_VanHoang_<YYYY-MM-DD>.md`. Mọi nội dung lâm sàng **chưa được bác sĩ duyệt từng chữ**.
- **Khung:** §4.2 của `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`. **Kỳ:** sau báo cáo `BAOCAO_VanHoang_2026-09-21.md`
  đến 16/10. Mọi ca là **tổng hợp**.

## 1. Đã làm

| WP | Việc | Tệp, dòng sai lệch |
|---|---|---|
| WP4 | Hội đồng chọn 15 mã, bỏ 7, gộp K81 vào K80; sổ mã khoá 16/10 | `du_lieu/20261016_WP4_SO_MA_UNG_VIEN_v0.5.csv`, `du_lieu/WP4_CODEBOOK_v1.0.csv` (DEV-032, DEV-033) |
| WP5 | Mã ẩn danh D01–D03 | `ma_an_danh.csv` (DEV-027) |
| WP5 | Buổi thử: vòng 1 (D01–D03, 20 ca) và vòng 2 (D01 gán lại 17 ca) ngày 14/10 | `du_lieu/20261014_WP5_VONG1_v1.0/`, `…_VONG2_v1.0/` |
| WP5 | Trao đổi 15/10: 7 ca lỗi do hướng dẫn, 3 ca khác biệt chuyên môn; gán lại 7 ca × 3 bác sĩ | `du_lieu/20261015_WP5_DEBRIEF_v1.0/`, `…_GAN_LAI_SAU_TRAO_DOI_v1.0/` (DEV-030) |
| WP5 | Khoá phiếu v1.3, sổ mã bác sĩ v1.3, hướng dẫn v1.5 | DEV-031 |
| WP5 | Đáp án v0.3 sau khi gộp K81 | `du_lieu/20261016_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.3.csv` (DEV-034) |
| WP5 | Dựng lại theo 15 mã: sổ mã bác sĩ v1.4, phiếu v1.4 (script v1.7), hướng dẫn v1.6 và bản Word, công cụ kiểm v0.3, thư v1.4 — **nháp** | DEV-035 đến DEV-039 |
| WP5 | Câu hỏi 5a–5c cho lần trao đổi sau | `file_nop/20261016_WP5_CAU_HOI_5A_5C_v1.0.md` |
| WP6 | Hồ sơ v0.3: dòng «Phân xử», danh sách người truy cập theo QĐ12–14 | `file_nop/20261016_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.3.md` |

## 2. Cách kiểm chứng

- `du_lieu/20261016_WP4_WP5_verify_v0.3.py`: **16 PASS, 0 FAIL**. Sửa một ô sổ mã bác sĩ trên bản sao: 1 FAIL đúng
  chỗ (nhật ký 16.17).
- Phiếu v1.4 điền thử theo đáp án v0.3, đọc bằng `doc`: 60 phiếu, 81 dòng điểm; `workbook_check` **ĐẠT, 0 vi phạm**
  (16.17).
- Ô KIỂM TRA phiếu v1.4, tính bằng thư viện `formulas` vì máy không có Excel: trống → «Chưa làm ca này»; điền đúng
  → «✓ Xong»; tổng 90, mã chính sai, thiếu ngày → đúng thông báo lỗi; tiến độ «1 / 20 ca» (16.21).

## 3. Chưa làm được

- Duyệt câu chữ hướng dẫn v1.6, rồi khoá hướng dẫn v1.6, phiếu v1.4, thư v1.4. Chưa mở phiếu bằng Excel thật để
  xem màu và phông.
- DEV-013 bước 2: bảng gán nhãn và bảng phân xử có thêm cột «ngoài sổ mã» không. Hiện kết quả này nằm ở
  `wp5_ngoai_so_ma.csv`, không nằm ở `annotations.csv`.
- Hồ sơ WP6 lên v1.0: còn bốn thông tin của đơn vị (A5) và kênh gửi nhận (nháp trả lời `ADJ01`, Q4).
- Chữ lâm sàng của sổ mã khoá chưa được bác sĩ duyệt từng chữ.

## 4. Giả định đã dùng

- Ví dụ «ghi mã nào» trong hướng dẫn v1.6 viết bằng mã X/Y/Z, vì ví dụ cụ thể soạn đầu tiên trùng đáp án ca đào
  tạo (16.17).
- Dòng N70 của sổ mã còn nhắc N73. Theo quyết định của nhóm, giữ chữ bản khoá; luật N70/N73 đặt ở hướng dẫn v1.6
  mục 2 (DEV-035).

## 5. Kết quả âm / điều không như mong đợi

- Sau buổi trao đổi, bất đồng **không giảm**: 7/7 ca gán lại lặp y nguyên (16.2).
- Gộp K81 làm `one_supported` lên 7, vượt trần 5: nới hạn mức thay vì viết lại ca (DEV-034).
- Đáp án lệch chữ của chính sổ mã ở hai chỗ: TR11 K35 (5a) và TR08 N70 «hai phần phụ» (5b). Bác sĩ ghi N83
  «Loại trừ» ở TR08 mà sổ mã không có căn cứ.
- Sổ mã khoá có 11 câu «X để trống hoặc conditional»: một ô cho hai câu trả lời, nên so với đáp án một câu trả lời
  thì bác sĩ «sai» dù đúng sổ mã (TR18 N10).
- Phiếu lưu bằng công cụ khác Excel không có giá trị tính sẵn của công thức, nên bước kiểm «✓ Xong» của `doc` không
  chạy được trên phiếu đó (DEV-028).

## 6. Đề xuất việc tiếp theo

1. Duyệt hướng dẫn v1.6 rồi khoá bộ v1.4/v1.6 — đây là việc chặn pilot (WP7).
2. Trả lời DEV-013 bước 2 trước pilot, vì nó quyết định cách ghi ca ngoài sổ mã ở bảng phân xử.
3. Rà hồ sơ WP6 v0.3 lên v1.0 khi có A5 và Bá Thành chọn kênh gửi nhận.
