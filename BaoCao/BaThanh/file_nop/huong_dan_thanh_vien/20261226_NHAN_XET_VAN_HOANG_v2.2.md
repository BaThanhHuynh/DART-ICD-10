# Hướng dẫn việc tiếp theo — Văn Hoàng · v2.2

- **Ngày:** 2026-12-26 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.6
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261226_DECISION_AND_DEVIATION_v1.6.md`) QĐ41, QĐ42, QĐ44, QĐ45; DEV-060.
- **Thay v2.1 (22/12).** Diễn tập làm lại với **bộ phiếu mới v1.1**, hạn dời từ 29/12 sang 30/12. Thêm một việc nhỏ:
  khai nguồn gốc hai phiếu em nộp 24/12. Mọi lệnh anh đã chạy thử; số ghi trong bản là số lệnh in ra.

## Trả lời câu em hỏi trên Zalo

- **Em không làm hỏng gì, và tệp không bị lỗi.** Hai tệp em mở (phiếu 3, phiếu 4) là **bản xem trước**: chỉ để nhìn bố
  cục, nên không có lời kể, không có mã, và trang «Sổ mã» khoá. Không ai đánh giá được trên hai tệp đó.
- **Phiếu 3 thật do một lệnh tạo ra** từ phiếu 1 và phiếu 2 đã điền (bước 4 dưới đây). Lệnh tự chép mã và lời kể vào.
  Em dừng ở bước 3 nên chưa có phiếu này.
- **Phần của anh:** bản xem trước cũ trông giống phiếu để điền, dễ nhầm. Anh đã sửa ở v1.1: chữ đỏ «KHÔNG ĐIỀN», mọi ô khoá.
- **Phiếu 3 thật sau này do bác sĩ điền, phiếu 4 do người phân xử điền.** Em chỉ đóng vai bác sĩ giả `D99` để thử.
- **«Không tìm thấy dữ liệu từ sổ tay bác sĩ»:** không cần tìm. Theo hướng dẫn 05/11 của thầy (mục 4.2), kế hoạch hiện tại
  **không dùng** sổ khám hay bệnh án thật. Ca của đề tài là **ca giả định do bác sĩ viết**, không mô phỏng một người bệnh nào.

## Nhận xét bài đã nộp

- **Nhiệm vụ 1 v2.1 (diễn tập phiếu trống, `40065ed`) — Chưa đạt, làm lại.** Em chạy được bước 1–3. Còn thiếu:
  - v2.1 yêu cầu **chữ giả** (`X01`, `BENH GIA 1`, `LOI KE GIA`), em điền mã và lời kể thật.
  - Chưa chạy bước 4–8, chưa có tệp `…_DIEN_TAP_PHIEU_TRONG_v1.0.md`.
  - v2.1 dặn không đưa tệp `.xlsx` diễn tập lên git. Đã lên rồi thì **để nguyên, không xoá**.
- **Hai phiếu đã điền không dùng làm dữ liệu (QĐ41).** Em viết tay là đúng tinh thần, nhưng còn vướng:
  - Sổ mã đã có bản v1.1, **không viết lại từ đầu**. Việc còn thiếu là bác sĩ duyệt và sửa từng mã; anh đang tìm bác sĩ. Thầy yêu cầu 12–15 mã **ba ký tự** thuộc **2–3 chương**; phiếu của em có
    11/15 mã dài hơn ba ký tự và trải khoảng 10 chương.
  - Trang «Xác nhận» của phiếu 1 chưa chọn «Có», nên lệnh từ chối đọc.
  - Phiếu 2: cột mã phải ghi mã, em ghi chữ; ô «Người viết» phải là mã ẩn danh, em ghi tên.
  - Ca mới phải do bác sĩ viết, em không tự soạn thay.
- **Làm tốt:** em báo ngay khi thấy vướng, gửi đủ ảnh chụp, và nói thật chỗ nào tự viết. Nhờ vậy anh tìm ra lỗi của phiếu.

## Tóm tắt 30 giây

- **Gấp nhất (28/12):** khai nguồn gốc hai phiếu ngày 24/12, nửa trang.
- **Việc chính (30/12):** diễn tập lại bằng **chữ giả**, đủ 8 bước, với bộ phiếu **v1.1**.
- **Không viết ca, mã hay triệu chứng thật. Không dùng AI để điền phiếu. Không mở phiếu có chữ «XEM TRƯỚC» để điền.**

| # | Nhiệm vụ | v2.1 | Hạn |
|---|---|---|---|
| 1 | Khai nguồn gốc phiếu 1, 2 ngày 24/12 | mới | **28/12** |
| 2 | Diễn tập lại bằng chữ giả, phiếu v1.1 | 1 | **30/12** |

## Nhiệm vụ

**Luật chung của nhóm** nay nằm ở thư mục `rules/`. Đọc `rules/LUAT_CHUNG.md`, `rules/DUNG_AI.md`, `rules/WP4_WP5.md`, `rules/WP6_WP7.md` trước khi làm.
`AGENTS.md` trên máy em vẫn là sổ riêng, `git pull` không đụng tới.

Mọi lệnh chạy trong **Git Bash**, đứng ở thư mục gốc repo, sau `git pull`. Lệnh cần `uv`; `uv --version` báo `command
not found` thì dừng, nhắn anh.

### 1. Khai nguồn gốc phiếu 1, 2 ngày 24/12 · hạn 28/12

**Để làm gì:** đề tài phải biết mỗi chữ trong repo do ai viết, lấy từ đâu. Khai thật là đủ, không ai bị trách.

**Làm thế nào:** tạo `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_NGUON_GOC_PHIEU_2412_v1.0.md`, **tự viết**, ba mục `##`:

1. **Nguồn:** phiếu 1 lấy từ đâu (em có gửi `https://icd10.kcb.vn/`; ghi ngày mở, cột nào lấy từ đó, cột nào em tự
   viết); phiếu 2 hai ca em viết dựa trên gì.
2. **AI:** có dùng ChatGPT, Gemini, Copilot, Claude… ở bước nào không, kể cả hỏi thử hay nhờ sửa câu. Có thì ghi công cụ,
   ngày, cột nào. Không thì ghi «không dùng AI».
3. **Đã xem trước đó:** khi viết em có mở sổ mã cũ hoặc 20 ca cũ không.

**Nộp:** commit `docs(wp5): provenance of 24 Dec forms`, push, nhắn anh mã commit.

### 2. Diễn tập lại bằng chữ giả, phiếu v1.1 · hạn 30/12

**Để làm gì:** thử phiếu trước khi gửi người thật. Chữ giả thì không ai nhầm nó là dữ liệu.

**Chữ giả:** mã `X01`, `X02`; tên `BENH GIA 1`; lời kể `LOI KE GIA`; gợi ý `CHU GIA`. Không viết chữ y khoa nào khác.

**Làm thế nào:**

1. Tạo bộ phiếu mới **ngoài repo**:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py mau --out ~/thu_phieu_v11/trong --so-ca 2
```

   Phải in 4 dòng `ghi …`. Em **chỉ mở** hai tệp có `PHIEU_1` và `PHIEU_2`. Hai tệp có `XEM_TRUOC_KHONG_DIEN` bỏ qua.
2. Mở `~/thu_phieu_v11/trong/20261226_WP4_PHIEU_1_SO_MA_v1.1.xlsx`, trang «Sổ mã», hai dòng: mã `X01`, `X02`; tên
   `BENH GIA 1`, `BENH GIA 2`; ba cột «Gợi ý …» ghi `CHU GIA`. Cột «Trạng thái» lúc này phải báo «Dòng đủ; còn chọn «Có»
   ở trang «Xác nhận»». Sang trang «Xác nhận»: người soạn `T99`, ngày, chọn «Có». Trạng thái chuyển «✓ Xong». Lưu thành
   `~/thu_phieu_v11/P1_gia.xlsx`.
3. Mở `~/thu_phieu_v11/trong/20261226_WP5_PHIEU_2_VIET_CA_v1.1.xlsx`, trang «Ca», hai dòng: lời kể `LOI KE GIA`; loại
   ca «Một mã Ủng hộ»; mã «Ủng hộ» `X01`; ba ô Có/Không chọn «Không»; người viết `T99`. Trang «Xác nhận» chọn «Có».
   Lưu thành `~/thu_phieu_v11/P2_gia.xlsx`.
4. **Tạo phiếu 3** (bước em bỏ lần trước):

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py gan-nhan --so-ma ~/thu_phieu_v11/P1_gia.xlsx --ca ~/thu_phieu_v11/P2_gia.xlsx --bac-si D99 --out ~/thu_phieu_v11/p3
```

   Phải in `ghi …20261226_WP5_PHIEU_GAN_NHAN_D99_VONG1_v1.1.xlsx`. Phiếu 1 hoặc 2 còn lỗi thì lệnh liệt kê từng lỗi: sửa
   theo lời báo rồi chạy lại.
5. Thử đọc khi **chưa** điền phiếu 3:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py doc --out ~/thu_phieu_v11/csv0 ~/thu_phieu_v11/p3/20261226_WP5_PHIEU_GAN_NHAN_D99_VONG1_v1.1.xlsx
```

   Phải từ chối: `… ô cam kết không dùng AI chưa chọn «Có» — không nhận phiếu.`
6. Mở phiếu 3 trong `~/thu_phieu_v11/p3/`. Lần này trang ca **đã có** `LOI KE GIA`, `X01`, `X02`. Đóng vai bác sĩ D99, mỗi
   ca: `X01` chọn «Ủng hộ», điểm `100`; mã chính `X01`; hai câu Có/Không chọn «Không»; thời gian `3`; ngày làm. Ô KIỂM
   TRA phải «✓ Xong». Trang «Bắt đầu» chọn «Có». Lưu thành `~/thu_phieu_v11/P3_gia.xlsx`.
7. **Thử sai có chủ ý**, mỗi lần một lỗi, ghi nguyên lời báo rồi sửa lại: (a) phiếu 3 đổi điểm thành `90`; (b) phiếu 3
   xoá ô thời gian; (c) phiếu 1 gõ `X01` ở cả hai dòng; (d) phiếu 1 gõ mã `X02.1`; (e) phiếu 2, ô mã «Ủng hộ» gõ
   `X01 BENH GIA 1`.
8. Đọc ra CSV:

```bash
PYTHONIOENCODING=utf-8 uv run --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py doc --out ~/thu_phieu_v11/csv ~/thu_phieu_v11/P1_gia.xlsx ~/thu_phieu_v11/P2_gia.xlsx ~/thu_phieu_v11/P3_gia.xlsx
```

   Phải in 5 dòng `ghi … (2 dòng)`: `P1_gia.csv`, `P2_gia_BLIND.csv`, `P2_gia_KEY_RESEARCHER_ONLY.csv`,
   `annotations.csv`, `plausibility.csv`.
9. Viết `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_DIEN_TAP_PHIEU_TRONG_v1.1.md`, **tự viết**, ba mục `##`:
   1. **Lệnh:** mỗi lệnh bước 1, 4, 5, 8 kèm dòng cuối nó in.
   2. **Thử sai:** năm lỗi bước 7, mỗi lỗi một dòng: làm gì, ô nào báo, lời báo nguyên văn.
   3. **Chỗ khó điền:** phiếu số mấy, trang, ô, vì sao khó. Không có thì ghi «không có».

**Nộp:** chỉ tệp `.md`. `git add` đúng tệp đó; `git status --short` phải có đúng 1 dòng bắt đầu bằng `A `. Commit
`docs(wp5): dry run of blank forms v1.1 with placeholder text`, push, nhắn anh mã commit.

## Không được làm

- Không viết ca, mã, triệu chứng thật. Không gửi phiếu cho ai, không liên hệ bác sĩ hay phòng khám khi anh chưa quyết.
- Không lấy ca từ sổ khám, bệnh án, hay chuyện người bệnh thật.
- Không dùng AI để điền phiếu, viết tệp khai nguồn gốc hay tệp diễn tập.
- Không đưa tệp trong `~/thu_phieu_v11/` lên git. Không xoá, không sửa bốn tệp đã nộp 24/12.
- Không sửa script hay phiếu trong `BaoCao/BaThanh/`. Thấy lỗi thì ghi vào mục 3, anh sửa.
- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.
- Không dùng `git add .`; không tải tệp lên qua trang GitHub.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy, bước mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30
phút thì nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Tệp có 3 mục `##`; mục «AI» có câu trả lời rõ (công cụ, ngày, cột; hoặc «không dùng AI»).

**Nhiệm vụ 2 — đạt khi:**

- ☐ Bước 4 in `ghi …PHIEU_GAN_NHAN_D99_VONG1_v1.1.xlsx`; bước 5 từ chối vì chưa cam kết.
- ☐ Bước 8 in đúng 5 dòng `ghi … (2 dòng)`.
- ☐ Mục «Thử sai» đủ 5 lỗi; lệnh sau ra `3`:

```bash
grep -c "^## " BaoCao/VanHoang/file_nop/<tệp diễn tập v1.1>
```

- ☐ Lệnh sau không in gì:

```bash
git ls-files | grep -i "P1_gia\|P2_gia\|P3_gia\|thu_phieu"
```
