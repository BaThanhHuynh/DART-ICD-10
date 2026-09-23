"""Hợp nhất hai bảng WP4 song song thành một sổ mã có đủ 10 trường bắt buộc.

Vì sao phải hợp nhất. Từ 16/09 tồn tại hai bảng cho cùng 23 mã ứng viên:

- `20260910_WP4_CODEBOOK_DRAFT_v0.1.csv` — đủ 10 trường mục 3.6 yêu cầu
  (`clinical_scope`, `inclusion_notes`, `conditional_notes`, `contradiction_notes`,
  `confusable_codes`, `taxonomy_mapping` …) nhưng không có số liệu audit và
  không có cột cho hội đồng điền.
- `20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv` — có số liệu audit MedicalGraph, số ca
  bác sĩ, bất đồng, và hai cột `committee_decision` / `committee_notes`, nhưng
  **không có một trường lâm sàng nào**.

Hội đồng được đề nghị chọn 12–15 mã trên bảng thứ hai, tức là chọn mà không đọc
được phạm vi lâm sàng, tiêu chí gộp/loại hay mã dễ lẫn. Script này nối hai bảng
theo `current_code` để hội đồng quyết trên một bảng duy nhất.

Script **không sinh nội dung mới**. Mọi ô đều sao y một trong hai bảng gốc; hai
cột hội đồng để trống. Chỗ nào hai bảng ghi khác nhau thì dừng và in ra, vì đó
là dữ kiện mâu thuẫn phải để Văn Hoàng xử lý, không phải để script chọn hộ.

    .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260923_WP4_hop_nhat_so_ma_v0.3.py

Ghi UTF-8, xuống dòng LF, không BOM — giống hai bảng gốc, vì `MANIFEST.csv` băm
byte thô (DEV-007).
"""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRAFT = HERE / "20260910_WP4_CODEBOOK_DRAFT_v0.1.csv"
SHORTLIST = HERE / "20260916_WP4_SO_MA_UNG_VIEN_v0.2.csv"
OUT = HERE / "20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv"

# Mười trường bắt buộc của mục 3.6 (V3), giữ đúng thứ tự tài liệu nêu, rồi tới
# số liệu audit, rồi hai cột hội đồng, cuối cùng là trạng thái rà soát.
BAT_BUOC = ["current_code", "current_name_vi", "chapter_block", "clinical_scope",
            "inclusion_notes", "conditional_notes", "contradiction_notes",
            "confusable_codes", "medicalgraph_coverage", "taxonomy_mapping"]
AUDIT = ["cluster", "coverage_level", "kg_entities_after_remap", "kg_entities_in_neo4j",
         "doctor_cases_total", "doctor_disagree_cases", "medicalgraph_gaps",
         "selection_rationale"]
CUOI = ["shortlist_suggestion", "committee_decision", "committee_notes", "review_status"]

# Cặp cột hai bảng cùng mô tả một dữ kiện: phải khớp, lệch là mâu thuẫn.
DOI_CHIEU = [("current_name_vi", "name_vi_4469"),
             ("chapter_block", "chapter_block"),
             ("shortlist_suggestion", "shortlist_suggestion_WP4")]


def doc(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    draft = {r["current_code"]: r for r in doc(DRAFT)}
    short = {r["current_code"]: r for r in doc(SHORTLIST)}

    assert len(draft) == len(doc(DRAFT)), "DRAFT co ma trung"
    assert len(short) == len(doc(SHORTLIST)), "SHORTLIST co ma trung"
    if set(draft) != set(short):
        sys.exit(f"DUNG: hai bang khong cung tap ma. Chi o DRAFT: "
                 f"{sorted(set(draft) - set(short))} | chi o SHORTLIST: "
                 f"{sorted(set(short) - set(draft))}")

    lech = [f"  {code} · {a}: DRAFT {draft[code][a]!r} != SHORTLIST {short[code][b]!r}"
            for code in draft for a, b in DOI_CHIEU
            if draft[code][a].strip() != short[code][b].strip()]
    if lech:
        sys.exit("DUNG: hai bang ghi khac nhau o nhung dong sau — Van Hoang phai "
                 "chot, script khong chon ho:\n" + "\n".join(lech))

    cot = BAT_BUOC + AUDIT + CUOI
    buf = io.StringIO(newline="")
    ghi = csv.DictWriter(buf, fieldnames=cot, lineterminator="\n")
    ghi.writeheader()
    for code in sorted(draft):
        hang = {c: draft[code][c] for c in BAT_BUOC}
        hang.update({c: short[code][c] for c in AUDIT})
        hang["shortlist_suggestion"] = draft[code]["shortlist_suggestion"]
        hang["committee_decision"] = short[code]["committee_decision"]
        hang["committee_notes"] = short[code]["committee_notes"]
        hang["review_status"] = draft[code]["review_status"]
        ghi.writerow(hang)

    OUT.write_bytes(buf.getvalue().encode("utf-8"))

    # Kiểm lại trên tệp vừa ghi, không tin biến trong bộ nhớ.
    lai = doc(OUT)
    assert len(lai) == len(draft) == 23, f"ghi ra {len(lai)} dong, cho doi 23"
    assert list(lai[0]) == cot, "thu tu cot sai"
    trong = [c for c in ("committee_decision", "committee_notes")
             if any(r[c].strip() for r in lai)]
    assert not trong, f"cot danh cho hoi dong da bi dien san: {trong}"
    for c in BAT_BUOC:
        thieu = [r["current_code"] for r in lai if not r[c].strip()]
        assert not thieu, f"truong bat buoc {c} con trong o: {thieu}"
    raw = OUT.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "co BOM"
    assert b"\r\n" not in raw, "co CRLF"

    print(f"DAT - da ghi {OUT.name}: {len(lai)} dong, {len(cot)} cot, {len(raw)} byte")
    print(f"  10 truong bat buoc: dien du 23/23 moi truong")
    print(f"  committee_decision / committee_notes: trong ca 23 dong, cho hoi dong")
    print(f"  doi chieu khop: {', '.join(a for a, _ in DOI_CHIEU)}")


if __name__ == "__main__":
    main()
