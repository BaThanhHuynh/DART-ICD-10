"""Them cot out_of_codebook (annotations) va out_of_codebook_final (adjudication) theo DEV-042.
Gia tri out_of_codebook lay tu cot la_ngoai_so_ma cua wp5_ngoai_so_ma.csv cung thu muc
(cung nguon cau 2 cua phieu). Ghi xuong dong LF.
Dung: python <tep nay> <thu muc ra> <thu muc vao 1> [<thu muc vao 2> ...]
Nhieu thu muc vao thi gop noi tiep theo dung thu tu."""
import csv
import sys
from pathlib import Path

ra, vao = Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]]
ra.mkdir(parents=True)  # da co thu muc thi dung, khong ghi de
TEP = ["annotations", "plausibility", "debrief", "adjudication", "wp5_ngoai_so_ma"]

def doc(p):
    with open(p, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)

for ten in TEP:
    cot, dong = None, []
    for d in vao:
        c, rows = doc(d / f"{ten}.csv")
        if ten == "annotations" and "out_of_codebook" not in c:
            ngoai = {(x["case_id"], x["annotator_id"]): x["la_ngoai_so_ma"]
                     for x in doc(d / "wp5_ngoai_so_ma.csv")[1]}
            c = c + ["out_of_codebook"]
            for x in rows:
                x["out_of_codebook"] = ngoai[(x["case_id"], x["annotator_id"])]
        if ten == "adjudication" and "out_of_codebook_final" not in c:
            c = c + ["out_of_codebook_final"]
        if cot is None:
            cot = c
        elif c != cot:
            sys.exit(f"{d / ten}.csv: cot khac voi thu muc truoc")
        dong += rows
    with open(ra / f"{ten}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cot, lineterminator="\n")
        w.writeheader()
        w.writerows(dong)
    print(ten, len(dong), "dong")
