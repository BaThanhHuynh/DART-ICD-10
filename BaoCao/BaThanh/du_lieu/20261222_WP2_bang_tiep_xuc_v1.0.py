"""WP2 bang tiep xuc AI theo tung bai, v1.0 (22/12/2026; AGENTS.md 6.4, DEV-059).

Luat 6.4: nguoi da xem dau ra AI ve mot bai thi khong lam nguoi doc bai do. Truoc luot doc kep
chinh, moi nguoi doc tu khai, tung bai, minh da tung thay dau ra AI ve bai do chua.

Ba lenh:

  tao   dung phieu trong cho mot nguoi doc: moi bai du dieu kien sang loc cua registry, tru tap
        huan B1. Cot `ai_trong_repo` do may dien: "co" neu bai co quyet dinh / de xuat AI trong
        mot tep nguon goc (--nguon-ai, chi doc). Nguoi doc chi dien `da_thay_ai` va `ghi_chu`.
  dem   kiem phieu da dien, dem so bai duoc doc. Thoat 1 neu con o trong hoac gia tri la.
  khoa  chi khoa khi `dem` sach; ghi SHA-256 vao log khoa.

Mot bai DUOC DOC khi `da_thay_ai = khong` va `ai_trong_repo` trong. `khong_nho` tinh nhu "co".
Neu `ai_trong_repo = co` ma em ghi "khong" (em chua bao gio mo tep do) thi phai ghi ly do o
`ghi_chu`; bai nay van KHONG duoc doc cho toi khi Ba Thanh duyet.

Script khong doc, khong in tieu de hay abstract ra man hinh. Can openpyxl (khong co trong .venv).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import re
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Protection
from openpyxl.worksheet.datavalidation import DataValidation

SHEET = "TiepXuc"
COLUMNS = ["record_id", "title", "ai_trong_repo", "nguon_ai", "reader_id", "da_thay_ai", "ghi_chu"]
CHOICES = ("co", "khong", "khong_nho")
READERS = ("R_A", "R_B")
LOG_FIELDS = ["locked_at", "file", "sha256", "reader_id", "n_records", "n_duoc_doc",
              "n_co", "n_khong_nho", "n_mau_thuan"]
WP2_ID = re.compile(r"^WP2-\d+$")
VANG = PatternFill("solid", fgColor="FFF2CC")


def eligible(registry: Path) -> list[dict]:
    with registry.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return [r for r in rows if r["screening_eligible"].strip().lower() in ("true", "1", "yes")]


def ids_of(path: Path) -> set[str]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {r["record_id"].strip() for r in csv.DictReader(f)}


def ai_ids(path: Path) -> set[str]:
    """Bai co dau vet AI trong mot tep nguon goc: cot ai_* khac rong/false, hoac reader/actor la AI."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or "record_id" not in rows[0]:
        sys.exit(f"DUNG: {path} khong co cot record_id")
    ai_cols = [c for c in rows[0] if c and c.startswith("ai_")]
    out = set()
    for r in rows:
        rid = (r.get("record_id") or "").strip()
        if not WP2_ID.match(rid):
            continue
        flagged = any((r.get(c) or "").strip().lower() not in ("", "false", "none", "no", "0") for c in ai_cols)
        if flagged or "AI" in (r.get("reader") or "") or (r.get("screening_actor") or "").strip() == "AI":
            out.add(rid)
    return out


def tao(a) -> None:
    out = Path(a.output)
    if out.exists():
        sys.exit(f"DUNG: {out} da co, khong ghi de")
    tap_huan = ids_of(Path(a.b1))
    nguon: dict[str, list[str]] = {}
    for p in a.nguon_ai:
        for rid in ai_ids(Path(p)):
            nguon.setdefault(rid, []).append(Path(p).name)
    rows = [r for r in eligible(Path(a.registry)) if r["record_id"].strip() not in tap_huan]
    wb = Workbook()
    ws = wb.worksheets[0]
    ws.title = SHEET
    ws.append(COLUMNS)
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in rows:
        rid = r["record_id"].strip()
        src = nguon.get(rid, [])
        ws.append([rid, r["title"].strip(), "co" if src else "", "; ".join(sorted(src)[:3]) + (" …" if len(src) > 3 else ""),
                   a.reader, None, None])
    n = len(rows) + 1
    dv = DataValidation(type="list", formula1='"' + ",".join(CHOICES) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"F2:F{n}")
    ws.protection.sheet = True
    for row in ws.iter_rows(min_row=2, max_row=n, min_col=6, max_col=7):
        for c in row:
            c.protection = Protection(locked=False)
            c.fill = VANG
    for col, w in zip("ABCDEFG", (11, 70, 14, 40, 9, 12, 40)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "B2"
    hd = wb.create_sheet("HuongDan")
    for line in (
        "Moi dong mot bai. Chi dien hai cot vang: da_thay_ai (co / khong / khong_nho) va ghi_chu.",
        "co = em da tung thay mot de xuat, nhan, ly do hay tom tat do AI tao ra ve bai nay (o bat ky tep, man hinh, tin nhan nao).",
        "khong = em chac chan chua tung thay. khong_nho = khong chac; tinh nhu co.",
        "ai_trong_repo = co: repo co quyet dinh AI ve bai nay (cot nguon_ai la ten tep). Em da mo tep do thi chon co.",
        "Khong mo abstract, khong doc bai de dien phieu nay. Khong dung AI de dien.",
    ):
        hd.append([line])
    hd.column_dimensions["A"].width = 120
    wb.save(out)
    print(f"{len(rows)} bai (da tru {len(tap_huan)} bai tap huan B1); ai_trong_repo = co: "
          f"{sum(1 for r in rows if r['record_id'].strip() in nguon)}")


def doc_phieu(path: Path):
    wb = load_workbook(path, read_only=True, data_only=True)
    if SHEET not in wb.sheetnames:
        sys.exit(f"DUNG: {path} khong co trang {SHEET}")
    it = wb[SHEET].iter_rows(values_only=True)
    header = [("" if h is None else str(h).strip()) for h in next(it)]
    if header[: len(COLUMNS)] != COLUMNS:
        sys.exit(f"DUNG: tieu de cot khac mau: {header}")
    rows = []
    for v in it:
        if v is None or all(x is None for x in v):
            continue
        rows.append({k: ("" if x is None else str(x).strip()) for k, x in zip(COLUMNS, v)})
    return rows


def dem_rows(rows, registry: Path, b1: Path):
    errors = []
    canon = [r["record_id"].strip() for r in eligible(registry)]
    tap_huan = ids_of(b1)
    canon = [x for x in canon if x not in tap_huan]
    got = [r["record_id"] for r in rows]
    if got != canon:
        errors.append(f"danh sach bai khac registry (phieu {len(got)}, registry {len(canon)}) — co dong bi them, xoa hay doi cho")
    readers = {r["reader_id"] for r in rows}
    if len(readers) != 1 or not readers <= set(READERS):
        errors.append(f"reader_id phai mot gia tri R_A hoac R_B, dang la {sorted(readers)}")
    trong = [r["record_id"] for r in rows if r["da_thay_ai"] == ""]
    la = [r["record_id"] for r in rows if r["da_thay_ai"] not in ("",) + CHOICES]
    mau_thuan = [r for r in rows if r["ai_trong_repo"] == "co" and r["da_thay_ai"] == "khong"]
    thieu_ly_do = [r["record_id"] for r in mau_thuan if r["ghi_chu"] == ""]
    if trong:
        errors.append(f"con {len(trong)} o da_thay_ai trong (vd {trong[:3]})")
    if la:
        errors.append(f"{len(la)} o da_thay_ai khong thuoc {CHOICES} (vd {la[:3]})")
    if thieu_ly_do:
        errors.append(f"{len(thieu_ly_do)} bai ai_trong_repo = co ma ghi khong, thieu ghi_chu (vd {thieu_ly_do[:3]})")
    duoc = [r for r in rows if r["da_thay_ai"] == "khong" and r["ai_trong_repo"] != "co"]
    stats = {
        "n_records": len(rows),
        "n_duoc_doc": len(duoc),
        "n_co": sum(r["da_thay_ai"] == "co" for r in rows),
        "n_khong_nho": sum(r["da_thay_ai"] == "khong_nho" for r in rows),
        "n_mau_thuan": len(mau_thuan),
        "reader_id": next(iter(readers)) if len(readers) == 1 else "",
    }
    return errors, stats


def in_ket_qua(stats) -> None:
    print(f"Tong {stats['n_records']} bai · co {stats['n_co']} · khong_nho {stats['n_khong_nho']} · "
          f"mau thuan (repo co, em ghi khong) {stats['n_mau_thuan']}")
    print(f"DUOC DOC (khong, repo trong): {stats['n_duoc_doc']}")


def dem(a) -> int:
    errors, stats = dem_rows(doc_phieu(Path(a.phieu)), Path(a.registry), Path(a.b1))
    in_ket_qua(stats)
    for e in errors:
        print("LOI:", e)
    print("DEM: PASS" if not errors else f"DEM: FAIL ({len(errors)} loi)")
    return 1 if errors else 0


def khoa(a) -> int:
    path = Path(a.phieu)
    errors, stats = dem_rows(doc_phieu(path), Path(a.registry), Path(a.b1))
    if errors:
        for e in errors:
            print("LOI:", e)
        print("KHONG KHOA: phieu chua sach")
        return 1
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    log = Path(a.log)
    new = not log.exists()
    with log.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        if new:
            w.writeheader()
        w.writerow({"locked_at": dt.datetime.now().isoformat(timespec="seconds"), "file": path.name,
                    "sha256": sha, **{k: stats[k] for k in LOG_FIELDS[3:]}})
    in_ket_qua(stats)
    print(f"DA KHOA {path.name} sha256 {sha}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tao")
    t.add_argument("--output", required=True)
    t.add_argument("--reader", required=True, choices=READERS)
    t.add_argument("--registry", required=True)
    t.add_argument("--b1", required=True, help="registry tap huan B1 (cac bai nay bi tru)")
    t.add_argument("--nguon-ai", nargs="*", default=[], help="tep CSV nguon goc co cot ai_* / reader / screening_actor")
    for name in ("dem", "khoa"):
        s = sub.add_parser(name)
        s.add_argument("phieu")
        s.add_argument("--registry", required=True)
        s.add_argument("--b1", required=True)
        if name == "khoa":
            s.add_argument("--log", required=True)
    a = p.parse_args()
    if a.cmd == "tao":
        tao(a)
        return 0
    return dem(a) if a.cmd == "dem" else khoa(a)


if __name__ == "__main__":
    sys.exit(main())
