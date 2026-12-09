# Hướng dẫn việc tiếp theo — Minh Hiền · v1.7

- **Ngày:** 2026-12-09 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.4
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261209_DECISION_AND_DEVIATION_v1.4.md`) QĐ29–QĐ32; DEV-049, DEV-058.
- **Thay v1.5 (30/11).** Bản v1.6 cùng ngày chưa gửi; v1.7 chỉ đổi cách trình bày, nhiệm vụ và hạn giữ nguyên.

## Nhận xét bài đã nộp

- **Việc 1 (rà guideline v2.3, `42c91e9`) — PASS.** Năm điểm QĐ19 đều có dòng; anh đã ghi DEV-058 vào
  `governance/DEVIATION_LOG.csv`.
- **Việc 6 (phiếu B1 người đọc B, `2c51bba`) — Đạt.** Khoá 08/12 21:48, đúng hạn; log 50 bản ghi, sha256
  `1d682a1c…964808ec`.
- **Việc 7 (rà bài Tâm, `0d46522`, `3586dd3`) — Đạt.** Có lệnh, có số dòng; em bắt đúng câu «chốt các đề xuất … có AI
  hỗ trợ» và chuyển anh. Anh quyết ở QĐ30: phiếu A của Tâm phải làm lại.
- **Lỗi của anh, không phải của em (QĐ31).** Hướng dẫn v1.5 chỉ ghi «nộp phiếu và log trong `du_lieu/`», nên phiếu B
  và số đếm nhãn lên git khi Tâm chưa khoá. Anh giữ B1 (vì là tập huấn) nhưng báo cáo B1 phải ghi rõ. **Lượt chính:**
  không ai đẩy phiếu hay log khoá trước khi cả hai đã khoá; chỉ gửi SHA-256 (dấu vân tay của tệp) qua Zalo.

## Tóm tắt 30 giây

- **Gấp nhất (13/12):** nhận mã sha256 phiếu A mới của Tâm. Không mở nội dung, không trả lời câu hỏi về bài nào.
- **Việc chính (15/12):** so B1 bằng `20261108_WP2_kappa_v1.0.py`, viết báo cáo B1.
- **Không đổi nội dung quy tắc nào trong guideline. Không sửa phiếu B đã khoá.**

| # | Nhiệm vụ | v1.5 | Hạn |
|---|---|---|---|
| 1 | Nhận sha256 phiếu A mới | mới | **13/12** |
| 2 | So B1, báo cáo B1 | mới | **15/12** |
| 3 | Rà bài Tâm | 7 | khi Tâm nộp |

## Nhiệm vụ

### 1. Nhận sha256 phiếu A mới · hạn 13/12

**Để làm gì:** phiếu A làm ngày 05/12 không dùng được (QĐ30). Tâm làm phiếu mới, khoá, rồi gửi em mã.

**Làm thế nào:**

1. Khi Tâm gửi mã, chạy (thay `<tệp log A>` bằng tên Tâm gửi):

```bash
cat BaoCao/TriTam/du_lieu/<tệp log A>
```

   Phải có đúng một dòng dữ liệu: `reader_id` là `R_A`, `n_records` là `50`, `sha256` trùng mã Tâm nhắn. Tâm có
   **hai** log: `…KHOA_LOG_PHIEU_AI…` là phiếu cũ đã tham khảo nhãn AI (QĐ30), **không dùng để so**; chỉ dùng log của
   phiếu `…PHIEU_DOC_A_v1.1.xlsx`.
2. Ghi một dòng vào `BaoCao/MinhHien/file_nop/<YYYYMMDD>_RA_BAI_TRI_TAM_v1.2.md` (chép v1.1, thêm dòng; không sửa
   v1.1). Không mở tệp xlsx của Tâm trước buổi so.

**Nộp:** commit `docs(minhhien): record reader A lock for B1`, push.

### 2. So B1, báo cáo B1 · hạn 15/12 (sau nhiệm vụ 1)

**Để làm gì:** B1 (vòng đọc kép tập huấn, 50 bài) tìm chỗ guideline v2.3 gây bất đồng, để anh chốt guideline trước
lượt chính (D03). Số đồng thuận B1 **chỉ để mô tả**, không vào kappa chính (DEV-049).

**Làm thế nào:** anh đã chạy thử cả bốn lệnh dưới trên bản sao (phiếu A giả chép từ phiếu B): thoát 0, n = 50.

1. Script `kappa` chỉ nhận **một** tệp log, nên gộp hai log (thay `<YYYYMMDD>` và `<tệp log A>`):

```bash
{ cat BaoCao/MinhHien/du_lieu/20261202_WP2_B1_KHOA_LOG_v1.0.csv; tail -n +2 BaoCao/TriTam/du_lieu/<tệp log A>; } > BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP2_B1_KHOA_LOG_GOP_v1.0.csv
```

   Tệp mới phải có 3 dòng: tiêu đề, dòng R_B, dòng R_A.

2. Tạo danh sách 50 mã tập huấn. Đọc bằng `csv`, **không dùng `cut -d,`** (cột abstract có dấu phẩy và xuống dòng,
   `cut` ra 57 dòng sai):

```bash
.venv/Scripts/python.exe -c "import csv; print('\n'.join(r['record_id'] for r in csv.DictReader(open('BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv', encoding='utf-8'))))" > BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP2_B1_DANH_SACH_MA_v1.0.txt
```

   Kiểm bằng `wc -l < <tệp vừa tạo>`: phải ra `50`.

3. Chạy so (thay `<tệp phiếu A>` bằng tên phiếu Tâm khoá):

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl --with numpy python BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py kappa --doc-a BaoCao/TriTam/du_lieu/<tệp phiếu A> --doc-b BaoCao/MinhHien/du_lieu/20261202_WP2_B1_PHIEU_DOC_B_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --log BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP2_B1_KHOA_LOG_GOP_v1.0.csv --pham-vi tap-huan --tap-huan BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP2_B1_DANH_SACH_MA_v1.0.txt --output BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP2_B1_KAPPA_v1.0.json
```

   Dòng đầu phải là «Pham vi: tap-huan · truoc phan xu (phieu da khoa) · mau so n = 50». Gặp bất kỳ dòng nào bắt đầu
   bằng `DUNG:` (vd. hai phiếu cùng `reader_id`, SHA-256 không có trong nhật ký khoá, thiếu nhãn, tệp JSON đã tồn tại)
   thì **dừng, nhắn anh** kèm dòng lỗi.

4. Sau khi có số, mở hai phiếu, liệt kê từng bài lệch nhãn. Viết `BaoCao/MinhHien/file_nop/<YYYYMMDD>_WP2_B1_BAO_CAO_v1.0.md`
   bốn mục `##`:
   1. **Số:** chép nguyên bảng 3×3, đồng thuận thô, kappa và CI từ đầu ra lệnh; ghi «chỉ để mô tả, không vào kappa chính».
   2. **Bài lệch:** mỗi bài một dòng: `record_id`, nhãn A, nhãn B, mã E/U mỗi bên, câu guideline v2.3 liên quan (số dòng).
   3. **Nguyên nhân:** mỗi bài lệch gán một trong ba: «câu guideline chưa rõ» · «đọc khác nguồn» · «khác đánh giá».
   4. **Giới hạn:** phiếu B lên main từ 08/12 22:20 (QĐ31); phiếu A làm lại sau khi Tâm đã thấy đề xuất AI ngày
      05/12 (QĐ30), nên cả 50 bài của A có `prior_exposure = true` (người đọc đã thấy bài hoặc một quyết định về bài).

**Nộp:** commit `data(wp2): B1 agreement report (training only)`, push, nhắn anh. Anh chốt guideline cho lượt chính.

### 3. Rà bài Trí Tâm · khi Tâm nộp

Giữ cách rà như v1.5 việc 7: mỗi bài một dòng PASS/FAIL, lệnh đã chạy, số dòng lỗi. Bài sắp tới của Tâm: nhật ký
dùng AI ngày 05/12 (hạn 10/12), phiếu A mới (hạn 13/12). Rà theo mục «Tiêu chí nghiệm thu» trong hướng dẫn của Tâm
(`BaoCao/BaThanh/file_nop/huong_dan_thanh_vien/20261209_NHAN_XET_TRI_TAM_v1.7.md`).

## Không được làm

- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không sửa phiếu B đã khoá, log khoá hay bất kỳ tệp đã nộp nào. Sửa = tệp mới, phiên bản mới.
- Không đổi nội dung quy tắc guideline; báo cáo B1 chỉ **đề xuất**, anh chốt.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Mã trong log A trùng mã Tâm nhắn.
- ☐ Tệp rà v1.2 có dòng «Phiếu B1 người đọc A mới» với ngày nhận và sha256.

**Nhiệm vụ 2 — đạt khi:**

- ☐ Lệnh bước 3 thoát 0, in «mau so n = 50».
- ☐ Lệnh sau ra `4`:

```bash
grep -c "^## " BaoCao/MinhHien/file_nop/<YYYYMMDD>_WP2_B1_BAO_CAO_v1.0.md
```

- ☐ Báo cáo không đề xuất sửa nhãn B1 (sau B1 chỉ sửa guideline, không sửa nhãn tập huấn).

**Nhiệm vụ 3 — đạt khi:**

- ☐ Mỗi bài Tâm nộp có một dòng PASS/FAIL kèm lệnh đã chạy.
