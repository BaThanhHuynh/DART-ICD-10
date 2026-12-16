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
