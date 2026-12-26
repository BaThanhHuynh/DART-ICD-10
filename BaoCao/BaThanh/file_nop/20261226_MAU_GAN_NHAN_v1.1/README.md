# Phiếu trống cho người làm dữ liệu — v1.1 (26/12/2026)

Thay `BaoCao/BaThanh/file_nop/20261219_MAU_GAN_NHAN_v1.0/` (giữ nguyên làm lịch sử, **không dùng nữa**).

Theo DEV-060: người quyết định, bác sĩ duyệt phần y khoa, chỗ nào có AI thì khai. Các phiếu ở đây **chỉ là khung**, không có chữ nào của ca
bệnh, sổ mã, đáp án hay nhãn. Script chỉ chép nguyên văn chữ người đã viết từ phiếu này sang phiếu kia và kiểm định dạng.

## Chỉ điền phiếu 1 và 2. Phiếu 3, 4 do lệnh sinh ra

| Phiếu | Ai điền | Lấy ở đâu |
|---|---|---|
| 1. Sổ mã (12–15 mã ba ký tự, 2–3 chương) | Chép sổ mã v1.1 vào, bác sĩ sửa và duyệt từng mã | `20261226_WP4_PHIEU_1_SO_MA_v1.1.xlsx` |
| 2. Viết ca + đáp án thiết kế (**chỉ nhóm giữ**) | Bác sĩ viết ca, khác bác sĩ gán | `20261226_WP5_PHIEU_2_VIET_CA_v1.1.xlsx` |
| 3. Gán nhãn, mỗi bác sĩ một tệp | Bác sĩ D01–D03 | **lệnh `gan-nhan`** sinh từ phiếu 1 + 2 đã điền |
| 4. Phân xử | ADJ01 | **lệnh `phan-xu`** sinh từ phiếu 1 + 2 + nhãn vòng 1 |

Hai tệp `…_XEM_TRUOC_KHONG_DIEN_…` chỉ để xem bố cục phiếu 3, 4: chưa có lời kể, chưa có mã, mọi ô đã khoá.

## Trình tự

Script: `BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py`. Cần `openpyxl` (không có trong `.venv`).

1. Bác sĩ duyệt phiếu 1 xong mới gửi phiếu 2 cho người viết ca (phiếu 2 dùng mã của phiếu 1). Ca mới mang mã `TM01`… để không
   trùng 20 ca cũ `TR01`–`TR20`. Nhận về,
   đặt tên mới (raw bất biến).
2. Quy tắc gán nhãn đã được bác sĩ duyệt, lưu thành tệp `.txt`. Script chép nguyên văn vào phiếu 3.
3. Sinh phiếu gán nhãn cho từng bác sĩ. Phiếu 1, 2 có lỗi thì lệnh in **mọi lỗi** rồi dừng:

```bash
uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py gan-nhan --so-ma <phiếu 1 đã điền> --ca <phiếu 2 đã điền> --bac-si D01 --quy-tac <quy_tac.txt> --out <thư mục>
```

4. Nhận phiếu 3 về, đọc ra CSV đúng schema pilot (`annotations.csv`, `plausibility.csv`):

```bash
uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py doc --out <thư mục csv> <phiếu 3 của D01> <phiếu 3 của D02> <phiếu 3 của D03>
```

5. Sinh phiếu phân xử từ nhãn vòng 1 (`phan-xu --so-ma … --ca … --nhan <thư mục csv> --out …`), nhận về, `doc` ra
   `adjudication.csv`.

## Khác v1.0

- Phiếu xem trước: chữ đỏ «KHÔNG ĐIỀN» ở mọi trang, bỏ nền vàng, khoá mọi ô; lệnh `doc` từ chối.
- Cột «Trạng thái» của phiếu 1, 2 báo thêm: chưa chọn «Có» ở trang «Xác nhận»; mã không đúng 3 ký tự; cột mã có chữ
  khác ngoài mã; ô người viết ghi tên thay vì mã ẩn danh.
- Lệnh `gan-nhan`, `phan-xu` in mọi lỗi của phiếu 1 và 2 một lần, không dừng ở lỗi đầu.

## Còn chặn trước khi chạy pilot thật

- `experiments/analyze_pilot.py` đang kiểm mã theo sổ mã cũ `WP4_CODEBOOK_v1.1.csv`. Khi bác sĩ duyệt xong và khoá bản mới,
  phải đổi `CODEBOOK_FILE` và ghi một dòng `DEVIATION_LOG.csv`.
- Phiếu viết ca đọc ra `is_synthetic = true`, `source_type = human_written` để phân biệt với 20 ca cũ
  (`synthetic_ai_draft`).
