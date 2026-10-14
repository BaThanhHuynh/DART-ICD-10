# Năm sửa đổi sau vòng 1 và vòng 2 — bản nháp cho buổi trao đổi

- **Ngày:** 2026-10-14 · **Người soạn:** trợ lý (Claude) theo lệnh Bá Thành · **Theo:** báo cáo vòng 1
  mục 4 (`20261014_WP5_BAO_CAO_VONG1_v1.0.md`), báo cáo vòng 2 (`20261014_WP5_BAO_CAO_VONG2_v1.0.md`)
- 🟡 **Tất cả là NHÁP, chưa khoá, chưa gửi.** Bác sĩ vẫn dùng hướng dẫn v1.4, sổ mã v1.2, phiếu v1.2.
  Hướng dẫn v1.4 mục 7: nguyên nhân bất đồng do buổi trao đổi quyết, có bác sĩ. Nên mục nào được xác
  nhận là `guideline_error` hay `taxonomy_error` thì mới khoá mục đó.
- Mọi ca là **tổng hợp**.

## 1. Bốn mục đã soạn thành tệp

| # | Sửa | Tệp nháp | Thay cho (giữ nguyên) | Đã kiểm |
|---|---|---|---|---|
| 1 | Trang «Bắt đầu» của phiếu: bước 3 thêm câu «Ghi mã nào». Quy tắc 4: luật «Loại trừ». Quy tắc 5: mã không thể mắc vì giới hoặc tuổi mà lời kể không gợi tới thì để trống. Quy tắc 1: không có tỷ lệ cố định khi chia điểm | `du_lieu/20261014_WP5_phieu_bac_si_v1.6.py` (phiếu vòng 1 mang số v1.3, phiếu gán lại v1.1) | `…_v1.5.py` | Dựng phiếu D01–D03 và phiếu gán lại D01: chạy được. So với phiếu v1.2 chỉ khác trang «Bắt đầu» và trang «Sổ mã»; 20 trang ca giống hệt. Công thức tiến độ trỏ đúng 20 ca. `doc` đọc lại 3 phiếu vòng 1 cho CSV giống hệt |
| 2 | Sổ mã, cột «Loại trừ khi» của N41, N70, N83, N94, O00: thêm «(chỉ ghi khi lời kể gợi tới mã này)» sau vế giới | `du_lieu/20261014_WP5_SO_MA_CHO_BAC_SI_v1.3.csv` | `…_v1.2.csv` | Đúng 5 ô khác v1.2, 23 dòng |
| 3 | Hướng dẫn mục 3, quy tắc 1: «Không có tỷ lệ cố định giữa nguyên nhân và biến chứng, hay giữa hai tầng của một bệnh: chia theo mức tin vào từng mã.» Mục 1 trỏ sổ mã v1.3 | `file_nop/20261014_WP5_ANNOTATION_PROTOCOL_v1.5.md` | `…_v1.4.md` | Đọc diff: chỉ phần đầu tệp, mục 1, mục 3, mục 7 |
| 4 | Thư: bỏ câu hứa `doc` «từ chối nếu còn ca chưa ✓ Xong»; `doc` v1.6 và `workbook_check` cùng bắt buộc; nói rõ tệp lưu ngoài Excel thì ô KIỂM TRA không tính. Thân thư thêm câu chia điểm và câu «xin điền bằng Excel» | `file_nop/20261014_WP5_GOI_GUI_BAC_SI_v1.3/20261014_WP5_THU_GUI_BAC_SI_v1.3.md` | thư v1.2 | Đọc diff. Gói chưa có phiếu: dựng lúc khoá, lệnh ở thư «Cách gửi» bước 0 |

Mục 1 và 2 sửa **cùng một lỗi**: luật QĐ-C đã có ở hướng dẫn mục 2, nhưng phiếu và sổ mã không truyền
được. Mục 2 trong hướng dẫn **không đổi chữ nào**.

**Cố ý chưa đụng:** 17 chỗ «hướng dẫn v1.3» trong sổ mã (ví dụ ô `conditional_notes` của N83). Việc
này cần Văn Hoàng đồng ý (nhật ký 14.2), nên sổ mã v1.3 giữ nguyên các chỗ đó.

## 2. Mục 5 — đáp án thiết kế: cần buổi trao đổi quyết, chưa sửa tệp

Đáp án (`du_lieu/20261013_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.2.csv`) là nội dung lâm sàng. Mỗi
câu hỏi dưới đây có phương án và ảnh hưởng **đã đo**. Tôi đã chạy `20261013_WP4_WP5_verify_v0.2.py`
trên bản sao đã sửa trong scratchpad; bản gốc vẫn 15 PASS, 0 FAIL.

Hạn mức phân bổ loại ca hiện tại (DEV-024): `one_supported` 5 (trần 5), `has_conditional` 5 (trần 5),
`two_supported` 4 (sàn 4), `has_contradicted` 3, `insufficient` 2, `out_of_codebook` 1. Vì vậy hầu
như mọi sửa đáp án làm đổi loại ca đều vượt hạn mức.

### 5a. TR11 — thiết kế K35 và N70 cùng «Ủng hộ»; cả ba bác sĩ: N70 «Ủng hộ», K35 «Cần thêm»

| Phương án | Ảnh hưởng đã đo |
|---|---|
| A. Sửa đáp án: K35 thành «Cần thêm», ca thành `has_conditional` | **FAIL**: `two_supported` 3 < sàn 4, `has_conditional` 6 > trần 5. Cần dòng sai lệch nới hạn mức |
| B. Sửa lời kể: thêm dấu hiệu dương của K35 (ví dụ đau khởi đầu quanh rốn rồi khu trú hố chậu phải) | Đáp án và hạn mức giữ nguyên. Là ca mới: lời kể v0.2, không so được với vòng 1 |
| C. Giữ nguyên, ghi là phát hiện: ba bác sĩ thống nhất với nhau, khác thiết kế | Không đổi tệp. Hỏi bác sĩ ở buổi trao đổi vì sao K35 chỉ «Cần thêm» |

### 5b. TR08 — thiết kế N70 «Loại trừ» vì «đã cắt tử cung và hai buồng trứng»

Sổ mã (v1.2 và v1.3) chỉ cho N70 «Loại trừ» khi «đã cắt bỏ tử cung và **hai phần phụ**». Phần phụ gồm
cả vòi trứng, và lời kể không nói tới vòi trứng. Đáp án vì vậy trái luật mã gộp của chính hướng dẫn
mục 2. Nhưng cả ba bác sĩ đều ghi N70 «Loại trừ» (cùng N83, O00; D03 thêm N94 ở vòng 1, D01 thêm N94
ở vòng 2). Tức bác sĩ đọc «cắt hai buồng trứng» là đủ. Đây là câu hỏi lâm sàng cho buổi trao đổi.

| Phương án | Ảnh hưởng đã đo |
|---|---|
| A. Sửa lời kể: «cắt tử cung và hai phần phụ» | Đáp án và hạn mức giữ nguyên. Ca mới (lời kể v0.2). N83 vẫn chỉ có vế «Nam giới», nên muốn N83 «Loại trừ» hợp lệ thì sổ mã phải thêm vế cắt bỏ |
| B. Sửa đáp án: bỏ N70 khỏi «Loại trừ», ca thành `one_supported` | **FAIL**: `one_supported` 6 > trần 5. Cần dòng sai lệch |
| C. Sửa luật: nới vế «hai phần phụ» của N70 và O00 nếu bác sĩ xác nhận cắt hai buồng trứng là đủ | Đổi sổ mã (`taxonomy_error`), đáp án giữ nguyên |

### 5c. Phạm vi «Cần thêm thông tin» của đáp án (báo cáo vòng 1 mục 2.2)

Có 7 mục «Cần thêm» ngoài thiết kế: TR02 K29, TR05 K81, TR10 K52, TR14 K27, TR15 K27, TR17 N20,
TR18 N10. Tất cả đều nằm ở cột «Dễ nhầm với».

| Phương án | Ảnh hưởng đã đo |
|---|---|
| A. Thêm 7 mã vào `design_A_cond` | Loại ca không đổi. Nhưng **FAIL** «mã ngoài shortlist» ở K52 (TR10) và K27 (TR14, TR15): `verify_v0.2` vẫn kiểm theo sổ mã nháp `20260910_WP4_CODEBOOK_DRAFT_v0.1.csv`, không theo 23 mã gửi bác sĩ. Phải sửa công cụ kiểm trước (bản mới) |
| B. Giữ đáp án; coi câu «Ghi mã nào» lên trang «Bắt đầu» (mục 1) là cách sửa | Không đổi tệp. Kiểm lại ở lần gán lại 5–10 ca khó (hướng dẫn mục 7) |
| C. Buổi trao đổi phân loại từng mục | Có thể ra một phần A, một phần B |

**Thấy khi đo, chưa sửa:** `verify_v0.2` kiểm đáp án theo sổ mã nháp v0.1, lệch với sổ mã 23 mã đang
dùng. Không ảnh hưởng đáp án hiện tại (15 PASS), nhưng chặn mọi đáp án dùng K52 hay K27.

## 3. Khi khoá — mỗi mục cần

1. Đổi dòng 🟡 NHÁP thành ngày khoá, trong cả bốn tệp.
2. Một dòng sai lệch (nguyên tắc 6.1.6). Có thể gộp mục 1–4 vào một dòng: «phiếu v1.3, sổ mã v1.3,
   hướng dẫn v1.5, thư v1.3 thay v1.2/v1.2/v1.4/v1.2 sau buổi trao đổi; nguyên nhân: …». Mục 5 mỗi
   phương án được chọn một dòng riêng, vì A ở 5a, B ở 5b và A ở 5c đổi hạn mức hoặc công cụ kiểm.
3. Dựng phiếu theo thư «Cách gửi» bước 0.
4. Ghi `CHANGELOG.md` theo bốn nhóm: mã (v1.6), dữ liệu (sổ mã, đáp án), protocol (hướng dẫn, thư),
   kết quả (không có).

## 4. Câu hỏi đưa ra buổi trao đổi

1. Ba bác sĩ có đồng ý luật «giới hoặc tuổi không gợi tới thì để trống» không, hay muốn ghi «Loại
   trừ» cho rõ? (mục 1–2)
2. TR11: vì sao K35 chỉ «Cần thêm»? Lời kể thiếu gì? (5a)
3. TR08: «cắt tử cung và hai buồng trứng» đã đủ để loại N70, N83, O00 chưa? (5b)
4. 7 mục «Cần thêm» ở 5c: mỗi mục có dữ kiện cụ thể nào trong lời kể làm mã đó đáng xét không?
5. TR05: chia 80/20 hay 70/30 K85–K80. Câu ở mục 3 hướng dẫn v1.5 có đủ không?
