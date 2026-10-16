"""Chuyển hướng dẫn gán nhãn v1.7 sang Word để gửi bác sĩ cùng phiếu v1.5 (sổ mã pilot 15 mã).

v1.2 (16/10/2026, DEV-047): đổi nguồn sang hướng dẫn v1.7, đích sang gói gửi bác sĩ v1.5, tiêu đề và dòng giới
thiệu (phiếu v1.5). Cách chuyển giữ nguyên v1.0.
v1.1 (16/10/2026, DEV-037): đổi nguồn sang hướng dẫn v1.6, đích sang gói gửi bác sĩ v1.4, dòng giới thiệu.
Cách chuyển giữ nguyên v1.0.

Chỉ lấy thân hướng dẫn (mục 1–9): bỏ phần đầu tệp (ghi chú soạn thảo, «thay đổi so với v1.5»,
nhắc DEV) và mục 10 «Còn chờ ai cái gì» — đó là ghi chú nội bộ, không phải luật cho bác sĩ.
Câu chữ mục 1–9 giữ nguyên; chỉ bỏ dấu markdown.

    uv run --no-project --with python-docx python BaoCao/VanHoang/du_lieu/20261016_WP5_huong_dan_word_v1.2.py
"""
import re
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "file_nop" / "20261016_WP5_ANNOTATION_PROTOCOL_v1.7.md"
OUT = HERE.parent / "file_nop" / "20261016_WP5_GOI_GUI_BAC_SI_v1.5" / "20261016_WP5_HUONG_DAN_GAN_NHAN_v1.7.docx"

lines = SRC.read_text(encoding="utf-8").splitlines()
start = lines.index("---") + 1
end = next(i for i, l in enumerate(lines) if l.startswith("## 10."))
body = lines[start:end]

doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
TOKEN = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")


def runs(p, text):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            p.add_run(part[2:-2]).bold = True
        elif part.startswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(10.5)
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            p.add_run(part[1:-1]).italic = True
        else:
            p.add_run(part)


doc.add_heading("Hướng dẫn gán nhãn DART-ICD — v1.7", level=0)
p = doc.add_paragraph(); r = p.add_run("Dùng với phiếu v1.5 và sổ mã pilot 15 mã, 16/10/2026. 20 ca là ca tổng hợp, "
                                       "không phải bệnh nhân thật. Xin không chuyển tiếp.")
r.italic = True; r.font.color.rgb = RGBColor.from_string("595959")

i, n_table = 0, 0
while i < len(body):
    line = body[i]
    s = line.strip()
    if not s:
        i += 1; continue
    if s.startswith("#"):
        level = len(s) - len(s.lstrip("#"))
        doc.add_heading(s.lstrip("#").strip(), level=min(level - 1, 3) or 1)
        i += 1; continue
    if s.startswith("|"):
        rows = []
        while i < len(body) and body[i].strip().startswith("|"):
            cells = [c.strip() for c in body[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                rows.append(cells)
            i += 1
        t = doc.add_table(rows=0, cols=len(rows[0])); t.style = "Table Grid"; n_table += 1
        for k, row in enumerate(rows):
            cells = t.add_row().cells
            for j, c in enumerate(row[:len(cells)]):
                cells[j].text = ""
                para = cells[j].paragraphs[0]
                runs(para, c)
                if k == 0:
                    for r in para.runs:
                        r.bold = True
        doc.add_paragraph()
        continue
    m = re.match(r"^(\s*)(-|\d+\.)\s+(.*)$", line)
    if m:
        style = "List Bullet" if m.group(2) == "-" else "List Number"
        text = m.group(3)
        i += 1
        while i < len(body) and body[i].startswith("   ") and body[i].strip() and \
                not re.match(r"^\s*(-|\d+\.)\s", body[i]):
            text += " " + body[i].strip(); i += 1
        runs(doc.add_paragraph(style=style), text)
        continue
    text = s
    i += 1
    while i < len(body) and body[i].strip() and not body[i].strip().startswith(("#", "|", "- ")) and \
            not re.match(r"^\s*\d+\.\s", body[i]):
        text += " " + body[i].strip(); i += 1
    runs(doc.add_paragraph(), text)

all_text = "\n".join(p.text for p in doc.paragraphs)
for leak in ("NHÁP", "Còn chờ ai", "Thay đổi so với"):
    assert leak not in all_text, leak
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("Đã ghi", OUT.name, "| bảng:", n_table, "| đoạn:", len(doc.paragraphs))
