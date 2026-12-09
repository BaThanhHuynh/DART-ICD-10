# Hướng dẫn việc tiếp theo — Trí Tâm · v1.7

- **Ngày:** 2026-12-09 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.4
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261209_DECISION_AND_DEVIATION_v1.4.md`) QĐ29–QĐ32; DEV-049, DEV-058.
- **Thay v1.5 (30/11).** Bản v1.6 cùng ngày chưa gửi; v1.7 chỉ đổi cách trình bày, nhiệm vụ và hạn giữ nguyên.

## Nhận xét bài đã nộp

- **Việc 1, 3, 4, 5 (guideline v2.3 `513eb32`, CHANGELOG `30363a6`, baseline v1.7 `9c572ab`, PRISMA v1.2 `893fbe7`) —
  PASS cả bốn** (Minh Hiền rà). Việc 4 phần (d) anh duyệt ở QĐ29, ký 09/12. Anh đã ghi DEV-058. Cả bốn đều trễ 1–3 ngày.
- **Nhật ký gửi v1.3 (`3812287`) — PASS**, trễ 1 ngày. Còn sót dòng 51, 90 viết trước khi nộp; không cần bản mới.
- **Việc 6 (phiếu B1 người đọc A) — Làm lại (QĐ30).** Nhật ký v1.3 dòng 88 ghi em «chốt các đề xuất trong bản review
  riêng có AI hỗ trợ», tức em đã dùng nhãn AI đề xuất làm tham khảo. Guideline v2.3 dòng 46 cho dùng AI để dịch, tóm
  tắt, nhưng **cấm hỏi AI để có nhãn hoặc lý do**. B1 kiểm hai **người** đọc có hiểu guideline giống nhau không, nên
  phiếu này không dùng để so: khoá giữ làm bằng chứng, rồi đọc lại và gán lại cả 50 bài.
- **Làm tốt:** chép biên nhận đúng từng chữ, tách «đã nhận bài» với «đã duyệt», và tự ghi thật việc dùng AI — nhờ vậy
  nhóm bắt được lỗi trước khi khoá phiếu.
- **Cần biết (QĐ31):** phiếu B của Minh Hiền đã lên git 08/12 (lỗi hướng dẫn của anh). **Không mở**
  `BaoCao/MinhHien/du_lieu/20261202_WP2_B1_PHIEU_DOC_B_v1.0.xlsx` và
  `BaoCao/MinhHien/du_lieu/20261202_WP2_B1_KHOA_LOG_v1.0.csv` cho tới khi phiếu em đã khoá.

## Tóm tắt 30 giây

- **Gấp nhất (10/12):** khoá phiếu cũ 05/12 (bản tham khảo AI) và ghi nhật ký dùng AI ngày 05/12.
- **Việc chính (13/12):** tạo phiếu A mới, **tự đọc lại và gán lại** 50 bài, không nhìn nhãn AI, rồi khoá.
- **Không mở phiếu B của Minh Hiền. Không sửa registry v2.2 đã khoá.**

| # | Nhiệm vụ | v1.5 | Hạn |
|---|---|---|---|
| 1 | Khoá phiếu cũ 05/12; nhật ký dùng AI | mới | **10/12** |
| 2 | Phiếu B1 người đọc A mới | 6 | **13/12** |

## Nhiệm vụ

### 1. Khoá phiếu cũ 05/12, ghi nhật ký dùng AI · hạn 10/12

**Để làm gì:** giữ nguyên phiếu đã tham khảo nhãn AI làm bằng chứng (khoá = ghi mã SHA-256, tức dấu vân tay của tệp;
sau đó sửa một ký tự là lộ). Guideline v2.3 dòng 46 còn bắt buộc lưu riêng mọi lần dùng AI; lần 05/12 chưa có nhật ký.

**Làm thế nào:**

1. Khoá phiếu cũ vào một log **riêng**, tên có chữ `PHIEU_AI` để không lẫn với phiếu thật. **Không sửa gì trong
   phiếu cũ** trước khi khoá:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa BaoCao/TriTam/du_lieu/20261205_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/TriTam/du_lieu/20261205_WP2_B1_KHOA_LOG_PHIEU_AI_v1.0.csv
```

   Phải in «DA KHOA … sha256 …». Nếu lệnh từ chối vì còn bài chưa đọc hay lỗi khác: **không sửa phiếu**, nhắn Minh
   Hiền dòng lỗi cuối.
2. Tạo `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_B1_NHAT_KY_DUNG_AI_v1.0.md`.
3. Viết một bảng, mỗi lần dùng một dòng, năm cột: **ngày** · **công cụ và phiên bản** · **em đưa gì vào** (bao nhiêu
   bài, chỉ abstract hay cả tiêu đề) · **AI trả ra gì** (dịch, tóm tắt, hay đề xuất nhãn / lý do) · **em dùng kết quả
   vào đâu**.
4. Viết một câu: «Phiếu 05/12 đã khoá ở log `PHIEU_AI`, sha256 `<mã>`; em đã nhìn nhãn AI đề xuất làm tham khảo
   nên phiếu này không dùng để so B1 (QĐ30). Phiếu A v1.1 đọc lại và gán lại từ đầu, không nhìn nhãn AI.» Không cần
   chép nguyên văn trả lời của AI.

**Nộp:** phiếu cũ, log `PHIEU_AI`, nhật ký AI; commit `docs(wp2): lock AI-referenced B1 draft and log AI use`, push,
nhắn Minh Hiền mã commit và sha256 phiếu cũ (ghi rõ «phiếu tham khảo AI, không so»).

### 2. Phiếu B1 người đọc A mới · hạn 13/12 (sau nhiệm vụ 1)

**Để làm gì:** tập huấn hai người đọc trên guideline v2.3 (DEV-049: B1 không vào kappa chính). Minh Hiền đang chờ
phiếu em để so (hạn so 15/12).

**Làm thế nào:** anh đã chạy thử lệnh `tao` và `kiem` trên bản sao: in «50 ban ghi, 2 ma E, 4 ma U» và «KIEM: PASS».

1. Tạo phiếu mới, bản **v1.1** để khác phiếu 05/12. Đổi `<YYYYMMDD>` thành ngày em tạo:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py tao --output BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_B1_PHIEU_DOC_A_v1.1.xlsx --reader R_A --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

   Phải in «50 ban ghi, 2 ma E, 4 ma U».
2. **Đọc lại cả 50 bài** **một mình**, từ `abstract_original`, và **gán lại từ đầu**. Mỗi bài một trong ba nhãn: include (ghi `supporting_text`), exclude
   (đúng một mã E), uncertain (đúng một mã U và `unresolved_question`; U02 thì `fulltext_needed = true`).
   - **Không** hỏi AI nhãn, lý do, hay «bài này nên include không». Dịch một câu khó thì được, nhưng ghi thêm dòng
     vào nhật ký nhiệm vụ 1.
   - Không mở phiếu cũ 05/12, không xem lại nhãn AI đề xuất, không chép nhãn từ phiếu cũ sang.
3. `prior_exposure = true` (em đã thấy bài, hoặc đã thấy một quyết định của người hay AI về bài đó) cho **cả 50 bài**:
   30 bài cũ em đọc 23/09, 20 bài mới em đã thấy đề xuất AI ngày 05/12.
4. Kiểm giữa chừng bao nhiêu lần cũng được:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py kiem BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_B1_PHIEU_DOC_A_v1.1.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

   Chú ý: phiếu trống cũng in «KIEM: PASS». Phải nhìn thêm dòng «chua doc: 0».
5. Đủ 50 bài, «chua doc: 0» thì khoá:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_B1_PHIEU_DOC_A_v1.1.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_B1_KHOA_LOG_v1.0.csv
```

   Phải in «DA KHOA <tệp> sha256 <mã>».

**Nộp:** phiếu và log khoá trong `BaoCao/TriTam/du_lieu/`, commit `data(wp2): lock reader A form v1.1 for B1`, push
**sau khi** đã nhắn mã sha256. Nhắn Minh Hiền: tên tệp phiếu, tên tệp log, mã sha256, mã commit.

## Không được làm

- Không sửa phiếu cũ 05/12 (chỉ khoá). Không dùng phiếu cũ hay nhãn AI khi gán phiếu v1.1.
- Không mở phiếu B, log khoá B của Minh Hiền trước khi em khoá phiếu v1.1.
- Không hỏi AI để có nhãn hoặc lý do (guideline v2.3 dòng 46, DEV-049).
- Không sửa registry v2.2, guideline v2.3, hay bất kỳ tệp đã nộp nào. Sửa thì tệp mới, phiên bản mới.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact` (hệ quả của một điểm lệch, đóng băng
  lúc duyệt) của dòng nào.
- Không cài thêm gói ngoài lệnh đã giao (lệnh dùng `--offline`; openpyxl đã có trong cache của em).
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn Minh Hiền qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30
phút thì nhắn ngay, đừng đoán. Đừng hỏi Hiền về nội dung bài nào cho tới khi cả hai đã khoá.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ `khoa` phiếu cũ in «DA KHOA»; log `20261205_WP2_B1_KHOA_LOG_PHIEU_AI_v1.0.csv` có đúng một dòng dữ liệu.
- ☐ Bảng nhật ký đủ năm cột; mỗi dòng ghi rõ AI có đề xuất nhãn hay không.

**Nhiệm vụ 2 — đạt khi:**

- ☐ `kiem` in «KIEM: PASS» **và** «chua doc: 0».
- ☐ `khoa` in «DA KHOA»; em nhắn mã sha256 cho Minh Hiền và anh.
- ☐ Sau khi khoá không sửa phiếu. Cần sửa thì tệp mới, phiên bản mới.
