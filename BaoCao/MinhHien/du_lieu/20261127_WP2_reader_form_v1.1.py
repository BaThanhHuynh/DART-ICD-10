"""WP2 blind reader form, version 1.1 (GVHD guidance 2026-11-05, section 3.1; DEV-049).

v1.1 (2026-11-27, DEV-058 point 4): kiem blocks U02 without fulltext_needed = true.

Three commands:

  tao   build the form a reader fills: one row per screening-eligible record of the
        master registry, no ai_* column, dropdowns for decision / codes / booleans.
        Without --registry it builds the empty template.
  kiem  check a filled form. Exit 1 on any blocking error.
  khoa  lock a form: refuse unless kiem is clean, every record has a decision and the
        reason-code list has E codes; then append its SHA-256 to the lock log.

Excel dropdowns can be bypassed by paste, so `kiem` is the real gate, not Excel.
Needs openpyxl, which the repo .venv does not ship: run with the system Python.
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
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

REFERENCE = ["record_id", "title", "authors", "year", "abstract_original"]
REQUIRED = ["record_id", "reader_id", "decision", "exclusion_reason", "uncertainty_reason",
            "unresolved_question", "supporting_text", "read_date", "fulltext_needed",
            "prior_exposure"]
COLUMNS = REFERENCE + REQUIRED[1:]
DECISIONS = ("include", "exclude", "uncertain")
BOOLEANS = ("true", "false")
SHEET = "Phieu"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOG_FIELDS = ["locked_at", "file", "sha256", "reader_id", "n_records",
              "n_include", "n_exclude", "n_uncertain"]


def read_codes(path: Path) -> tuple[list[str], list[str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        codes = [row["code"].strip() for row in csv.DictReader(f)]
    return [c for c in codes if c.startswith("E")], [c for c in codes if c.startswith("U")]


def read_registry(path: Path) -> list[dict[str, str]]:
    """Screening-eligible records, in registry order. No eligibility column = all rows."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if rows and "screening_eligible" in rows[0]:
        rows = [r for r in rows if r["screening_eligible"].strip().lower() in ("true", "1", "yes")]
    return rows


def text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dt.datetime, dt.date)):
        return value.strftime("%Y-%m-%d")
    return str(value).strip()


# --- tao ---------------------------------------------------------------------------

def build(output: Path, codes_path: Path, reader: str, registry: Path | None) -> int:
    if output.exists():
        print(f"DUNG: {output} da ton tai - khong ghi de", file=sys.stderr)
        return 1
    e_codes, u_codes = read_codes(codes_path)
    records = read_registry(registry) if registry else []
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    ws.append(COLUMNS)
    for rec in records:
        ws.append([rec.get(c, "") for c in REFERENCE] + [reader] + [""] * (len(REQUIRED) - 2))
    last = max(len(records) + 1, 1000)
    col = {name: ws.cell(row=1, column=i + 1).column_letter for i, name in enumerate(COLUMNS)}
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for name, width in {"title": 40, "abstract_original": 80, "unresolved_question": 40,
                        "supporting_text": 50}.items():
        ws.column_dimensions[col[name]].width = width
    for row in ws.iter_rows(min_row=2, max_row=len(records) + 1):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    for r in range(2, last + 1):
        ws[f"{col['read_date']}{r}"].number_format = "@"   # keep ISO text, no Excel date
    ws.freeze_panes = "B2"

    ma = wb.create_sheet("Ma")
    ma.append(["code", "meaning"])
    with codes_path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ma.append([row["code"], row["meaning"]])

    def dropdown(formula: str, name: str) -> None:
        dv = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=True)
        dv.add(f"{col[name]}2:{col[name]}{last}")
        ws.add_data_validation(dv)

    dropdown('"' + ",".join(DECISIONS) + '"', "decision")
    dropdown('"' + ",".join(BOOLEANS) + '"', "fulltext_needed")
    dropdown('"' + ",".join(BOOLEANS) + '"', "prior_exposure")
    if u_codes:
        dropdown('"' + ",".join(u_codes) + '"', "uncertainty_reason")
    if e_codes:
        dropdown('"' + ",".join(e_codes) + '"', "exclusion_reason")

    guide = wb.create_sheet("HuongDan")
    for line in [
        "Moi dong mot ban ghi. Chi dien cac cot tu reader_id tro di; khong sua record_id, title, abstract.",
        "decision: include / exclude / uncertain. Quyet dinh dua tren abstract goc.",
        "exclude -> bat buoc exclusion_reason (ma E o sheet Ma). uncertain -> bat buoc uncertainty_reason "
        "(U01-U04) VA unresolved_question.",
        "Khong tu doi uncertain thanh exclude. Khong dung AI de goi y giu/loai.",
        "read_date dang YYYY-MM-DD. fulltext_needed, prior_exposure: true / false.",
        "prior_exposure = true neu da tung thay ban ghi nay, nhan xet ve no, hoac quyet dinh AI cua no.",
        "Khoa phieu bang lenh khoa (SHA-256 vao nhat ky). Sau khi khoa khong sua nua.",
    ]:
        guide.append([line])
    if not e_codes:
        guide.append(["CHUA CO MA E: cho huong dan sang loc v2 (viec 5.2). Phieu chua khoa duoc."])
    wb.save(output)
    print(f"Da tao {output}: {len(records)} ban ghi, {len(e_codes)} ma E, {len(u_codes)} ma U")
    return 0


# --- kiem --------------------------------------------------------------------------

def check(form: Path, codes_path: Path, registry: Path, log: Path | None = None) -> dict:
    """Return {'errors': [...], 'missing': [...], 'unread': [...], 'counts': {...}, 'reader': str}."""
    e_codes, u_codes = read_codes(codes_path)
    canon = [r["record_id"].strip() for r in read_registry(registry)]
    canon_set = set(canon)
    wb = load_workbook(form, read_only=True, data_only=True)
    rows = iter(list(wb[SHEET].iter_rows(values_only=True)))
    wb.close()   # read-only mode keeps the file open on Windows otherwise
    header = [text(h) for h in next(rows)]
    errors: list[str] = []
    for h in header:
        if h.lower().startswith("ai_"):
            errors.append(f"cot AI trong phieu: {h}")
    absent = [c for c in REQUIRED if c not in header]
    if absent:
        errors.append(f"thieu cot bat buoc: {', '.join(absent)}")
        return {"errors": errors, "missing": [], "unread": [], "counts": {}, "reader": ""}
    idx = {name: header.index(name) for name in REQUIRED}

    seen: set[str] = set()
    unread: list[str] = []
    readers: set[str] = set()
    counts = {d: 0 for d in DECISIONS}
    for n, raw in enumerate(rows, start=2):
        v = {name: text(raw[i]) if i < len(raw) else "" for name, i in idx.items()}
        if not any(v.values()):
            continue
        rid, dec = v["record_id"], v["decision"].lower()
        where = f"dong {n} ({rid or 'khong co record_id'})"
        if rid not in canon_set:
            errors.append(f"{where}: record_id khong co trong danh muc chuan")
        if rid in seen:
            errors.append(f"{where}: record_id trung dong")
        seen.add(rid)
        if not dec:
            unread.append(rid)
            continue
        if dec not in DECISIONS:
            errors.append(f"{where}: decision '{v['decision']}' khong thuoc {'/'.join(DECISIONS)}")
            continue
        counts[dec] += 1
        e, u = v["exclusion_reason"], v["uncertainty_reason"]
        if dec == "exclude" and not e:
            errors.append(f"{where}: exclude thieu ma E")
        elif dec == "exclude" and e not in e_codes:
            errors.append(f"{where}: ma E '{e}' khong co trong bang ma"
                          + (" (bang ma chua co ma E nao)" if not e_codes else ""))
        if dec == "uncertain" and u not in u_codes:
            errors.append(f"{where}: uncertain thieu ma U hop le (U01-U04), dang ghi '{u}'")
        if dec == "uncertain" and not v["unresolved_question"]:
            errors.append(f"{where}: uncertain thieu cau hoi con treo")
        if u == "U02" and v["fulltext_needed"].lower() != "true":
            errors.append(f"{where}: U02 (can toan van) phai co fulltext_needed = true (DEV-058)")
        if (dec != "exclude" and e) or (dec != "uncertain" and u):
            errors.append(f"{where}: ma ly do khong khop quyet dinh {dec}")
        if not DATE.match(v["read_date"]):
            errors.append(f"{where}: read_date phai dang YYYY-MM-DD")
        for name in ("fulltext_needed", "prior_exposure"):
            if v[name].lower() not in BOOLEANS:
                errors.append(f"{where}: {name} phai la true/false")
        if not v["reader_id"]:
            errors.append(f"{where}: thieu reader_id")
        readers.add(v["reader_id"])
    if len(readers - {""}) > 1:
        errors.append(f"nhieu reader_id trong mot phieu: {', '.join(sorted(readers - {''}))}")

    if log is not None and log.exists():
        digest = hashlib.sha256(form.read_bytes()).hexdigest()
        with log.open(encoding="utf-8", newline="") as f:
            for entry in csv.DictReader(f):
                if entry["file"] == form.name and entry["sha256"] != digest:
                    errors.append(f"phieu da khoa {entry['locked_at']} nhung SHA-256 da doi")
    return {"errors": errors, "missing": [r for r in canon if r not in seen], "unread": unread,
            "counts": counts, "reader": next(iter(readers - {""}), "")}


def report(res: dict) -> None:
    c = res["counts"]
    print(f"Da doc: {sum(c.values())} (include {c.get('include', 0)}, exclude {c.get('exclude', 0)}, "
          f"uncertain {c.get('uncertain', 0)}) · chua doc: {len(res['unread'])} · "
          f"thieu khoi phieu: {len(res['missing'])}")
    for err in res["errors"]:
        print(f"  LOI  {err}")
    print("KIEM: " + ("FAIL" if res["errors"] else "PASS (khong co loi chan)"))


# --- khoa --------------------------------------------------------------------------

def lock(form: Path, codes_path: Path, registry: Path, log: Path) -> int:
    res = check(form, codes_path, registry, log)
    report(res)
    refuse = []
    if res["errors"]:
        refuse.append("con loi chan")
    if res["unread"] or res["missing"]:
        refuse.append(f"{len(res['unread']) + len(res['missing'])} ban ghi chua co quyet dinh")
    if not read_codes(codes_path)[0]:
        refuse.append("bang ma chua co ma E (cho huong dan sang loc v2)")
    if log.exists():
        with log.open(encoding="utf-8", newline="") as f:
            if any(e["file"] == form.name for e in csv.DictReader(f)):
                refuse.append("phieu nay da khoa truoc do - khong khoa lai")
    if refuse:
        print("KHONG KHOA: " + "; ".join(refuse))
        return 1
    digest = hashlib.sha256(form.read_bytes()).hexdigest()
    new = not log.exists()
    with log.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS, lineterminator="\n")
        if new:
            w.writeheader()
        c = res["counts"]
        w.writerow({"locked_at": dt.datetime.now().isoformat(timespec="seconds"), "file": form.name,
                    "sha256": digest, "reader_id": res["reader"], "n_records": sum(c.values()),
                    "n_include": c["include"], "n_exclude": c["exclude"],
                    "n_uncertain": c["uncertain"]})
    print(f"DA KHOA {form.name} sha256 {digest}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p =argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tao")
    t.add_argument("--output", type=Path, required=True)
    t.add_argument("--reader", required=True)
    t.add_argument("--registry", type=Path)
    for name in ("kiem", "khoa"):
        s = sub.add_parser(name)
        s.add_argument("form", type=Path)
        s.add_argument("--registry", type=Path, required=True)
        s.add_argument("--log", type=Path, required=(name == "khoa"))
    for s in sub.choices.values():
        s.add_argument("--ma", type=Path, required=True, help="bang ma ly do (csv: code,meaning,source)")
    a = p.parse_args(argv)
    if a.cmd == "tao":
        return build(a.output, a.ma, a.reader, a.registry)
    if a.cmd == "kiem":
        res = check(a.form, a.ma, a.registry, a.log)
        report(res)
        return 1 if res["errors"] else 0
    return lock(a.form, a.ma, a.registry, a.log)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
