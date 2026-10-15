"""Ra doc lap bao cao WP3B v1.4 (Tri Tam, 14/10/2026): tinh lai tu raw.

Khong import script cua Tri Tam. Doc simulation_v2_runs.csv cua hai khoi, tinh mean/MCSE
(ddof=1, /sqrt(200)), hieu ghep cap theo seed, phan tram tuong doi + MCSE delta method,
roi so voi tung so trong bang cua bao cao. Chay: python <tep> <goc repo>
"""
import csv, re, sys, json
from pathlib import Path
import numpy as np

ROOT = Path(sys.argv[1])
OLD = ROOT / "results/wp3b_confirmatory_20260911"
NEW = ROOT / "results/wp3b_dev018_supplementary_20260929"
REPORT = ROOT / "BaoCao/TriTam/file_nop/20261014_WP3B_BASELINE_REPORT_v1.4.md"
METRICS = {"Size": "average_set_size", "Precision": "set_precision",
           "IC": "intersection_coverage", "MM": "missed_expert_mass"}
FAM = {"APS": ("aps_dual", "aps_rand_dual"), "RAPS": ("raps_dual", "raps_rand_dual")}


def load(path, method):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["method"] == method]
    by_seed = {int(r["seed"]): r for r in rows}
    assert len(by_seed) == len(rows) == 200, (path, method, len(rows))
    assert sorted(by_seed) == list(range(200)), (path, method)
    return by_seed


cells = sorted(p.name for p in NEW.iterdir() if p.is_dir() and "__" in p.name)
assert len(cells) == 12, cells
calc = {}   # (cell, fam) -> dict
extra = []
for cell in cells:
    hier, scen = cell.split("__", 1)
    for fam, (m_old, m_new) in FAM.items():
        a = load(OLD / cell / "simulation_v2_runs.csv", m_old)
        b = load(NEW / cell / "simulation_v2_runs.csv", m_new)
        old_rand = load(OLD / cell / "simulation_v2_runs.csv", m_new)
        for s in range(200):
            for r in (a[s], b[s]):
                assert r["hierarchy"] == hier and r["scenario"] == scen, (cell, s)
        d = {}
        for lab, col in METRICS.items():
            x = np.array([float(a[s][col]) for s in range(200)])
            y = np.array([float(b[s][col]) for s in range(200)])
            z = np.array([float(old_rand[s][col]) for s in range(200)])
            n = 200
            mcse = lambda v: v.std(ddof=1) / np.sqrt(n)
            mx, my = x.mean(), y.mean()
            diff = y - x
            cov = np.cov(x, y, ddof=1)
            var_r = (cov[1, 1] / mx**2 + my**2 * cov[0, 0] / mx**4 - 2 * my * cov[0, 1] / mx**3) / n
            d[lab] = dict(old=(mx, mcse(x)), new=(my, mcse(y)), diff=(diff.mean(), mcse(diff)),
                          pct=(100 * (my / mx - 1), 100 * np.sqrt(var_r)),
                          oldrand_vs_new=((y - z).mean(), mcse(y - z)))
        calc[(cell, fam)] = d

# --- doc bang trong bao cao ---
num = r"(-?[\d.]+)\s*±\s*([\d.]+)"
text = REPORT.read_text(encoding="utf-8")
lines = [l for l in text.splitlines() if l.startswith("| ") and "__" in l]
n_cmp = 0
worst = 0.0
bad = []
seen = {"blocks": 0, "delta": 0, "pct": 0}
for l in lines:
    cols = [c.strip() for c in l.strip("|").split("|")]
    cell, fam = cols[0], cols[1]
    d = calc[(cell, fam)]
    if cols[2] in ("Gốc", "DEV018"):
        key = "old" if cols[2] == "Gốc" else "new"
        seen["blocks"] += 1
        for lab, c in zip(METRICS, cols[3:7]):
            m, e = map(float, re.fullmatch(num, c).groups())
            for got, want, nd in ((m, d[lab][key][0], 6), (e, d[lab][key][1], 6)):
                err = abs(got - want); n_cmp += 1; worst = max(worst, err)
                if err > 0.6 * 10**-nd:
                    bad.append((cell, fam, cols[2], lab, got, want))
    elif cols[2] in METRICS.values():
        seen["pct"] += 1
        lab = {v: k for k, v in METRICS.items()}[cols[2]]
        got_p = float(cols[3].replace("%", "").replace("+", "").replace("−", "-"))
        got_e = float(cols[4])
        for got, want in ((got_p, d[lab]["pct"][0]), (got_e, d[lab]["pct"][1])):
            dec = len(cols[3].split(".")[-1].rstrip("%")) if "." in cols[3] else 0
            err = abs(got - want); n_cmp += 1
            if err > 0.6 * 10**-max(dec, 3):
                bad.append((cell, fam, "pct", lab, got, want))
    else:
        seen["delta"] += 1
        for lab, c in zip(METRICS, cols[2:6]):
            m, e = map(float, re.fullmatch(num, c.replace("−", "-").replace("+", "")).groups())
            for got, want in ((m, d[lab]["diff"][0]), (e, d[lab]["diff"][1])):
                err = abs(got - want); n_cmp += 1; worst = max(worst, err)
                if err > 6e-7:
                    bad.append((cell, fam, "delta", lab, got, want))

print("dong bang doc duoc:", seen, "so gia tri so:", n_cmp, "sai lech lon nhat (bang khoi/delta):", worst)
print("KHONG KHOP:", len(bad))
for b in bad[:20]:
    print("  ", b)

# --- cac khoang trong loi van ---
def rng(cells_, fam, lab):
    v = [calc[(c, fam)][lab]["pct"][0] for c in cells_]
    return round(min(v), 3), round(max(v), 3)
easy = [c for c in cells if c.endswith("id_moderate") or c.endswith("long_tail")]
print("APS size 4 o de:", rng(easy, "APS", "Size"), " precision:", rng(easy, "APS", "Precision"))
print("u30 id_moderate APS size:", round(calc[("unbalanced_30__id_moderate", "APS")]["Size"]["pct"][0], 3))
ovc = [c for c in cells if c.endswith("overconfident_shift")]
ood = [c for c in cells if c.endswith("ood_cross_chapter")]
print("overconf APS size:", rng(ovc, "APS", "Size"), " RAPS:", rng(ovc, "RAPS", "Size"))
print("OOD precision APS:", rng(ood, "APS", "Precision"), " RAPS:", rng(ood, "RAPS", "Precision"))
for c in ood:
    for f in FAM:
        print("  OOD", c, f, {k: round(calc[(c, f)][k]["diff"][0], 4) for k in METRICS})
print("cac o (kich ban) con lai, APS size %:",
      {c: round(calc[(c, 'APS')]['Size']['pct'][0], 1) for c in cells if c not in easy + ovc + ood})
print("cac o (kich ban) con lai, APS precision %:",
      {c: round(calc[(c, 'APS')]['Precision']['pct'][0], 1) for c in cells if c not in easy + ovc + ood})
# tac dong DEV-018 that su: rand cu (U chung) -> rand moi
shift = [(c, f, k, calc[(c, f)][k]["oldrand_vs_new"]) for (c, f) in calc for k in METRICS]
n3 = sum(1 for *_, (m, e) in shift if abs(m) > 3 * e)
print("rand cu -> rand moi: so cap (o x ho x chi so) lech > 3 MCSE:", n3, "/", len(shift))
# dau hieu so sanh 'Goc' co thuc su la phi ngau nhien
print("randomize cua comparator aps_dual/raps_dual:", sorted({r["randomize"] for c in cells
      for r in csv.DictReader(open(OLD / c / "simulation_v2_runs.csv", encoding="utf-8"))
      if r["method"] in ("aps_dual", "raps_dual")}))
easy_mm = [calc[(c, f)]["MM"]["diff"] for c in easy for f in FAM]
easy_ic = [calc[(c, f)]["IC"]["diff"] for c in easy for f in FAM]
print("4 o de x 2 ho, delta MM:", round(min(m for m, _ in easy_mm), 6), "..", round(max(m for m, _ in easy_mm), 6),
      "| MCSE lon nhat", round(max(e for _, e in easy_mm), 6))
print("4 o de x 2 ho, delta IC:", round(min(m for m, _ in easy_ic), 6), "..", round(max(m for m, _ in easy_ic), 6))
print("4 o de x 2 ho, MM % tuong doi:", round(min(calc[(c, f)]["MM"]["pct"][0] for c in easy for f in FAM), 1), "..",
      round(max(calc[(c, f)]["MM"]["pct"][0] for c in easy for f in FAM), 1))
rest = [c for c in cells if c not in easy + ovc + ood]
print("high_ambiguity/q_mismatch RAPS size %:", rng(rest, "RAPS", "Size"), " precision %:", rng(rest, "RAPS", "Precision"))
print("high_ambiguity/q_mismatch APS size %:", rng(rest, "APS", "Size"), " precision %:", rng(rest, "APS", "Precision"))
