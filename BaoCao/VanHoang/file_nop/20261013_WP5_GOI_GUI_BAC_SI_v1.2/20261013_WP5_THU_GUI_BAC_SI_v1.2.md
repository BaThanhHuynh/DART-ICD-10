# Thư gửi bác sĩ — buổi thử hướng dẫn gán nhãn (bản dán vào email)

- **Ngày soạn:** 2026-10-13 · **Người gửi:** Bá Thành (biên bản v1.5 QĐ9)
- **Thay cho:** thư mời ở `20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` mục 2. Thư cũ hẹn 06/10–17/10,
  hạn đó đã qua. Thư này gộp lời mời và tài liệu làm việc vào một lần gửi. Cũng thay cho gói
  `20261012_WP5_GOI_GUI_BAC_SI_v1.0/` và `20261013_WP5_GOI_GUI_BAC_SI_v1.1/` (giữ nguyên, không sửa).
- **Theo hướng dẫn v1.4** (`20261013_WP5_ANNOTATION_PROTOCOL_v1.4.md`) và sổ mã v1.2
  (`20261013_WP5_SO_MA_CHO_BAC_SI_v1.2.csv`). So với v1.2, mục 2 đổi cách hiểu «Ủng hộ», «Cần thêm
  thông tin», «Loại trừ» sau buổi diễn tập AI01 (DEV-024); v1.4 chỉ đổi một ví dụ (DEV-026). Phiếu Excel và phần «Hướng dẫn chi tiết»
  dưới đây trình bày lại các luật đó (mục 2–6 của hướng dẫn).
- 🟡 **Chưa gửi:** chờ Văn Hoàng duyệt sổ mã v1.2 (35 ô, hai vế O00 và N94) và hướng dẫn v1.4
  (`20261013_WP5_DE_XUAT_SO_MA_v1.2.md`). Gửi đi là việc của Bá Thành.

## Cách gửi (cho người gửi, không dán vào email)

1. Chọn bác sĩ gán nhãn chính, nhận mã **D01**: người chắc chắn rảnh khoảng hai tuần sau, vì
   chỉ người này gán lại. Hai người còn lại nhận **D02**, **D03** (`ma_an_danh.csv`).
2. Gửi **ba email riêng**, không CC chung, để ba người gán độc lập và giữ ẩn danh.
3. Mỗi email: dán tiêu đề và thân thư đúng mẫu (mẫu A cho D01, mẫu B cho D02 và D03), điền
   `[tên]` và `[số điện thoại]`, đính kèm **đúng một** tệp Excel mang mã của người đó.
4. Gửi xong: ghi bảng mã ↔ tên ở chỗ ngoài repo (QĐ12). **Không lưu tên bác sĩ vào repo.** Báo
   Văn Hoàng ghi `trang_thai`, `ngay_cap` cho mã đó trong
   `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv`.
5. Nhận tệp về: đọc ra CSV rồi kiểm, bằng hai lệnh dưới. Lệnh thứ nhất từ chối nếu còn ca nào
   chưa hiện «✓ Xong», và không ghi đè thư mục đã có.

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261013_WP5_phieu_bac_si_v1.3.py doc --ra <thư mục mới> <tệp D01> <tệp D02> <tệp D03>
```

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu <thư mục mới>
```

---

## Mẫu B — gửi D02 và D03

**Tiêu đề:** Nhờ anh/chị đọc 20 ca bệnh ngắn — thử hướng dẫn gán nhãn, tối đa 3 giờ

Kính gửi Bác sĩ [tên],

Nhóm nghiên cứu DART-ICD nhờ anh/chị một việc: đọc 20 lời kể bệnh ngắn và cho biết anh/chị
nghĩ tới nhóm bệnh nào. Đây là buổi thử bản hướng dẫn của chúng tôi, **không phải đánh giá
anh/chị**. Cả 20 ca đều do nhóm tự dựng, không phải bệnh nhân thật.

**Tóm tắt — mọi thứ nằm trong một tệp Excel đính kèm**

1. Mở tệp bằng Excel trên máy tính. Mã của anh/chị đã ghi sẵn.
2. Mỗi ca một trang. Đọc lời kể, trả lời 2 câu hỏi, rồi chọn nhận định cho những mã anh/chị
   nghĩ tới.
3. Chia 100 điểm cho các mã «Ủng hộ». Chọn mã chính.
4. Ô **KIỂM TRA** cuối trang hiện «✓ Xong» màu xanh là xong ca đó.
5. Xong 20 ca: lưu tệp, trả lời email này kèm tệp.

**Thời gian.** Tối đa 3 giờ cho cả 20 ca. Làm nhiều lần cũng được, tệp giữ nguyên phần đã
điền. Xin gửi lại trong vòng **7 ngày** kể từ khi nhận thư. Nếu thấy sắp vượt 3 giờ, xin dừng
và báo chúng tôi: đó là dấu hiệu hướng dẫn cần sửa, không phải lỗi của anh/chị.

**Hướng dẫn chi tiết**

*Mở tệp*
- Nếu Excel hiện thanh vàng «Chế độ xem được bảo vệ» (Protected View), bấm «Cho phép chỉnh
  sửa» (Enable Editing).
- Ô nền vàng nhạt là ô để điền. Bấm vào ô có danh sách sẽ thấy mũi tên nhỏ bên phải để chọn.
  Muốn bỏ một lựa chọn: chọn ô đó rồi bấm phím Delete.
- Trang «Bắt đầu» có bảng tiến độ; bấm tên ca để nhảy tới ca đó.

*Hai câu hỏi đầu mỗi ca*
- **Câu 1 — Lời kể có đủ thông tin không?** Chọn «Không đủ» chỉ khi lời kể quá ít để ủng hộ bất
  kỳ mã nào. Khi đó không có mã «Ủng hộ» nào, nhưng vẫn được ghi mã «Cần thêm thông tin».
- **Câu 2 — Chẩn đoán nghĩ tới có nằm ngoài 23 mã không?** Nếu có, chọn «Có» và ghi ngắn chẩn
  đoán đó. Trường hợp này xin **đừng** chọn «Không đủ» ở câu 1: lời kể không thiếu, chỉ là
  danh sách mã không có.

*Bảng 23 mã — chỉ điền những mã anh/chị có ý kiến, mã không nghĩ tới thì để trống*
- **Ủng hộ:** lời kể có dấu hiệu dương cho nhóm bệnh này. **Không đòi** kết quả xét nghiệm, nội soi
  hay hình ảnh, vì lời kể không bao giờ có các kết quả đó. Cột «Gợi ý «Cần thêm thông tin» khi» ở
  trang «Sổ mã» không lấn được định nghĩa này.
- **Cần thêm thông tin:** lời kể gợi tới nhóm bệnh này nhưng thiếu dấu hiệu dương chủ chốt; phải
  hỏi thêm, khám hoặc xét nghiệm mới nói được.
- **Loại trừ:** chỉ khi **chắc chắn**: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói
  rõ điều làm nhóm bệnh này không thể có. **Vắng** một triệu chứng chính (ví dụ «không sốt») chưa
  đủ — để trống. Mã gộp nhiều vị trí (ví dụ K80 gồm sỏi túi mật và sỏi ống mật chủ) chỉ «Loại trừ»
  khi loại được mọi vị trí.
- **Ghi mã nào:** chỉ ghi mã mà lời kể có dữ kiện cụ thể làm mã đó đáng xét (ví dụ: đã mổ cắt
  ruột thừa → ghi K35 «Loại trừ»). Không rà cả cột «Dễ nhầm với» của sổ mã. Mã không thể mắc vì giới
  hoặc tuổi mà lời kể không gợi tới thì để trống.
- **Hai mã cùng một bệnh cảnh:** hai tầng của một bệnh (viêm bàng quang lan lên thận) hoặc nguyên
  nhân và hậu quả (sỏi mật gây viêm tụy): mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia điểm
  theo mức tin.
- Mô tả đầy đủ từng mã ở trang «Sổ mã» (phạm vi, khi nào ủng hộ, khi nào loại trừ, mã dễ nhầm).

*Điểm và mã chính*
- Chia đúng **100 điểm** cho các mã «Ủng hộ», theo mức anh/chị tin vào từng mã. Ngang nhau thì
  chia đều: hai mã 50–50, ba mã 34–33–33.
- Mã «Cần thêm thông tin» và «Loại trừ» **không có điểm**.
- **Mã chính** là mã «Ủng hộ» có điểm cao nhất; hoà điểm thì chọn một trong các mã đó. Không có
  mã «Ủng hộ» nào thì để trống ô mã chính.

*Ngày, thời gian, ghi chú*
- Ngày gán: gõ dạng ngày/tháng/năm.
- Thời gian: số phút làm **riêng ca đó**, không tính lúc nghỉ. Ước lượng là được.
- Ô «Câu hỏi hoặc chỗ khó»: ghi ngay khi gặp. Ví dụ hướng dẫn chỗ nào chưa rõ, mô tả mã nào
  sai hoặc thiếu, ca nào khó và vì sao. Đây là phần chúng tôi cần nhất.

*Ô KIỂM TRA*
- Xanh «✓ Xong»: xong ca. Vàng «Còn thiếu…»: còn ô chưa điền. Đỏ «Lỗi…»: ô nói rõ cần sửa gì,
  ví dụ tổng điểm chưa bằng 100.

**Ba điều xin anh/chị lưu ý**

- **Làm độc lập.** Xin chưa trao đổi về các ca với các bác sĩ khác cho tới buổi trao đổi chung.
- **Không có đáp án đúng sẵn.** Chúng tôi muốn biết anh/chị thật sự nghĩ gì khi đọc lời kể.
- **Ẩn danh.** Tên anh/chị không xuất hiện trong tệp hay dữ liệu nào. Chỉ trưởng nhóm giữ bảng
  đối chiếu mã với tên.

**Sau đó.** Khi cả ba bác sĩ đã gửi lại, chúng tôi mời một buổi trao đổi ngắn để nghe chỗ nào
trong hướng dẫn gây khó.

Nếu anh/chị không tham gia được, xin trả lời một dòng để chúng tôi mời người khác.

Trân trọng,
Bá Thành — trưởng nhóm nghiên cứu DART-ICD
[số điện thoại]

---

## Mẫu A — gửi D01

Giống hệt mẫu B, thêm đúng một đoạn ngay sau đoạn «**Sau đó.** …»:

> **Gán lại.** Khoảng hai tuần sau (ít nhất 14 ngày), chúng tôi nhờ anh/chị gán lại một số ca
> theo thứ tự mới, tối đa 2 giờ. Khoảng cách 14 ngày là cố định, để lần sau không bị ảnh hưởng
> bởi trí nhớ về lần trước.
