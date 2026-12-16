# Hướng dẫn việc tiếp theo — Văn Hoàng · v1.9

- **Ngày:** 2026-12-11 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.4
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261209_DECISION_AND_DEVIATION_v1.4.md`) mục 2, QĐ32; D01 v1.1 QĐ16; DEV-057.
- **Thay v1.8 (09/12).** Việc 1, 2 của v1.8 đã nhận. Việc 3 (D07 v1.3) chưa nộp, dời hạn sang **12/12**. Thêm hai
  việc mới: chuyển chữ ký WP8 vào tệp gốc (12/12) và sửa đường dẫn cũ trong WP6, D08 (13/12).

## Nhận xét bài nộp 10/12

Anh đã kiểm commit `488900d` (10/12 19:26, ba tệp).

- **Việc 1 (ký WP8 v1.1) — Đạt về nội dung, sai chỗ nộp.** Em ký ngày 2026-12-10 và chỉ đổi đúng dòng 192 (anh so
  từng byte với tệp gốc). Nhưng em ký trên **bản sao** `BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`.
  Tệp gốc `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 192 vẫn `*(chờ)*`. Repo đang có
  hai tệp cùng tên, khác nội dung: người đọc không biết tệp nào có hiệu lực.
- **Việc 2 (WP6 v1.4, D08 v1.3) — PASS.** Lệnh grep ra `0` cả hai tệp; `truy cập DD/MM/2026` ra `3`; WP6 chỉ đổi dòng 1,
  3, 36–38, 176; D08 dẫn đúng WP6 v1.4, dòng 17 ghi kết quả mở URL và giữ đủ bốn mục còn chờ. Không có câu «đã được
  Hội đồng Đạo đức thẩm định / chấp thuận / miễn».
- **Việc 3 (D07 v1.3) — Chưa làm.** Không có tệp D07 v1.3. D07 v1.2 dòng 57 vẫn «PENDING … chờ Văn Hoàng xem xét».
- **Làm tốt:** nộp đúng hạn 10/12; sửa đúng phạm vi, không lan sang chỗ khác; viết ngôi thứ nhất («tôi đã tự mở»), đã
  bỏ hẳn câu ngôi thứ ba về chính em.
- **Cần sửa — vẫn tải lên qua trang GitHub** (lần thứ ba; người commit là `GitHub`). Lần này **bắt buộc** nộp bằng
  Git Bash trên máy em. Nhiệm vụ 1 viết từng lệnh.
- **Cần sửa — ký thẳng vào tệp gốc.** Khi hướng dẫn bảo «thay dòng X của tệp Y», em sửa chính tệp Y. Không chép tệp
  sang thư mục của em.
- **Không phải lỗi của em — đường dẫn cũ.** Ngày 09/12 anh chia `BaoCao/BaThanh/file_nop/` thành 5 thư mục con
  (`quyet_dinh/`, `thu_ben_ngoai/`, `wp_ky_thuat/`, `huong_dan_thanh_vien/`, `gui_thay/`; bảng cũ → mới ở
  `BaoCao/BaThanh/file_nop/README.md`). Vì thế WP6 v1.4 có 18 dòng, D08 v1.3 có 5 dòng, D07 v1.2 có 3 dòng trỏ tới tệp
  đã chuyển chỗ. Anh viết sẵn script để em sửa trong vài phút (nhiệm vụ 2, 3).

## Tóm tắt 30 giây

- **Gấp nhất (12/12):** chuyển chữ ký WP8 vào tệp gốc, xoá bản sao, bằng Git Bash. Anh chờ việc này để ghi WP8 PASS
  vào D01.
- **Cùng hạn 12/12:** D07 v1.3 ghi chữ ký WP8.
- **Hạn 13/12:** WP6 v1.5, D08 v1.4 — chỉ sửa đường dẫn.
- **Kế hoạch thử ca mới:** vẫn chờ anh và thầy trả lời bốn câu ở mục 7. **Không sinh ca, không liên hệ bác sĩ.**
- **Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`. Không ghi «bác sĩ đã duyệt / đã ký» khi không có tệp chứng minh.**

| # | Nhiệm vụ | v1.8 | Hạn |
|---|---|---|---|
| 1 | Chuyển chữ ký WP8 vào tệp gốc | 1 | **12/12** |
| 2 | D07 v1.3 (dòng 57 + đường dẫn) | 3 | **12/12** |
| 3 | WP6 v1.5, D08 v1.4: sửa đường dẫn | mới | **13/12** |

## Nhiệm vụ

### 1. Chuyển chữ ký WP8 vào tệp gốc · hạn 12/12

**Để làm gì:** chữ ký chỉ có hiệu lực ở tệp gốc mà `governance/MANIFEST.csv` theo dõi. Anh cần dòng 192 của tệp gốc có
ngày ký để ghi WP8 PASS vào D01.

**Làm thế nào** (mọi lệnh chạy trong **Git Bash**, đứng ở thư mục gốc repo):

1. Lấy bản mới nhất:

```bash
git pull
```

   Phải in `Already up to date.` hoặc danh sách tệp; không có chữ `CONFLICT`.

2. Kiểm tên và email:

```bash
git config user.email
```

   Phải in một địa chỉ có dấu `@`. Không in gì thì chạy `git config --global user.email "<email của em>"`.

3. Mở `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` bằng VS Code. Dòng 192: thay `*(chờ)*`
   bằng `2026-12-10` (ngày em đã ký). Lưu. Không sửa chỗ khác.
4. So tệp gốc vừa sửa với bản sao em đã nộp:

```bash
diff BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

   Phải **không in gì** (hai tệp giống hệt). In ra dòng nào là em sửa lệch chỗ đó; in ra cả tệp là trình soạn đã đổi
   kiểu xuống dòng — mở lại bằng VS Code, góc dưới phải chọn `LF`, lưu lại.

5. Xoá bản sao (vẫn còn trong lịch sử git ở commit `488900d`) và đưa tệp gốc vào commit:

```bash
git rm BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

```bash
git add BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

```bash
git status --short
```

   Phải in đúng hai dòng: `M  BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` và
   `D  BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`.

6. Commit và đẩy lên:

```bash
git commit -m "docs(wp8): move VH signature into canonical WP8 v1.1, drop copy"
```

```bash
git push
```

```bash
git log -1 --format='%h %cn'
```

   Phải in mã commit và **tên em**, không phải `GitHub`. Ghi lại mã này cho nhiệm vụ 2.

**Nộp:** nhắn anh mã commit.

### 2. D07 v1.3 · hạn 12/12 (sau nhiệm vụ 1)

**Để làm gì:** D07 dòng 57 đang ghi WP8 «PENDING». Phải ghi kết quả ký để D01 dẫn được.

**Làm thế nào:**

1. Tạo tệp `BaoCao/VanHoang/du_lieu/20261211_WP6_sua_duong_dan_v1.0.py`, chép nguyên mã sau (script đổi đường dẫn cũ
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
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261211_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261207_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.2.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md
```

   Phải in `da sua 3; khong tim thay 0: []`.

3. Mở tệp v1.3. Sửa dòng 1 (`v1.2` → `v1.3`), dòng 3 («Thay v1.2 (07/12) theo nhận xét v1.9; giữ nguyên v1.2, v1.1»),
   dòng 4 (ngày lập, phiên bản).
4. Viết lại dòng 57 thành:
   «**Ghi chú WP8 v1.1:** **ĐÃ KÝ** — Văn Hoàng ký ngày 10/12/2026 (lần đầu trên bản sao, commit `488900d`); chữ ký ở
   dòng 192 tệp gốc `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md` từ commit `<mã nhiệm vụ 1>`.»
   Không sửa chỗ khác.

**Nộp:** commit `docs(wp5): D07 v1.3 records WP8 signature` (gồm cả script), push bằng Git Bash, nhắn anh mã commit.

### 3. WP6 v1.5, D08 v1.4: sửa đường dẫn · hạn 13/12

**Để làm gì:** hồ sơ WP6 và D08 sẽ đưa thầy và phòng khám đọc. Đường dẫn trỏ vào tệp không còn ở đó thì người đọc
không kiểm lại được căn cứ. Lần này **chỉ sửa đường dẫn**, nội dung giữ như v1.4 / v1.3.

**Làm thế nào:**

1. Tạo WP6 v1.5 từ v1.4:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261211_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.5.md
```

   Phải in `da sua 20; khong tim thay 0: []` (20 chỗ trên 18 dòng).

2. Mở WP6 v1.5. Sửa dòng 1 (`v1.4` → `v1.5`) và dòng 3: ngày lập; «sửa từ v1.4 theo nhận xét v1.9: chỉ đổi đường dẫn
   tới tệp đã chuyển thư mục ngày 09/12»; thêm v1.4 vào danh sách bản giữ nguyên. Không sửa chỗ khác.
3. Tạo D08 v1.4 từ v1.3:

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261211_WP6_sua_duong_dan_v1.0.py BaoCao/VanHoang/file_nop/20261210_WP6_ETHICS_AND_CASE_PROVENANCE_v1.3.md BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_ETHICS_AND_CASE_PROVENANCE_v1.4.md
```

   Phải in `da sua 8; khong tim thay 0: []`.

4. Mở D08 v1.4. Sửa dòng 1, 3, 4 (phiên bản, «Thay v1.3 theo nhận xét v1.9», ngày lập). Dòng 11: trỏ tới WP6 v1.5,
   ghi «v1.5 chỉ đổi đường dẫn, nội dung như v1.4». Dòng 9, 12, 17: đổi `v1.4` thành `v1.5`. Không sửa chỗ khác.

**Nộp:** commit `docs(wp6): dossier v1.5 and D08 v1.4 fix moved paths`, push bằng Git Bash, nhắn anh mã commit.

## Không được làm

- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.
- Không sửa raw annotation hay tệp đã nộp. Sửa = tệp mới, phiên bản mới. (Ngoại lệ duy nhất lần này: dòng 192 tệp
  WP8 gốc là chỗ để em ký.)
- Không chép tệp của người khác sang thư mục em để sửa.
- Không tải tệp lên qua trang GitHub.
- Không sinh ca, không làm phiếu, không liên hệ bác sĩ hay phòng khám cho vòng thử mới khi anh chưa quyết.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán. Git Bash báo lỗi khi `git push` (thường là `rejected` hoặc hỏi mật khẩu) thì dừng, chụp màn hình
gửi anh; **không** quay lại tải qua trang web.

## Tiêu chí nghiệm thu

**Chung cho mọi nhiệm vụ:**

- ☐ Lệnh sau in tên em ở cả ba dòng, không dòng nào là `GitHub` (bài 10/12 in `GitHub`):

```bash
git log -3 --format='%h %cn %s'
```

**Nhiệm vụ 1 — đạt khi:**

- ☐ Lệnh sau không in gì (hiện in dòng 192 `*(chờ)*`):

```bash
grep -n "(chờ)" BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

- ☐ Lệnh sau báo `No such file` (bản sao đã xoá):

```bash
ls BaoCao/VanHoang/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

**Nhiệm vụ 2 — đạt khi:**

- ☐ Lệnh sau ra `0` cho cả hai mẫu (trên D07 v1.2 ra `1` và `3`):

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

- ☐ Dòng 57 có `488900d` và mã commit nhiệm vụ 1.

**Nhiệm vụ 3 — đạt khi:**

- ☐ Lệnh sau ra `0` cho cả hai tệp (trên WP6 v1.4 ra `18`, D08 v1.3 ra `5`):

```bash
grep -c "BaoCao/BaThanh/file_nop/[0-9]" BaoCao/VanHoang/file_nop/<WP6 v1.5> BaoCao/VanHoang/file_nop/<D08 v1.4>
```

- ☐ Lệnh sau ra `20` (18 dòng đường dẫn + dòng 1, 3):

```bash
diff BaoCao/VanHoang/file_nop/20261210_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.4.md BaoCao/VanHoang/file_nop/<WP6 v1.5> | grep -c '^<'
```

- ☐ WP6 v1.5 vẫn ra `3` với `grep -c "truy cập [0-9][0-9]/[0-9][0-9]/2026"`.
- ☐ D08 v1.4: `grep -c "DAO_DUC_v1.4.md"` ra `0` (v1.3 ra `1`), `grep -c "DAO_DUC_v1.5.md"` ra `1`.
