"""Phieu Excel xin hoi dong WP4 chon toi da 15 trong 23 ma ung vien, va bo doc nguoc ve CSV.

Mot tep Excel gui hoi dong: trang "Huong dan" (6 dong), trang "So ma" (23 ma tu so ma ung vien v0.4,
cot quyet dinh Giu / Bo / Gop, o dem "So ma giu" do khi qua 15). 7 cot ra soat lam sang cua v0.4 la
ban nhap do tro ly AI soan, KHONG phai y kien bac si that; tieu de cot ghi ro "Nhap AI".

    uv run --no-project --with openpyxl python <tep nay> tao --ra <thu muc moi>
    .venv/Scripts/python.exe <tep nay> doc --ra <thu muc moi> <phieu hoi dong gui lai>.xlsx

`tao` can openpyxl (qua `uv run --with`). `doc` chi dung thu vien chuan nen chay duoc trong `.venv` cua
repo. `doc` ghi quyet_dinh_hoi_dong.csv (code,decision,merge_into,note; decision = keep / drop / merge) vao
thu muc moi, khong ghi de. `doc` tu choi khi: con ma chua quyet; "Gop" khong co ma nhan, ma nhan khong co
trong so ma, la chinh no, hoac khong phai ma "Giu"; "Gop vao ma" dien khi khong chon Gop; sheet thieu hoac
du ma so voi v0.4; so ma "Giu" > 15. Duoi 12 ma "Giu" chi canh bao (huong dan xin 12-15 ma).

Bo cuc trang "So ma" duoi day la nguon duy nhat cho ca hai lenh. Tep nay khong ghi vao
`committee_decision` cua v0.4: dua quyet dinh vao so ma la buoc rieng, sau khi doc va xem CSV.
"""
import argparse
import csv
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
CODEBOOK = HERE / "20260926_WP4_SO_MA_UNG_VIEN_v0.4.csv"
OUT_XLSX = "20261016_WP4_PHIEU_HOI_DONG_v1.0.xlsx"
OUT_CSV = "quyet_dinh_hoi_dong.csv"

SHEET = "Sổ mã"
CAP, LOW = 15, 12                       # tran 15 nhan o buoc nay (thiet ke tran 40); huong dan xin 12-15
R_COUNT, R_GROUP, R_HEAD = 2, 3, 4      # dong dem, dong nhom cot, dong tieu de
R_FIRST = 5                             # 23 ma: R_FIRST .. R_LAST
R_LAST = R_FIRST + 22
COL_CODE, COL_DECISION, COL_MERGE, COL_NOTE, COL_CHECK = "A", "C", "D", "E", "F"
KEEP, DROP, MERGE = "Giữ", "Bỏ", "Gộp"
VALUE = {KEEP: "keep", DROP: "drop", MERGE: "merge"}

# (khoa v0.4, tieu de cot, do rong). Nhom "ai" la 7 cot ra soat lam sang cua tro ly AI.
INFO = [("shortlist_suggestion", "Gợi ý ban đầu (15 mã «có»)", 12),
        ("selection_rationale", "Lý do gợi ý ban đầu", 40),
        ("chapter_block", "Chương / nhóm ICD-10", 28),
        ("clinical_scope", "Phạm vi lâm sàng", 40),
        ("inclusion_notes", "Nhận vào khi", 40),
        ("confusable_codes", "Dễ nhầm với", 14),
        ("coverage_level", "Độ phủ dữ liệu", 12),
        ("kg_entities_after_remap", "Số bệnh trong đồ thị tri thức (sau sửa ánh xạ)", 12),
        ("doctor_cases_total", "Số ca trong bộ nhãn bác sĩ của MedicalGraph", 12),
        ("doctor_disagree_cases", "Trong đó bác sĩ bất đồng", 12),
        ("medicalgraph_gaps", "Khoảng trống dữ liệu", 40),
        ("taxonomy_mapping", "Đối chiếu 4469/QĐ-BYT 2020 và MedicalGraph", 40)]
AI = [("clinician_review_proposal", "Nháp AI — đề xuất", 24),
      ("proposed_shortlist", "Nháp AI — danh sách rút gọn", 14),
      ("committee_priority", "Nháp AI — mức ưu tiên", 11),
      ("clinical_review_notes", "Nháp AI — nhận xét lâm sàng", 50),
      ("kg_mapping_issues", "Nháp AI — lỗi ánh xạ", 40),
      ("codebook_rule_proposal", "Nháp AI — đề xuất quy tắc sổ mã", 45),
      ("name_check", "Nháp AI — kiểm tên mã", 18)]
NUMERIC = {"kg_entities_after_remap", "doctor_cases_total", "doctor_disagree_cases"}

GUIDE = [
    "1. Việc cần làm: ở trang «Sổ mã», mỗi mã (23 mã) chọn một quyết định ở cột «Quyết định»: Giữ, Bỏ hoặc Gộp.",
    f"2. Giữ tối đa {CAP} mã (hướng dẫn xin {LOW}–{CAP} mã). Ô «Số mã giữ» ở đầu trang chuyển đỏ khi quá {CAP}.",
    "3. Chọn «Gộp» thì ghi mã nhận ở cột «Gộp vào mã»; mã nhận phải là mã «Giữ». Lý do ghi ở cột «Ghi chú». "
    "Cột «Kiểm tra» báo ô còn thiếu hoặc sai.",
    "4. Các cột đầu «Nháp AI» (nền cam) do trợ lý AI đóng vai bác sĩ soạn ngày 26/09/2026. Đó KHÔNG phải ý kiến "
    "của bác sĩ thật; chỉ để tham khảo. Hội đồng không bắt buộc theo cột gợi ý nào.",
    "5. Đây là việc chọn nhóm mã cho một thiết kế nghiên cứu trên ca tổng hợp. Không phải gán mã lâm sàng, "
    "không phải chẩn đoán tự động.",
    "6. Xong thì lưu (Ctrl+S) và gửi lại nguyên tệp này theo hạn trong thư. Ô nền vàng nhạt là ô để điền; "
    "các ô khác đã khoá để khỏi xoá nhầm.",
]


def _read_codebook():
    with open(CODEBOOK, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s).strip()


def _col(i: int) -> str:
    """Chi so cot 1.. -> chu cai (den Z la du: bang co 24 cot)."""
    return chr(ord("A") + i - 1)


# ---------------------------------------------------------------- tao
def _folder_moi(out_dir: Path) -> None:
    if out_dir.exists():
        sys.exit(f"{out_dir} da ton tai - khong ghi de, dung thu muc moi")


def tao(out_dir: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.formatting.rule import CellIsRule, FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
    from openpyxl.worksheet.datavalidation import DataValidation

    codes = _read_codebook()
    assert len(codes) == 23, f"{CODEBOOK.name}: can 23 ma, co {len(codes)}"
    _folder_moi(out_dir)
    out_dir.mkdir(parents=True)

    F = "Arial"
    base, bold, small = Font(name=F, size=11), Font(name=F, size=11, bold=True), Font(name=F, size=10)
    big = Font(name=F, size=15, bold=True)
    INPUT, HEAD = PatternFill("solid", fgColor="FFF4CC"), PatternFill("solid", fgColor="DCE6F1")
    AIHEAD, AICELL = PatternFill("solid", fgColor="F8CBAD"), PatternFill("solid", fgColor="FDEBDD")
    thin = Side(style="thin", color="BFBFBF")
    box = Border(left=thin, right=thin, top=thin, bottom=thin)
    wrap = Alignment(wrap_text=True, vertical="top")
    centre = Alignment(wrap_text=True, vertical="center", horizontal="center")

    def put(ws, ref, value, font=base, fill=None, align=wrap, edit=False):
        c = ws[ref]
        c.value, c.font, c.alignment = value, font, align
        if fill:
            c.fill = fill
        if edit:
            c.fill, c.border = INPUT, box
            c.protection = Protection(locked=False)
        return c

    wb = Workbook()
    guide = wb.active
    guide.title = "Hướng dẫn"
    guide.column_dimensions["A"].width = 120
    put(guide, "A1", "Phiếu xin hội đồng chọn tối đa 15 trong 23 nhóm mã — WP4, DART-ICD-10", big, align=None)
    for i, line in enumerate(GUIDE):
        put(guide, f"A{3 + i}", line)
        guide.row_dimensions[3 + i].height = 15 * (len(line) // 105 + 1) + 6

    ws = wb.create_sheet(SHEET)
    infos, ais = INFO, AI
    first_info = 7                       # cot G; A..F la ma, ten, 3 o dien, kiem tra
    last_info = first_info + len(infos) - 1
    first_ai = last_info + 1
    last_ai = first_ai + len(ais) - 1
    for col, w in (("A", 8), ("B", 34), ("C", 13), ("D", 13), ("E", 30), ("F", 26)):
        ws.column_dimensions[col].width = w
    for i, (_, _, w) in enumerate(infos + ais):
        ws.column_dimensions[_col(first_info + i)].width = w

    rng = f"${COL_DECISION}${R_FIRST}:${COL_DECISION}${R_LAST}"
    codes_rng = f"${COL_CODE}${R_FIRST}:${COL_CODE}${R_LAST}"
    put(ws, "A1", "Sổ mã ứng viên — 23 mã", big, align=None)
    put(ws, f"A{R_COUNT}", "Số mã giữ", bold, align=None)
    put(ws, f"B{R_COUNT}", f'=COUNTIF({rng},"{KEEP}")', Font(name=F, size=14, bold=True),
        align=Alignment(horizontal="left"))
    ws.conditional_formatting.add(f"B{R_COUNT}", CellIsRule(
        operator="greaterThan", formula=[str(CAP)], fill=PatternFill("solid", fgColor="FFC7CE", bgColor="FFC7CE"),
        font=Font(color="9C0006", bold=True)))
    ws.merge_cells(f"C{R_COUNT}:F{R_COUNT}")
    n = f"COUNTA({rng})"
    put(ws, f"C{R_COUNT}",
        f'=IF(B{R_COUNT}>{CAP},"Vượt trần: phải bỏ hoặc gộp thêm "&(B{R_COUNT}-{CAP})&" mã",'
        f'IF({n}<23,"Còn "&(23-{n})&" mã chưa quyết",'
        f'IF(B{R_COUNT}<{LOW},"Mới "&B{R_COUNT}&" mã giữ; hướng dẫn xin {LOW}–{CAP} mã",'
        f'"Hợp lệ: "&B{R_COUNT}&" mã giữ")))', bold, align=Alignment(vertical="center"))

    for ref, text, fill in ((f"C{R_GROUP}:F{R_GROUP}", "QUYẾT ĐỊNH CỦA HỘI ĐỒNG (điền)", INPUT),
                            (f"G{R_GROUP}:{_col(last_info)}{R_GROUP}", "DỮ LIỆU VÀ ĐỘ PHỦ (từ sổ mã ứng viên v0.4)", HEAD),
                            (f"{_col(first_ai)}{R_GROUP}:{_col(last_ai)}{R_GROUP}",
                             "NHÁP AI — do trợ lý AI đóng vai bác sĩ soạn 26/09/2026, KHÔNG phải ý kiến bác sĩ thật",
                             AIHEAD)):
        ws.merge_cells(ref)
        put(ws, ref.split(":")[0], text, bold, fill, align=centre)
    ws.row_dimensions[R_GROUP].height = 22

    heads = [("A", "Mã"), ("B", "Nhóm bệnh"), ("C", "Quyết định"), ("D", "Gộp vào mã"), ("E", "Ghi chú"),
             ("F", "Kiểm tra")]
    heads += [(_col(first_info + i), t) for i, (_, t, _) in enumerate(infos)]
    heads += [(_col(first_ai + i), t) for i, (_, t, _) in enumerate(ais)]
    for col, title in heads:
        fill = AIHEAD if title.startswith("Nháp AI") else (INPUT if col in "CDEF" else HEAD)
        put(ws, f"{col}{R_HEAD}", title, bold, fill, align=centre)
    ws.row_dimensions[R_HEAD].height = 62

    for j, code in enumerate(codes):
        r = R_FIRST + j
        put(ws, f"A{r}", code["current_code"], bold)
        put(ws, f"B{r}", code["current_name_vi"], small)
        for col in (COL_DECISION, COL_MERGE, COL_NOTE):
            put(ws, f"{col}{r}", None, small, edit=True)
        c, d, a = f"C{r}", f"D{r}", f"A{r}"
        put(ws, f"F{r}",
            f'=IF({c}="","Chưa quyết",'
            f'IF(AND({c}<>"{MERGE}",{d}<>""),"Lỗi: chỉ điền «Gộp vào mã» khi chọn Gộp",'
            f'IF({c}<>"{MERGE}","✓",'
            f'IF({d}="","Lỗi: thiếu «Gộp vào mã»",'
            f'IF({d}={a},"Lỗi: không gộp vào chính nó",'
            f'IF(COUNTIFS({codes_rng},{d},{rng},"{KEEP}")=0,"Lỗi: mã nhận phải là mã Giữ","✓"))))))',
            Font(name=F, size=10, bold=True))
        height = 0
        for i, (key, _, w) in enumerate(infos + ais):
            raw = code[key]
            value = int(raw) if key in NUMERIC and raw.isdigit() else raw.replace(";", ", ")
            put(ws, f"{_col(first_info + i)}{r}", value, small, AICELL if i >= len(infos) else None)
            height = max(height, -(-len(str(raw)) // w))
        height = max(height, -(-len(code["current_name_vi"]) // 34))
        ws.row_dimensions[r].height = min(15 * height + 6, 400)

    key_area = f"A{R_FIRST}:B{R_LAST}"
    for label, colour in ((KEEP, "C6EFCE"), (MERGE, "FFEB9C"), (DROP, "E7E6E6")):
        ws.conditional_formatting.add(key_area, FormulaRule(
            formula=[f'$C{R_FIRST}="{label}"'], fill=PatternFill("solid", fgColor=colour, bgColor=colour)))
    check = f"F{R_FIRST}:F{R_LAST}"
    for formula, colour in ((f'LEFT(F{R_FIRST},1)="✓"', "C6EFCE"), (f'LEFT(F{R_FIRST},3)="Lỗi"', "FFC7CE"),
                            (f'LEFT(F{R_FIRST},4)="Chưa"', "FFEB9C")):
        ws.conditional_formatting.add(check, FormulaRule(
            formula=[formula], fill=PatternFill("solid", fgColor=colour, bgColor=colour)))

    for ref, dv in ((f"C{R_FIRST}:C{R_LAST}", DataValidation(type="list", formula1=f'"{KEEP},{DROP},{MERGE}"',
                                                             error="Chọn Giữ, Bỏ hoặc Gộp.", showErrorMessage=True)),
                    (f"D{R_FIRST}:D{R_LAST}", DataValidation(type="list", formula1=f"={codes_rng}",
                                                             error="Chọn một mã trong sổ mã.",
                                                             showErrorMessage=True))):
        ws.add_data_validation(dv)
        dv.add(ref)

    ws.freeze_panes = f"C{R_FIRST}"      # tieu de, ma va ten dung yen khi cuon
    ws.protection.sheet = True
    ws.protection.formatColumns = ws.protection.formatRows = False
    guide.protection.sheet = True
    for sheet in wb.worksheets:
        sheet.sheet_view.zoomScale = 100
    path = out_dir / OUT_XLSX
    wb.save(path)
    print("da tao", path)


# ---------------------------------------------------------------- doc
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"


def _sheet_cells(path: Path, name: str) -> dict[str, str]:
    """{o: gia tri} cua mot trang, chi bang thu vien chuan (tep co the da luu bang Excel hoac cong cu khac)."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
        rels = {r.get("Id"): r.get("Target")
                for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).iter(f"{REL}Relationship")}
        for sh in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
            if _nfc(sh.get("name")) != name:
                continue
            target = rels[sh.get(f"{{{NS['r']}}}id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            cells = {}
            for c in ET.fromstring(z.read(target)).iter(f"{{{NS['m']}}}c"):
                kind, v = c.get("t"), c.find("m:v", NS)
                if kind == "inlineStr":
                    val = "".join(t.text or "" for t in c.iter(f"{{{NS['m']}}}t"))
                elif v is None:
                    continue
                elif kind == "s":
                    val = shared[int(v.text)]
                else:
                    val = v.text or ""
                cells[c.get("r")] = _nfc(val)
            return cells
    sys.exit(f"{path.name}: khong co trang {SHEET!r}")


def doc(out_dir: Path, path: Path) -> None:
    _folder_moi(out_dir)
    expected = [r["current_code"] for r in _read_codebook()]
    cells = _sheet_cells(path, SHEET)
    rows = {}          # so dong -> ma
    for ref, val in cells.items():
        col, num = ref.rstrip("0123456789"), int(ref.lstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
        if col == COL_CODE and num >= R_FIRST and val:
            rows[num] = val
    errors = []
    codes = list(rows.values())
    missing, extra = sorted(set(expected) - set(codes)), sorted(set(codes) - set(expected))
    if missing or extra or len(codes) != len(set(codes)):
        errors.append(f"danh sach ma khong khop so ma v0.4: thieu {missing}, thua {extra}, "
                      f"trung {sorted({c for c in codes if codes.count(c) > 1})} - tep da bi chen, xoa hoac sap xep dong; "
                      "xin lai tep goc")
    decision = {rows[r]: cells.get(f"{COL_DECISION}{r}", "") for r in rows}
    merge = {rows[r]: cells.get(f"{COL_MERGE}{r}", "") for r in rows}
    note = {rows[r]: " ".join(cells.get(f"{COL_NOTE}{r}", "").split()) for r in rows}
    kept = [c for c in codes if decision[c] == KEEP]
    for c in codes:
        d, m = decision[c], merge[c]
        if not d:
            errors.append(f"{c}: chua co quyet dinh")
        elif d not in VALUE:
            errors.append(f"{c}: quyet dinh {d!r} la (chi nhan Giữ, Bỏ, Gộp)")
        elif d == MERGE:
            if not m:
                errors.append(f"{c}: chon Gop nhung khong ghi 'Gộp vào mã'")
            elif m not in expected:
                errors.append(f"{c}: ma nhan {m!r} khong co trong so ma")
            elif m == c:
                errors.append(f"{c}: khong gop vao chinh no")
            elif m not in kept:
                errors.append(f"{c}: ma nhan {m} khong phai ma Giu (quyet dinh cua {m}: {decision[m] or 'trong'})")
        elif m:
            errors.append(f"{c}: dien 'Gộp vào mã' ({m}) nhung quyet dinh la {d}")
    if len(kept) > CAP:
        errors.append(f"giu {len(kept)} ma, vuot tran {CAP}: phai bo hoac gop them {len(kept) - CAP} ma")
    if errors:
        sys.exit("Chua doc duoc, sua trong phieu (hoac hoi lai hoi dong) roi chay lai:\n  " + "\n  ".join(errors))

    out_dir.mkdir(parents=True)   # du lieu quyet dinh khong ghi de
    with open(out_dir / OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "decision", "merge_into", "note"])
        for c in expected:
            w.writerow([c, VALUE[decision[c]], merge[c] if decision[c] == MERGE else "", note[c]])
    merges = [f"{c}->{merge[c]}" for c in expected if decision[c] == MERGE]
    print(f"da ghi {out_dir / OUT_CSV}: {len(codes)} ma, giu {len(kept)}, "
          f"bo {sum(decision[c] == DROP for c in codes)}, gop {len(merges)}"
          + (f" ({', '.join(merges)})" if merges else ""))
    print("giu:", " ".join(c for c in expected if c in kept))
    if len(kept) < LOW:
        print(f"CANH BAO: giu {len(kept)} ma, duoi {LOW} (huong dan xin {LOW}-{CAP} ma). Hoi lai hoi dong neu can.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="lenh", required=True)
    t = sub.add_parser("tao")
    t.add_argument("--ra", type=Path, required=True)
    d = sub.add_parser("doc")
    d.add_argument("--ra", type=Path, required=True)
    d.add_argument("tep", type=Path)
    a = p.parse_args()
    tao(a.ra) if a.lenh == "tao" else doc(a.ra, a.tep)
