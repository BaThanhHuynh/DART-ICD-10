"""Kiểm bản nháp WP4 (sổ mã) + WP5 (20 ca đào tạo) v0.2. Chạy SAU script audit.

    .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261013_WP4_WP5_verify_v0.2.py

v0.2 (13/10/2026) đọc khoá v0.2 (DEV-024): thêm loại ca `out_of_codebook`, nới hai khoảng của bảng 7.1.
Bản v0.1 vẫn kiểm khoá v0.1 như cũ.

Chỉ kiểm tính nhất quán hình thức và các ràng buộc của tài liệu hướng dẫn 31/07
(mục 6.3 trường sổ mã, bảng 7.1 phân bổ ca, 9.3 kiểm soát chất lượng). KHÔNG kiểm
đúng/sai lâm sàng — việc đó của bác sĩ.
"""
from __future__ import annotations

import collections
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEBOOK = HERE / "20260910_WP4_CODEBOOK_DRAFT_v0.1.csv"
BLIND = HERE / "20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv"
KEY = HERE / "20261013_WP5_TRAINING_CASES_KEY_RESEARCHER_ONLY_v0.2.csv"

REQUIRED = [  # mục 6.3 hướng dẫn 31/07
    "current_code", "current_name_vi", "chapter_block", "clinical_scope", "inclusion_notes",
    "conditional_notes", "contradiction_notes", "confusable_codes", "medicalgraph_coverage",
    "taxonomy_mapping",
]
QUOTA = {  # bảng 7.1 hướng dẫn 31/07, nới theo DEV-024 (khoá v0.2: TR17 -> out_of_codebook, TR20 -> has_conditional)
    "one_supported": (5, 5),
    "two_supported": (4, 5),      # bảng 7.1 đòi 5; còn 4 sau khi TR20 chuyển loại
    "has_conditional": (3, 5),    # bảng 7.1 đòi 3-4; thành 5 sau khi TR20 chuyển loại
    "has_contradicted": (2, 3),
    "insufficient": (2, 3),
    "out_of_codebook": (0, 1),    # loại mới: ca có chẩn đoán khả dĩ nằm ngoài sổ mã (TR17)
}
BLIND_COLUMNS = ["case_id", "narrative_vi", "is_synthetic", "source_type"]
LEAK = re.compile(r"\b[A-Z]\d{2}(\.\d+)?\b|supported|conditional|contradicted|A_sup|q_sup|INSUFFICIENT", re.I)
PII = re.compile(r"(\+?84|0)\d{8,10}\b|\S+@\S+\.\w+|https?://|www\.", re.I)

results: list[tuple[str, str]] = []


def record(ok: bool | None, msg: str) -> None:
    results.append(("INFO" if ok is None else ("PASS" if ok else "FAIL"), msg))


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def codes(s: str) -> list[str]:
    return [c.strip() for c in (s or "").split(";") if c.strip()]


def main() -> int:
    for p in (CODEBOOK, BLIND, KEY):
        if not p.exists():
            print(f"FAIL: thiếu {p.name} — chạy script audit trước", file=sys.stderr)
            return 2

    cb = read(CODEBOOK)
    all_codes = [r["current_code"] for r in cb]
    shortlist = [r["current_code"] for r in cb if r["shortlist_suggestion"] == "có"]

    empty = [(r["current_code"], f) for r in cb for f in REQUIRED if not r.get(f, "").strip()]
    record(not empty, f"sổ mã: {len(cb)} mã × 10 trường bắt buộc đều có nội dung" if not empty else f"sổ mã thiếu trường: {empty}")
    record(len(set(all_codes)) == len(all_codes) and all(re.fullmatch(r"[A-Z]\d{2}", c) for c in all_codes),
           "sổ mã: mã duy nhất, đúng dạng 3 ký tự")
    record(20 <= len(all_codes) <= 25, f"danh sách ứng viên: {len(all_codes)} mã (V1 đòi 20–25)")
    record(12 <= len(shortlist) <= 15, f"gợi ý shortlist: {len(shortlist)} mã (WP4 đòi 12–15)")
    chapters = sorted({c[0] for c in shortlist})
    record(2 <= len(chapters) <= 3, f"shortlist thuộc {len(chapters)} chương {chapters} (WP4 đòi 2–3)")
    outside = sorted({x for r in cb for x in codes(r["confusable_codes"])} - set(all_codes))
    record(None, f"mã dễ nhầm nằm ngoài danh sách ứng viên (cần quyết giữ/bỏ): {outside or 'không có'}")

    blind, key = read(BLIND), read(KEY)
    with BLIND.open(encoding="utf-8-sig", newline="") as f:
        header = next(csv.reader(f))
    record(header == BLIND_COLUMNS, f"bản mù chỉ có cột {BLIND_COLUMNS} — không lộ nhãn thiết kế")
    ids = [r["case_id"] for r in blind]
    record(len(ids) == 20 and len(set(ids)) == 20, f"bản mù: {len(set(ids))} ca, ID duy nhất")
    record(all(r["is_synthetic"] == "true" for r in blind), "mọi ca gắn cờ synthetic (mục 8.1)")
    leaks = [r["case_id"] for r in blind if LEAK.search(r["narrative_vi"])]
    record(not leaks, "không ca nào lộ mã ICD hoặc thuật ngữ nhãn trong lời kể" if not leaks else f"lộ nhãn ở: {leaks}")
    pii = [r["case_id"] for r in blind if PII.search(r["narrative_vi"])]
    record(not pii, "không có mẫu SĐT/email/URL trong lời kể" if not pii else f"mẫu PII ở: {pii}")

    record(sorted(ids) == sorted(r["case_id"] for r in key), "bản khoá và bản mù cùng bộ ID")
    counts = collections.Counter(r["case_type"] for r in key)
    bad_quota = {t: counts.get(t, 0) for t, (lo, hi) in QUOTA.items() if not lo <= counts.get(t, 0) <= hi}
    record(not bad_quota and set(counts) <= set(QUOTA),
           f"phân bổ loại ca đúng bảng 7.1 đã nới theo DEV-024: {dict(counts)}" if not bad_quota else f"lệch bảng 7.1 (DEV-024): {bad_quota}")

    errors = []
    for r in key:
        cid, t = r["case_id"], r["case_type"]
        sup, cond, contra = codes(r["design_A_sup"]), codes(r["design_A_cond"]), codes(r["design_contradicted"])
        insuff = r["design_insufficient"] == "true"
        used = sup + cond + contra
        if not set(used) <= set(shortlist):
            errors.append(f"{cid}: dùng mã ngoài shortlist {sorted(set(used) - set(shortlist))}")
        if len(sup) > 3:
            errors.append(f"{cid}: quá 3 mã supported")
        if set(sup) & set(cond) or set(contra) & set(sup + cond):
            errors.append(f"{cid}: một mã nằm ở hai lớp")
        if insuff != (t == "insufficient"):
            errors.append(f"{cid}: cờ insufficient không khớp loại ca")
        if insuff and (sup or cond):
            errors.append(f"{cid}: ca insufficient mà có mã supported/conditional")
        rules = {
            "one_supported": len(sup) == 1,
            "two_supported": len(sup) == 2,
            "has_conditional": len(sup) >= 1 and len(cond) >= 1,
            "has_contradicted": len(sup) >= 1 and len(contra) >= 1,
            "insufficient": not sup,
            "out_of_codebook": not sup and not insuff,
        }
        if not rules.get(t, False):
            errors.append(f"{cid}: không thoả định nghĩa loại '{t}'")
    record(not errors, "mọi ca thoả ràng buộc lớp nhãn (mục 7.1, 9.3)" if not errors else "; ".join(errors))

    by_type = lambda col: sorted({r["case_type"] for r in key if r[col] == "true"})
    neg, col = by_type("has_negation"), by_type("has_colloquial")
    n_neg = sum(r["has_negation"] == "true" for r in key)
    n_col = sum(r["has_colloquial"] == "true" for r in key)
    record(len(neg) >= 3, f"ca có phủ định: {n_neg}/20, rải trên {len(neg)} loại ca")
    record(len(col) >= 3, f"ca diễn đạt đời thường: {n_col}/20, rải trên {len(col)} loại ca")
    record(None, f"trạng thái duyệt lâm sàng: {dict(collections.Counter(r['clinical_review_status'] for r in key))}")

    for status, msg in results:
        print(f"{status}: {msg}")
    fails = sum(s == "FAIL" for s, _ in results)
    print(f"\n{len(results) - fails - sum(s == 'INFO' for s, _ in results)} PASS · {fails} FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
