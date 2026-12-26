"""Dựng phiếu Excel trống cho người làm dữ liệu, và đọc phiếu đã điền ra CSV.

v1.1 (26/12/2026) thay 20261219_WP5_mau_gan_nhan_v1.0.py sau lượt diễn tập của Văn Hoàng 24/12:
  - phiếu 3, 4 xem trước ghi rõ KHÔNG ĐIỀN, khoá mọi ô, `doc` từ chối;
  - phiếu 1, 2 tự báo thiếu cam kết, mã sai dạng, tên thật ở ô mã người viết;
  - `gan-nhan`, `phan-xu` liệt kê mọi lỗi của phiếu 1 và 2 trong một lần chạy.

rules/DUNG_AI.md (DEV-060): người quyết định, bác sĩ duyệt. Script này KHÔNG chứa và KHÔNG sinh
chữ nào của ca bệnh, sổ mã, đáp án hay nhãn. Nó chỉ dựng khung, chép máy móc
chữ người đã viết từ phiếu này sang phiếu kia, và kiểm định dạng.

Bốn phiếu:
  1. Sổ mã (hội đồng / bác sĩ viết)            -> mau
  2. Viết ca + đáp án thiết kế (người viết ca)  -> mau
  3. Gán nhãn (mỗi bác sĩ một tệp)              -> gan-nhan, từ phiếu 1 + 2 đã điền
  4. Phân xử (ADJ01)                            -> phan-xu, từ phiếu 1 + 2 + nhãn bác sĩ

Chạy (openpyxl không có trong .venv, dùng như nhóm vẫn dùng):
  uv run --no-project --with openpyxl python <script> mau --out <thư mục>
  uv run --no-project --with openpyxl python <script> gan-nhan --so-ma P1.xlsx --ca P2.xlsx --bac-si D01 --out <thư mục>
  uv run --no-project --with openpyxl python <script> phan-xu --so-ma P1.xlsx --ca P2.xlsx --nhan <thư mục csv> --out <thư mục>
  uv run --no-project --with openpyxl python <script> doc --out <thư mục csv> <phiếu đã điền>...
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import random
import re
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.properties import PageSetupProperties

PHIEN_BAN = "1.1"
NGAY = "20261226"
SO_MA_TOI_DA = 15          # luat_pilot.md: không mở rộng lên 30–40 mã

# Nhãn hiển thị -> giá trị schema (gia_tri_hop_le.json của workbook v1.2)
LOP = {"Ủng hộ": "supported", "Cần thêm thông tin": "conditional", "Loại trừ": "contradicted"}
CO_KHONG = {"Có": "true", "Không": "false"}
LOAI_CA = {
    "Một mã Ủng hộ": "one_supported",
    "Hai mã Ủng hộ": "two_supported",
    "Có mã Cần thêm thông tin": "has_conditional",
    "Có mã Loại trừ": "has_contradicted",
    "Không đủ thông tin": "insufficient",
    "Ngoài sổ mã": "out_of_codebook",
}
DANG_MA = re.compile(r"[A-Z]\d\d")            # mã ba ký tự (hướng dẫn 31/07, mục 6.3)
DANG_NGUOI = re.compile(r"[A-Z]{1,4}\d{2,3}")  # mã ẩn danh: W01, ADJ01
CAM_KET = "Tôi xác nhận: tự làm hoàn toàn, KHÔNG dùng AI (ChatGPT, Gemini, Claude, Copilot…) ở bất kỳ bước nào."
CAM_KET_SO_MA = "Tôi xác nhận: bác sĩ đã đọc và duyệt từng mã. Chỗ nào do AI nháp đã ghi rõ ở cột «Ghi chú hội đồng»."

# ---------------------------------------------------------------- kiểu dáng
XANH = "1F4E79"
F_TIEU_DE = Font(name="Calibri", size=16, bold=True, color=XANH)
F_MUC = Font(name="Calibri", size=12, bold=True, color="FFFFFF")
F_DAM = Font(name="Calibri", size=11, bold=True)
F_THUONG = Font(name="Calibri", size=11)
F_CAM = Font(name="Calibri", size=14, bold=True, color="C00000")
F_NHO = Font(name="Calibri", size=9, italic=True, color="808080")
F_KE = Font(name="Calibri", size=13)
NEN_MUC = PatternFill("solid", fgColor=XANH)
NEN_DAU = PatternFill("solid", fgColor="D9E2F3")
NEN_DIEN = PatternFill("solid", fgColor="FFF2CC")      # ô vàng = ô người điền
NEN_KE = PatternFill("solid", fgColor="F2F2F2")
NEN_LOI = PatternFill("solid", fgColor="FFC7CE")
# Tô màu có điều kiện: Excel đọc màu nền ở bgColor, không ở fgColor.
CF_XONG = PatternFill(bgColor="C6EFCE")
CF_LOI = PatternFill(bgColor="FFC7CE")
CF_CHUA = PatternFill(bgColor="EDEDED")
_S = Side(style="thin", color="BFBFBF")
VIEN = Border(left=_S, right=_S, top=_S, bottom=_S)
BOC = Alignment(wrap_text=True, vertical="top")
GIUA = Alignment(horizontal="center", vertical="center", wrap_text=True)
MO = Protection(locked=False)
# Dòng đã đủ nhưng trang «Xác nhận» chưa chọn «Có» thì chưa «✓ Xong»: script sẽ không nhận phiếu.
THIEU_CAM_KET = "IF('Xác nhận'!$B$7<>\"Có\",\"Dòng đủ; còn chọn «Có» ở trang «Xác nhận»\","


def _o(ws, ref, value=None, font=F_THUONG, fill=None, align=BOC, border=True):
    c = ws[ref]
    if value is not None:
        c.value = value
    if font is F_TIEU_DE:              # tiêu đề: một dòng, không gói chữ
        align = Alignment(vertical="center")
        ws.row_dimensions[c.row].height = 28
    c.font = font
    c.alignment = align
    if fill:
        c.fill = fill
    if border:
        c.border = VIEN
    return c


def _o_dien(ws, ref, align=BOC):
    c = _o(ws, ref, fill=NEN_DIEN, align=align)
    c.protection = MO
    return c


def _muc(ws, row, text, last_col="F"):
    ws.merge_cells(f"A{row}:{last_col}{row}")
    _o(ws, f"A{row}", text, font=F_MUC, fill=NEN_MUC, align=Alignment(vertical="center"), border=False)
    ws.row_dimensions[row].height = 22


def _do_rong(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


def _khoa(ws, ngang=False):
    """Khoá trang (không mật khẩu, chỉ chống sửa nhầm) và đặt in vừa một trang ngang."""
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    if ngang:
        ws.page_setup.orientation = "landscape"
    ws.protection.sheet = True
    ws.protection.formatCells = False
    ws.protection.formatRows = False
    ws.protection.formatColumns = False


def _ds(ws, ref, values, prompt=None):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True,
                        showErrorMessage=True, errorTitle="Giá trị không hợp lệ",
                        error="Chọn trong danh sách.")
    if prompt:
        dv.promptTitle, dv.prompt, dv.showInputMessage = "Gợi ý", prompt, True
    ws.add_data_validation(dv)
    dv.add(ref)


def _trang_thai(ws, ref):
    """Tô màu ô trạng thái: xanh = xong, xám = chưa làm, đỏ = còn lỗi."""
    ws.conditional_formatting.add(ref, CellIsRule(operator="equal", formula=['"✓ Xong"'], fill=CF_XONG))
    ws.conditional_formatting.add(ref, CellIsRule(operator="equal", formula=['"Chưa làm"'], fill=CF_CHUA))
    ws.conditional_formatting.add(ref, FormulaRule(formula=[f'AND({ref.split(":")[0]}<>"✓ Xong",'
                                                            f'{ref.split(":")[0]}<>"Chưa làm",'
                                                            f'{ref.split(":")[0]}<>"")'], fill=CF_LOI))


def _meta(wb, **kv):
    ws = wb.create_sheet("_meta")
    for i, (k, v) in enumerate(kv.items(), 1):
        ws.cell(i, 1, k)
        ws.cell(i, 2, json.dumps(v, ensure_ascii=False))
    ws.sheet_state = "veryHidden"


def _doc_meta(wb):
    if "_meta" not in wb.sheetnames:
        raise SystemExit("Tệp không phải phiếu do script này dựng (thiếu trang _meta).")
    ws = wb["_meta"]
    return {r[0]: json.loads(r[1]) for r in ws.iter_rows(values_only=True) if r[0]}


def _huong_dan(wb, title, dong):
    """Trang đầu: chỉ cách dùng phiếu. Không chứa quy tắc chuyên môn."""
    ws = wb.active
    ws.title = "Hướng dẫn"
    _do_rong(ws, {"A": 4, "B": 100})
    _o(ws, "B1", title, font=F_TIEU_DE, border=False)
    _o(ws, "B2", f"Phiếu v{PHIEN_BAN} · dựng {NGAY[6:]}/{NGAY[4:6]}/{NGAY[:4]}", font=F_NHO, border=False)
    r = 4
    for d in dong:
        if d.startswith("#"):
            _muc(ws, r, d[1:].strip(), last_col="B")
        else:
            _o(ws, f"B{r}", d, border=False)
        r += 1
    _o(ws, f"B{r + 1}", "Ô màu vàng là ô bạn điền. Các ô khác đã khoá để tránh sửa nhầm.",
       font=F_DAM, fill=NEN_DIEN)
    _khoa(ws)
    return ws


def _trang_cam_ket(wb, vai, cam_ket=CAM_KET):
    ws = wb.create_sheet("Xác nhận")
    _do_rong(ws, {"A": 34, "B": 60})
    _o(ws, "A1", "XÁC NHẬN CỦA NGƯỜI LÀM", font=F_TIEU_DE, border=False)
    hang = [(f"Mã {vai} (không ghi tên thật)", None), ("Ngày hoàn thành", None),
            ("Người duyệt (mã)", None), ("Ngày duyệt", None), (cam_ket, list(CO_KHONG))]
    for i, (nhan, ds) in enumerate(hang, 3):
        _o(ws, f"A{i}", nhan, font=F_DAM, fill=NEN_DAU)
        _o_dien(ws, f"B{i}")
        ws.row_dimensions[i].height = 34 if ds else 20
        if ds:
            _ds(ws, f"B{i}", ds, "Chọn «Có» nếu đúng như vậy.")
    _o(ws, "A9", "Phiếu chỉ được nhận khi ô cam kết là «Có». Đã từng xem gợi ý của AI cho nội dung này "
                 "thì báo trưởng nhóm để ghi vào hồ sơ nguồn gốc.", font=F_NHO, border=False)
    ws.merge_cells("A9:B10")
    _khoa(ws)
    return ws


# ---------------------------------------------------------------- phiếu 1: sổ mã
COT_SO_MA = [  # (nhãn hiển thị, tên cột CSV sổ mã WP4, độ rộng)
    ("Mã ICD-10", "current_code", 11),
    ("Tên bệnh (tiếng Việt)", "current_name_vi", 26),
    ("Chương / khối", "chapter_block", 13),
    ("Phạm vi lâm sàng", "clinical_scope", 30),
    ("Gợi ý «Ủng hộ» khi", "inclusion_notes", 36),
    ("Gợi ý «Cần thêm thông tin» khi", "conditional_notes", 36),
    ("Gợi ý «Loại trừ» khi", "contradiction_notes", 36),
    ("Mã dễ nhầm", "confusable_codes", 16),
    ("Ánh xạ cây phân loại", "taxonomy_mapping", 18),
    ("Độ phủ MedicalGraph (nhóm kỹ thuật điền)", "medicalgraph_coverage", 16),
    ("Ghi chú hội đồng", "committee_notes", 26),
]


def phieu_so_ma(path: Path):
    wb = Workbook()
    _huong_dan(wb, "PHIẾU 1 — SỔ MÃ PILOT", [
        "# Phiếu này để làm gì",
        "Hội đồng / bác sĩ viết hoặc duyệt sổ mã dùng cho gán nhãn: 12–15 mã ba ký tự, thuộc 2–3 chương ICD, mỗi mã một dòng.",
        "Chữ trong phiếu được chép nguyên văn sang phiếu gán nhãn của bác sĩ, không ai sửa lại.",
        "# Cách điền",
        "1. Mở trang «Sổ mã». Mỗi dòng là một mã, điền từ trái sang phải.",
        "2. Bắt buộc: Mã ICD-10, Tên bệnh, ba cột «Gợi ý …». Cột «Độ phủ MedicalGraph» để trống.",
        "3. Cột «Trạng thái» tự báo dòng còn thiếu gì. Mã trùng sẽ hiện đỏ.",
        "4. Mã đúng ba ký tự (một chữ, hai số). Không đủ 15 mã thì để trống các dòng dưới.",
        "5. Mở trang «Xác nhận», điền mã người soạn, ngày, và chọn «Có» ở ô cam kết.",
        "6. Lưu tệp (giữ đuôi .xlsx), gửi lại trưởng nhóm. Không đổi tên trang, không chèn cột.",
    ])
    ws = wb.create_sheet("Sổ mã")
    n_cot = len(COT_SO_MA) + 2
    last = get_column_letter(n_cot)
    _o(ws, "A1", "SỔ MÃ PILOT — mỗi dòng một mã", font=F_TIEU_DE, border=False)
    for j, (nhan, ten, w) in enumerate([("STT", "", 5)] + COT_SO_MA + [("Trạng thái", "", 26)], 1):
        col = get_column_letter(j)
        ws.column_dimensions[col].width = w
        _o(ws, f"{col}3", nhan, font=F_DAM, fill=NEN_DAU, align=GIUA)
        _o(ws, f"{col}4", ten, font=F_NHO, fill=NEN_DAU, align=GIUA)
    ws.row_dimensions[3].height = 34
    for i in range(SO_MA_TOI_DA):
        r = 5 + i
        _o(ws, f"A{r}", i + 1, align=GIUA)
        for j in range(len(COT_SO_MA)):
            _o_dien(ws, f"{get_column_letter(j + 2)}{r}")
        ws.row_dimensions[r].height = 60
        b, c, f, g, h = (f"{x}{r}" for x in "BCFGH")
        ws[f"{last}{r}"] = (f'=IF(COUNTA(B{r}:{get_column_letter(n_cot - 1)}{r})=0,"Chưa làm",'
                            f'IF({b}="","Thiếu mã",IF(LEN(TRIM({b}))<>3,"Mã phải đúng 3 ký tự (chữ + 2 số)",IF(COUNTIF($B$5:$B${4 + SO_MA_TOI_DA},{b})>1,"Mã bị trùng",'
                            f'IF({c}="","Thiếu tên bệnh",IF(OR({f}="",{g}="",{h}=""),"Thiếu cột «Gợi ý …»",'
                            f'{THIEU_CAM_KET}"✓ Xong")))))))')
        _o(ws, f"{last}{r}", align=GIUA)
    _trang_thai(ws, f"{last}5:{last}{4 + SO_MA_TOI_DA}")
    ws.conditional_formatting.add(f"B5:B{4 + SO_MA_TOI_DA}",
                                  FormulaRule(formula=[f"AND(B5<>\"\",COUNTIF($B$5:$B${4 + SO_MA_TOI_DA},B5)>1)"],
                                              fill=CF_LOI))
    ws.freeze_panes = "C5"
    _khoa(ws, ngang=True)
    _trang_cam_ket(wb, "người soạn", CAM_KET_SO_MA)
    _meta(wb, loai_phieu="so_ma", phien_ban=PHIEN_BAN)
    wb.save(path)


def doc_so_ma(path: Path) -> list[dict]:
    wb = load_workbook(path, data_only=True)
    if _doc_meta(wb).get("loai_phieu") != "so_ma":
        raise SystemExit(f"{path.name}: không phải phiếu sổ mã.")
    loi = _loi_cam_ket(wb, path)
    ws, rows = wb["Sổ mã"], []
    for r in range(5, 5 + SO_MA_TOI_DA):
        rec = {ten: _chu(ws.cell(r, j + 2).value) for j, (_, ten, _) in enumerate(COT_SO_MA)}
        if any(rec.values()):
            for need in ("current_code", "current_name_vi", "inclusion_notes", "conditional_notes",
                         "contradiction_notes"):
                if not rec[need]:
                    loi.append(f"{path.name}: dòng {r - 4} thiếu {need}.")
            if rec["current_code"] and not DANG_MA.fullmatch(rec["current_code"]):
                loi.append(f"{path.name}: dòng {r - 4}, mã {rec['current_code']!r} phải đúng 3 ký tự (chữ + 2 số).")
            rows.append(rec)
    ma = [x["current_code"] for x in rows]
    if len(set(ma)) != len(ma):
        loi.append(f"{path.name}: có mã trùng.")
    if not rows:
        loi.append(f"{path.name}: sổ mã trống.")
    _dung(loi)
    return rows


# ---------------------------------------------------------------- phiếu 2: viết ca
COT_CA = [  # (nhãn, tên cột, rộng, danh sách chọn)
    ("Lời kể triệu chứng\n(lời người bệnh, tiếng Việt)", "narrative_vi", 60, None),
    ("Loại ca thiết kế", "case_type", 20, list(LOAI_CA)),
    ("Mã «Ủng hộ»\ntheo thiết kế", "design_A_sup", 18, None),
    ("Mã «Cần thêm thông tin»\ntheo thiết kế", "design_A_cond", 18, None),
    ("Mã «Loại trừ»\ntheo thiết kế", "design_contradicted", 16, None),
    ("Không đủ thông tin?", "design_insufficient", 11, list(CO_KHONG)),
    ("Có câu phủ định?", "has_negation", 11, list(CO_KHONG)),
    ("Có khẩu ngữ?", "has_colloquial", 11, list(CO_KHONG)),
    ("Lý do thiết kế", "design_rationale", 36, None),
    ("Người viết (mã)", "written_by", 11, None),
    ("Người duyệt lâm sàng (mã)", "clinical_reviewer", 12, None),
    ("Ngày duyệt", "reviewed_on", 12, None),
]


def phieu_viet_ca(path: Path, so_ca: int, tien_to: str):
    wb = Workbook()
    _huong_dan(wb, "PHIẾU 2 — VIẾT CA VÀ ĐÁP ÁN THIẾT KẾ", [
        "# Phiếu này để làm gì",
        "Người viết ca soạn lời kể triệu chứng và đáp án thiết kế. Mỗi dòng một ca.",
        "🔴 Phiếu có ĐÁP ÁN: chỉ nhóm nghiên cứu giữ, KHÔNG gửi bác sĩ gán nhãn.",
        "Bác sĩ chỉ nhận cột «Lời kể», do script chép nguyên văn sang phiếu gán nhãn.",
        "# Cách điền",
        "1. Mở trang «Ca». Mã ca đã có sẵn ở cột A, không sửa.",
        "2. Viết lời kể như người bệnh tự kể. Không ghi tên, ngày sinh, địa chỉ hay bất kỳ thông tin định danh nào.",
        "3. Ba cột mã (D, E, F): chỉ ghi mã có trong sổ mã (phiếu 1), không ghi tên bệnh hay lời giải thích; nhiều mã ngăn bằng «;».",
        "    Giải thích thì ghi ở cột «Lý do thiết kế». Cột «Người viết» ghi mã ẩn danh (ví dụ W01), không ghi tên.",
        "4. Cột có mũi tên ▼ thì chọn trong danh sách.",
        "5. Cột «Trạng thái» tự báo dòng còn thiếu gì.",
        "6. Mở trang «Xác nhận», điền và chọn «Có» ở ô cam kết. Lưu, gửi lại trưởng nhóm.",
    ])
    ws = wb.create_sheet("Ca")
    n_cot = len(COT_CA) + 2
    last = get_column_letter(n_cot)
    _o(ws, "A1", "CA TỔNG HỢP — mỗi dòng một ca · CHỈ NHÓM NGHIÊN CỨU", font=F_TIEU_DE, border=False)
    for j, (nhan, ten, w, _) in enumerate([("Mã ca", "case_id", 9, None)] + COT_CA
                                          + [("Trạng thái", "", 22, None)], 1):
        col = get_column_letter(j)
        ws.column_dimensions[col].width = w
        _o(ws, f"{col}3", nhan, font=F_DAM, fill=NEN_DAU, align=GIUA)
        _o(ws, f"{col}4", ten, font=F_NHO, fill=NEN_DAU, align=GIUA)
    ws.row_dimensions[3].height = 64
    end = 4 + so_ca
    for j, (_, _, _, ds) in enumerate(COT_CA, 2):
        if ds:
            _ds(ws, f"{get_column_letter(j)}5:{get_column_letter(j)}{end}", ds)
    for i in range(so_ca):
        r = 5 + i
        _o(ws, f"A{r}", f"{tien_to}{i + 1:02d}" if tien_to != "C" else f"C{i + 1:03d}", font=F_DAM, align=GIUA)
        for j in range(len(COT_CA)):
            _o_dien(ws, f"{get_column_letter(j + 2)}{r}")
        ws.row_dimensions[r].height = 90
        # n mã ba ký tự ngăn bằng «;» dài nhất 5n (tính cả dấu cách); dài hơn là có chữ khác.
        dai = ",".join(f'LEN({x}{r})>5*(LEN({x}{r})-LEN(SUBSTITUTE({x}{r},";",""))+1)' for x in "DEF")
        ws[f"{last}{r}"] = (f'=IF(COUNTA(B{r}:{get_column_letter(n_cot - 1)}{r})=0,"Chưa làm",'
                            f'IF(B{r}="","Thiếu lời kể",IF(C{r}="","Thiếu loại ca",'
                            f'IF(OR(G{r}="",H{r}="",I{r}=""),"Thiếu ô Có/Không",'
                            f'IF(OR({dai}),"Cột mã: chỉ ghi mã 3 ký tự, ngăn bằng «;»",'
                            f'IF(K{r}="","Thiếu người viết",IF(ISERROR(VALUE(RIGHT(K{r},2))),'
                            f'"Người viết: ghi mã (ví dụ W01), không ghi tên",{THIEU_CAM_KET}"✓ Xong"))))))))')
        _o(ws, f"{last}{r}", align=GIUA)
    _trang_thai(ws, f"{last}5:{last}{end}")
    ws.freeze_panes = "B5"
    _khoa(ws, ngang=True)
    _trang_cam_ket(wb, "người viết ca")
    _meta(wb, loai_phieu="viet_ca", phien_ban=PHIEN_BAN, so_ca=so_ca)
    wb.save(path)


def doc_ca(path: Path, ma_hop_le: set[str] | None = None) -> list[dict]:
    wb = load_workbook(path, data_only=True)
    if _doc_meta(wb).get("loai_phieu") != "viet_ca":
        raise SystemExit(f"{path.name}: không phải phiếu viết ca.")
    loi = _loi_cam_ket(wb, path)
    ws, rows = wb["Ca"], []
    for r in range(5, ws.max_row + 1):
        cid = _chu(ws.cell(r, 1).value)
        rec = {ten: _chu(ws.cell(r, j + 2).value) for j, (_, ten, _, _) in enumerate(COT_CA)}
        if not cid or not any(rec.values()):
            continue
        if not rec["narrative_vi"] or not rec["case_type"] or not rec["written_by"]:
            loi.append(f"{path.name}: ca {cid} thiếu lời kể / loại ca / người viết.")
        if rec["written_by"] and not DANG_NGUOI.fullmatch(rec["written_by"]):
            loi.append(f"{path.name}: ca {cid}, người viết phải là mã ẩn danh (ví dụ W01), không ghi tên.")
        rec["case_type"] = LOAI_CA.get(rec["case_type"], rec["case_type"])
        for k in ("design_insufficient", "has_negation", "has_colloquial"):
            rec[k] = CO_KHONG.get(rec[k], rec[k])
        for k in ("design_A_sup", "design_A_cond", "design_contradicted"):
            codes = [x.strip() for x in rec[k].replace(",", ";").split(";") if x.strip()]
            if not all(DANG_MA.fullmatch(x) for x in codes):
                loi.append(f"{path.name}: ca {cid}, cột {k}: chỉ ghi mã 3 ký tự, ngăn bằng «;».")
            elif ma_hop_le is not None and not set(codes) <= ma_hop_le:
                loi.append(f"{path.name}: ca {cid}, cột {k}: mã {sorted(set(codes) - ma_hop_le)} không có trong sổ mã.")
            rec[k] = ";".join(codes)
        rows.append({"case_id": cid, **rec})
    if not rows:
        loi.append(f"{path.name}: chưa có ca nào.")
    _dung(loi)
    return rows


def _doc_hai_phieu(so_ma_path, ca_path):
    """Đọc phiếu 1 và 2; gom lỗi của cả hai để người điền sửa một lần."""
    loi, so_ma, cases = [], None, None
    try:
        so_ma = doc_so_ma(so_ma_path)
    except SystemExit as e:
        loi.append(str(e))
    try:
        cases = doc_ca(ca_path, {m["current_code"] for m in so_ma} if so_ma else None)
    except SystemExit as e:
        loi.append(str(e))
    _dung(loi)
    return so_ma, cases


# ---------------------------------------------------------------- phiếu 3: gán nhãn
R_MA = 9   # dòng mã đầu tiên trên trang ca


def _trang_ca(wb, stt, n, case_id, ke, so_ma, nhan_bac_si=None, phan_xu=False):
    """Một trang cho một ca. Bác sĩ: Đánh giá + Điểm. Phân xử: nhãn các bác sĩ + Kết luận."""
    ws = wb.create_sheet(f"Ca {stt:02d}")
    bs = sorted(nhan_bac_si or {})
    cot_bs = [get_column_letter(3 + k) for k in range(len(bs))]
    c_lop = get_column_letter(3 + len(bs)) if phan_xu else "C"
    c_diem = None if phan_xu else "D"
    last = c_lop if phan_xu else "D"
    widths = {"A": 11, "B": 34}
    for c in cot_bs:
        widths[c] = 24
    widths[c_lop] = 24
    if c_diem:
        widths[c_diem] = 16
    _do_rong(ws, widths)

    ws.merge_cells(f"A1:{last}1")
    _o(ws, "A1", f"Ca {stt} / {n}   ·   Mã ca {case_id}", font=F_TIEU_DE, border=False)
    _o(ws, "A2", "KIỂM TRA", font=F_DAM, align=GIUA)
    ws.merge_cells(f"B2:{last}2")
    ws.row_dimensions[2].height = 24
    _muc(ws, 4, "LỜI KỂ CỦA NGƯỜI BỆNH", last_col=last)
    ws.merge_cells(f"A5:{last}5")
    _o(ws, "A5", ke, font=F_KE, fill=NEN_KE)
    ws.row_dimensions[5].height = max(60, 20 * (len(ke) // 75 + 2))

    _muc(ws, 7, "BƯỚC 1 — ĐÁNH GIÁ TỪNG MÃ" if not phan_xu else "BƯỚC 1 — KẾT LUẬN TỪNG MÃ", last_col=last)
    _o(ws, "A8", "Mã", font=F_DAM, fill=NEN_DAU, align=GIUA)
    _o(ws, "B8", "Tên bệnh", font=F_DAM, fill=NEN_DAU, align=GIUA)
    for c, b in zip(cot_bs, bs):
        _o(ws, f"{c}8", f"Bác sĩ {b}", font=F_DAM, fill=NEN_DAU, align=GIUA)
    _o(ws, f"{c_lop}8", "Kết luận cuối ▼" if phan_xu else "Đánh giá ▼", font=F_DAM, fill=NEN_DAU, align=GIUA)
    if c_diem:
        _o(ws, f"{c_diem}8", "Điểm\n(chỉ mã «Ủng hộ», tổng = 100)", font=F_DAM, fill=NEN_DAU, align=GIUA)
    ws.row_dimensions[8].height = 48
    r_cuoi = R_MA + len(so_ma) - 1
    for i, m in enumerate(so_ma):
        r = R_MA + i
        _o(ws, f"A{r}", m["current_code"], font=F_DAM, align=GIUA)
        _o(ws, f"B{r}", m["current_name_vi"])
        for c, b in zip(cot_bs, bs):
            _o(ws, f"{c}{r}", nhan_bac_si[b].get(m["current_code"], ""), align=GIUA)
        _o_dien(ws, f"{c_lop}{r}", align=GIUA)
        if c_diem:
            _o_dien(ws, f"{c_diem}{r}", align=GIUA)
        ws.row_dimensions[r].height = 20
    _ds(ws, f"{c_lop}{R_MA}:{c_lop}{r_cuoi}", list(LOP), "Để trống nếu mã này không liên quan.")
    if c_diem:
        dv = DataValidation(type="whole", operator="between", formula1="0", formula2="100", allow_blank=True,
                            showErrorMessage=True, errorTitle="Điểm", error="Số nguyên từ 0 đến 100.")
        ws.add_data_validation(dv)
        dv.add(f"{c_diem}{R_MA}:{c_diem}{r_cuoi}")
        r_tong = r_cuoi + 1
        _o(ws, f"{c_lop}{r_tong}", "Tổng điểm", font=F_DAM, align=GIUA)
        ws[f"{c_diem}{r_tong}"] = f"=SUM({c_diem}{R_MA}:{c_diem}{r_cuoi})"
        _o(ws, f"{c_diem}{r_tong}", font=F_DAM, align=GIUA)
    else:
        r_tong = r_cuoi

    r0 = r_tong + 2
    _muc(ws, r0, "BƯỚC 2 — KẾT LUẬN CHUNG CHO CA", last_col=last)
    hang = ([("Mã chính ▼ (mã «Ủng hộ» bạn cho là khả dĩ nhất; không có mã Ủng hộ thì để trống)", "P")]
            if not phan_xu else [])
    hang += [("Không đủ thông tin để gán? ▼", "I"), ("Có chẩn đoán khả dĩ NGOÀI sổ mã? ▼", "O")]
    if not phan_xu:
        hang.append(("Thời gian làm ca này (phút)", "T"))
    hang += [("Ngày làm (ví dụ 2027-01-15)", "N"), ("Ghi chú (không bắt buộc)", "G")]
    o = {}
    for k, (nhan, key) in enumerate(hang):
        r = r0 + 1 + k
        ws.merge_cells(f"A{r}:B{r}")
        _o(ws, f"A{r}", nhan, font=F_DAM, fill=NEN_DAU)
        ws.merge_cells(f"{c_lop}{r}:{last}{r}") if c_lop != last else None
        _o_dien(ws, f"{c_lop}{r}", align=GIUA if key != "G" else BOC)
        ws.row_dimensions[r].height = 48 if key == "G" else 30
        o[key] = f"{c_lop}{r}"
    if "P" in o:
        dv = DataValidation(type="list", formula1=f"=$A${R_MA}:$A${r_cuoi}", allow_blank=True,
                            showErrorMessage=True, error="Chọn một mã trong bảng.")
        ws.add_data_validation(dv)
        dv.add(o["P"])
    _ds(ws, o["I"], list(CO_KHONG))
    _ds(ws, o["O"], list(CO_KHONG))
    if "T" in o:
        dv = DataValidation(type="decimal", operator="between", formula1="0.1", formula2="600", allow_blank=True,
                            showErrorMessage=True, error="Số phút, từ 0,1 đến 600.")
        ws.add_data_validation(dv)
        dv.add(o["T"])

    # Trạng thái: chỉ kiểm định dạng của schema đã khoá, không phán xét chuyên môn.
    C = f"${c_lop}${R_MA}:${c_lop}${r_cuoi}"
    A = f"$A${R_MA}:$A${r_cuoi}"
    n_sup = f'COUNTIF({C},"Ủng hộ")'
    dieu = [(f'{o["I"]}=""', "Chưa chọn «Không đủ thông tin»"),
            (f'AND({o["I"]}="Có",{n_sup}>0)', "«Không đủ thông tin» = Có thì không được có mã «Ủng hộ»"),
            (f'AND({o["I"]}="Không",COUNTA({C})=0,{o["O"]}<>"Có")', "Chưa đánh giá mã nào")]
    if c_diem:
        D = f"${c_diem}${R_MA}:${c_diem}${r_cuoi}"
        dieu += [(f'COUNTIFS({C},"<>Ủng hộ",{D},"<>")>0', "Chỉ mã «Ủng hộ» mới có điểm"),
                 (f'COUNTIFS({C},"Ủng hộ",{D},"")>0', "Mã «Ủng hộ» chưa có điểm"),
                 (f'AND({n_sup}>0,SUMIF({C},"Ủng hộ",{D})<>100)',
                  f'"Tổng điểm phải là 100 (đang là "&SUMIF({C},"Ủng hộ",{D})&")"'),
                 (f'AND({n_sup}>0,{o["P"]}="")', "Chưa chọn mã chính"),
                 (f'AND({o["P"]}<>"",COUNTIFS({A},{o["P"]},{C},"Ủng hộ")=0)', "Mã chính phải là một mã «Ủng hộ»"),
                 (f'{o["T"]}=""', "Chưa ghi thời gian")]
    dieu += [(f'{o["O"]}=""', "Chưa chọn «ngoài sổ mã»"), (f'{o["N"]}=""', "Chưa ghi ngày")]
    f = '"✓ Xong"'
    for cond, msg in reversed(dieu):
        msg = msg if msg.startswith('"') else f'"{msg}"'
        f = f"IF({cond},{msg},{f})"
    o_nhap = [x for k, x in o.items() if k != "G"]
    ws["B2"] = f'=IF(COUNTA({C})+{"+".join(f"COUNTA({x})" for x in o_nhap)}=0,"Chưa làm",{f})'
    _o(ws, "B2", font=F_DAM, align=GIUA)
    _trang_thai(ws, "B2")
    ws[o["N"]].number_format = "yyyy-mm-dd"
    ws.freeze_panes = "A3"
    _khoa(ws)
    return ws.title, o, c_lop, c_diem


def _trang_bat_dau(ws, tieu_de, dong_ma, vong, cases, ghi_chu):
    _do_rong(ws, {"A": 10, "B": 14, "C": 30, "D": 50})
    ws.merge_cells("A1:D1")
    _o(ws, "A1", tieu_de, font=F_TIEU_DE, border=False)
    _o(ws, "A3", dong_ma, font=F_DAM, fill=NEN_DAU)
    ws.merge_cells("A3:B3")
    _o(ws, "C3", vong, font=F_DAM, fill=NEN_DAU)
    r = 5
    _muc(ws, r, "CÁCH LÀM", last_col="D")
    for d in ghi_chu:
        r += 1
        ws.merge_cells(f"A{r}:D{r}")
        _o(ws, f"A{r}", d, border=False)
    r += 1
    ws.merge_cells(f"A{r}:D{r}")
    _o(ws, f"A{r}", "Ô màu vàng là ô bạn điền. Các ô khác đã khoá để tránh sửa nhầm.", font=F_DAM,
       fill=NEN_DIEN)
    r += 2
    _muc(ws, r, "TIẾN ĐỘ — bấm tên trang để mở ca", last_col="D")
    r += 1
    n = len(cases)
    r_dau = r + 2
    ws[f"A{r}"] = f'="Đã xong "&COUNTIF(C{r_dau}:C{r_dau + n - 1},"✓ Xong")&" / {n} ca"'
    ws.merge_cells(f"A{r}:D{r}")
    _o(ws, f"A{r}", font=F_DAM)
    r += 1
    for col, t in zip("ABC", ("Trang", "Mã ca", "Trạng thái")):
        _o(ws, f"{col}{r}", t, font=F_DAM, fill=NEN_DAU, align=GIUA)
    for k, (title, cid) in enumerate(cases):
        rr = r_dau + k
        c = _o(ws, f"A{rr}", title, font=Font(name="Calibri", size=11, color="0563C1", underline="single"),
               align=GIUA)
        c.hyperlink = f"#'{title}'!A1"
        _o(ws, f"B{rr}", cid, align=GIUA)
        ws[f"C{rr}"] = f"='{title}'!B2"
        _o(ws, f"C{rr}", align=GIUA)
    _trang_thai(ws, f"C{r_dau}:C{r_dau + n - 1}")
    _khoa(ws)
    return r_dau + n + 1


def _trang_so_ma_tham_khao(wb, so_ma):
    ws = wb.create_sheet("Sổ mã")
    _o(ws, "A1", "SỔ MÃ — để tra cứu, chép nguyên văn từ phiếu sổ mã của hội đồng", font=F_TIEU_DE, border=False)
    cot = [x for x in COT_SO_MA if x[1] not in ("medicalgraph_coverage", "taxonomy_mapping", "committee_notes")]
    for j, (nhan, ten, w) in enumerate(cot, 1):
        col = get_column_letter(j)
        ws.column_dimensions[col].width = w
        _o(ws, f"{col}3", nhan, font=F_DAM, fill=NEN_DAU, align=GIUA)
        for i, m in enumerate(so_ma):
            _o(ws, f"{col}{4 + i}", m.get(ten, ""))
    for i in range(len(so_ma)):
        ws.row_dimensions[4 + i].height = 75
    ws.freeze_panes = "C4"
    _khoa(ws, ngang=True)


def _trang_quy_tac(wb, quy_tac: str | None):
    ws = wb.create_sheet("Quy tắc gán nhãn")
    _do_rong(ws, {"A": 110})
    _o(ws, "A1", "QUY TẮC GÁN NHÃN — chép nguyên văn từ bản do nhóm viết", font=F_TIEU_DE, border=False)
    if quy_tac:
        for i, line in enumerate(quy_tac.splitlines(), 3):
            _o(ws, f"A{i}", line, border=False)
    else:
        _o(ws, "A3", "CHƯA CÓ: nhóm chưa đưa quy tắc gán nhãn do người viết. Dùng bản giấy nhóm phát.",
           font=F_DAM, fill=NEN_LOI)
    _khoa(ws)


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def gan_nhan(so_ma_path, ca_path, bac_si, vong, out_dir, seed=None, danh_sach=None, quy_tac=None,
             so_ma=None, cases=None, ten_tep=None):
    if so_ma is None:
        so_ma, cases = _doc_hai_phieu(so_ma_path, ca_path)
    if danh_sach:
        chon = json.loads(Path(danh_sach).read_text(encoding="utf-8"))["cases"]
        by_id = {c["case_id"]: c for c in cases}
        thieu = [x for x in chon if x not in by_id]
        if thieu:
            raise SystemExit(f"Danh sách gán lại có ca không có trong phiếu viết ca: {thieu}")
        cases = [by_id[x] for x in chon]
    if seed is not None:
        cases = cases[:]
        random.Random(f"{seed}-{bac_si}-{vong}").shuffle(cases)
    wb = Workbook()
    start = wb.active
    start.title = "Bắt đầu"
    _trang_quy_tac(wb, Path(quy_tac).read_text(encoding="utf-8") if quy_tac else None)
    _trang_so_ma_tham_khao(wb, so_ma)
    trang, o_map = [], {}
    for k, c in enumerate(cases, 1):
        title, o, c_lop, c_diem = _trang_ca(wb, k, len(cases), c["case_id"], c["narrative_vi"], so_ma)
        trang.append((title, c["case_id"]))
        o_map[title] = {"case_id": c["case_id"], "o": o, "c_lop": c_lop, "c_diem": c_diem}
    r = _trang_bat_dau(start, "PHIẾU GÁN NHÃN CA BỆNH", f"Bác sĩ: {bac_si}", f"Vòng {vong}", trang, [
        "1. Đọc trang «Quy tắc gán nhãn» và tra trang «Sổ mã» khi cần.",
        "2. Mở từng ca (bấm tên trang ở bảng dưới, hoặc các thẻ «Ca 01», «Ca 02»… ở đáy cửa sổ).",
        "3. Bước 1: với mỗi mã liên quan, chọn Ủng hộ / Cần thêm thông tin / Loại trừ. Mã không liên quan để trống.",
        "4. Chia 100 điểm cho các mã «Ủng hộ» (mã khác để trống ô điểm).",
        "5. Bước 2: chọn mã chính, trả lời hai câu Có/Không, ghi số phút và ngày làm.",
        "6. Ô KIỂM TRA ở đầu mỗi ca chuyển xanh «✓ Xong» là ca đó đủ. Đỏ thì đọc lời báo và sửa.",
        "7. Làm một mình, không bàn với bác sĩ khác, không dùng AI. Xong hết thì chọn «Có» ở ô cam kết dưới đây.",
    ])
    r += 1
    start.merge_cells(f"A{r}:C{r}")
    _o(start, f"A{r}", CAM_KET, font=F_DAM, fill=NEN_DAU)
    start.row_dimensions[r].height = 34
    _o_dien(start, f"D{r}", align=GIUA)
    _ds(start, f"D{r}", list(CO_KHONG), "Chọn «Có» nếu đúng như vậy.")
    _meta(wb, loai_phieu="gan_nhan", phien_ban=PHIEN_BAN, annotator_id=bac_si, round=vong,
          trang=o_map, cam_ket=f"D{r}", codes=[m["current_code"] for m in so_ma],
          nguon={"so_ma": _sha(so_ma_path) if so_ma_path else None, "ca": _sha(ca_path) if ca_path else None})
    out = Path(out_dir) / (ten_tep or f"{NGAY}_WP5_PHIEU_GAN_NHAN_{bac_si}_VONG{vong}_v{PHIEN_BAN}.xlsx")
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return out


def phan_xu(so_ma_path, ca_path, nhan_dir, out_dir, so_ma=None, cases=None, ten_tep=None):
    if so_ma is None:
        so_ma, cases = _doc_hai_phieu(so_ma_path, ca_path)
    nhan = {}   # case -> bac_si -> code -> "Ủng hộ (60)"
    if nhan_dir:
        hien = {v: k for k, v in LOP.items()}
        with open(Path(nhan_dir) / "plausibility.csv", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                if row["round"] != "1":
                    continue
                t = hien[row["class"]] + (f" ({row['points']})" if row["class"] == "supported" else "")
                nhan.setdefault(row["case_id"], {}).setdefault(row["annotator_id"], {})[row["code"]] = t
        with open(Path(nhan_dir) / "annotations.csv", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                if row["round"] == "1":
                    nhan.setdefault(row["case_id"], {}).setdefault(row["annotator_id"], {})
    wb = Workbook()
    start = wb.active
    start.title = "Bắt đầu"
    _trang_so_ma_tham_khao(wb, so_ma)
    trang, o_map = [], {}
    for k, c in enumerate(cases, 1):
        title, o, c_lop, _ = _trang_ca(wb, k, len(cases), c["case_id"], c["narrative_vi"], so_ma,
                                       nhan_bac_si=nhan.get(c["case_id"], {}), phan_xu=True)
        trang.append((title, c["case_id"]))
        o_map[title] = {"case_id": c["case_id"], "o": o, "c_lop": c_lop}
    r = _trang_bat_dau(start, "PHIẾU PHÂN XỬ", "Người phân xử: ADJ01", "Nhãn vòng 1", trang, [
        "1. Mỗi ca hiện nhãn vòng 1 của từng bác sĩ (số trong ngoặc là điểm).",
        "2. Bước 1: ở cột «Kết luận cuối», chọn Ủng hộ / Cần thêm thông tin / Loại trừ cho từng mã; không liên quan để trống.",
        "3. Bước 2: trả lời hai câu Có/Không và ghi ngày.",
        "4. Ô KIỂM TRA chuyển xanh «✓ Xong» là ca đó đủ.",
        "5. Không dùng AI. Xong hết thì chọn «Có» ở ô cam kết dưới đây.",
    ])
    r += 1
    start.merge_cells(f"A{r}:C{r}")
    _o(start, f"A{r}", CAM_KET, font=F_DAM, fill=NEN_DAU)
    start.row_dimensions[r].height = 34
    _o_dien(start, f"D{r}", align=GIUA)
    _ds(start, f"D{r}", list(CO_KHONG))
    _meta(wb, loai_phieu="phan_xu", phien_ban=PHIEN_BAN, adjudicator_id="ADJ01", trang=o_map,
          cam_ket=f"D{r}", codes=[m["current_code"] for m in so_ma])
    out = Path(out_dir) / (ten_tep or f"{NGAY}_WP7_PHIEU_PHAN_XU_ADJ01_v{PHIEN_BAN}.xlsx")
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return out


# ---------------------------------------------------------------- đọc phiếu đã điền
def _chu(v) -> str:
    if v is None:
        return ""
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%Y-%m-%d")
    return str(v).strip()


def _ngay(v, where) -> str:
    s = _chu(v)
    try:
        return dt.date.fromisoformat(s[:10]).isoformat()
    except ValueError:
        raise SystemExit(f"{where}: ngày {s!r} không đúng dạng YYYY-MM-DD.")


def _loi_cam_ket(wb, path, ref=None) -> list[str]:
    ok = (wb["Bắt đầu"][ref].value if ref else wb["Xác nhận"]["B7"].value)
    gi = "bác sĩ đã duyệt từng mã" if _doc_meta(wb).get("loai_phieu") == "so_ma" else "không dùng AI"
    return [] if _chu(ok) == "Có" else [f"{path.name}: ô cam kết {gi} chưa chọn «Có» — không nhận phiếu."]


def _dung(loi: list[str]):
    if loi:
        raise SystemExit("\n".join(loi))


def doc_phieu(paths, out_dir: Path):
    ann, pla, adj = [], [], []
    for p in map(Path, paths):
        wb = load_workbook(p, data_only=False)
        meta = _doc_meta(wb)
        loai = meta["loai_phieu"]
        if loai == "so_ma":
            _ghi(out_dir / f"{p.stem}.csv", [x[1] for x in COT_SO_MA], doc_so_ma(p))
            continue
        if loai == "viet_ca":
            rows = doc_ca(p)
            _ghi(out_dir / f"{p.stem}_BLIND.csv", ["case_id", "narrative_vi", "is_synthetic", "source_type"],
                 [{"case_id": r["case_id"], "narrative_vi": r["narrative_vi"], "is_synthetic": "true",
                   "source_type": "human_written"} for r in rows])
            _ghi(out_dir / f"{p.stem}_KEY_RESEARCHER_ONLY.csv", ["case_id"] + [x[1] for x in COT_CA[1:]], rows)
            continue
        if loai == "xem_truoc":
            raise SystemExit(f"{p.name}: đây là bản XEM TRƯỚC, không phải phiếu để điền. "
                             "Sinh phiếu thật bằng lệnh gan-nhan / phan-xu.")
        _dung(_loi_cam_ket(wb, p, meta["cam_ket"]))
        codes = meta["codes"]
        for title, info in meta["trang"].items():
            ws, o, cid = wb[title], info["o"], info["case_id"]
            where = f"{p.name} / {title} ({cid})"
            lop = {}
            for i, code in enumerate(codes):
                v = _chu(ws[f"{info['c_lop']}{R_MA + i}"].value)
                if v:
                    if v not in LOP:
                        raise SystemExit(f"{where}: mã {code} có đánh giá lạ {v!r}.")
                    lop[code] = LOP[v]
            ins = CO_KHONG.get(_chu(ws[o["I"]].value))
            ooc = CO_KHONG.get(_chu(ws[o["O"]].value))
            if ins is None or ooc is None:
                raise SystemExit(f"{where}: chưa trả lời câu Có/Không.")
            ngay = _ngay(ws[o["N"]].value, where)
            if ins == "true" and "supported" in lop.values():
                raise SystemExit(f"{where}: «Không đủ thông tin» = Có nhưng có mã «Ủng hộ».")
            if loai == "phan_xu":
                adj.append({"case_id": cid,
                            "A_sup_final": ";".join(c for c, k in lop.items() if k == "supported"),
                            "A_cond_final": ";".join(c for c, k in lop.items() if k == "conditional"),
                            "contradicted_final": ";".join(c for c, k in lop.items() if k == "contradicted"),
                            "insufficient_final": ins, "adjudicated_at": ngay,
                            "adjudicator_id": meta["adjudicator_id"], "out_of_codebook_final": ooc})
                continue
            diem = {}
            for i, code in enumerate(codes):
                v = ws[f"{info['c_diem']}{R_MA + i}"].value
                if v not in (None, ""):
                    if lop.get(code) != "supported":
                        raise SystemExit(f"{where}: mã {code} có điểm nhưng không phải «Ủng hộ».")
                    diem[code] = int(v)
            sup = [c for c, k in lop.items() if k == "supported"]
            if sup and (set(diem) != set(sup) or sum(diem.values()) != 100):
                raise SystemExit(f"{where}: điểm của các mã «Ủng hộ» phải đủ và cộng lại = 100.")
            primary = _chu(ws[o["P"]].value)
            if (primary or sup) and primary not in sup:
                raise SystemExit(f"{where}: mã chính phải là một mã «Ủng hộ» (không có thì để trống).")
            if not lop and ooc != "true" and ins != "true":
                raise SystemExit(f"{where}: chưa đánh giá mã nào.")
            phut = ws[o["T"]].value
            if phut in (None, ""):
                raise SystemExit(f"{where}: chưa ghi thời gian.")
            ann.append({"case_id": cid, "annotator_id": meta["annotator_id"], "round": meta["round"],
                        "annotated_at": ngay, "primary_code": primary, "insufficient": ins,
                        "time_spent_sec": round(float(phut) * 60), "notes": _chu(ws[o["G"]].value),
                        "out_of_codebook": ooc})
            for code, k in lop.items():
                pla.append({"case_id": cid, "annotator_id": meta["annotator_id"], "round": meta["round"],
                            "code": code, "class": k, "points": diem.get(code, 0)})
    if ann:
        _ghi(out_dir / "annotations.csv", ["case_id", "annotator_id", "round", "annotated_at", "primary_code",
                                           "insufficient", "time_spent_sec", "notes", "out_of_codebook"], ann)
        _ghi(out_dir / "plausibility.csv", ["case_id", "annotator_id", "round", "code", "class", "points"], pla)
    if adj:
        _ghi(out_dir / "adjudication.csv", ["case_id", "A_sup_final", "A_cond_final", "contradicted_final",
                                            "insufficient_final", "adjudicated_at", "adjudicator_id",
                                            "out_of_codebook_final"], adj)


def _ghi(path: Path, cols, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"ghi {path} ({len(rows)} dòng)")


# ---------------------------------------------------------------- mẫu trống + xem trước
def _danh_dau_xem_truoc(path: Path, lenh: str):
    """Biến phiếu trống thành bản xem trước: báo đỏ ở mọi trang, khoá mọi ô, bỏ nền vàng, đổi _meta."""
    wb = load_workbook(path)
    for ws in wb:
        if ws.title == "_meta":
            for row in ws.iter_rows():
                if row[0].value == "loai_phieu":
                    row[1].value = json.dumps("xem_truoc")
            continue
        ws["A1"].value = f"BẢN XEM TRƯỚC — KHÔNG ĐIỀN · phiếu thật do lệnh {lenh} sinh ra"
        ws["A1"].font = F_CAM
        ws.sheet_properties.tabColor = "C00000"
        for row in ws.iter_rows():
            for c in row:
                c.protection = Protection(locked=True)
                if c.fill.fgColor.rgb in ("00FFF2CC", "FFFFF2CC"):
                    c.fill = NEN_KE
                if isinstance(c.value, str) and c.value.startswith("Ô màu vàng"):
                    c.value = "Bản này chỉ để xem bố cục: mọi ô đã khoá, chưa có lời kể và mã."
    wb.save(path)


def mau(out_dir: Path, so_ca: int, tien_to: str):
    out_dir.mkdir(parents=True, exist_ok=True)
    p1 = out_dir / f"{NGAY}_WP4_PHIEU_1_SO_MA_v{PHIEN_BAN}.xlsx"
    p2 = out_dir / f"{NGAY}_WP5_PHIEU_2_VIET_CA_v{PHIEN_BAN}.xlsx"
    phieu_so_ma(p1)
    phieu_viet_ca(p2, so_ca, tien_to)
    # Xem trước bố cục: ô trống, KHÔNG có mã hay chữ ca nào.
    rong = [{"current_code": "", "current_name_vi": ""} for _ in range(SO_MA_TOI_DA)]
    ca = [{"case_id": f"{tien_to}{i:02d}", "narrative_vi": "(Trống vì đây là bản xem trước. Lệnh sinh phiếu thật chép lời kể từ phiếu 2 vào đây.)"}
          for i in (1, 2)]
    p3 = gan_nhan(None, None, "D01", 1, out_dir, so_ma=rong, cases=ca,
                  ten_tep=f"{NGAY}_WP5_PHIEU_3_GAN_NHAN_XEM_TRUOC_KHONG_DIEN_v{PHIEN_BAN}.xlsx")
    p4 = phan_xu(None, None, None, out_dir, so_ma=rong, cases=ca,
                 ten_tep=f"{NGAY}_WP7_PHIEU_4_PHAN_XU_XEM_TRUOC_KHONG_DIEN_v{PHIEN_BAN}.xlsx")
    _danh_dau_xem_truoc(p3, "gan-nhan")
    _danh_dau_xem_truoc(p4, "phan-xu")
    for p in (p1, p2, p3, p4):
        print(f"ghi {p}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="lenh", required=True)
    a = sub.add_parser("mau", help="phiếu 1, 2 trống + bản xem trước phiếu 3, 4")
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--so-ca", type=int, default=20)
    a.add_argument("--tien-to", default="TR", help="TR -> TR01.. ; C -> C001..")
    b = sub.add_parser("gan-nhan", help="phiếu 3 cho một bác sĩ, từ phiếu 1 + 2 đã điền")
    b.add_argument("--so-ma", type=Path, required=True)
    b.add_argument("--ca", type=Path, required=True)
    b.add_argument("--bac-si", required=True, help="mã ẩn danh, ví dụ D01")
    b.add_argument("--vong", type=int, choices=(1, 2), default=1)
    b.add_argument("--danh-sach", type=Path, help="vòng 2: tệp JSON của experiments/select_retest.py")
    b.add_argument("--seed", help="xáo thứ tự ca (bắt buộc ở vòng 2, DEV-011)")
    b.add_argument("--quy-tac", type=Path, help="tệp .txt quy tắc gán nhãn DO NGƯỜI VIẾT, chép nguyên văn")
    b.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("phan-xu", help="phiếu 4 cho ADJ01")
    c.add_argument("--so-ma", type=Path, required=True)
    c.add_argument("--ca", type=Path, required=True)
    c.add_argument("--nhan", type=Path, help="thư mục có annotations.csv + plausibility.csv vòng 1")
    c.add_argument("--out", type=Path, required=True)
    d = sub.add_parser("doc", help="đọc phiếu đã điền ra CSV đúng schema pilot")
    d.add_argument("--out", type=Path, required=True)
    d.add_argument("phieu", nargs="+", type=Path)
    x = ap.parse_args(argv)
    if x.lenh == "mau":
        mau(x.out, x.so_ca, x.tien_to)
    elif x.lenh == "gan-nhan":
        if x.vong == 2 and (not x.danh_sach or x.seed is None):
            raise SystemExit("Vòng 2 cần --danh-sach (từ select_retest.py) và --seed (DEV-011).")
        print(f"ghi {gan_nhan(x.so_ma, x.ca, x.bac_si, x.vong, x.out, x.seed, x.danh_sach, x.quy_tac)}")
    elif x.lenh == "phan-xu":
        print(f"ghi {phan_xu(x.so_ma, x.ca, x.nhan, x.out)}")
    else:
        doc_phieu(x.phieu, x.out)


if __name__ == "__main__":
    sys.exit(main())
