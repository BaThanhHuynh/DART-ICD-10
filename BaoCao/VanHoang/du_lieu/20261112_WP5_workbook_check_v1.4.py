"""Kiem workbook gan nhan v1.2 - mau rong truoc khi giao, du lieu that sau khi nhan (script v1.4).

    python .../20261112_WP5_workbook_check_v1.4.py --mau  <thu muc workbook>
    python .../20261112_WP5_workbook_check_v1.4.py --du-lieu <thu muc da nhap lieu>
    python .../20261112_WP5_workbook_check_v1.4.py --tu-kiem

Luat schema KHONG duoc viet lai o day: che do --du-lieu goi
experiments/analyze_pilot.py::validate, dung bo luat ma phan phan tich dung. Cho nay
chi kiem nhung gi analyze_pilot khong kiem, vi no khong biet workbook ton tai:
cot dung ten, mau con rong, ma an danh co thuc, va quy tac primary_code cua VH-6.

Ma thoat 0 = dat, 1 = co vi pham. In moi vi pham trong mot luot.

v1.3 (16/10/2026, DEV-042): o che do --du-lieu, khi out_of_codebook_flag = true, tieu de annotations va
adjudication phai co them cot tuy chon cua tu dien (cot_tuy_chon), gia tri true/false.

v1.4 (12/11/2026, DEV-050): tach rieng hai bo dem o kiem_primary_code:
  (1) Phieu khong co ma chinh ma khong phai insufficient: nam ngoai kappa M02 (hop le theo VH-6).
  (2) Phieu ngoai so ma: duoc tinh vao kappa M02 nhu mot hang muc rieng (hop le theo DEV-042).
Khong con dem gop hai loai phieu va khong con in cau 'nam ngoai kappa M02' cho phieu ngoai so ma.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from experiments.analyze_pilot import _read, validate  # noqa: E402

WORKBOOK = HERE / "20260921_WP5_WORKBOOK_v1.2"
CAU_HINH = ROOT / "configs" / "pilot_analysis.json"
BANG = ("annotations", "plausibility", "adjudication", "debrief")


def tu_dien(thu_muc: Path) -> dict:
    return json.loads((thu_muc / "gia_tri_hop_le.json").read_text(encoding="utf-8"))


def kiem_cot(thu_muc: Path, td: dict, chi_mau: bool, bat_co: bool = False) -> list[str]:
    """Ten cot dung tu dien; o che do mau thi bon tep phai con rong.

    bat_co (out_of_codebook_flag) va khong phai mau: them cot tuy chon cua tu dien, gia tri true/false.
    """
    loi = []
    for ten in BANG:
        tep = thu_muc / f"{ten}.csv"
        if not tep.exists():
            loi.append(f"thieu {ten}.csv")
            continue
        tho = tep.read_bytes()
        if b"\r\n" in tho:
            loi.append(f"{ten}.csv: xuong dong CRLF, phai chuan hoa LF truoc khi bam hash")
        with tep.open("r", encoding="utf-8", newline="") as f:
            dong = list(csv.reader(f))
        if not dong:
            loi.append(f"{ten}.csv: rong hoan toan, thieu ca dong tieu de")
            continue
        tuy_chon = list(td["bang"][ten].get("cot_tuy_chon", {})) if bat_co and not chi_mau else []
        mong = list(td["bang"][ten]["cot"]) + tuy_chon
        if dong[0] != mong:
            loi.append(f"{ten}.csv: cot la {dong[0]}, tu dien noi {mong}")
        elif tuy_chon:
            for i, cot in enumerate(mong):
                if cot in tuy_chon:
                    xau = sorted({d[i] for d in dong[1:] if d[i] not in ("true", "false")})
                    if xau:
                        loi.append(f"{ten}.csv: cot {cot} chi nhan true/false, gap {xau}")
        if chi_mau and len(dong) > 1:
            loi.append(f"{ten}.csv: mau phai rong, dang co {len(dong) - 1} dong du lieu")
    return loi


def kiem_tep_rieng_wp5(thu_muc: Path, td: dict, chi_mau: bool) -> list[str]:
    """wp5_ngoai_so_ma.csv la TUY CHON: chi buoi thu WP5 co, pilot khong co.

    Co mat thi phai dung cot. SAP khong doc tep nay, nen no khong bao gio lam doi
    mot con so quyet dinh - xem gia_tri_hop_le.json muc bang_rieng_wp5.
    """
    ten = "wp5_ngoai_so_ma"
    tep = thu_muc / f"{ten}.csv"
    if not tep.exists():
        return []
    loi = []
    with tep.open("r", encoding="utf-8", newline="") as f:
        dong = list(csv.reader(f))
    mong = list(td["bang_rieng_wp5"][ten]["cot"])
    if not dong or dong[0] != mong:
        loi.append(f"{ten}.csv: cot la {dong[0] if dong else []}, tu dien noi {mong}")
    if chi_mau and len(dong) > 1:
        loi.append(f"{ten}.csv: mau phai rong, dang co {len(dong) - 1} dong du lieu")
    return loi


def kiem_ma_an_danh(thu_muc: Path, bang: dict) -> list[str]:
    """Moi annotator_id / adjudicator_id phai co trong ma_an_danh.csv."""
    tep = thu_muc / "ma_an_danh.csv"
    if not tep.exists():
        return ["thieu ma_an_danh.csv"]
    ma = {r["ma_an_danh"] for r in _read(tep)}
    loi = []
    for ten, cot in (("annotations", "annotator_id"), ("plausibility", "annotator_id"),
                     ("adjudication", "adjudicator_id")):
        for r in bang.get(ten, []):
            gia_tri = (r.get(cot) or "").strip()
            if gia_tri and gia_tri not in ma:
                loi.append(f"{ten}.csv: {cot} = {gia_tri!r} khong co trong ma_an_danh.csv")
    return sorted(set(loi))


def kiem_primary_code(bang: dict) -> tuple[list[str], int, int]:
    """VH-6 phuong an (a): primary_code phai nam trong tap supported, hoac de rong.

    Ghi ma chinh ngoai tap supported la VI PHAM (huong dan 9.3).
    Tach hai bo dem (v1.4):
      - dem_khong_ma_chinh: de rong ma khong phai insufficient va khong phai ngoai so ma.
        Hop le theo VH-6 nhung nam ngoai kappa M02.
      - dem_ngoai_so_ma: phieu ngoai so ma (out_of_codebook hoac co trong wp5_ngoai_so_ma).
        Hop le theo DEV-042, duoc tinh vao kappa M02 nhu mot hang muc rieng.
    """
    sup: dict[tuple[str, str, str], set[str]] = {}
    for r in bang.get("plausibility", []):
        if (r.get("class") or "").strip() == "supported":
            khoa = (r["case_id"], r["annotator_id"], str(r["round"]))
            sup.setdefault(khoa, set()).add((r.get("code") or "").strip())

    ngoai_so_ma_set: set[tuple[str, str]] = set()
    for r in bang.get("wp5_ngoai_so_ma", []):
        if str(r.get("la_ngoai_so_ma", "")).strip().lower() in ("true", "1", "yes"):
            ngoai_so_ma_set.add((r.get("case_id"), r.get("annotator_id")))

    loi = []
    dem_khong_ma_chinh = 0
    dem_ngoai_so_ma = 0

    for r in bang.get("annotations", []):
        khoa = (r["case_id"], r["annotator_id"], str(r["round"]))
        ma_chinh = (r.get("primary_code") or "").strip()
        thieu_tin = str(r.get("insufficient", "")).strip().lower() in ("true", "1", "yes")
        la_ngoai_so_ma = (str(r.get("out_of_codebook", "")).strip().lower() in ("true", "1", "yes")
                          or (r.get("case_id"), r.get("annotator_id")) in ngoai_so_ma_set)

        if ma_chinh and ma_chinh not in sup.get(khoa, set()):
            loi.append(f"annotations.csv: {khoa} primary_code = {ma_chinh!r} khong nam trong "
                       "tap supported cua chinh phieu do (huong dan 9.3)")

        if la_ngoai_so_ma:
            dem_ngoai_so_ma += 1
        elif not ma_chinh and not thieu_tin:
            dem_khong_ma_chinh += 1

    return loi, dem_khong_ma_chinh, dem_ngoai_so_ma


def chay(thu_muc: Path, chi_mau: bool) -> int:
    td = tu_dien(WORKBOOK)
    cau_hinh = json.loads(CAU_HINH.read_text("utf-8"))
    bat_co = cau_hinh.get("out_of_codebook_flag") is True
    loi = kiem_cot(thu_muc, td, chi_mau, bat_co) + kiem_tep_rieng_wp5(thu_muc, td, chi_mau)
    if not chi_mau:
        bang = {ten: _read(thu_muc / f"{ten}.csv") for ten in BANG
                if (thu_muc / f"{ten}.csv").exists()}
        if (thu_muc / "wp5_ngoai_so_ma.csv").exists():
            bang["wp5_ngoai_so_ma"] = _read(thu_muc / "wp5_ngoai_so_ma.csv")
        loi += validate(bang, cau_hinh)
        loi += kiem_ma_an_danh(WORKBOOK, bang)
        loi_pc, dem_khong_ma_chinh, dem_ngoai_so_ma = kiem_primary_code(bang)
        loi += loi_pc
        print(f"Phieu khong co ma chinh ma khong phai insufficient: {dem_khong_ma_chinh} "
              "(hop le theo VH-6, nhung nam ngoai kappa M02 - phai bao cao)")
        print(f"Phieu ngoai so ma: {dem_ngoai_so_ma} "
              "(hop le theo DEV-042, duoc tinh vao kappa M02 nhu mot hang muc rieng)")
    for dong in loi:
        print("VI PHAM:", dong)
    print(f"{'DAT' if not loi else 'KHONG DAT'} - {len(loi)} vi pham - {thu_muc}")
    return 1 if loi else 0


def tu_kiem() -> int:
    """Bo kiem nho nhat: hong luat nao thi hong o day truoc khi hong tren du lieu that."""
    assert chay(WORKBOOK, chi_mau=True) == 0, "mau v1.2 phai dat che do --mau"

    tot = {
        "annotations": [{"case_id": "TR01", "annotator_id": "D01", "round": "1",
                         "annotated_at": "2026-10-01", "primary_code": "N30",
                         "insufficient": "false", "time_spent_sec": "600", "notes": "",
                         "out_of_codebook": "false"},
                        # chi co ma conditional: khong co ma chinh, khong phai insufficient, khong phai ngoai so ma
                        {"case_id": "TR03", "annotator_id": "D01", "round": "1",
                         "annotated_at": "2026-10-01", "primary_code": "",
                         "insufficient": "false", "time_spent_sec": "420", "notes": "",
                         "out_of_codebook": "false"},
                        # ngoai so ma: khong co ma chinh, out_of_codebook = true
                        {"case_id": "TR17", "annotator_id": "D01", "round": "1",
                         "annotated_at": "2026-10-01", "primary_code": "",
                         "insufficient": "false", "time_spent_sec": "360", "notes": "",
                         "out_of_codebook": "true"}],
        "plausibility": [{"case_id": "TR01", "annotator_id": "D01", "round": "1",
                          "code": "N30", "class": "supported", "points": "100"},
                         {"case_id": "TR03", "annotator_id": "D01", "round": "1",
                          "code": "N70", "class": "conditional", "points": "0"}],
    }
    loi, dem_khong_ma_chinh, dem_ngoai_so_ma = kiem_primary_code(tot)
    assert loi == [], loi
    assert dem_khong_ma_chinh == 1, f"dem_khong_ma_chinh={dem_khong_ma_chinh}, mong doi 1"
    assert dem_ngoai_so_ma == 1, f"dem_ngoai_so_ma={dem_ngoai_so_ma}, mong doi 1"

    xau = json.loads(json.dumps(tot))
    xau["annotations"][1]["primary_code"] = "N70"  # ma conditional lam ma chinh
    loi, _, _ = kiem_primary_code(xau)
    assert len(loi) == 1 and "9.3" in loi[0], loi

    assert kiem_tep_rieng_wp5(WORKBOOK, tu_dien(WORKBOOK), chi_mau=True) == [], \
        "mau wp5_ngoai_so_ma phai dung cot va con rong"

    la = {"annotations": [dict(tot["annotations"][0], annotator_id="D99")]}
    assert kiem_ma_an_danh(WORKBOOK, la), "ma an danh la phai bi bat"

    # v1.3: cot tuy chon out_of_codebook (DEV-042)
    td = tu_dien(WORKBOOK)
    with tempfile.TemporaryDirectory() as tam:
        tam = Path(tam)
        for ten in BANG:
            cot = list(td["bang"][ten]["cot"]) + list(td["bang"][ten].get("cot_tuy_chon", {}))
            gia_tri = ["x"] * len(cot)
            gia_tri[-1] = "true" if td["bang"][ten].get("cot_tuy_chon") else "x"
            # ghi byte: write_text tren Windows doi \n thanh CRLF, ma kiem_cot bat CRLF
            (tam / f"{ten}.csv").write_bytes((",".join(cot) + "\n" + ",".join(gia_tri) + "\n").encode("utf-8"))
        assert kiem_cot(tam, td, chi_mau=False, bat_co=True) == [], "co bat: cot tuy chon phai duoc nhan"
        assert len(kiem_cot(tam, td, chi_mau=False, bat_co=False)) == 2, "co tat: cot tuy chon phai bi bat"
        p = tam / "annotations.csv"
        p.write_bytes(p.read_bytes().replace(b",true\n", b",co\n"))
        assert len(kiem_cot(tam, td, chi_mau=False, bat_co=True)) == 1, "gia tri khac true/false phai bi bat"

    print("TU KIEM DAT - 10 bai (v1.4 tach hai bo dem: khong ma chinh vs ngoai so ma)")
    return 0


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--mau", type=Path, help="Thu muc workbook mau, bon tep phai con rong")
    g.add_argument("--du-lieu", type=Path, help="Thu muc da nhap lieu")
    g.add_argument("--tu-kiem", action="store_true", help="Chay bo kiem cua chinh script nay")
    a = p.parse_args()
    if a.tu_kiem:
        raise SystemExit(tu_kiem())
    raise SystemExit(chay(a.mau or a.du_lieu, chi_mau=a.mau is not None))


if __name__ == "__main__":
    main()
