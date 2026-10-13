# Đề xuất sổ mã cho bác sĩ v1.2 — rà cột «Khi nào loại trừ» theo QĐ-E

- **Ngày:** 2026-10-13 · **Người soạn:** trợ lý (Claude), theo lệnh Bá Thành (nhật ký 13.8, phiên B)
- **Trạng thái:** 🟡 **trợ lý rà, chờ Văn Hoàng duyệt.** Trợ lý không tự duyệt câu chữ chính nó viết.
  Chưa gửi gì cho bác sĩ.
- **Căn cứ:** QĐ-C, QĐ-E, QĐ-F (`20261013_WP5_BAO_CAO_DIEN_TAP_AI01_v1.0.md` mục 5); hướng dẫn v1.3
  mục 2. Sai lệch ghi ở DEV-025.
- **Tệp:** `du_lieu/20261013_WP5_SO_MA_CHO_BAC_SI_v1.2.csv` thay v1.1 (giữ nguyên, không sửa).

## 1. Kết quả

- Rà cột `contradiction_notes` của **cả 23 mã**. Nhật ký ghi «18 mã còn lại», nhưng v1.1 chỉ rà cột
  này ở K80 và N83, và báo cáo AI01 mục 6.2 lấy chính K35 làm ví dụ chưa rà.
- 31 vế: 7 chắc chắn (giữ) · 1 câu nhắc luật mã gộp (K80, giữ) · 3 vắng triệu chứng (bỏ) · 18
  nghiêng mã khác (chuyển sang `conditional_notes`) · 1 thêm mới · 1 cần quyết. Hai vế cuối gắn 🟡 ở bảng mục 3.
- 35 ô đổi: 19 ô `contradiction_notes`, 16 ô `conditional_notes`. Các cột khác giữ nguyên từng ký tự.
  Bốn mã giữ nguyên cột loại trừ: K81, N41, N70, N83.
- Mã không còn vế chắc chắn nào thì cột loại trừ ghi một câu chung: «Lời kể hiếm khi đủ chắc chắn để
  «Loại trừ» mã này: vắng triệu chứng thì để trống (hướng dẫn v1.3 mục 2)». Ô bỏ trống dễ bị đọc là
  thiếu dữ liệu.
- Vế chuyển sang `conditional_notes` ghi theo mẫu N83 của v1.1: «<dấu hiệu>: nghiêng <mã khác>, <mã
  này> để trống hoặc conditional».

## 2. Luật phân loại (QĐ-E)

| Loại | Khi nào | Xử lý ở v1.2 |
|---|---|---|
| chắc chắn | Cơ quan đã cắt bỏ ở **mọi** vị trí của mã; giới tính không thể mắc; lời kể nói rõ điều làm mã không thể có | Giữ ở cột loại trừ |
| vắng triệu chứng | Vế chỉ nói thiếu một dấu hiệu, hoặc lời kể không gợi tới mã | Bỏ; mã để trống (QĐ-C) |
| nghiêng mã khác | Vế là dấu hiệu dương của mã hoặc nhóm bệnh khác; mã này vẫn còn khả dĩ | Chuyển sang `conditional_notes` |

## 3. Bảng lý do từng vế

| Mã | Vế trong v1.1 | Loại | Xử lý ở v1.2 |
|---|---|---|---|
| A09 | Tiêu chảy kéo dài nhiều tháng, không sốt, đỡ đau sau đại tiện (nghiêng K58) | nghiêng mã khác | sang `conditional_notes`; «không sốt» là vắng triệu chứng nên bỏ |
| K21 | Đau khu trú hạ vị/hố chậu, không có triệu chứng thượng vị–ngực | vắng triệu chứng | bỏ: lời kể không gợi tới K21 thì để trống (QĐ-C) |
| K21 | Đau ngực khi gắng sức lan tay trái kèm vã mồ hôi (hướng tim mạch, ngoài sổ) | nghiêng mã khác | sang `conditional_notes` |
| K27 | Đau khu trú hố chậu phải | nghiêng mã khác | sang `conditional_notes` (nghiêng K35) |
| K27 | Sốt rét run kèm vàng da | nghiêng mã khác | sang `conditional_notes` (nghiêng K80, K81) |
| K29 | Đau quặn thắt lưng lan xuống bẹn kèm tiểu máu | nghiêng mã khác | sang `conditional_notes` (nghiêng N20) |
| K29 | Đau khu trú hố chậu phải | nghiêng mã khác | sang `conditional_notes` (nghiêng K35) |
| K30 | Có dấu hiệu báo động: sụt cân, nôn ra máu, phân đen, nuốt khó tăng dần; sốt; vàng da | nghiêng mã khác | sang `conditional_notes`: dấu hiệu báo động đòi tìm nguyên nhân thực thể, chưa làm K30 thành không thể có |
| K35 | Đã mổ cắt ruột thừa | chắc chắn | giữ: cơ quan đã cắt bỏ |
| K35 | Đau tái diễn nhiều tháng không sốt | vắng triệu chứng | bỏ: ví dụ chính báo cáo AI01 mục 6.2 nêu |
| K52 | Sốt cao; nhiều người cùng ăn cùng bị (hướng A09) | nghiêng mã khác | sang `conditional_notes`; yếu tố dịch tễ chưa phải điều chắc chắn (báo cáo AI01 mục 3, TR10) |
| K58 | Sụt cân, phân lẫn máu, sốt, đánh thức về đêm, khởi phát mới trên 50 tuổi (hướng nguyên nhân thực thể) | nghiêng mã khác | sang `conditional_notes`: dấu hiệu báo động, chưa làm K58 thành không thể có |
| K59 | Tiêu chảy cấp kèm sốt | nghiêng mã khác | sang `conditional_notes` (nghiêng A09) |
| K60 | Phân đen, máu trộn lẫn phân kèm sụt cân (ngoài bệnh hậu môn đơn thuần) | nghiêng mã khác | sang `conditional_notes`: có thể đi kèm bệnh hậu môn, chưa loại được |
| K64 | Phân đen hoặc máu trộn lẫn phân, sụt cân | nghiêng mã khác | sang `conditional_notes`: có thể đi kèm trĩ, chưa loại được |
| K80 | (v1.1) Đã cắt túi mật chưa đủ để «Loại trừ» K80… | luật mã gộp | giữ: câu nói khi nào **không** được «Loại trừ», đúng luật mã gộp |
| K80 | (v1.1) Đau nóng rát thượng vị đỡ khi ăn…: nghiêng K29 hoặc K27; để trống K80 | nghiêng mã khác | sang `conditional_notes` cho cùng cách với 22 mã kia |
| K81 | Đã mổ cắt túi mật | chắc chắn | giữ: cơ quan đã cắt bỏ, K81 chỉ ở túi mật |
| K85 | Đau âm ỉ kéo dài nhiều năm, đỡ khi ăn | nghiêng mã khác | sang `conditional_notes` (nghiêng K27) |
| N10 | Đau quặn từng cơn lan xuống bẹn, không sốt (nghiêng N20) | nghiêng mã khác | sang `conditional_notes` |
| N20 | Triệu chứng hoàn toàn liên quan bữa ăn (ợ chua, đầy bụng), không có dấu hiệu tiết niệu | vắng triệu chứng | bỏ: lời kể không gợi tới N20 thì để trống (QĐ-C) |
| N30 | Sốt cao rét run kèm đau hông lưng rõ (nghiêng N10 hơn là N30 đơn thuần) | nghiêng mã khác | sang `conditional_notes`, kèm luật hai tầng một bệnh (QĐ-F) |
| N39 | Có dữ kiện định vị rõ (hướng N30 hoặc N10) | nghiêng mã khác | sang `conditional_notes`: là luật chọn mã vị trí, không phải điều làm N39 không thể có |
| N41 | Người bệnh là nữ | chắc chắn | giữ: giới tính không thể mắc |
| N70 | Nam giới | chắc chắn | giữ: giới tính không thể mắc |
| N70 | Đã cắt bỏ tử cung và hai phần phụ | chắc chắn | giữ: N70 gồm vòi trứng và buồng trứng, cả hai đã cắt |
| N83 | (v1.1) Nam giới | chắc chắn | giữ: giới tính không thể mắc |
| N94 | Đau không liên quan chu kỳ kinh, kèm sốt | nghiêng mã khác | sang `conditional_notes`: N94 còn gồm đau không theo chu kỳ (ví dụ đau khi giao hợp) |
| N94 | Nam giới | thêm mới | 🟡 thêm: giới tính không thể mắc, cùng cách N70, N83, O00 — chờ duyệt |
| O00 | Nam giới | chắc chắn | giữ: giới tính không thể mắc |
| O00 | Đã cắt tử cung | cần quyết | 🟡 đổi thành «đã cắt tử cung và hai phần phụ»: chửa ngoài tử cung nằm ở vòi trứng, buồng trứng, ổ bụng; cắt tử cung đơn thuần không bỏ hết các vị trí đó (luật mã gộp) — chờ duyệt |

## 4. Ba điểm cần quyết

1. **O00 «đã cắt tử cung»** (Văn Hoàng). Chửa ngoài tử cung nằm ở vòi trứng, buồng trứng hoặc ổ bụng.
   Cắt tử cung đơn thuần không bỏ hết các vị trí đó, nên theo luật mã gộp của hướng dẫn v1.3 chưa đủ
   «chắc chắn». Đề xuất: «đã cắt tử cung và hai phần phụ». Nếu giữ câu cũ theo thói quen lâm sàng,
   cần ghi lý do, vì nó trái luật mã gộp.
2. **N94 thêm «Nam giới»** (Văn Hoàng). Cùng cách N70, N83, O00. Theo QĐ-C, mã không thể mắc vì giới
   mà lời kể không gợi tới thì vẫn để trống, nên vế này hiếm khi được dùng.
3. **Ví dụ «đã cắt buồng trứng → ghi N83 «Loại trừ»»** (Bá Thành). Câu này nằm ở hướng dẫn v1.3
   mục 2 và thư v1.1, không nằm trong sổ mã. Nó trái luật mã gộp: N83 gồm cả vòi trứng và dây chằng
   rộng. Đề xuất đổi thành «đã mổ cắt ruột thừa → ghi K35 «Loại trừ»», trùng vế chắc chắn của K35
   trong sổ mã. Sửa câu này là sửa hướng dẫn và thư, nên chưa làm. Cần chọn số hiệu bản: hướng dẫn
   v1.3 mục 7 đã dành v1.4 cho bản sau debrief.
   **Đã quyết** (Bá Thành, 13/10): đổi sang K35, làm hướng dẫn v1.4 và thư v1.2 (DEV-026).

## 5. Soát lại 7 ô của v1.1

- `conditional_notes` của K30, K35, K80, K85, N83 và `contradiction_notes` của N83: khớp QĐ-D,
  QĐ-E. Giữ nguyên.
- `contradiction_notes` của K80: giữ vế «đã cắt túi mật chưa đủ…» (đúng luật mã gộp). Vế «nghiêng K29
  hoặc K27» chuyển sang `conditional_notes`, cho cùng cách với 22 mã kia.

## 6. Thấy khi rà, chưa sửa (ngoài QĐ-E)

`conditional_notes` của 8 mã còn nhắc nội soi, xét nghiệm hoặc hình ảnh như điều kiện: K21 (nuốt
khó), K27, K29, K52, K58, N20, N41, O00. QĐ-D chỉ sửa K30, K80, K85, N83. Hướng dẫn v1.3 mục 2 đã nói
cột này không lấn được định nghĩa «Ủng hộ», nên phiếu vẫn dùng được. Muốn đồng bộ thì cần một quyết
định kiểu QĐ-D cho 8 mã này.

## 7. Phiếu D01–D03 v1.2

Dựng bằng `tao` của `du_lieu/20261013_WP5_phieu_bac_si_v1.3.py`. Script này giống v1.2, chỉ đổi đường
dẫn sổ mã và tên phiếu; `doc` không đổi. So từng phiếu với v1.1: 22 trang cùng tên; 101 công thức,
140 luật danh sách thả, 80 khối tô màu, 21 trang khoá đều trùng. Chỉ trang «Sổ mã» khác, đúng 35 ô
của sổ mã. Không chạy lại kiểm bằng Excel thật, vì công thức và luật kiểm không đổi (cùng lý do
nhật ký 13.4).

Thư v1.2 thêm vào gói sau khi quyết mục 4.3: trỏ hướng dẫn v1.4, sổ mã v1.2, `doc` của script v1.3,
và dùng ví dụ K35 (DEV-026).
