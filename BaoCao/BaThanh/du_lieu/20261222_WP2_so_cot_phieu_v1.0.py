"""So hai phieu doc WP2 (.xlsx) theo tung cot, v1.0 (22/12/2026).

Dung de nguoi doc tu kiem: giua ban em gui va ban da khoa, chi nhung cot nao doi.
Script CHI IN SO O KHAC THEO COT va SHA-256 hai tep, khong bao gio in noi dung o.

  python <tep nay> <phieu 1.xlsx> <phieu 2.xlsx> [--sheet Phieu]

Thoat 0 khi doc duoc ca hai tep (ke ca khi co o khac). Thoat 1 khi tieu de cot hoac so dong
khac nhau (khi do khong so tung o). Can openpyxl (khong co trong .venv).
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

from openpyxl import load_workbook


def rows_of(path: Path, sheet: str):
    wb = load_workbook(path, read_only=True, data_only=True)
    if sheet not in wb.sheetnames:
        sys.exit(f"DUNG: {path.name} khong co trang {sheet}")
    out = []
    for v in wb[sheet].iter_rows(values_only=True):
        if v is None or all(x is None for x in v):
            continue
        out.append(["" if x is None else str(x).strip() for x in v])
    return out


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("phieu1")
    p.add_argument("phieu2")
    p.add_argument("--sheet", default="Phieu")
    a = p.parse_args()
    f1, f2 = Path(a.phieu1), Path(a.phieu2)
    for f in (f1, f2):
        print(f"sha256 {hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
    r1, r2 = rows_of(f1, a.sheet), rows_of(f2, a.sheet)
    if r1[0] != r2[0]:
        print("DUNG: tieu de cot khac nhau")
        return 1
    if len(r1) != len(r2):
        print(f"DUNG: so dong khac nhau ({len(r1) - 1} va {len(r2) - 1})")
        return 1
    header = r1[0]
    width = len(header)
    diff = {h: 0 for h in header}
    for a_row, b_row in zip(r1[1:], r2[1:]):
        a_row = (a_row + [""] * width)[:width]
        b_row = (b_row + [""] * width)[:width]
        for h, x, y in zip(header, a_row, b_row):
            if x != y:
                diff[h] += 1
    print(f"{len(r1) - 1} dong, {width} cot")
    for h in header:
        print(f"{h}: {diff[h]}")
    print(f"cot co o khac: {sum(1 for h in header if diff[h])} · tong o khac: {sum(diff.values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
