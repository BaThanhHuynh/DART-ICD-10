# Ý kiến bác sĩ về 5a–5c — tổng hợp và phương án cho nhóm

- **Ngày:** 2026-10-16 · **Người soạn:** trợ lý (Claude) theo lệnh Bá Thành
- **Nguồn:** nguyên văn `BaoCao/VanHoang/du_lieu/20261016_WP5_Y_KIEN_5A_5C_THO_v1.0.md` (D02, D03); câu hỏi và phép
  đo ở `20261016_WP5_CAU_HOI_5A_5C_v1.0.md` mục 2–6.
- 🔴 **Có nhắc đáp án (RESEARCHER_ONLY). Không gửi bác sĩ.**
- **D01 chưa hỏi:** hỏi sau khi D01 nộp gói gán lại từ 28/10, để không neo D01 (TR02, TR08, TR11 nằm trong các ca
  gán lại).
- Mọi ca là **tổng hợp**.

## 1. Bảng ý kiến (mục 6 tệp câu hỏi)

| Câu | D02 | D03 | Đọc chung |
|---|---|---|---|
| 5a — TR11: K35 cần thêm gì | Ít nhất 2/3: đau khởi phát quanh rốn rồi khu trú hố chậu phải; đau tăng khi đi lại, ho, dằn xóc; buồn nôn/nôn sau đau, chán ăn. Có câu lời kể mẫu | Như D02: cùng ba nhóm, ít nhất 2/3 | Lời kể TR11 không có dấu hiệu nào trong ba nhóm. «Cần thêm» của bác sĩ đúng; «Ủng hộ» của đáp án không có căn cứ trong lời kể |
| 5b — TR08: N70 | Đủ để «Loại trừ»: cắt tử cung và hai buồng trứng ở tuổi mãn kinh gần như luôn cắt cả vòi trứng; người bệnh không nói «phần phụ» | Đủ, cùng lý do | Đáp án N70 «Loại trừ» đúng về lâm sàng; chữ sổ mã thiếu vế «hai buồng trứng» |
| 5b — TR08: N83 | Đủ: buồng trứng đã cắt thì không còn nang hay xoắn; sổ mã thiếu vế | Đủ; sổ mã có «khoảng trống» | Đáp án đang để trống N83 là thiếu; sổ mã thiếu vế cắt bỏ |
| 5c — TR02 K29 | Không có dữ kiện của K29; đồng ý để trống | Như D02 | Khớp đáp án và luật «Ghi mã nào» (hướng dẫn v1.6 mục 2) |
| 5c — TR17 N20 | «Bệnh thận» là nỗi lo của người bệnh, không phải dữ kiện; đồng ý để trống | Như D02 | Như trên |

Câu chữ sổ mã hai bác sĩ đề xuất (nguyên văn ở tệp thô):
- N70, cột «Loại trừ khi»: thêm «(hoặc đã cắt tử cung và hai/cả hai buồng trứng)».
- N83, cột «Loại trừ khi»: thêm «đã cắt bỏ cả hai buồng trứng (hoặc đã cắt tử cung và hai buồng trứng / hai phần phụ)».

## 2. Phương án cho nhóm — Bá Thành quyết

**5a — TR11.** Hai bác sĩ xác nhận chỗ hở nằm ở đáp án và lời kể, không nằm ở bác sĩ.
- A. Sửa đáp án: K35 thành «Cần thêm», ca thành `has_conditional`. **Đã đo — FAIL:** `two_supported` 3, dưới sàn 4;
  cần dòng nới hạn mức.
- B. Sửa lời kể TR11 (lời kể v0.2): thêm ít nhất hai nhóm dấu hiệu, ví dụ theo câu mẫu của D02. Đáp án và hạn mức
  giữ nguyên. Là ca mới, không so được với vòng 1.
- C. Giữ (B2 hiện tại), ghi là phát hiện có hai bác sĩ xác nhận.

**5b — TR08.** Đây là lỗi sổ mã (`taxonomy_error`): sổ mã khoá `WP4_CODEBOOK_v1.0` (DEV-033) thiếu vế cắt bỏ.
- Sửa sổ mã: sổ mã khoá v1.1 (cột «Loại trừ khi» của N70, N83), sổ mã bác sĩ v1.5, công cụ kiểm bản mới (vì
  `verify_v0.3` kiểm sổ mã bác sĩ khớp từng ô với bản khoá), đáp án v0.4 (TR08 thêm N83 «Loại trừ»; loại ca vẫn
  `has_contradicted`). Bộ khoá DEV-040 dùng sổ mã bác sĩ v1.4, nên pilot phải chuyển sang v1.5. Câu chữ lâm sàng của
  sổ mã chưa từng được bác sĩ duyệt từng chữ; đây là lần đầu có hai bác sĩ đề xuất chữ.
- Hoặc giữ sổ mã, ghi luật vào hướng dẫn bản sau (như cách làm với N70/N73 ở DEV-035).

**5c.** Không đổi gì. Hai bác sĩ xác nhận luật «Ghi mã nào» (B1).

## 3. Cần lưu ý trước khi dùng các ý kiến này

- **Hai câu trả lời gần như cùng một khuôn:** cùng ba nhóm dấu hiệu, cùng «ít nhất 2 trong 3», cùng câu đề xuất sửa
  sổ mã, cùng lý lẽ về «mô hình học máy». Nếu hai bác sĩ trao đổi với nhau hoặc dùng cùng một công cụ để soạn, đây
  gần với một ý kiến hơn là hai ý kiến độc lập. Nên hỏi lại nhẹ nhàng trước khi tính là hai xác nhận độc lập. Với
  pilot: nhãn phải gán độc lập, không có gợi ý từ mô hình nào (thư mời `ADJ01` cũng ghi điều này).
  **Bá Thành xác nhận 2026-10-16: ý kiến D02 và D03 là độc lập.** Tính là hai xác nhận.
- D03 ghi bệnh nhân TR08 «51 tuổi»; lời kể là 55 tuổi. Không đổi kết luận, ghi lại để khỏi chép nhầm.
- Hai câu trả lời nhắc «hướng dẫn v1.5»: đúng bản bác sĩ đang có; hướng dẫn v1.6 chưa gửi bác sĩ nào.
