"""Dựng registry con cho vòng đọc mù B1 (WP2) — bản nháp v0.1, chờ Bá Thành duyệt.

Đầu vào (chỉ đọc): registry v2.2 của Trí Tâm + phiếu 30 bài đọc mù 13/10 của Minh Hiền.
Đầu ra: CSV giữ nguyên mọi cột registry, dùng làm --registry cho reader_form tao/kiem/khoa.
Gồm: 30 bài cũ (ánh xạ theo tiêu đề chuẩn hoá) + 20 bài mới rút bằng seed cố định.
Loại khỏi phần rút: legacy_seed, screening_eligible != true, bản ghi phụ của nhóm trùng.

Chạy:
  uv run --offline --no-project --with openpyxl python \
    BaoCao/BaThanh/du_lieu/20261125_WP2_tao_B1_registry_v0.1.py <output.csv>
"""
import csv
import random
import re
import sys

import openpyxl

REGISTRY = "BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv"
PHIEU_30 = "BaoCao/MinhHien/du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx"
SEED = 20261125
SO_BAI_MOI = 20


def chuan(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def la_ban_ghi_chinh(r):
    # Nhóm trùng đặt tên theo bản ghi chính: dup-WP2-589 → WP2-589.
    g = r["duplicate_group"]
    return not g or g == "dup-" + r["record_id"]


def main(out):
    with open(REGISTRY, encoding="utf-8-sig", newline="") as f:
        doc = csv.DictReader(f)
        cot = doc.fieldnames
        reg = list(doc)
    hop_le = [r for r in reg if r["screening_eligible"] == "true"
              and r["source_database"] != "legacy_seed" and la_ban_ghi_chinh(r)]
    theo_ten = {}
    for r in hop_le:
        theo_ten.setdefault(chuan(r["title"]), []).append(r)

    ws = openpyxl.load_workbook(PHIEU_30, read_only=True).worksheets[0]
    ten_30 = [row[1] for row in list(ws.iter_rows(values_only=True))[1:] if row[1]]
    cu = []
    for t in ten_30:
        khop = theo_ten.get(chuan(t), [])
        if len(khop) != 1:
            sys.exit(f"LOI: '{t[:60]}' khop {len(khop)} ban ghi")
        cu.append(khop[0])

    id_cu = {r["record_id"] for r in cu}
    con_lai = sorted((r for r in hop_le if r["record_id"] not in id_cu),
                     key=lambda r: r["record_id"])
    moi = random.Random(SEED).sample(con_lai, SO_BAI_MOI)

    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot)
        w.writeheader()
        w.writerows(cu + moi)
    print(f"cu {len(cu)} | moi {len(moi)} | tong {len(cu) + len(moi)} | "
          f"kho rut {len(con_lai)} | seed {SEED}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
