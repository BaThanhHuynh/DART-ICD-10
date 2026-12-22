# Hướng dẫn việc tiếp theo — Văn Hoàng · v2.1

- **Ngày:** 2026-12-22 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.5
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261222_DECISION_AND_DEVIATION_v1.5.md`) QĐ33, QĐ34, QĐ38; DEV-059.
- **Thay v2.0 (16/12).** Ba việc của v2.0 đã xong. Bản này báo luật mới «dữ liệu chỉ do người làm» và giao một việc
  mới. Mọi lệnh anh đã chạy thử trên bản sao; số ghi trong bản là số lệnh in ra.

## Luật mới từ 19/12 — đọc trước

Đề tài kiểm tra AI, nên dữ liệu có AI ở bất kỳ bước nào thì **không dùng được** cho bài báo (DEV-059).

- **AI (Claude, Codex, ChatGPT, mọi công cụ) không được** viết, gán, dịch, tóm tắt, đề xuất, sửa hay rà **nội dung**:
  ca bệnh, đáp án thiết kế, sổ mã, quy tắc gán nhãn, nhãn bác sĩ, phân xử, debrief.
- **AI chỉ được:** viết và chạy mã, dựng phiếu trống, kiểm cấu trúc và định dạng, băm SHA-256, chép máy móc.
- **Người đã xem đầu ra AI về một mục thì không làm người đọc, người gán mục đó.**
- **Phải làm lại vì đã dính AI:** 20 ca WP5 cũ (`source_type = synthetic_ai_draft`) cùng đáp án và hướng dẫn
  v1.3–v1.7; sổ mã WP4 v1.0/v1.1. Làm lại bằng bộ phiếu trống
  `BaoCao/BaThanh/file_nop/20261219_MAU_GAN_NHAN_v1.0/` (đọc `README.md` trong đó).
- Kế hoạch thử ca mới v0.1 của em vẫn chờ anh trả lời bốn câu ở mục 7. Ca mới, khi làm, sẽ do người viết qua phiếu 2.

## Nhận xét bài nộp 16/12

Anh đã kiểm ba commit `ce21d5c`, `898686e`, `07f1596` (16/12 18:51–18:54).

- **Nhiệm vụ 1 (xoá 6 tệp thừa) — PASS.** `git ls-files` ba đường dẫn ra `0` dòng; `grep "(chờ)"` trên tệp WP8 gốc
  ra `0`. Commit chỉ có đúng 6 tệp bị xoá.
- **Nhiệm vụ 2 (D07 v1.3) — PASS.** Hai lệnh `grep -c` ra `0` và `0`; `diff … | grep -c '^<'` ra `6`; dòng 57 có
  `488900d` và `7a515a7`.
- **Nhiệm vụ 3 (WP6 v1.5, D08 v1.4) — PASS.** Cả hai tệp `grep -c "BaoCao/BaThanh/file_nop/[0-9]"` ra `0`; diff ra
  `20` và `12`; WP6 v1.5 vẫn `3` ngày truy cập; D08 v1.4 `DAO_DUC_v1.4.md` ra `0`, `DAO_DUC_v1.5.md` ra `1`. Anh rà
  thêm: 0 đường dẫn gãy trong cả ba tệp.
- **Chung — PASS.** `git log -3` ra tên em ở cả ba dòng; lời commit đúng câu anh giao; mỗi nhiệm vụ một commit.
- **Làm tốt:** nộp 16/12, sớm hơn hạn 17–19/12; sửa đúng chỗ, không lan. Chữ ký WP8 của em làm WP8 đủ chữ ký (QĐ34).

## Tóm tắt 30 giây

- **Việc chính (29/12):** diễn tập bộ phiếu trống bằng **chữ giả**, ghi chỗ nào khó điền. Anh sửa phiếu trước khi gửi
  bác sĩ.
- **Không viết ca thật, không gửi phiếu cho ai, không liên hệ bác sĩ hay phòng khám. Không dùng AI để điền phiếu.**
- **Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.**

| # | Nhiệm vụ | v2.0 | Hạn |
|---|---|---|---|
| 1 | Diễn tập bộ phiếu trống bằng chữ giả | mới | **29/12** |

## Nhiệm vụ

Mọi lệnh chạy trong **Git Bash**, đứng ở thư mục gốc repo, sau `git pull` (phải in `Already up to date.` hoặc danh sách
tệp, không có `CONFLICT`). Lệnh cần `uv`; gõ `uv --version` mà báo `command not found` thì dừng, nhắn anh.

### 1. Diễn tập bộ phiếu trống bằng chữ giả · hạn 29/12

**Để làm gì:** bốn phiếu Excel sẽ gửi hội đồng, người viết ca và bác sĩ. Em là người kiểm chất lượng gán nhãn: em thử
điền trước bằng chữ giả để tìm chỗ khó hiểu, ô báo sai, lệnh lỗi. Anh sửa xong rồi mới gửi người thật.

**Chữ giả** là chữ không có nghĩa y khoa: mã `X01`, `X02`; tên `BENH GIA 1`; lời kể `LOI KE GIA`; gợi ý `CHU GIA`.
**Không** viết triệu chứng hay mã ICD thật nào, kể cả để thử.

**Làm thế nào:**

1. Tạo bộ phiếu mới **ngoài repo** (tệp giả không được lên git):

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py mau --out ~/thu_phieu/trong --so-ca 2
```

   Phải in 4 dòng `ghi …`: `PHIEU_1_SO_MA`, `PHIEU_2_VIET_CA`, `PHIEU_3_GAN_NHAN_XEM_TRUOC`, `PHIEU_4_PHAN_XU_XEM_TRUOC`.
2. Mở `~/thu_phieu/trong/20261219_WP4_PHIEU_1_SO_MA_v1.0.xlsx`. Trang «Sổ mã»: điền hai dòng, mã `X01` và `X02`,
   tên `BENH GIA 1`, `BENH GIA 2`, ba cột «Gợi ý …» ghi `CHU GIA`. Cột «Trạng thái» phải chuyển «✓ Xong». Trang «Xác
   nhận»: mã người soạn `T99`, ngày, chọn «Có» ở ô cam kết. Lưu thành `~/thu_phieu/P1_gia.xlsx`.
3. Mở `~/thu_phieu/trong/20261219_WP5_PHIEU_2_VIET_CA_v1.0.xlsx`. Trang «Ca», hai dòng: lời kể `LOI KE GIA`, loại ca
   «Một mã Ủng hộ», mã «Ủng hộ» `X01`, ba ô Có/Không chọn «Không», người viết `T99`. Trang «Xác nhận» chọn «Có».
   Lưu thành `~/thu_phieu/P2_gia.xlsx`.
4. Sinh phiếu gán nhãn cho bác sĩ giả `D99`:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py gan-nhan --so-ma ~/thu_phieu/P1_gia.xlsx --ca ~/thu_phieu/P2_gia.xlsx --bac-si D99 --out ~/thu_phieu/p3
```

   Phải in `ghi …20261219_WP5_PHIEU_GAN_NHAN_D99_VONG1_v1.0.xlsx`.
5. Thử đọc khi **chưa** điền phiếu 3:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py doc --out ~/thu_phieu/csv0 ~/thu_phieu/p3/20261219_WP5_PHIEU_GAN_NHAN_D99_VONG1_v1.0.xlsx
```

   Phải từ chối: `… ô cam kết không dùng AI chưa chọn «Có» — không nhận phiếu.`
6. Mở phiếu 3, đóng vai bác sĩ D99. Mỗi ca: mã `X01` chọn «Ủng hộ», điểm `100`; mã chính `X01`; hai câu Có/Không chọn
   «Không»; thời gian `3`; ngày làm. Ô KIỂM TRA mỗi ca phải chuyển «✓ Xong». Trang «Bắt đầu» chọn «Có» ở ô cam kết.
   Lưu thành `~/thu_phieu/P3_gia.xlsx`.
7. **Thử sai có chủ ý**, mỗi lần một lỗi, xem ô KIỂM TRA / «Trạng thái» báo gì rồi sửa lại: (a) phiếu 3 đổi điểm thành
   `90`; (b) phiếu 3 bỏ trống ô thời gian; (c) phiếu 1 gõ `X01` ở cả hai dòng. Ghi nguyên lời báo.
8. Đọc ra CSV:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py doc --out ~/thu_phieu/csv ~/thu_phieu/P1_gia.xlsx ~/thu_phieu/P2_gia.xlsx ~/thu_phieu/P3_gia.xlsx
```

   Phải in 5 dòng `ghi … (2 dòng)`: `P1_gia.csv`, `P2_gia_BLIND.csv`, `P2_gia_KEY_RESEARCHER_ONLY.csv`,
   `annotations.csv`, `plausibility.csv`.
9. Viết `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_DIEN_TAP_PHIEU_TRONG_v1.0.md`, **tự viết**, ba mục `##`:
   1. **Lệnh:** mỗi lệnh bước 1, 4, 5, 8 kèm dòng cuối nó in.
   2. **Thử sai:** ba lỗi bước 7, mỗi lỗi một dòng: em làm gì, ô nào báo, lời báo nguyên văn.
   3. **Chỗ khó điền:** mỗi chỗ một dòng: phiếu số mấy, trang, ô, vì sao khó (chữ hướng dẫn khó hiểu, danh sách chọn
      thiếu, ô khoá nhầm…). Không thấy chỗ nào thì ghi «không có».

**Nộp:** chỉ tệp `.md` (không nộp tệp `.xlsx`, `.csv` giả). `git add` đúng tệp đó; `git status --short` phải in đúng 1
dòng bắt đầu bằng `A `. Commit `docs(wp5): dry run of blank labelling forms with placeholder text`, `git push`, nhắn anh
mã commit.

## Không được làm

- Không viết ca, mã, triệu chứng thật. Không gửi phiếu cho ai, không liên hệ bác sĩ hay phòng khám khi anh chưa quyết.
- Không dùng AI để điền phiếu hay viết tệp diễn tập.
- Không commit tệp trong `~/thu_phieu/`; không chép chúng vào repo.
- Không sửa script hay phiếu trong `BaoCao/BaThanh/`. Thấy lỗi thì ghi vào mục 3, anh sửa.
- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.
- Không sửa raw annotation hay tệp đã nộp. Sửa = tệp mới, phiên bản mới.
- Không dùng `git add .`; không tải tệp lên qua trang GitHub.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán. `git push` báo `rejected` thì chạy `git pull` rồi `git push` lại; vẫn lỗi thì dừng, chụp màn
hình gửi anh.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Bước 5 từ chối với lời «ô cam kết không dùng AI chưa chọn «Có»».
- ☐ Bước 8 in đúng 5 dòng `ghi … (2 dòng)`.
- ☐ Lệnh sau ra `3`:

```bash
grep -c "^## " BaoCao/VanHoang/file_nop/<tệp diễn tập>
```

- ☐ Lệnh sau không in gì (không có tệp giả trong repo):

```bash
git ls-files | grep -i "P1_gia\|P2_gia\|P3_gia\|thu_phieu"
```

- ☐ `git log -1 --format='%an %s'` in tên em và đúng lời commit.
