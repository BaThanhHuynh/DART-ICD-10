# Phiếu trống cho người làm dữ liệu — v1.0 (19/12/2026)

Theo `AGENTS.md` §6.4: dữ liệu chỉ do người làm. Các phiếu ở đây **chỉ là khung**. Không có chữ nào của ca bệnh, sổ
mã, đáp án hay nhãn. Script chỉ chép nguyên văn chữ người đã viết từ phiếu này sang phiếu kia và kiểm định dạng.

| Phiếu | Ai điền | Tệp |
|---|---|---|
| 1. Sổ mã (tối đa 15 mã) | Hội đồng / bác sĩ | `20261219_WP4_PHIEU_1_SO_MA_v1.0.xlsx` |
| 2. Viết ca + đáp án thiết kế (**chỉ nhóm giữ**) | Người viết ca, bác sĩ duyệt | `20261219_WP5_PHIEU_2_VIET_CA_v1.0.xlsx` |
| 3. Gán nhãn, mỗi bác sĩ một tệp | Bác sĩ D01–D03 | sinh từ phiếu 1 + 2; bố cục mẫu: `…PHIEU_3_GAN_NHAN_XEM_TRUOC…` |
| 4. Phân xử | ADJ01 | sinh từ phiếu 1 + 2 + nhãn vòng 1; bố cục mẫu: `…PHIEU_4_PHAN_XU_XEM_TRUOC…` |

Mọi phiếu: ô vàng là ô điền, ô khác đã khoá (không mật khẩu, chỉ chống sửa nhầm), ô «Trạng thái» / «KIỂM TRA» tự báo
còn thiếu gì. Phiếu nào chưa chọn «Có» ở ô cam kết không dùng AI thì script từ chối đọc.

## Trình tự

Script: `BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py`. Cần `openpyxl` (không có trong `.venv`).

1. Gửi phiếu 1 cho hội đồng, phiếu 2 cho người viết ca. Nhận về, đặt tên mới (raw bất biến, `AGENTS.md` §10).
2. Quy tắc gán nhãn do người viết, lưu thành tệp `.txt`. Script chép nguyên văn vào phiếu 3.
3. Sinh phiếu gán nhãn cho từng bác sĩ:

```bash
uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py gan-nhan --so-ma <phiếu 1 đã điền> --ca <phiếu 2 đã điền> --bac-si D01 --quy-tac <quy_tac.txt> --out <thư mục>
```

4. Nhận phiếu 3 về, đọc ra CSV đúng schema pilot (`annotations.csv`, `plausibility.csv`):

```bash
uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py doc --out <thư mục csv> <phiếu 3 của D01> <phiếu 3 của D02> <phiếu 3 của D03>
```

5. Sinh phiếu phân xử từ nhãn vòng 1 (`phan-xu --so-ma … --ca … --nhan <thư mục csv> --out …`), nhận về, `doc` ra
   `adjudication.csv`.
6. Vòng 2: `gan-nhan … --vong 2 --danh-sach <tệp JSON của experiments/select_retest.py> --seed <số>`.

## Còn chặn trước khi chạy pilot thật

- `experiments/analyze_pilot.py` đang kiểm mã theo sổ mã cũ `WP4_CODEBOOK_v1.1.csv` (dính AI). Khi sổ mã mới khoá,
  phải đổi `CODEBOOK_FILE` và ghi một dòng `DEVIATION_LOG.csv`.
- Phiếu viết ca đọc ra `source_type = human_written` để phân biệt với 20 ca cũ (`synthetic_ai_draft`).
