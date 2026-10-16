# Thư gửi bác sĩ — buổi thử hướng dẫn gán nhãn (bản dán vào email)

- **Ngày soạn:** 2026-10-16 · **Người gửi:** Bá Thành (biên bản v1.5 QĐ9)
- **Khoá 2026-10-16 (DEV-047), chưa gửi.** Thay thư v1.5 (khoá DEV-044, giữ nguyên) theo quyết định 5b của Bá
  Thành 16/10 (sổ mã khoá `WP4_CODEBOOK_v1.1`, DEV-045). Bá Thành duyệt; Văn Hoàng duyệt câu chữ 16/10 (Bá Thành báo trong phiên). Gói này
  chưa có phiếu: phiếu v1.5 dựng lúc gửi, bằng lệnh ở «Cách gửi» bước 0. Bản Word hướng dẫn v1.7 nằm cùng thư mục.
- **Thay cho:** thư v1.5 (`20261016_WP5_GOI_GUI_BAC_SI_v1.4/`, giữ nguyên, không sửa) cho mọi lần gửi
  sau. Không dùng cho gói gán lại D01 từ 28/10: gói đó vẫn dùng phiếu 23 mã (biên bản v1.7 QĐ6).
- **Theo hướng dẫn v1.7** (`20261016_WP5_ANNOTATION_PROTOCOL_v1.7.md`) và sổ mã v1.5
  (`20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv`).
- **Thay đổi so với v1.5:** «Cách gửi» dựng và đọc phiếu v1.5 bằng `20261016_WP5_phieu_bac_si_v1.9.py`: trang «Sổ
  mã» theo sổ mã bác sĩ v1.5, cột «Loại trừ khi» của N70, N83 thêm vế cắt hai buồng trứng (DEV-045). Bản Word đính
  kèm là hướng dẫn v1.7. Thân thư không đổi.
- **Thay đổi của v1.5 so với v1.4:** đính kèm thêm bản Word hướng dẫn v1.6 (biên bản v1.8 QĐ4); «Cách gửi» dựng và đọc
  phiếu bằng `20261016_WP5_phieu_bac_si_v1.8.py`, kiểm bằng `20261016_WP5_workbook_check_v1.3.py` (DEV-042). Phiếu
  vẫn là v1.4.
- **Thay đổi của v1.4 so với v1.3:**
  - «Cách gửi»: phiếu v1.4 dựng và đọc bằng `20261016_WP5_phieu_bac_si_v1.7.py`.
  - Thân thư: «23 mã» thành «15 mã». Đoạn «Ghi mã nào» viết lại theo hướng dẫn v1.6 mục 2, ví dụ dạng mã
    X/Y/Z. Thêm ba luật của hội đồng 16/10 (N70 và N73, nhiễm khuẩn tiết niệu không rõ vị trí, K21) và
    cờ bắt buộc ở mục «Ngày, thời gian, ghi chú».

## Cách gửi (cho người gửi, không dán vào email)

0. Dựng phiếu (lúc khoá; thư mục ra phải chưa có):

```bash
uv run --no-project --with openpyxl python BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.9.py tao --ra BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.5/phieu D01 D02 D03
```

1. Chọn bác sĩ gán nhãn chính, nhận mã **D01**: người chắc chắn rảnh khoảng hai tuần sau, vì
   chỉ người này gán lại. Hai người còn lại nhận **D02**, **D03** (`ma_an_danh.csv`).
2. Gửi **ba email riêng**, không CC chung, để ba người gán độc lập và giữ ẩn danh.
3. Mỗi email: dán tiêu đề và thân thư đúng mẫu (mẫu A cho D01, mẫu B cho D02 và D03), điền
   `[tên]` và `[số điện thoại]`, đính kèm **đúng hai** tệp: tệp Excel mang mã của người đó và bản Word `20261016_WP5_HUONG_DAN_GAN_NHAN_v1.7.docx`.
4. Gửi xong: ghi bảng mã ↔ tên ở chỗ ngoài repo (QĐ12). **Không lưu tên bác sĩ vào repo.** Báo
   Văn Hoàng ghi `trang_thai`, `ngay_cap` cho mã đó trong
   `BaoCao/VanHoang/du_lieu/20260921_WP5_WORKBOOK_v1.2/ma_an_danh.csv`.
5. Nhận tệp về: đọc ra CSV rồi kiểm, bằng hai lệnh dưới, **cả hai đều bắt buộc**. Lệnh thứ nhất
   không ghi đè thư mục đã có. Nó từ chối trang ca báo lỗi, nhưng tệp lưu ngoài Excel (ví dụ
   openpyxl) không có giá trị của ô KIỂM TRA; khi đó nó in «CANH BAO» kèm số trang và tên tệp, và
   lệnh thứ hai là bước kiểm duy nhất cho các trang đó. Chỉ nhận dữ liệu khi lệnh thứ hai báo «DAT».

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261016_WP5_phieu_bac_si_v1.9.py doc --ra <thư mục mới> <tệp D01> <tệp D02> <tệp D03>
```

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261016_WP5_workbook_check_v1.3.py --du-lieu <thư mục mới>
```

---

## Mẫu B — gửi D02 và D03

**Tiêu đề:** Nhờ anh/chị đọc 20 ca bệnh ngắn — thử hướng dẫn gán nhãn, tối đa 3 giờ

Kính gửi Bác sĩ [tên],

Nhóm nghiên cứu DART-ICD nhờ anh/chị một việc: đọc 20 lời kể bệnh ngắn và cho biết anh/chị
nghĩ tới nhóm bệnh nào. Đây là buổi thử bản hướng dẫn của chúng tôi, **không phải đánh giá
anh/chị**. Cả 20 ca đều do nhóm tự dựng, không phải bệnh nhân thật.

**Tóm tắt — anh/chị điền phiếu trong tệp Excel đính kèm; bản Word đính kèm là hướng dẫn đầy đủ, đọc khi cần**

1. Mở tệp bằng Excel trên máy tính. Mã của anh/chị đã ghi sẵn. Xin điền và lưu bằng Excel: công
   cụ khác không tính được ô KIỂM TRA, chúng tôi sẽ phải kiểm tay.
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
- **Câu 2 — Chẩn đoán nghĩ tới có nằm ngoài 15 mã không?** Nếu có, chọn «Có» và ghi ngắn chẩn
  đoán đó. Trường hợp này xin **đừng** chọn «Không đủ» ở câu 1: lời kể không thiếu, chỉ là
  danh sách mã không có.

*Bảng 15 mã — chỉ điền mã mà lời kể có dữ kiện về chính mã đó, mã khác để trống*
- **Ủng hộ:** lời kể có dấu hiệu dương cho nhóm bệnh này. **Không đòi** kết quả xét nghiệm, nội soi
  hay hình ảnh, vì lời kể không bao giờ có các kết quả đó. Cột «Gợi ý «Cần thêm thông tin» khi» ở
  trang «Sổ mã» không lấn được định nghĩa này.
- **Cần thêm thông tin:** lời kể gợi tới nhóm bệnh này nhưng thiếu dấu hiệu dương chủ chốt; phải
  hỏi thêm, khám hoặc xét nghiệm mới nói được.
- **Loại trừ:** chỉ khi **chắc chắn**: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói
  rõ điều làm nhóm bệnh này không thể có. **Vắng** một triệu chứng chính (ví dụ «không sốt») chưa
  đủ — để trống. Mã gộp nhiều vị trí (ví dụ K80 gồm sỏi túi mật và sỏi ống mật chủ) chỉ «Loại trừ»
  khi loại được mọi vị trí.
- **Ghi mã nào:** chỉ ghi một mã khi lời kể có ít nhất một dữ kiện về **chính** mã đó, theo các cột
  «Gợi ý … khi» ở trang «Sổ mã». Mã chỉ «có thể nghĩ tới» (cùng vùng đau, hoặc nằm ở cột «Dễ nhầm với»
  của mã khác) mà lời kể không có dữ kiện nào như thế: để trống, **không** chọn «Cần thêm thông tin».
  Ca «Không đủ» cũng theo luật này. Ví dụ (cách điền, không phải đáp án của ca nào): lời kể nói đã mổ
  cắt bỏ cơ quan của mã X → X «Loại trừ»; lời kể có dấu hiệu «Ủng hộ» của mã Y, còn mã Z (dễ nhầm với
  Y) không có dữ kiện nào → Y «Ủng hộ», Z để trống. Mã không thể mắc vì giới hoặc tuổi mà lời kể không
  gợi tới thì để trống.
- **Hai mã cùng một bệnh cảnh:** hai tầng của một bệnh (viêm bàng quang lan lên thận) hoặc nguyên
  nhân và hậu quả (sỏi mật gây viêm tụy): mã nào có dấu hiệu dương thì «Ủng hộ», rồi chia điểm
  theo mức tin. Không có tỷ lệ cố định giữa hai mã.
- **Ba luật của hội đồng chuyên môn (16/10):** viêm phần phụ hay viêm vùng chậu nói chung đều ghi N70
  (N73 không có trong sổ mã). Nhiễm khuẩn tiết niệu không rõ vị trí: không sốt, không đau hông → N30
  «Cần thêm thông tin»; có sốt hoặc đau hông → N10 «Cần thêm thông tin». Không dùng mã triệu chứng R
  (R06, R07, R10, R12) thay cho K21.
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
- **Cờ bắt buộc, ghi vào cùng ô đó:** «Cần loại trừ chửa ngoài tử cung» khi ca nữ tuổi sinh đẻ có đau
  bụng dưới hoặc hố chậu, kèm chậm kinh hoặc ra máu bất thường (sổ mã không có mã này); cờ tim mạch khi
  đau ngực khi gắng sức.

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
