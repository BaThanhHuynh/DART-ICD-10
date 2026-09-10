"""WP8 power analysis: can the locked go/no-go thresholds actually be read at n = 100?

This script computes nothing about DART-ICD's methods. It asks one question about
the *measurement plan*: for each threshold locked in
BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md, how often does the locked
reading rule of that document's section 1 return a definite answer rather than
"vung xam" (grey zone)?

The reading rule is not a hypothesis test, so classical power does not apply
directly. What is computed instead is the exact probability of each of the three
verdicts the rule can return, enumerated over the binomial distribution. No Monte
Carlo, no seeds: every number here is exact to floating point.

Nothing in this script proposes a new threshold. Thresholds belong to the team
lead and are locked.

Run:
    .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py
"""

from __future__ import annotations

import math

Z = 1.959963984540054  # two-sided 95%
MARGIN = 0.08  # section 1: lower bound may sit at most 8 pp below the threshold


def wilson(k: int, n: int, z: float = Z) -> tuple[float, float]:
    """Wilson score interval, no continuity correction."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def binom_pmf(k: int, n: int, p: float) -> float:
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


# --- the three verdicts of section 1, as a function ---------------------------


def verdict_generic(k: int, n: int, threshold: float) -> str:
    """Section 1 rule for a threshold phrased as 'rate >= threshold'.

    dat            : point estimate above threshold AND lower bound not more
                     than MARGIN below it
    khong_dat_ro   : upper bound below the threshold
    vung_xam       : anything else
    """
    lo, hi = wilson(k, n)
    point = k / n
    if point >= threshold and lo >= threshold - MARGIN:
        return "dat"
    if hi < threshold:
        return "khong_dat_ro"
    return "vung_xam"


def verdict_g4(k: int, n: int) -> str:
    """G4 carries its own rule: rate < 10% AND upper CI < 0.20 -> THU HEP."""
    lo, hi = wilson(k, n)
    if k / n < 0.10 and hi < 0.20:
        return "kich_hoat"
    if lo >= 0.10:
        return "ro_rang_khong_kich_hoat"
    return "vung_xam"


def verdict_g6(k: int, n: int) -> str:
    """G6 carries its own rule: rate > 10% AND lower CI > 0.05 -> THEM TANG defer."""
    lo, hi = wilson(k, n)
    if k / n > 0.10 and lo > 0.05:
        return "kich_hoat"
    if hi <= 0.10:
        return "ro_rang_khong_kich_hoat"
    return "vung_xam"


def verdict_probabilities(n: int, p_true: float, rule) -> dict[str, float]:
    out: dict[str, float] = {}
    for k in range(n + 1):
        out[rule(k, n)] = out.get(rule(k, n), 0.0) + binom_pmf(k, n, p_true)
    return out


def _row(label: str, probs: dict[str, float], keys: list[str]) -> str:
    cells = "".join(f"{probs.get(key, 0.0) * 100:10.1f}" for key in keys)
    return f"  {label:<14}{cells}"


def section(title: str) -> None:
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


# =============================================================================
# 1. G1 -- bat dong thuc chat >= 20%, n = 100
# =============================================================================
section("[1] G1  bat dong thuc chat >= 20%   (n = 100, quy tac chung muc 1)")
keys = ["dat", "vung_xam", "khong_dat_ro"]
print(f"  {'p that':<14}{'P(dat)':>10}{'P(xam)':>10}{'P(ko dat)':>10}")
for p in [0.10, 0.15, 0.20, 0.25, 0.28, 0.30, 0.35, 0.40]:
    print(_row(f"{p:.2f}", verdict_probabilities(100, p, lambda k, n: verdict_generic(k, n, 0.20)), keys))

for target in (0.80, 0.90):
    found = None
    for i in range(1, 900):
        p = i / 1000
        if verdict_probabilities(100, p, lambda k, n: verdict_generic(k, n, 0.20)).get("dat", 0.0) >= target:
            found = p
            break
    print(f"  -> P(dat) >= {target:.0%} bat dau tu p that = {found:.3f}")

# =============================================================================
# 2. G4 -- ty le |A_sup| > 1 duoi 10%, n = 100
# =============================================================================
section("[2] G4  ty le |A_sup| > 1 < 10% va can tren CI < 0.20   (n = 100)")
keys4 = ["kich_hoat", "vung_xam", "ro_rang_khong_kich_hoat"]
print(f"  {'p that':<14}{'P(THU HEP)':>10}{'P(xam)':>10}{'P(khong)':>10}")
for p in [0.03, 0.05, 0.08, 0.10, 0.12, 0.15, 0.20, 0.30]:
    print(_row(f"{p:.2f}", verdict_probabilities(100, p, verdict_g4), keys4))

# =============================================================================
# 3. G6 -- ty le INSUFFICIENT_INFORMATION tren 10%, n = 100
# =============================================================================
section("[3] G6  ty le INSUFFICIENT > 10% va can duoi CI > 0.05   (n = 100)")
print(f"  {'p that':<14}{'P(defer)':>10}{'P(xam)':>10}{'P(khong)':>10}")
for p in [0.03, 0.05, 0.08, 0.10, 0.12, 0.15, 0.20, 0.30]:
    print(_row(f"{p:.2f}", verdict_probabilities(100, p, verdict_g6), keys4))

# =============================================================================
# 4. G3 -- mau so KHONG phai 100, ma la so ca bat dong
# =============================================================================
section("[4] G3  >= 50% ca bat dong do loi guideline/taxonomy")
print("  Mau so cua G3 la SO CA BAT DONG, khong phai 100 ca.")
print("  Neu ty le bat dong dung bang nguong G1 (20%) thi mau so ~ 20 ca.")
print()
print(f"  {'n bat dong':<14}{'P(dat)':>10}{'P(xam)':>10}{'P(ko dat)':>10}   (p that = 0.65)")
for nd in [10, 20, 30, 40, 50, 100]:
    probs = verdict_probabilities(nd, 0.65, lambda k, n: verdict_generic(k, n, 0.50))
    print(_row(f"{nd}", probs, keys))
print()
print("  Do rong CI Wilson 95% khi quan sat dung 50%:")
for nd in [10, 20, 30, 40, 50, 100]:
    lo, hi = wilson(nd // 2, nd)
    print(f"    n = {nd:3d}  ->  [{lo:.3f}, {hi:.3f}]   rong {100*(hi-lo):5.1f} diem phan tram")

# =============================================================================
# 5. G5 / G1 -- phan vi cua JS divergence tren 20 ca test-retest
# =============================================================================
section("[5] G5 + G1  phan vi JS divergence tren n = 20 ca test-retest")
print("  Chuyen bai toan phan vi thanh bai toan ty le (khong can gia dinh phan phoi):")
print("    'phan vi 90 <= 0.25'  <=>  'ty le ca co JS > 0.25  <=  10%'")
print("    'trung vi    <= 0.10'  <=>  'ty le ca co JS > 0.10  <=  50%'")
print()
print("  Do rong CI Wilson 95% cho ty le duoi, tai n = 20:")
for k in range(0, 7):
    lo, hi = wilson(k, 20)
    print(f"    quan sat {k}/20 = {k/20:.2f}  ->  [{lo:.3f}, {hi:.3f}]   rong {100*(hi-lo):5.1f} pp")
print()
print("  Ky vong quan sat khi ty le duoi that = 0.10 la 2/20.")
lo, hi = wilson(2, 20)
print(f"    CI cua 2/20 = [{lo:.3f}, {hi:.3f}] -- chua ca 0.05 lan 0.25.")
print("    Nguong can phan biet la 0.10. CI nay khong phan biet duoc gi.")
print()
print("  Xac suat quan sat lon nhat trong n ca van THAP hon phan vi 90 that:")
for n in [20, 30, 50, 100]:
    print(f"    n = {n:3d}  ->  0.9^{n} = {0.9**n:.4f}")
print("    Tuc la o n = 20, hon 12% so lan chay thi ngay ca gia tri LON NHAT quan")
print("    sat duoc van nam duoi phan vi 90 that. Uoc luong lech xuong co he thong.")
print()
print("  CI phi tham so cho phan vi 90 tu thong ke thu tu:")
print("    So quan sat nam duoi phan vi 90 that la K ~ Bin(n, 0.9).")
print("    Khoang (X_(r), X_(s)] phu phan vi 90 khi r <= K < s.")
for n in [20, 50, 100]:
    best = None
    for r in range(0, n + 1):
        for s in range(r, n + 2):
            if sum(binom_pmf(k, n, 0.9) for k in range(r, s)) >= 0.95:
                if best is None or (s - r) < (best[1] - best[0]):
                    best = (r, s)
                break
    r, s = best
    lo_txt = "-vo cuc" if r == 0 else f"X_({r})"
    hi_txt = "+vo cuc" if s == n + 1 else f"X_({s})"
    print(f"    n = {n:3d}  ->  ({lo_txt}, {hi_txt}]"
          f"   = {s - r} bac thong ke thu tu tren {n}")
print()
print("  Can bao nhieu ca? Tieu chi: khi ty le duoi that = 0.20 (phan vi 90 ro rang")
print("  tren 0.25), muon CI Wilson 95% loai tru duoc 0.10 voi xac suat >= 80%.")
for n in range(20, 601, 5):
    prob = 0.0
    for k in range(n + 1):
        lo, _ = wilson(k, n)
        if lo > 0.10:
            prob += binom_pmf(k, n, 0.20)
    if prob >= 0.80:
        print(f"    -> can n >= {n} ca test-retest  (dat P = {prob:.3f})")
        break
else:
    print("    -> khong dat trong pham vi da quet (n <= 600)")
print()
print("  So sanh: trung vi (nguong ty le 0.50) tai n = 20, ty le duoi that = 0.50:")
lo, hi = wilson(10, 20)
print(f"    quan sat 10/20 -> CI [{lo:.3f}, {hi:.3f}]  rong {100*(hi-lo):.1f} pp")
print("    CI nay chua ca 0.50, tuc la o dung nguong thi ket qua la VUNG XAM.")
print("    Trung vi la phan vi duoc uoc luong tot nhat, va ngay ca no cung rong.")
print()
print("  Can bao nhieu ca cho tieu chi TRUNG VI? Tieu chi doi xung: khi ty le")
print("  duoi that = 0.35 (trung vi ro rang duoi 0.10), muon CI loai tru 0.50")
print("  voi xac suat >= 80%.")
for n in range(20, 601, 5):
    prob = 0.0
    for k in range(n + 1):
        _, hi_k = wilson(k, n)
        if hi_k < 0.50:
            prob += binom_pmf(k, n, 0.35)
    if prob >= 0.80:
        print(f"    -> can n >= {n} ca test-retest  (dat P = {prob:.3f})")
        break
else:
    print("    -> khong dat trong pham vi da quet (n <= 600)")

# =============================================================================
# 6. Do rong CI o n = 100 -- doi chieu voi cau muc 1 cua go/no-go
# =============================================================================
section("[6] Doi chieu cau '~ +/- 8 diem phan tram' cua go/no-go muc 1")
print("  Go/no-go muc 1 viet: 'Voi n = 100, ty le quanh 0,20 co CI rong khoang")
print("  +/- 8 diem phan tram.' Kiem lai:")
for p in [0.10, 0.15, 0.20, 0.25, 0.50]:
    k = round(p * 100)
    lo, hi = wilson(k, 100)
    print(f"    p = {p:.2f} (k = {k:3d}/100)  ->  [{lo:.3f}, {hi:.3f}]"
          f"   nua-rong {100*(hi-lo)/2:.1f} pp")
print()
print("  Ket luan: cau do DUNG. Nua-rong tai p = 0.20 la ~7.9 pp.")
print("  Bien 8 pp cua quy tac 'dat' khong phai con so tuy tien -- no dung bang")
print("  mot nua do rong CI tai chinh nguong G1. Nghia la quy tac 'dat' cho phep")
print("  can duoi cham day CI khi diem uoc luong dung tai nguong.")
print()

# =============================================================================
# 7. Bien 8 pp co bao gio la dieu kien rang buoc khong?
# =============================================================================
section("[7] Bien 8 pp co phai dieu kien rang buoc cua quy tac 'dat' khong?")
print("  Quy tac 'dat' co HAI dieu kien:")
print("    (a) diem uoc luong >= nguong")
print("    (b) can duoi CI >= nguong - 0.08")
print("  Kiem xem co gia tri k nao thoa (a) ma truot (b) khong.")
for n, thr in [(100, 0.20), (20, 0.50), (30, 0.50), (50, 0.50)]:
    binding = [k for k in range(n + 1)
               if k / n >= thr and wilson(k, n)[0] < thr - MARGIN]
    k_min = math.ceil(thr * n)
    lo_at_min, _ = wilson(k_min, n)
    status = f"co, tai k = {binding}" if binding else "KHONG co k nao"
    print(f"    n = {n:3d}, nguong {thr:.2f}: {status}")
    print(f"        k nho nhat thoa (a) la {k_min}; can duoi CI = {lo_at_min:.3f}"
          f"  vs  nguong - 0.08 = {thr - MARGIN:.3f}")
print()
print("  Neu (b) khong bao gio rang buoc thi quy tac 'dat' rut gon con (a).")
print("  Ma P(diem uoc luong >= nguong) khi p that DUNG BANG nguong luon xap xi")
print("  50% -- do la tinh chat cua uoc luong khong chech, khong phai loi cua")
print("  nguong. He qua: khong nguong nao tu xac nhan duoc chinh no.")
