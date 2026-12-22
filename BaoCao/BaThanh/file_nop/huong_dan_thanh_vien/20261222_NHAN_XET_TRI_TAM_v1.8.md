# Hướng dẫn việc tiếp theo — Trí Tâm · v1.8

- **Ngày:** 2026-12-22 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.5
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261222_DECISION_AND_DEVIATION_v1.5.md`) QĐ33–QĐ38; DEV-059.
- **Thay v1.7 (09/12).** Hai việc của v1.7 đã nộp. Bản này thêm luật mới «dữ liệu chỉ do người làm» (QĐ33) và hai
  việc mới. Mọi lệnh anh đã chạy thử trên bản sao; số ghi trong bản là số lệnh in ra.

## Luật mới từ 19/12 — đọc trước

Đề tài kiểm tra AI, nên dữ liệu có AI ở bất kỳ bước nào thì **không dùng được** cho bài báo (DEV-059).

- **AI (Codex, Claude, ChatGPT, mọi công cụ) không được** viết, gán, dịch, tóm tắt, đề xuất, sửa hay rà **nội dung**:
  nhãn, lý do sàng lọc, quy tắc guideline, ma trận tính mới. **AI cũng không được ghi vào ô nào của phiếu.**
- **AI chỉ được:** chạy lệnh của nhóm, kiểm cấu trúc, băm SHA-256, chép máy móc giữa tệp (không đổi chữ).
- **Người đã xem đầu ra AI về một bài thì không đọc, không gán bài đó.**
- Guideline v2.3 dòng 46 (cho AI dịch / tóm tắt) hết hiệu lực.

## Nhận xét bài đã nộp

- **Việc 1 v1.7 (khoá phiếu cũ, nhật ký dùng AI, `419887f`) — Đạt.** Bảng nhật ký đủ năm cột; dòng nào cũng ghi rõ AI
  có đề xuất nhãn hay không. Phiếu chuẩn 05/12 không khoá được vì 50 ô quyết định trống (nhãn AI nằm ở bản review
  riêng); em dừng, không sửa phiếu, đúng. Anh nhận bảng băm 12 tệp thay log `PHIEU_AI`. Trễ 1 ngày (hạn 10/12).
- **Bổ sung nhật ký (+70 dòng vào tệp đã nộp, `b5f5821`) — Nhận, lần này là ngoại lệ.** `git diff --numstat` ra
  `70 0`: chỉ thêm ở cuối, đúng phiếu BS2. **Từ nay sửa = tệp mới, phiên bản mới.**
- **Việc 2 v1.7 (phiếu A v1.1, `b5f5821`) — Đạt hình thức, trễ 5 ngày** (hạn 13/12, khoá 18/12). Anh chạy lại `kiem`:
  `chua doc: 0`, `KIEM: PASS`; sha256 `d2636a90…0756d` khớp log. Hai chỗ còn phải làm rõ (nhiệm vụ 1):
  - Nhật ký AI dòng 93–94: Codex chép `R_A` vào `F2:F51` và `true` vào `N2:N51`. Theo luật mới AI không ghi vào ô
    phiếu. Lần này xảy ra trước luật nên anh nhận, nhưng em phải tự chứng minh chỉ hai cột đó đổi.
  - Em nhắn «đọc khoảng 17h ngày 18/12», nhưng log khoá ghi 16:21:58, commit 16:27:34. Ghi lại giờ đọc thật.
- **B1 sau luật mới (QĐ36):** em đã thấy nhãn AI cả 50 bài ngày 05/12, nên phiếu A v1.1 chỉ dùng để tập huấn và góp ý
  guideline, không làm dữ liệu.
- **Lượt chính (QĐ35):** em vẫn là người đọc A, nhưng **chỉ đọc bài em chưa từng thấy đầu ra AI**. Tệp sàng lọc
  v0.x của em có quyết định AI cho 621/669 bài lượt chính (DEV-017), nên em đọc được nhiều nhất 48 bài. Nhiệm vụ 2
  lập bảng để biết chính xác.
- **Làm tốt:** ghi thật cả điều bất lợi («đề xuất nhãn và lý do cho cả 50 bài»); dừng khi `khoa` từ chối.
- **Cần sửa:** đọc kỹ bước giao trước khi nộp. Bản em gửi ghi `Tri Tam` ở cột `reader_id` (phải là `R_A`) và `false`
  ở `prior_exposure` (v1.7 bước 3 ghi `true` cả 50 bài). Đọc đúng thì không cần ai sửa hộ.

## Tóm tắt 30 giây

- **Gấp nhất (24/12):** tự so cột bản gốc với phiếu đã khoá, ghi giờ đọc thật. Minh Hiền chờ để rà.
- **Hạn 28/12:** bảng tiếp xúc AI người đọc A, **tự điền**, khoá rồi push.
- **Không để AI ghi vào ô phiếu nào. Không sửa phiếu A v1.1, registry v2.2 hay tệp đã nộp.**

| # | Nhiệm vụ | v1.7 | Hạn |
|---|---|---|---|
| 1 | So cột phiếu A, giờ đọc thật | mới | **24/12** |
| 2 | Bảng tiếp xúc AI người đọc A | mới | **28/12** |

Lệnh viết cho Git Bash, đứng ở gốc repo, sau `git pull`. Chạy trong PowerShell thì bỏ `PYTHONIOENCODING=utf-8` ở đầu
lệnh, chạy trước một lần `$env:PYTHONIOENCODING = "utf-8"`.

## Nhiệm vụ

### 1. So cột phiếu A, giờ đọc thật · hạn 24/12

**Để làm gì:** chứng minh giữa bản em gửi (trước khi Codex chép F, N) và phiếu đã khoá, chỉ hai cột `reader_id`,
`prior_exposure` đổi, không nhãn nào đổi. Script chỉ in số ô khác theo từng cột, không in nội dung ô nào.

**Làm thế nào:**

1. Tìm bản gốc `20261218_WP2_B1_PHIEU_DOC_A_v1.1_TriTam.xlsx` trong thư mục bằng chứng ngoài repo. **Không chép nó
   vào repo.**
2. Chạy (thay `<đường dẫn bản gốc>`):

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261222_WP2_so_cot_phieu_v1.0.py "<đường dẫn bản gốc>" BaoCao/TriTam/du_lieu/20261218_WP2_B1_PHIEU_DOC_A_v1.1.xlsx
```

   Lệnh in sha256 hai tệp, rồi số ô khác của 14 cột. Đúng như nhật ký thì phải ra `reader_id: 50`,
   `prior_exposure: 50`, 12 cột còn lại `0`, dòng cuối `cot co o khac: 2 · tong o khac: 100`. Dòng sha256 đầu phải là
   `b28c39b7a596dac322f5094bb113d5d0dcb2a99d63fa859644a4d85e494bdf32` (nhật ký AI dòng 102). Ra khác thì **không sửa
   gì**, nhắn Minh Hiền nguyên đầu ra.
3. Tạo `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_B1_SO_COT_PHIEU_A_v1.0.md`. **Em tự viết**, không nhờ AI:
   - lệnh đã chạy và đầu ra, chép nguyên trong khối mã;
   - một câu giờ đọc thật ngày 18/12 (từ mấy giờ tới mấy giờ, trước lúc khoá 16:21:58); không nhớ thì ghi «không nhớ».
4. Từ nay mỗi lần dùng AI (kể cả chỉ chạy lệnh) ghi vào nhật ký **mới**
   `BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_NHAT_KY_DUNG_AI_v1.1.md`, cùng năm cột như v1.0. Không thêm vào v1.0.

**Nộp:** commit `docs(wp2): compare reader A form columns before and after lock`, push, nhắn Minh Hiền mã commit.

### 2. Bảng tiếp xúc AI người đọc A · hạn 28/12

**Để làm gì:** lượt chính chỉ dùng bài em chưa từng thấy đầu ra AI (QĐ35). Em tự khai từng bài.

**Làm thế nào:**

1. Tạo phiếu (669 bài: bài đủ điều kiện của registry v2.2 trừ 50 bài B1):

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py tao --output BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_BANG_TIEP_XUC_R_A_v1.0.xlsx --reader R_A --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --nguon-ai BaoCao/TriTam/du_lieu/20261019_WP2_SCREENING_TriTam_v0.16.csv
```

   Phải in `669 bai (da tru 50 bai tap huan B1); ai_trong_repo = co: 621`.
2. Mở phiếu bằng Excel. **Tự điền**, chỉ hai cột vàng: `da_thay_ai` (`co` / `khong` / `khong_nho`) và `ghi_chu`.
   - 621 dòng `ai_trong_repo = co`: đó là bài AI đã sàng lọc theo uỷ quyền của em (DEV-017). Chọn `co`; dán xuống cả
     cột cho nhanh cũng được.
   - 48 dòng còn lại (từ `WP2-669`): xem tiêu đề, tự hỏi em đã từng đưa bài này vào AI, hay thấy AI nói gì về nó
     chưa (kể cả trong Codex, ChatGPT, tin nhắn). Chắc chưa thì `khong`; không chắc thì `khong_nho`.
   - Không mở abstract, không nhờ AI điền hay gợi ý.
3. Kiểm:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py dem BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_BANG_TIEP_XUC_R_A_v1.0.xlsx --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv
```

   Phiếu trống in `LOI: con 669 o da_thay_ai trong` và `DEM: FAIL`. Điền xong phải in `DEM: PASS`. Dòng
   `DUOC DOC (khong, repo trong)` là số bài em được đọc ở lượt chính, không quá `48`.
4. Khoá:

```bash
PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py khoa BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_BANG_TIEP_XUC_R_A_v1.0.xlsx --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --log BaoCao/TriTam/du_lieu/<YYYYMMDD>_WP2_BANG_TIEP_XUC_KHOA_LOG_v1.0.csv
```

   Phải in `DA KHOA … sha256 …`.

**Nộp:** phiếu và log, commit `data(wp2): lock reader A AI-exposure table`, push, nhắn Minh Hiền và anh số «DUOC DOC»,
sha256, mã commit.

## Không được làm

- Không để AI ghi vào ô phiếu nào, không hỏi AI nhãn, lý do hay «bài này đã thấy chưa».
- Không chép bản gốc `…_TriTam.xlsx` hay bằng chứng 05/12 vào repo (nhãn AI không lên git, QĐ35).
- Không sửa phiếu A v1.1, registry v2.2, guideline v2.3, nhật ký AI v1.0 hay bất kỳ tệp đã nộp nào. Sửa = tệp mới.
- Không tạo phiếu đọc lượt chính trước khi anh mở (QĐ37).
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact` (hệ quả của một điểm lệch, đóng băng
  lúc duyệt) của dòng nào.
- Không cài thêm gói ngoài lệnh đã giao.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn Minh Hiền qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30
phút thì nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Đầu ra lệnh so có `cot co o khac: 2 · tong o khac: 100`, hai cột khác là `reader_id` và `prior_exposure`.
- ☐ Dòng sha256 đầu là `b28c39b7…bdf32`; dòng thứ hai là `d2636a90…0756d`.
- ☐ Tệp `…_SO_COT_PHIEU_A_v1.0.md` có câu giờ đọc thật; `git status --short` không có dòng `M` (không sửa tệp cũ).

**Nhiệm vụ 2 — đạt khi:**

- ☐ `tao` in `669 bai … ai_trong_repo = co: 621`.
- ☐ `dem` in `DEM: PASS`, `DUOC DOC` không quá `48`.
- ☐ `khoa` in `DA KHOA`; log có đúng một dòng dữ liệu, `reader_id` là `R_A`.
- ☐ Nhật ký AI v1.1 có dòng cho mọi lần dùng AI trong nhiệm vụ 1, 2 (không dùng thì ghi «không dùng AI»).
