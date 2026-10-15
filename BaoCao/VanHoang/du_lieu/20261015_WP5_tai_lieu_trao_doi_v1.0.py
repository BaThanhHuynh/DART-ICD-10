"""Sinh tài liệu đọc trước cho buổi trao đổi sau vòng 1 (hướng dẫn v1.4 mục 7).

Gửi bác sĩ D01–D03. Chỉ dùng lời kể (BLIND), sổ mã gửi bác sĩ v1.2 và phiếu vòng 1–2 của chính ba
bác sĩ. KHÔNG đọc đáp án RESEARCHER_ONLY, KHÔNG đưa nguyên nhân đề xuất của nhóm vào tài liệu —
để bác sĩ không bị neo trước buổi trao đổi và trước lần gán lại.

Chạy (python-docx không có trong .venv, dùng môi trường tạm như các script phiếu):
    uv run --no-project --with python-docx python BaoCao/VanHoang/du_lieu/20261015_WP5_tai_lieu_trao_doi_v1.0.py
"""
import csv
from collections import defaultdict
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HERE = Path(__file__).resolve().parent
VONG1 = HERE / "20261014_WP5_VONG1_v1.0"
VONG2 = HERE / "20261014_WP5_VONG2_v1.0"
CASES = HERE / "20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv"
CODEBOOK = HERE / "20261013_WP5_SO_MA_CHO_BAC_SI_v1.2.csv"
OUT = HERE.parent / "file_nop" / "20261015_WP5_GOI_TRAO_DOI_v1.0" / "20261015_WP5_TAI_LIEU_TRAO_DOI_v1.0.docx"

# Ca đưa ra buổi trao đổi: báo cáo vòng 1 mục 3 (10 ca bất đồng giữa ba bác sĩ) + TR08 N94 vòng 2.
DEBRIEF_CASES = ["TR01", "TR02", "TR04", "TR05", "TR06", "TR08", "TR15", "TR16", "TR17", "TR18"]
# Câu hỏi 4: các mục «Cần thêm thông tin» ở mã cột «Dễ nhầm với» (báo cáo vòng 1 mục 2.2).
NEED_MORE = [("TR02", "K29"), ("TR05", "K81"), ("TR10", "K52"), ("TR14", "K27"), ("TR15", "K27"),
             ("TR17", "N20"), ("TR18", "N10")]
DOCTORS = ["D01", "D02", "D03"]
LABEL = {"supported": "Ủng hộ", "conditional": "Cần thêm", "contradicted": "Loại trừ"}


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


narrative = {r["case_id"]: r["narrative_vi"] for r in read(CASES)}
code_name = {r["current_code"]: r["current_name_vi"] for r in read(CODEBOOK)}
assert len(code_name) == 23, len(code_name)


def load_round(folder, rnd):
    marks = defaultdict(dict)       # (case, code) -> {doctor: (class, points)}
    ann = {}                        # (case, doctor) -> row
    for r in read(folder / "plausibility.csv"):
        if r["round"] == rnd:
            marks[(r["case_id"], r["code"])][r["annotator_id"]] = (r["class"], int(r["points"] or 0))
    for r in read(folder / "annotations.csv"):
        if r["round"] == rnd:
            ann[(r["case_id"], r["annotator_id"])] = r
    return marks, ann


marks1, ann1 = load_round(VONG1, "1")
marks2, ann2 = load_round(VONG2, "2")
assert all((c, d) in ann1 for c in DEBRIEF_CASES for d in DOCTORS)


def cell_text(m):
    if m is None:
        return "—"
    cls, pts = m
    return f"{LABEL[cls]} {pts}" if cls == "supported" else LABEL[cls]


def shade(cell, hex_fill):
    tc = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    tc.append(shd)


doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")


def para(text, bold=False, italic=False, size=None, color=None, align=None):
    p = doc.add_paragraph()
    run = p.add_run(text); run.bold = bold; run.italic = italic
    if size: run.font.size = Pt(size)
    if color: run.font.color.rgb = RGBColor.from_string(color)
    if align: p.alignment = align
    return p


def table(header, rows, widths=None, highlight=None):
    t = doc.add_table(rows=1, cols=len(header)); t.style = "Table Grid"
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]; c.text = ""; c.paragraphs[0].add_run(h).bold = True; shade(c, "D9E2F3")
    for k, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
            if highlight and highlight[k]:
                shade(cells[i], "FFF2CC")
    return t


para("DART-ICD — Buổi thử gán nhãn 20 ca", bold=True, size=11, color="595959")
doc.add_heading("Tài liệu đọc trước buổi trao đổi sau vòng 1", level=1)
para("Phiên bản v1.0 · 15/10/2026 · Gửi anh/chị D01, D02, D03", italic=True)
para("Cả 20 ca là ca tổng hợp do nhóm nghiên cứu soạn, không phải bệnh nhân thật. Tài liệu chỉ dùng "
     "trong buổi thử; xin anh/chị không chuyển tiếp.", italic=True, color="7F7F7F")

doc.add_heading("1. Buổi trao đổi để làm gì", level=2)
para("Cảm ơn anh/chị đã hoàn thành vòng 1. Ở 10 ca dưới đây, nhận định của ba anh/chị khác nhau ít nhất "
     "một chỗ. Buổi trao đổi không nhằm tìm ai đúng ai sai, và không chấm điểm bác sĩ. Với mỗi ca, "
     "chúng ta cùng thống nhất một nguyên nhân chính của chỗ khác nhau, chọn trong ba nhóm "
     "(hướng dẫn v1.4 mục 7):")
table(["Nguyên nhân", "Nghĩa là", "Nhóm nghiên cứu sẽ"], [
    ["Hướng dẫn chưa rõ", "Hướng dẫn hoặc phiếu nói chưa rõ, chưa đủ, hoặc dễ hiểu sai", "Sửa hướng dẫn, phiếu"],
    ["Sổ mã chưa đúng", "Sổ mã thiếu mã, gộp mã chưa hợp lý, hoặc mô tả mã chưa đúng", "Sửa sổ mã"],
    ["Khác biệt chuyên môn thật", "Đọc cùng lời kể, anh/chị thật sự nghĩ khác nhau", "Giữ nguyên — đây chính là điều dự án nghiên cứu"],
])
para("")
para("Nhãn anh/chị đã ghi ở vòng 1 được giữ nguyên, không ai sửa, kể cả khi buổi trao đổi cho thấy có chỗ "
     "nhầm. Anh/chị không cần chuẩn bị gì thêm; chỉ cần đọc lướt các ca và năm câu hỏi ở mục 4.")

doc.add_heading("2. Cách đọc bảng", level=2)
para("Mỗi ca có lời kể như trong phiếu, và một bảng: mỗi dòng là một mã có ít nhất một anh/chị ghi nhận "
     "định; mỗi cột là một anh/chị. «Ủng hộ 70» nghĩa là «Ủng hộ» với 70 điểm. «—» nghĩa là để trống. "
     "Dòng tô vàng là dòng ba anh/chị ghi khác nhau. Dòng cuối là mã chính.")

doc.add_heading("3. Mười ca có chỗ khác nhau", level=2)
diff_count = {}
for case in DEBRIEF_CASES:
    doc.add_heading(f"Ca {case}", level=3)
    para(narrative[case], italic=True)
    codes = sorted({code for (c, code) in marks1 if c == case})
    rows, hl = [], []
    for code in codes:
        m = marks1[(case, code)]
        vals = [cell_text(m.get(d)) for d in DOCTORS]
        rows.append([f"{code} — {code_name.get(code, '(ngoài sổ mã)')}"] + vals)
        hl.append(len(set(vals)) > 1)
    prim = []
    for d in DOCTORS:
        a = ann1[(case, d)]
        prim.append("Không đủ thông tin" if a["insufficient"] == "true" else (a["primary_code"] or "(không ghi)"))
    rows.append(["Mã chính"] + prim); hl.append(len(set(prim)) > 1)
    diff_count[case] = sum(hl)
    table(["Mã", "D01", "D02", "D03"], rows, highlight=hl)
    if case == "TR08":
        m2 = marks2.get(("TR08", "N94"), {}).get("D01")
        para(f"Ghi chú: ở lần gán lại ngày 14/10, D01 ghi N94 là «{cell_text(m2)}».", italic=True)
    para("")

doc.add_heading("4. Năm câu hỏi chung", level=2)
para("Câu 1 — Mã mà giới tính không gợi tới.", bold=True)
para("Hướng dẫn v1.4 mục 2: mã mà giới tính hay tuổi của người bệnh không gợi tới thì để trống, không ghi "
     "«Loại trừ». Ở vòng 1, mỗi anh/chị ghi «Loại trừ» khoảng 12 mục chỉ vì giới (N41 ở 8 ca nữ; N70, N83, "
     "N94, O00 ở ca nam TR13). Phiếu chưa nhắc luật này ở trang «Bắt đầu», còn cột «Loại trừ khi» của sổ mã "
     "lại ghi «Nam giới» / «Người bệnh là nữ». Anh/chị muốn giữ luật «để trống», hay muốn ghi «Loại trừ» "
     "cho rõ? Nếu giữ «để trống», phiếu nên nói thế nào để dễ thấy?")
para("Câu 2 — Ca TR11.", bold=True)
tr11 = "; ".join(f"{code} {', '.join(f'{d} {cell_text(marks1[("TR11", code)].get(d))}' for d in DOCTORS)}"
                 for code in ("K35", "N70"))
para(f"{narrative['TR11']}", italic=True)
para(f"Ba anh/chị ghi giống nhau: {tr11}. Lời kể còn thiếu dữ kiện gì để K35 lên «Ủng hộ»?")
para("Câu 3 — Ca TR08: «đã cắt tử cung và hai buồng trứng».", bold=True)
para("Sổ mã ghi N70 và O00 «Loại trừ» khi «đã cắt bỏ tử cung và hai phần phụ» (phần phụ gồm cả vòi trứng); N83 và N94 chỉ có điều kiện «Nam giới». "
     "Lời kể TR08 chỉ nói cắt tử cung và hai buồng trứng. Chi tiết đó đã đủ để ghi «Loại trừ» chắc chắn cho "
     "N70, N83, O00 (và N94) chưa? Nếu đủ, sổ mã nên sửa điều kiện thế nào?")
para("Câu 4 — Bảy mục «Cần thêm thông tin».", bold=True)
para("Các mã dưới đây đều nằm ở cột «Dễ nhầm với» của sổ mã. Với mỗi mục: lời kể có dữ kiện cụ thể nào "
     "làm mã đó đáng xét không, hay ghi vì mã đó dễ nhầm với mã chính?")
nm_rows = []
for case, code in NEED_MORE:
    m = marks1.get((case, code), {})
    nm_rows.append([case, f"{code} — {code_name[code]}"] + [cell_text(m.get(d)) for d in DOCTORS])
table(["Ca", "Mã", "D01", "D02", "D03"], nm_rows)
para("")
para("Câu 5 — Chia điểm giữa nguyên nhân và biến chứng (ca TR05).", bold=True)
tr05 = "; ".join(f"{d}: K85 {marks1[('TR05', 'K85')].get(d, (None, 0))[1]} / K80 "
                 f"{marks1[('TR05', 'K80')].get(d, (None, 0))[1]}" for d in DOCTORS)
para(f"Ở TR05, điểm «Ủng hộ» chia giữa K85 và K80 như sau: {tr05}. Khi một mã là nguyên nhân và mã kia là "
     "biến chứng, anh/chị muốn hướng dẫn quy định cách chia điểm thế nào?")

doc.add_heading("5. Sau buổi trao đổi", level=2)
para("Ngay sau buổi trao đổi, trong hôm nay, nhóm nghiên cứu sửa phiếu và sổ mã theo những gì buổi trao đổi "
     "thống nhất, rồi gửi mỗi anh/chị một phiếu gán lại khoảng 5–10 ca. Đó là những ca có chỗ khác nhau do "
     "hướng dẫn hoặc sổ mã; danh sách do phần mềm chọn theo luật đã chốt trước buổi trao đổi, không ai chọn "
     "tay. Khi gán lại, xin anh/chị làm độc lập, không mở lại phiếu vòng 1 và tài liệu này.")

text = "\n".join(p.text for p in doc.paragraphs) + "\n".join(
    c.text for t in doc.tables for r in t.rows for c in r.cells)
for banned in ("đáp án", "thiết kế", "RESEARCHER", "guideline_error", "taxonomy_error", "substantive",
               "Đề xuất"):
    assert banned not in text, banned
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("Đã ghi", OUT)
print("Số dòng tô vàng mỗi ca:", diff_count)
print("TR11:", tr11)
print("TR05:", tr05)
for r in nm_rows:
    print("Câu 4:", r)
