# Hướng dẫn việc tiếp theo — Văn Hoàng · v2.0

- **Ngày:** 2026-12-16 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.4
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261209_DECISION_AND_DEVIATION_v1.4.md`) mục 2, QĐ32; D01 v1.1 QĐ16; DEV-057.
- **Thay v1.9 (11/12).** Bản v1.9 chưa lên git; em chưa nhận thì chỉ cần đọc bản này. Việc ký WP8 đã xong ở tệp gốc.
  Còn lại: dọn các bản sao em đã đẩy lên (mới), D07 v1.3 và WP6 v1.5, D08 v1.4 (giữ nội dung như v1.9, đổi hạn vì
  hạn cũ 12/12, 13/12 đã qua).

## Nhận xét bài nộp 16/12

Anh đã kiểm commit `7a515a7` và `4873e23` (16/12 17:33).

- **Ký WP8 v1.1 vào tệp gốc — PASS.** `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 192
  đã ghi `2026-12-10`, chỉ đổi đúng dòng đó. `grep "(chờ)"` trên tệp gốc ra `0`.
- **Nộp bằng Git trên máy — PASS.** Người commit là `Đậu Văn Hoàng`, không còn `GitHub`. `git pull` gộp nhánh đúng,
  không xung đột.
- **Bản sao — Làm lại.** Repo hiện có thêm 6 tệp thừa, đều đã có ở chỗ khác:
  - `BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` (bản sao WP8 từ 10/12, vẫn chưa xoá).
  - `BaoCao/VanHoang/tonghop/` gồm 4 tệp: 3 tệp giống hệt từng byte bản trong `file_nop/` hoặc tệp WP8 gốc (anh đã
    so bằng `cmp`), và `mew.md` rỗng.
  - `BaoCao/VanHoang/20261210_TONG_HOP_FILE_DA_TAO_v1.0.md`: chính dòng 3 của tệp này ghi «cục bộ, KHÔNG commit lên
    Git», nhưng em vẫn commit.
- **D07 v1.3 — Chưa làm.** D07 v1.2 dòng 57 vẫn «PENDING … chờ Văn Hoàng».
- **WP6 v1.5, D08 v1.4 — Chưa làm** (việc mới của v1.9).
- **Làm tốt:** lần đầu tự commit và push từ máy; sửa tệp gốc đúng một dòng, không lan sang chỗ khác.
- **Cần sửa — mỗi tệp chỉ có một bản.** Muốn đối chiếu thì mở tệp thật; không chép sang thư mục khác rồi commit.
  Hai bản cùng tên, cùng nội dung ở hai chỗ làm người đọc không biết bản nào là bản chính.
- **Cần sửa — trước khi commit phải xem `git status --short`.** Chỉ `git add` đúng tệp của nhiệm vụ. Không dùng
  `git add .`.
- **Cần sửa — lời commit nói đúng việc đã làm.** Commit `7a515a7` ghi «Add WP6 … create new placeholder file», không
  nhắc chữ ký WP8 là việc chính. Mỗi nhiệm vụ một commit, lời commit dùng câu anh ghi sẵn ở mục «Nộp».
- **Không phải lỗi của em — đường dẫn cũ.** Ngày 09/12 anh chia `BaoCao/BaThanh/file_nop/` thành 5 thư mục con
  (`quyet_dinh/`, `thu_ben_ngoai/`, `wp_ky_thuat/`, `huong_dan_thanh_vien/`, `gui_thay/`; bảng cũ → mới ở
  `BaoCao/BaThanh/file_nop/README.md`). Vì thế D07 v1.2 có 3 dòng, WP6 v1.4 có 18 dòng, D08 v1.3 có 5 dòng trỏ tới
  tệp đã chuyển chỗ. Anh viết sẵn script để em sửa trong vài phút (nhiệm vụ 2, 3).

## Tóm tắt 30 giây

- **Gấp nhất (17/12):** xoá 6 tệp thừa bằng `git rm`. Anh chờ việc này để chạy lại `governance/MANIFEST.csv`.
- **Hạn 18/12:** D07 v1.3 ghi chữ ký WP8 + sửa đường dẫn.
- **Hạn 19/12:** WP6 v1.5, D08 v1.4 — chỉ sửa đường dẫn.
- **Kế hoạch thử ca mới:** vẫn chờ anh và thầy trả lời bốn câu ở mục 7. **Không sinh ca, không liên hệ bác sĩ.**
- **Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`. Không ghi «bác sĩ đã duyệt / đã ký» khi không có tệp chứng minh.**

| # | Nhiệm vụ | v1.9 | Hạn |
|---|---|---|---|
| 1 | Xoá 6 tệp thừa | mới | **17/12** |
| 2 | D07 v1.3 (dòng 57 + đường dẫn) | 2 | **18/12** |
| 3 | WP6 v1.5, D08 v1.4: sửa đường dẫn | 3 | **19/12** |

## Nhiệm vụ

Mọi lệnh chạy trong **Git Bash**, đứng ở thư mục gốc repo. Trước mỗi nhiệm vụ chạy `git pull`; lệnh phải in
`Already up to date.` hoặc danh sách tệp, không có chữ `CONFLICT`.

### 1. Xoá 6 tệp thừa · hạn 17/12

**Để làm gì:** mỗi tệp chỉ một bản ở đúng chỗ. Anh cần repo sạch để sinh lại `governance/MANIFEST.csv` (danh sách
mã băm SHA-256 của mọi tệp bàn giao); bản sao làm danh sách này phình ra vô ích.

**Làm thế nào:**

1. Xoá khỏi repo (vẫn còn trong lịch sử git, lấy lại được khi cần):

```bash
git rm BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

```bash
git rm -r BaoCao/VanHoang/tonghop
```

```bash
git rm BaoCao/VanHoang/20261210_TONG_HOP_FILE_DA_TAO_v1.0.md
```

   Lệnh thứ hai in 4 dòng `rm '…'`. Muốn giữ tệp tổng hợp để tự đọc thì chép nó ra ngoài repo (vd. `Documents/`)
   **trước** lệnh thứ ba.

2. Kiểm:

```bash
git status --short
```

   Phải in đúng 6 dòng, dòng nào cũng bắt đầu bằng `D ` (chữ D rồi dấu cách):
   `BaoCao/VanHoang/20261210_TONG_HOP_FILE_DA_TAO_v1.0.md`, `BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`
   và 4 tệp trong `BaoCao/VanHoang/tonghop/`. Có dòng `M` hay `??` là em đang sửa dở tệp khác — dừng, nhắn anh.

3. Commit và đẩy lên:

```bash
git commit -m "chore(vh): remove duplicate copies and local summary"
```

```bash
git push
```

**Nộp:** nhắn anh mã commit (`git log -1 --format=%h`).

### 2. D07 v1.3 · hạn 18/12

**Để làm gì:** D07 dòng 57 đang ghi WP8 «PENDING». Phải ghi kết quả ký để anh dẫn vào D01 bản mới.

**Làm thế nào:**

1. Tạo tệp `BaoCao/VanHoang/du_lieu/20261216_WP6_sua_duong_dan_v1.0.py`, chép nguyên mã sau (script đổi đường dẫn cũ
   `BaoCao/BaThanh/file_nop/<tên>` sang thư mục con mới; không ghi đè tệp đã có):

```python
"""Doi duong dan cu BaoCao/BaThanh/file_nop/<ten> sang thu muc con moi (chia ngay 09/12/2026).

Chay tu goc repo:  python <tep nay> <tep vao.md> <tep ra.md>
Khong ghi de tep ra da co. In so cho da sua va ten khong tim thay.
"""
import re
import sys
from pathlib import Path

GOC = Path("BaoCao/BaThanh/file_nop")
MAU = re.compile(r"BaoCao/BaThanh/file_nop/([^/`\s)|*,;]+)")

vao, ra = Path(sys.argv[1]), Path(sys.argv[2])
if ra.exists():
    sys.exit(f"{ra} da co, khong ghi de")

da_sua = 0
khong_thay = set()


def doi(m):
    global da_sua
    ten = m.group(1)
    if (GOC / ten).exists():
        return m.group(0)
    thay = list(GOC.glob("*/" + ten))
    if len(thay) != 1:
        khong_thay.add(ten)
        return m.group(0)
    da_sua += 1
    return thay[0].as_posix()


chu = MAU.sub(doi, vao.read_text(encoding="utf-8"))
ra.write_text(chu, encoding="utf-8", newline="")
print(f"da sua {da_sua}; khong tim thay {len(khong_thay)}: {sorted(khong_thay)}")
```

2. Chép D07 v1.2 sang bản mới, đồng thời sửa đường dẫn (thay `<YYYYMMDD>` bằng ngày em làm):

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261216_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md
```

   Phải in `da sua 3; khong tim thay 0: []`.

3. Mở tệp v1.3 bằng VS Code. Sửa dòng 1 (`v1.2` → `v1.3`), dòng 3 («Thay v1.2 (07/12) theo nhận xét v2.0; giữ
   nguyên v1.2, v1.1»), dòng 4 (ngày lập, phiên bản).
4. Viết lại dòng 57 thành:
   «**Ghi chú WP8 v1.1:** **ĐÃ KÝ** — Văn Hoàng ký ngày 10/12/2026 (lần đầu trên bản sao, commit `488900d`); chữ ký ở
   dòng 192 tệp gốc `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` từ commit `7a515a7`.»
   Không sửa chỗ khác.
5. Đưa đúng hai tệp vào commit:

```bash
git add BaoCao/VanHoang/du_lieu/20261216_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md
```

```bash
git status --short
```

   Phải in đúng 2 dòng bắt đầu bằng `A `.

**Nộp:** commit `docs(wp5): D07 v1.3 records WP8 signature`, `git push`, nhắn anh mã commit.

### 3. WP6 v1.5, D08 v1.4: sửa đường dẫn · hạn 19/12

**Để làm gì:** hồ sơ WP6 và D08 sẽ đưa thầy và phòng khám đọc. Đường dẫn trỏ vào tệp không còn ở đó thì người đọc
không kiểm lại được căn cứ. Lần này **chỉ sửa đường dẫn**, nội dung giữ như WP6 v1.4 / D08 v1.3.

**Làm thế nào:**

1. Tạo WP6 v1.5 từ v1.4:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261216_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.5.md
```

   Phải in `da sua 20; khong tim thay 0: []` (20 chỗ trên 18 dòng).

2. Mở WP6 v1.5. Sửa dòng 1 (`v1.4` → `v1.5`) và dòng 3: ngày lập; «sửa từ v1.4 theo nhận xét v2.0: chỉ đổi đường dẫn
   tới tệp đã chuyển thư mục ngày 09/12»; thêm v1.4 vào danh sách bản giữ nguyên. Không sửa chỗ khác.
3. Tạo D08 v1.4 từ v1.3:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261216_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_ETHICS_AND_CASE_PROVENANCE_v1.4.md
```

   Phải in `da sua 8; khong tim thay 0: []`.

4. Mở D08 v1.4. Sửa dòng 1, 3, 4 (phiên bản, «Thay v1.3 theo nhận xét v2.0», ngày lập). Dòng 11: trỏ tới WP6 v1.5,
   ghi «v1.5 chỉ đổi đường dẫn, nội dung như v1.4». Dòng 9, 12, 17: đổi `v1.4` thành `v1.5`. Không sửa chỗ khác.
5. `git add` đúng hai tệp mới; `git status --short` phải in đúng 2 dòng bắt đầu bằng `A `.

**Nộp:** commit `docs(wp6): dossier v1.5 and D08 v1.4 fix moved paths`, `git push`, nhắn anh mã commit.

## Không được làm

- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.
- Không sửa raw annotation hay tệp đã nộp. Sửa = tệp mới, phiên bản mới.
- Không chép tệp (của em hay của người khác) sang thư mục khác rồi commit. Không commit tệp rỗng, tệp nháp.
- Không dùng `git add .`; không tải tệp lên qua trang GitHub.
- Không sinh ca, không làm phiếu, không liên hệ bác sĩ hay phòng khám cho vòng thử mới khi anh chưa quyết.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán. `git push` báo `rejected` thì chạy `git pull` rồi `git push` lại; vẫn lỗi thì dừng, chụp màn
hình gửi anh. **Không** quay lại tải qua trang web.

## Tiêu chí nghiệm thu

**Chung cho mọi nhiệm vụ:**

- ☐ Xong cả ba nhiệm vụ, lệnh sau in tên em ở cả ba dòng, không dòng nào là `GitHub` hay `hateyou2k7-cell` (tên
  khi tải qua web ngày 10/12):

```bash
git log -3 --format='%h %an %s' -- BaoCao/VanHoang
```

**Nhiệm vụ 1 — đạt khi:**

- ☐ Lệnh sau không in gì (hiện in 6 dòng):

```bash
git ls-files BaoCao/VanHoang/tonghop BaoCao/VanHoang/20261210_TONG_HOP_FILE_DA_TAO_v1.0.md BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

- ☐ Lệnh sau vẫn không in gì (tệp WP8 gốc giữ chữ ký):

```bash
grep -n "(chờ)" BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

**Nhiệm vụ 2 — đạt khi:**

- ☐ Hai lệnh sau đều ra `0` (trên D07 v1.2 ra `1` và `3`):

```bash
grep -c "chờ Văn Hoàng\|Văn Hoàng xem xét" BaoCao/VanHoang/file_nop/<D07 v1.3>
```

```bash
grep -c "BaoCao/BaThanh/file_nop/[0-9]" BaoCao/VanHoang/file_nop/<D07 v1.3>
```

- ☐ Lệnh sau ra `6` (dòng 1, 3, 4, 57 và hai dòng đường dẫn 5, 38):

```bash
diff BaoCao/VanHoang/file_nop/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md BaoCao/VanHoang/file_nop/<D07 v1.3> | grep -c '^<'
```

- ☐ Dòng 57 có `488900d` và `7a515a7`.

**Nhiệm vụ 3 — đạt khi:**

- ☐ Lệnh sau ra `0` cho cả hai tệp (trên WP6 v1.4 ra `18`, D08 v1.3 ra `5`):

```bash
grep -c "BaoCao/BaThanh/file_nop/[0-9]" BaoCao/VanHoang/file_nop/<WP6 v1.5> BaoCao/VanHoang/file_nop/<D08 v1.4>
```

- ☐ Lệnh sau ra `20` (18 dòng đường dẫn + dòng 1, 3):

```bash
diff BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md BaoCao/VanHoang/file_nop/<WP6 v1.5> | grep -c '^<'
```

- ☐ Lệnh sau ra `12` (5 dòng đường dẫn + dòng 1, 3, 4, 9, 11, 12, 17):

```bash
diff BaoCao/VanHoang/file_nop/20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md BaoCao/VanHoang/file_nop/<D08 v1.4> | grep -c '^<'
```

- ☐ WP6 v1.5 vẫn ra `3` với `grep -c "truy cập [0-9][0-9]/[0-9][0-9]/2026"`.
- ☐ D08 v1.4: `grep -c "DAO_DUC_v1.4.md"` ra `0` (v1.3 ra `1`), `grep -c "DAO_DUC_v1.5.md"` ra `1`.
