"""Chọn ca gán lại sau buổi trao đổi (hướng dẫn v1.4 mục 7: «gán lại 5–10 ca khó để xác nhận lỗi đã giảm»).

Luật chốt 15/10/2026, TRƯỚC buổi trao đổi: lấy mọi ca mà `debrief.csv` ghi nguyên nhân chính là
`guideline_error` hoặc `taxonomy_error` — tức lỗi do tài liệu, thứ mà bản sửa nhắm tới. Ca
`substantive_clinical_disagreement` không lấy: tài liệu không sửa được nó. Thứ tự xáo bằng seed
`retest_selection_seed` của `configs/pilot_analysis.json`. Không tham số nào trên dòng lệnh đổi được
ca nào ra; script không ghi đè danh sách đã có.

    .venv/Scripts/python.exe <tệp này> --debrief <thư mục DEBRIEF>/debrief.csv --ra <danh_sach.json>
"""
import argparse
import csv
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LOI_TAI_LIEU = ("guideline_error", "taxonomy_error")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--debrief", type=Path, required=True)
    ap.add_argument("--ra", type=Path, required=True)
    a = ap.parse_args()
    if a.ra.exists():
        sys.exit(f"{a.ra} da co - khong ghi de (sinh lai thi xoa tay va ghi ly do)")
    with open(a.debrief, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len({r["case_id"] for r in rows}) != len(rows):
        sys.exit("debrief.csv trung case_id - chay workbook_check truoc")
    seed = json.loads((ROOT / "configs" / "pilot_analysis.json").read_text(encoding="utf-8"))["retest_selection_seed"]
    ids = sorted(r["case_id"] for r in rows if r["cause"] in LOI_TAI_LIEU)
    random.Random(seed).shuffle(ids)
    out = {
        "artifact": "WP5 danh sach gan lai sau buoi trao doi - huong dan v1.4 muc 7",
        "rule": "cause in (guideline_error, taxonomy_error), xao bang seed",
        "seed": seed,
        "n_debrief": len(rows),
        "n_selected": len(ids),
        "debrief_sha256": sha(a.debrief),
        "cases": ids,
        "cases_sha256": hashlib.sha256("\n".join(ids).encode("utf-8")).hexdigest(),
        "cases_sha256_of": "UTF-8 cua cac case_id noi bang xuong dong, dung thu tu chon",
    }
    if not 5 <= len(ids) <= 10:
        out["finding"] = f"{len(ids)} ca, ngoai khoang 5-10 cua huong dan muc 7 - phai bao cao, khong them bot tay"
    a.ra.parent.mkdir(parents=True, exist_ok=True)
    a.ra.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(ids)} ca: {', '.join(ids)}" + (f"  -- {out['finding']}" if "finding" in out else ""))


if __name__ == "__main__":
    main()
