"""Minimal md -> docx cho ban huong dan thanh vien (docs/knowledge/cach_viet_huong_dan_thanh_vien.md).

Hieu: heading, bullet (ca dong xuong hang), muc danh so, bang, khoi ma, **dam**, `ma`.
Chay: uv run --offline --no-project --with python-docx python docs/knowledge/md2docx.py <in.md> <out.docx>
In `sot N` (so doan chu thuong con ** hoac backtick); N > 0 thi tra ma 1.
"""
import re
import sys
from docx import Document
from docx.shared import Pt, Cm

sys.stdout.reconfigure(encoding="utf-8")
src, out = sys.argv[1], sys.argv[2]
lines = open(src, encoding="utf-8").read().splitlines()

d = Document()
for s in d.sections:
    s.top_margin = s.bottom_margin = Cm(2)
    s.left_margin = s.right_margin = Cm(2)
d.styles["Normal"].font.name = "Times New Roman"
d.styles["Normal"].font.size = Pt(12)

TOK = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")
sot = []  # doan chu thuong con dau markdown chua dong


def runs(par, text):
    for part in TOK.split(text):
        if not part:
            continue
        tok = TOK.fullmatch(part)  # chi token dong du; "**abc" thieu dau dong de lai nguyen cho kiem `sot`
        if tok and part.startswith("**"):
            par.add_run(part[2:-2].replace("`", "")).bold = True
        elif tok:
            r = par.add_run(part[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(10)
        else:
            par.add_run(part)
    if "**" in par.text or "`" in par.text:
        sot.append(par.text[:70])


i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("```"):
        i += 1
        while not lines[i].startswith("```"):
            r = d.add_paragraph().add_run(lines[i])
            r.font.name, r.font.size = "Consolas", Pt(10)
            i += 1
    elif ln.startswith("#"):
        lvl = len(ln) - len(ln.lstrip("#"))
        d.add_heading(ln.lstrip("# ").strip().replace("`", ""), level=lvl - 1 if lvl > 1 else 0)
    elif ln.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append(cells)
            i += 1
        t = d.add_table(rows=len(rows), cols=len(rows[0]))
        t.style = "Table Grid"
        for ri, row in enumerate(rows):
            for ci, txt in enumerate(row):
                p = t.cell(ri, ci).paragraphs[0]
                runs(p, f"**{txt}**" if ri == 0 and "**" not in txt else txt)
        continue
    elif re.match(r"^(\s*)(- |\d+\. )", ln):
        m = re.match(r"^(\s*)(- |\d+\. )(.*)", ln)
        text = m.group(3)
        indent = len(m.group(1)) + len(m.group(2))
        while i + 1 < len(lines) and lines[i + 1].startswith(" " * indent) and lines[i + 1].strip() \
                and not re.match(r"^\s*(- |\d+\. )", lines[i + 1]):
            i += 1
            text += " " + lines[i].strip()
        if m.group(2) == "- ":
            runs(d.add_paragraph(style="List Bullet 2" if m.group(1) else "List Bullet"), text)
        else:  # so ghi tay: Word "List Number" danh lien mach qua cac muc
            p = d.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.75 + 0.75 * bool(m.group(1)))
            p.paragraph_format.first_line_indent = Cm(-0.5)
            runs(p, f"{m.group(2)}{text}")
    elif ln.strip():
        text = ln.strip()
        while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r"^(#|\||```|\s*- |\s*\d+\. )", lines[i + 1]):
            i += 1
            text += " " + lines[i].strip()
        runs(d.add_paragraph(), text)
    i += 1

d.save(out)
print("saved", out, "paragraphs", len(d.paragraphs), "tables", len(d.tables), "sot", len(sot))
for s in sot:
    print("  sot:", s)
sys.exit(1 if sot else 0)
