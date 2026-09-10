"""Why the unit of analysis decides M10 and M07, worked out rather than asserted.

Two definitions in the WP8 SAP look like implementation detail and are not:

  M10  test-retest agreement on the class label (supported / conditional).
       Is the unit "every code in the codebook" or "codes appearing in at
       least one of the two rounds"?

  M07  Spearman correlation of q_sup between rounds. Over the whole codebook
       (mostly zeros) or over the codes actually used?

Both choices change the number, and for M10 the first choice can hand a passing
score to a case where the annotator changed their mind completely. This script
computes that, so the SAP can state it as a measured fact.

Run:
    .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_unit_choice_v0.1.py
"""

from __future__ import annotations


def agreement_whole_codebook(n_codebook: int, k_per_round: int) -> float:
    """Worst case: the two rounds use completely disjoint sets of k codes.

    Unit = every code in the codebook, three classes {supported, conditional,
    absent}. The codes neither round touched agree trivially on "absent".
    """
    touched = 2 * k_per_round
    agree = n_codebook - touched
    return agree / n_codebook


def agreement_union_only(k_per_round: int) -> float:
    """Same worst case, unit = codes appearing in at least one round."""
    union = 2 * k_per_round
    return 0.0 / union if union else float("nan")


print("=" * 78)
print("[1] M10 -- doi lap hoan toan giua hai luot, diem agreement la bao nhieu?")
print("=" * 78)
print("  Kich ban: bac si doi y HOAN TOAN. Luot 2 dung k ma khac han luot 1.")
print("  Nguong G1 doi test-retest agreement tren nhan lop >= 0.80.")
print()
print(f"  {'so ma':<8}{'k moi luot':<14}{'don vi = ca so ma':>20}{'don vi = hop 2 luot':>22}")
for n_codebook in (12, 15):
    for k in (1, 2, 3):
        a_all = agreement_whole_codebook(n_codebook, k)
        a_uni = agreement_union_only(k)
        flag = "  <-- DAT 0.80 du doi y hoan toan!" if a_all >= 0.80 else ""
        print(f"  {n_codebook:<8}{k:<14}{a_all:>20.3f}{a_uni:>22.3f}{flag}")
print()
print("  Nguong k lon nhat con 'dat' khi doi y hoan toan, theo co so ma:")
for n_codebook in (12, 15, 20, 30):
    k_max = 0
    for k in range(0, n_codebook // 2 + 1):
        if agreement_whole_codebook(n_codebook, k) >= 0.80:
            k_max = k
    print(f"    so ma = {n_codebook:2d}  ->  k <= {k_max}"
          f"   (dieu kien: 2k <= 0.2 x {n_codebook} = {0.2*n_codebook:.1f})")
print()
print("  KET LUAN M10: neu don vi la 'ca so ma' thi mot ca ma bac si doi sang")
print("  MOT ma khac han van dat 0.80 o so ma 15. Do la diem cao gia tao, do")
print("  cac ma khong ai dung 'dong y' voi nhau ve trang thai absent.")
print("  -> Don vi phai la HOP CUA HAI LUOT. Chon sai la nguong G1 mat tac dung.")

print()
print("=" * 78)
print("[2] M07 -- Spearman tren vector q_sup co bao nhieu gia tri khong trung?")
print("=" * 78)
print("  q_sup la phan bo plausibility. Neu tinh tren toan bo so ma thi phan lon")
print("  toa do bang 0, tuc la TRUNG HANG hang loat.")
print()
print(f"  {'so ma':<8}{'so ma khac 0':<16}{'so toa do trung 0':>20}{'ty le trung':>14}")
for n_codebook in (12, 15):
    for k in (1, 2, 3, 4):
        ties = n_codebook - k
        print(f"  {n_codebook:<8}{k:<16}{ties:>20}{ties / n_codebook:>14.1%}")
print()
print("  Voi k = 1 thi mot luot chi co DUNG MOT gia tri khac 0: bien khong doi")
print("  gan nhu hoan toan, Spearman khong xac dinh hoac vo nghia.")
print()
print("  Neu tinh tren HOP hai luot thi do dai vector la:")
for k in (1, 2, 3):
    for overlap in (0, 1):
        length = 2 * k - overlap
        note = "khong du de tinh tuong quan" if length < 4 else ""
        print(f"    k = {k}, chong lap {overlap}  ->  do dai {length}   {note}")
print()
print("  KET LUAN M07: ca hai don vi deu co van de.")
print("    - toan bo so ma  -> trung hang chiem 70-90%, he so bi ties chi phoi")
print("    - hop hai luot   -> vector dai 2-6, qua ngan de co y nghia tung ca")
print("  -> Phai gop qua ca, khong tinh he so rieng tung ca roi lay trung binh.")
print("     Day la cau hoi Q5, khong tu quyet duoc.")
