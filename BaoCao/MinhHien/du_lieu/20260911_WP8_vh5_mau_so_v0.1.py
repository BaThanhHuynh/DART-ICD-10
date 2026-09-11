"""VH-5: how much does the OUT_OF_CODEBOOK flag, and its denominator, move G6, G4 and G1?

Question for the team lead (2026-09-11): if the protocol gains an OUT_OF_CODEBOOK
flag, does a case outside the codebook stay in N_ca ('all_cases') or leave it
('in_codebook')? This script puts numbers on the three answers -- no flag, flag
with all_cases, flag with in_codebook -- for every row that divides by N_ca.

Model, per case and independently (assumption A2 of the SAP): out of the codebook
with probability o; otherwise the case behaves like an in-codebook case, where
the rate of interest (genuinely insufficient, multi-support, substantive
disagreement) is r. Without the flag an out-of-codebook case is lumped into
INSUFFICIENT, as the WP5 draft fears; for M05 and M09 it simply sits in N_ca with
an empty A_sup, which is the same as 'all_cases'.

Exact enumeration over the binomial, and over the multinomial count of
out-of-codebook cases for 'in_codebook'. No Monte Carlo, no seed.

Run:
    .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260911_WP8_vh5_mau_so_v0.1.py
"""

from __future__ import annotations

import math

Z = 1.959963984540054
MARGIN = 0.08
N = 100


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1.0 + Z * Z / n
    centre = (p + Z * Z / (2 * n)) / d
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return centre - half, centre + half


def pmf(k: int, n: int, p: float) -> float:
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def g6_fires(k: int, n: int) -> bool:
    return n > 0 and k / n > 0.10 and wilson(k, n)[0] > 0.05


def g4_fires(k: int, n: int) -> bool:
    return n > 0 and k / n < 0.10 and wilson(k, n)[1] < 0.20


def g1a_passes(k: int, n: int) -> bool:
    return n > 0 and k / n >= 0.20 and wilson(k, n)[0] >= 0.20 - MARGIN


def p_fixed(rate: float, rule) -> float:
    """Denominator N; numerator Bin(N, rate)."""
    return sum(pmf(k, N, rate) for k in range(N + 1) if rule(k, N))


def p_in_codebook(r: float, o: float, rule) -> float:
    """Denominator N - M with M ~ Bin(N, o); numerator Bin(N - M, r)."""
    total = 0.0
    for m in range(N + 1):
        pm = pmf(m, N, o)
        if pm < 1e-15:
            continue
        n = N - m
        total += pm * sum(pmf(k, n, r) for k in range(n + 1) if rule(k, n))
    return total


def table(title: str, header: list[str], rows: list[list[str]]) -> None:
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)
    print("  " + "".join(f"{h:>19}" for h in header))
    for row in rows:
        print("  " + "".join(f"{cell:>19}" for cell in row))


def pct(x: float) -> str:
    return f"{100 * x:.1f} %"


# [1] G6 -- g = share of ALL N cases that are genuinely insufficient, the framing of
#     schema v0.2 section 6. Without the flag the out-of-codebook cases join the
#     numerator (rate g + o); with 'in_codebook' the in-codebook rate is g / (1 - o).
rows = []
for g in (0.05, 0.08):
    for o in (0.03, 0.07, 0.10):
        no_flag = p_fixed(g + o, g6_fires)
        all_cases = p_fixed(g, g6_fires)
        in_codebook = p_in_codebook(g / (1 - o), o, g6_fires)
        rows.append([f"{g:.2f}", f"{o:.2f}", pct(no_flag), pct(all_cases), pct(in_codebook)])
table("[1] G6  P(THEM TANG defer)  - g = ty le ca INSUFFICIENT that tren toan bo 100 ca",
      ["g", "o ngoai so", "khong co", "co + all_cases", "co + in_codebook"], rows)

# [2] G4 -- multi-support rate s among in-codebook cases; out-of-codebook cases have
#     A_sup empty. No flag and all_cases put them in N_ca alike.
rows = []
for s in (0.08, 0.10, 0.12, 0.15):
    o = 0.07
    rows.append([f"{s:.2f}", f"{o:.2f}", pct(p_fixed(s * (1 - o), g4_fires)),
                 pct(p_in_codebook(s, o, g4_fires))])
table("[2] G4  P(THU HEP)  - s = ty le |A_sup| > 1 trong ca thuoc so ma",
      ["s", "o ngoai so", "khong co = all", "co + in_codebook"], rows)

# [3] G1a -- substantive disagreement rate t among in-codebook cases.
rows = []
for t in (0.20, 0.23, 0.25, 0.28):
    o = 0.07
    rows.append([f"{t:.2f}", f"{o:.2f}", pct(p_fixed(t * (1 - o), g1a_passes)),
                 pct(p_in_codebook(t, o, g1a_passes))])
table("[3] G1a P(dat)  - t = ty le bat dong thuc chat trong ca thuoc so ma",
      ["t", "o ngoai so", "khong co = all", "co + in_codebook"], rows)

print()
print("Doc bang: moi o la xac suat chinh xac (liet ke), khong phai mo phong.")
print("Kiem cheo voi 20260909_WP8_POWER_OUTPUT_v0.1.txt muc [3]: dong g = 0.05, o = 0.07")
print("cot 'khong co' phai bang dong p = 0.12 o do, cot 'co + all_cases' bang dong p = 0.05.")
