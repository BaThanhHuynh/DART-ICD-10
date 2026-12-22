# Hướng dẫn việc tiếp theo — Minh Hiền · v1.8

- **Ngày:** 2026-12-22 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.5
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261222_DECISION_AND_DEVIATION_v1.5.md`) QĐ33–QĐ38; DEV-059.
- **Thay v1.7 (09/12).** Ba việc của v1.7 đã làm. Bản này thêm luật mới «dữ liệu chỉ do người làm» (QĐ33) và bốn việc
  mới. Mọi lệnh anh đã chạy thử trên bản sao; số ghi trong bản là số lệnh in ra.

## Luật mới từ 19/12 — đọc trước

Đề tài kiểm tra AI, nên dữ liệu có AI ở bất kỳ bước nào thì **không dùng được** cho bài báo (DEV-059).

- **AI (Claude, Codex, ChatGPT, mọi công cụ) không được** viết, gán, dịch, tóm tắt, đề xuất, sửa hay rà **nội dung**:
  nhãn, lý do sàng lọc, quy tắc guideline, phân tích bài lệch, ca bệnh, sổ mã, ma trận tính mới.
- **AI chỉ được:** viết và chạy mã, dựng phiếu trống, kiểm cấu trúc và định dạng, băm SHA-256, chép máy móc giữa
  tệp (không đổi chữ), rà nguồn gốc.
- **Người đã xem đầu ra AI về một bài thì không đọc, không gán bài đó.**
- Quy tắc cũ cho AI dịch / tóm tắt (DEV-049, guideline v2.3 dòng 46) hết hiệu lực.

## Nhận xét bài đã nộp

- **Việc 1 v1.7 (nhận sha256 phiếu A, `9701263`) — Đạt.** Tệp rà v1.3 dòng 19 có phiếu A mới, sha256
  `d2636a90…0756d` khớp log khoá. Trễ vì Tâm khoá 18/12, không phải lỗi của em.
- **Việc 2 v1.7 (so B1, `31f5aae`) — Mục 1 PASS, mục 2–3 Làm lại.** Anh chạy lại lệnh so: thoát 0, «mau so n = 50»,
  đồng thuận thô 42/50, kappa 0,7133; JSON trùng từng trường với tệp em nộp. Báo cáo đủ 4 mục `##`. Nhưng dòng 62
  ghi Claude soạn cột «câu guideline» ở mục 2 và hai cột ở mục 3. Theo luật mới, phần đó không dùng được (QĐ36).
  Anh **không** rà nội dung mục 2–3: trợ lý AI của anh cũng không được đọc phần này.
- **Việc 3 v1.7 (rà bài Tâm, `9701263`) — Đạt.** Mỗi bài một dòng, có lệnh và số. Em bắt đúng hai chỗ quan trọng:
  Codex chép 100 ô cột F, N trước khi khoá, và giờ đọc «khoảng 17h» lệch với giờ khoá 16:21:58.
- **Làm tốt:** em tự ghi thật việc dùng Claude ở dòng 62, nên nhóm bắt được ngay. Em còn tìm ra lỗi BOM của script
  kappa (danh sách có BOM thì ra n = 49 mà vẫn thoát 0) — nhiệm vụ 4 sửa lỗi này.
- **Không phải lỗi riêng của em:** luật mới ra 19/12 nhưng anh chưa báo nhóm trước 21/12.
- **Năm câu em hỏi ở tệp rà v1.3 mục «Cần anh Thành quyết» (QĐ35):**
  1. Tiêu chí log `PHIEU_AI` của Tâm không áp dụng; nhận bảng băm 12 tệp (Zalo 13/12) làm bằng chứng.
  2. Bằng chứng 05/12 giữ ngoài repo. Chỉ bảng băm lên git, nhãn AI không lên git.
  3. Hạn: xem bảng dưới (QĐ38).
  4. Mã `sheet1.xml`: đã xong ở BS3 (em tái tạo đúng từng byte ngày 18/12).
  5. Lỗi BOM: nhiệm vụ 4.

## Tóm tắt 30 giây

- **Gấp nhất (27/12):** báo cáo B1 v1.1 — **tự viết lại** mục 2–3, không AI. Anh chờ bản này để chốt guideline v2.4.
- **Hạn 28/12:** bảng tiếp xúc AI của em (người đọc B), khoá rồi push.
- **Khi Tâm nộp (29/12):** rà hai bài của Tâm.
- **Trước lượt chính:** sửa lỗi BOM của script kappa (v1.1).
- **Không dùng AI cho bất kỳ chữ nào của báo cáo B1, bảng tiếp xúc hay tệp rà. Không sửa phiếu B đã khoá.**

| # | Nhiệm vụ | v1.7 | Hạn |
|---|---|---|---|
| 1 | Báo cáo B1 v1.1 (tự viết mục 2–3) | 2 | **27/12** |
| 2 | Bảng tiếp xúc AI người đọc B | mới | **28/12** |
| 3 | Rà bài Tâm | 3 | **29/12** |
| 4 | Script kappa v1.1 (sửa lỗi BOM) | mới | trước lượt chính |

Mọi lệnh chạy trong **Git Bash**, đứng ở gốc repo, sau `git pull`. Máy em không có `uv` nên lệnh dùng `python` hệ
thống (openpyxl 3.1.5, numpy 1.26.4 như em đã dùng).

## Nhiệm vụ

### 1. Báo cáo B1 v1.1 · hạn 27/12

**Để làm gì:** anh dựa vào mục 2–3 để sửa guideline v2.4 cho lượt chính. Nếu phần đó do AI soạn thì guideline cũng
dính AI.

**Làm thế nào:**

1. Tạo bản mới từ v1.0 (v1.0 giữ nguyên, không sửa):

```bash
cp BaoCao/MinhHien/file_nop/20261221_WP2_B1_BAO_CAO_v1.0.md BaoCao/MinhHien/file_nop/20261222_WP2_B1_BAO_CAO_v1.1.md
```

   Đổi `20261222` thành ngày em làm, ở cả lệnh này và các lệnh dưới.
2. Mở v1.1. Dòng 1: `v1.0` → `v1.1`. Thêm ngay dưới dòng 2: «- Thay v1.0 (21/12) theo QĐ36: mục 2–3 viết lại, không AI.»
3. **Mục 1 giữ nguyên từng chữ.** Đó là đầu ra script, không phải chữ AI.
4. **Xoá hết nội dung mục 2 và mục 3** (giữ hai dòng tiêu đề `## 2. Bài lệch`, `## 3. Nguyên nhân`), kể cả dòng 62.
5. **Tự viết lại** hai mục, cùng bốn phần như v1.7 đã giao: mỗi bài lệch một dòng (`record_id`, nhãn A, nhãn B, mã
   E/U mỗi bên, câu guideline v2.3 liên quan kèm số dòng); mỗi bài một nguyên nhân trong ba loại.
   - Mở hai phiếu đã khoá và guideline v2.3. **Không mở v1.0** khi viết, không chép câu nào từ v1.0 mục 2–3.
   - Không hỏi AI câu nào về bài, nhãn, câu guideline hay nguyên nhân. AI chỉ được chạy lệnh.
6. Mục 4 thêm hai gạch ở cuối:
   - «Theo luật dữ liệu chỉ do người làm (DEV-059), người đọc A đã thấy nhãn AI cả 50 bài nên B1 chỉ dùng để góp ý
     guideline, không làm dữ liệu.»
   - «Mục 2–3 bản v1.0 do Claude soạn đề xuất (21/12). Em đã xem bản đó trước khi tự viết lại v1.1.»

**Nộp:** commit `data(wp2): B1 report v1.1 rewritten without AI`, push, nhắn anh mã commit.

### 2. Bảng tiếp xúc AI người đọc B · hạn 28/12

**Để làm gì:** lượt chính chỉ dùng bài mà người đọc chưa từng thấy đầu ra AI (QĐ35). Em tự khai từng bài: em đã thấy
đề xuất, nhãn, lý do hay tóm tắt của AI về bài đó chưa.

**Làm thế nào:**

1. Tạo phiếu (669 bài: bài đủ điều kiện của registry v2.2 trừ 50 bài B1):

```bash
PYTHONIOENCODING=utf-8 python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py tao --output BaoCao/MinhHien/du_lieu/20261222_WP2_BANG_TIEP_XUC_R_B_v1.0.xlsx --reader R_B --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --nguon-ai BaoCao/TriTam/du_lieu/20261019_WP2_SCREENING_TriTam_v0.16.csv
```

   Phải in `669 bai (da tru 50 bai tap huan B1); ai_trong_repo = co: 621`.
2. Mở phiếu. Chỉ điền hai cột vàng: `da_thay_ai` (`co` / `khong` / `khong_nho`) và `ghi_chu`.
   - `ai_trong_repo = co` nghĩa là tệp sàng lọc v0.x của Tâm có quyết định AI về bài đó. Em từng mở tệp đó (vd. khi
     điều phối Tâm từ 19/09) thì chọn `co`.
   - Em chắc chưa từng mở thì chọn `khong` và ghi lý do ở `ghi_chu`. Một câu giống nhau cho nhiều dòng thì dán
     xuống cả cột được.
   - Không chắc thì chọn `khong_nho` (tính như `co`).
   - Đọc tiêu đề là đủ. Không mở abstract, không dùng AI để điền.
3. Kiểm:

```bash
PYTHONIOENCODING=utf-8 python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py dem BaoCao/MinhHien/du_lieu/20261222_WP2_BANG_TIEP_XUC_R_B_v1.0.xlsx --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv
```

   Phiếu trống in `LOI: con 669 o da_thay_ai trong` và `DEM: FAIL`. Điền xong phải in `DEM: PASS`.
4. Khoá:

```bash
PYTHONIOENCODING=utf-8 python BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py khoa BaoCao/MinhHien/du_lieu/20261222_WP2_BANG_TIEP_XUC_R_B_v1.0.xlsx --registry BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv --b1 BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --log BaoCao/MinhHien/du_lieu/20261222_WP2_BANG_TIEP_XUC_KHOA_LOG_v1.0.csv
```

   Phải in `DA KHOA … sha256 …` và dòng `DUOC DOC (khong, repo trong): <số>`.

**Nộp:** phiếu và log, commit `data(wp2): lock reader B AI-exposure table`, push, nhắn anh số «DUOC DOC» và sha256.

### 3. Rà bài Tâm · hạn 29/12

Giữ cách rà như v1.7: mỗi bài một dòng PASS/FAIL, lệnh đã chạy, số dòng lỗi. Ghi vào
`BaoCao/MinhHien/file_nop/<YYYYMMDD>_RA_BAI_TRI_TAM_v1.4.md` (chép v1.3, thêm dòng; không sửa v1.3). Hai bài của
Tâm (`BaoCao/BaThanh/file_nop/huong_dan_thanh_vien/20261222_NHAN_XET_TRI_TAM_v1.8.md`):

- **So cột (hạn 24/12):** Tâm gửi đầu ra lệnh so cột. Đạt khi in `reader_id: 50`, `prior_exposure: 50` và
  `cot co o khac: 2 · tong o khac: 100`; sha256 dòng đầu trùng `b28c39b7…bdf32` (nhật ký AI của Tâm dòng 102).
  Tâm cũng ghi lại giờ đọc thật.
- **Bảng tiếp xúc R_A (hạn 28/12):** chạy lệnh `dem` của nhiệm vụ 2 trên phiếu của Tâm, phải in `DEM: PASS`; số
  `DUOC DOC` không quá `48`.

Em chỉ kiểm lệnh và số, không mở abstract.

### 4. Script kappa v1.1 (sửa lỗi BOM) · trước lượt chính

**Để làm gì:** ở lượt chính (`--pham-vi chinh`) script **bỏ** các bài tập huấn. Nếu danh sách có BOM, mã đầu không khớp
nên một bài tập huấn lọt vào kappa chính mà không báo gì. Anh đã chạy thử: v1.0 với danh sách có BOM in
«mau so n = 49», thoát 0.

**Làm thế nào:**

1. Chép v1.0 thành v1.1 và chép bộ test (v1.0 giữ nguyên):

```bash
cp BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py BaoCao/MinhHien/du_lieu/20261222_WP2_kappa_v1.1.py
```

```bash
sed 's/20261108_WP2_kappa_v1.0.py/20261222_WP2_kappa_v1.1.py/' BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_test_v1.0.py > BaoCao/MinhHien/du_lieu/20261222_WP2_kappa_test_v1.1.py
```

2. Mở `20261222_WP2_kappa_v1.1.py`, thay dòng 146:

```python
        train = {line.strip() for line in training.read_text(encoding="utf-8").splitlines() if line.strip()}
```

   bằng bốn dòng (giữ 8 dấu cách đầu dòng):

```python
        train = {line.strip() for line in training.read_text(encoding="utf-8-sig").splitlines() if line.strip()}
        unknown = sorted(train - set(eligible))
        if unknown:
            raise KappaError(f"danh sach tap huan co {len(unknown)} ma khong co trong registry: {unknown[:3]}")
```

3. Chạy test:

```bash
PYTHONIOENCODING=utf-8 python BaoCao/MinhHien/du_lieu/20261222_WP2_kappa_test_v1.1.py
```

   Phải in `Ran 10 tests` và `OK`.

**Nộp:** commit `fix(wp2): kappa v1.1 reads BOM lists and stops on unknown training ids`, push.

## Không được làm

- Không dùng AI cho nội dung (mục «Luật mới» ở đầu). AI chỉ chạy lệnh, kiểm định dạng, băm.
- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không sửa phiếu B đã khoá, log khoá, báo cáo B1 v1.0 hay bất kỳ tệp đã nộp nào. Sửa = tệp mới, phiên bản mới.
- Không đổi nội dung quy tắc guideline; báo cáo B1 chỉ **đề xuất**, anh chốt.
- Không tạo phiếu đọc lượt chính trước khi anh mở (QĐ37).
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Lệnh sau không in gì (mục 1 giữ nguyên từng chữ):

```bash
diff <(sed -n '/^## 1/,/^## 2/p' BaoCao/MinhHien/file_nop/20261221_WP2_B1_BAO_CAO_v1.0.md) <(sed -n '/^## 1/,/^## 2/p' BaoCao/MinhHien/file_nop/<B1 v1.1>)
```

- ☐ Lệnh sau ra `0` (trên v1.0 ra `1`, dòng 62):

```bash
sed -n '/^## 2/,/^## 4/p' BaoCao/MinhHien/file_nop/<B1 v1.1> | grep -ci "claude\|codex\|chatgpt\|gemini\|copilot"
```

- ☐ `grep -c "^## "` trên v1.1 ra `4`.
- ☐ Mục 4 có hai gạch mới; v1.0 không đổi (`git status` không có dòng `M` cho v1.0).

**Nhiệm vụ 2 — đạt khi:**

- ☐ `tao` in `669 bai … ai_trong_repo = co: 621`.
- ☐ `dem` in `DEM: PASS`; `khoa` in `DA KHOA`; log có đúng một dòng dữ liệu, `reader_id` là `R_B`.

**Nhiệm vụ 3 — đạt khi:**

- ☐ Tệp rà v1.4 có một dòng PASS/FAIL cho mỗi bài của Tâm, kèm lệnh đã chạy.

**Nhiệm vụ 4 — đạt khi:**

- ☐ Test in `Ran 10 tests` và `OK`.
- ☐ `diff` giữa v1.0 và v1.1 chỉ khác đúng dòng 146 (thêm 3 dòng):

```bash
diff BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py BaoCao/MinhHien/du_lieu/20261222_WP2_kappa_v1.1.py | grep -c '^>'
```

  Phải ra `4`.
