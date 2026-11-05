"""Nghiem thu doc lap bao cao WP3B v1.5 (Tri Tam, 19/10/2026): tinh lai MOI so tu raw.

Khong import / chay script cua Tri Tam. Chay tu goc repo:
  PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/BaThanh/du_lieu/20261105_WP3B_nghiem_thu_v1.5.py
Dung sai: nua don vi chu so cuoi bao cao in ra. MCSE = SD mau (ddof=1) / sqrt(n).
"""
import csv, datetime, hashlib, json, re, subprocess, sys, platform
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
OLD = ROOT / "results/wp3b_confirmatory_20260911"
NEW = ROOT / "results/wp3b_dev018_supplementary_20260929"
REPORT = ROOT / "BaoCao/TriTam/file_nop/20261019_WP3B_BASELINE_REPORT_v1.5.md"
CHECK = ROOT / "BaoCao/TriTam/du_lieu/20261019_WP3B_V1_5_CHECK_v1.0.json"
NUMLOG = ROOT / "BaoCao/TriTam/du_lieu/20261014_WP3B_NUMPY_CHECK_v1.0.txt"
IMPACT = ROOT / "BaoCao/TriTam/du_lieu/20261006_WP3B_DEV018_IMPACT_v1.0.json"
METRICS = {"Size": "average_set_size", "Precision": "set_precision",
           "IC": "intersection_coverage", "MM": "missed_expert_mass"}
FAM = {"APS": ("aps_dual", "aps_rand_dual"), "RAPS": ("raps_dual", "raps_rand_dual")}
N = 200
EPS = 1e-9
tot = ok = 0
bad = []   # (vi tri, mo ta)


def chk(good, where, what):
    global tot, ok
    tot += 1
    if good:
        ok += 1
    else:
        bad.append((where, what))


print("Thoi diem:", datetime.datetime.now().astimezone().isoformat(timespec="seconds"))
print("Python:", sys.version.split()[0], "| NumPy:", np.__version__, "|", platform.platform())


def load(path, method):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["method"] == method]
    by = {int(r["seed"]): r for r in rows}
    assert len(by) == len(rows) == N and sorted(by) == list(range(N)), (path, method)
    return by


cells = sorted(p.name for p in NEW.iterdir() if p.is_dir() and "__" in p.name)
assert len(cells) == 12
calc, raw = {}, {}
for cell in cells:
    hier, scen = cell.split("__", 1)
    for fam, (mo, mn) in FAM.items():
        a = load(OLD / cell / "simulation_v2_runs.csv", mo)
        b = load(NEW / cell / "simulation_v2_runs.csv", mn)
        for s in range(N):
            for r in (a[s], b[s]):
                assert r["hierarchy"] == hier and r["scenario"] == scen
        d = {}
        for lab, col in METRICS.items():
            x = np.array([float(a[s][col]) for s in range(N)])
            y = np.array([float(b[s][col]) for s in range(N)])
            mcse = lambda v: v.std(ddof=1) / np.sqrt(N)
            mx, my = x.mean(), y.mean()
            c = np.cov(x, y, ddof=1)
            var_r = (c[1, 1] / mx**2 + my**2 * c[0, 0] / mx**4 - 2 * my * c[0, 1] / mx**3) / N
            d[lab] = dict(old=(mx, mcse(x)), new=(my, mcse(y)), diff=((y - x).mean(), mcse(y - x)),
                          pct=(100 * (my / mx - 1), 100 * np.sqrt(var_r)), x=x, y=y)
        calc[(cell, fam)] = d
        raw[(cell, fam)] = (a, b)

# ---------- 1. ba bang trong bao cao ----------
text = REPORT.read_text(encoding="utf-8")
lines = text.splitlines()
nrm = [l.replace("−", "-") for l in lines]
num = r"([+-]?[\d.]+)\s*±\s*([\d.]+)"
seen = {"khoi": 0, "delta": 0, "pct": 0}
for i, l in enumerate(nrm, 1):
    if not l.startswith("| unbalanced_"):
        continue
    cols = [c.strip() for c in l.strip("|").split("|")]
    cell, fam = cols[0], cols[1]
    d = calc[(cell, fam)]
    if cols[2] in ("Gốc", "DEV018"):
        seen["khoi"] += 1
        key = "old" if cols[2] == "Gốc" else "new"
        for lab, c in zip(METRICS, cols[3:7]):
            m, e = map(float, re.fullmatch(num, c).groups())
            for nm, got, want in (("mean", m, d[lab][key][0]), ("MCSE", e, d[lab][key][1])):
                chk(abs(got - want) <= 0.5e-6 + EPS, f"dong {i}", f"{cell} {fam} {cols[2]} {lab} {nm}: bao cao {got} vs tinh {want:.8f}")
    elif cols[2] in METRICS.values():
        seen["pct"] += 1
        lab = {v: k for k, v in METRICS.items()}[cols[2]]
        got_p, got_e = float(cols[3]), float(cols[4])
        chk(abs(got_p - d[lab]["pct"][0]) <= 0.5e-6 + EPS, f"dong {i}", f"{cell} {fam} {lab} pct: {got_p} vs {d[lab]['pct'][0]:.8f}")
        chk(abs(got_e - d[lab]["pct"][1]) <= 0.5e-6 + EPS, f"dong {i}", f"{cell} {fam} {lab} pct-MCSE: {got_e} vs {d[lab]['pct'][1]:.8f}")
    else:
        seen["delta"] += 1
        for lab, c in zip(METRICS, cols[2:6]):
            m, e = map(float, re.fullmatch(num, c).groups())
            for nm, got, want in (("diff", m, d[lab]["diff"][0]), ("MCSE", e, d[lab]["diff"][1])):
                chk(abs(got - want) <= 0.5e-6 + EPS, f"dong {i}", f"{cell} {fam} delta {lab} {nm}: {got} vs {want:.8f}")
print("Dong bang doc duoc:", seen, "(ky vong 48/24/24)")
chk(seen == {"khoi": 48, "delta": 24, "pct": 24}, "bang", f"so dong bang {seen}")
n_tables = tot
print("So muc so trong 3 bang:", n_tables)

# ---------- 2. loi van ----------
easy = [c for c in cells if c.endswith(("id_moderate", "long_tail"))]
ovc = [c for c in cells if c.endswith("overconfident_shift")]
ood = [c for c in cells if c.endswith("ood_cross_chapter")]
rest = [c for c in cells if c.endswith(("high_ambiguity", "q_mismatch"))]
P = lambda cs, fam, lab: [calc[(c, fam)][lab]["pct"][0] for c in cs]
D = lambda cs, lab: [calc[(c, f)][lab]["diff"] for c in cs for f in FAM]


def fmt(v, nd, comma=False, sign=False):
    s = f"{v:+.{nd}f}" if sign else f"{v:.{nd}f}"
    return s.replace(".", ",") if comma else s


def claim(expected, label):
    line = next((i for i, l in enumerate(nrm, 1) if expected in l), None)
    chk(line is not None, f"dong {line}" if line else "khong thay cum", f"{label}: cum '{expected}' khong co trong bao cao")
    print(("  khop  " if line else "  LECH  ") + f"[dong {line}] {expected}")


print("Khoang trong loi van:")
sz, pr = P(easy, "APS", "Size"), P(easy, "APS", "Precision")
claim(f"size thay đổi {fmt(max(sz),3,True,True)}% đến {fmt(min(sz),3,True,True)}%", "APS size 4 o de")
claim(f"precision {fmt(min(pr),3,True,True)}% đến {fmt(max(pr),3,True,True)}%", "APS precision 4 o de")
claim(f"size {fmt(calc[('unbalanced_30__id_moderate','APS')]['Size']['pct'][0],3,True,True)}", "u30 id_moderate APS size")
oa, orr = P(ovc, "APS", "Size"), P(ovc, "RAPS", "Size")
claim(f"APS {fmt(min(oa),3,True,True)}% đến {fmt(max(oa),3,True,True)}%; RAPS {fmt(min(orr),3,True,True)}% đến {fmt(max(orr),3,True,True)}%", "overconfident size §1")
mm, ic = D(easy, "MM"), D(easy, "IC")
mm_rel = [calc[(c, f)]["MM"]["pct"][0] for c in easy for f in FAM]
claim(f"MM tăng từ {fmt(min(m for m,_ in mm),6,False,True)} đến {fmt(max(m for m,_ in mm),6,False,True)}", "MM tuyet doi")
claim(f"(tương đối {fmt(min(mm_rel),1,False,True)}% đến {fmt(max(mm_rel),1,False,True)}%)", "MM tuong doi")
claim(f"IC chỉ tăng {fmt(min(m for m,_ in ic),6,False,True)} đến {fmt(max(m for m,_ in ic),6,False,True)}", "IC tuyet doi")
claim(f"MCSE của hiệu MM lớn nhất là {max(e for _,e in mm):.6f}", "MCSE MM lon nhat")
ratio = min(m / e for m, e in mm)
print(f"  min(dMM/MCSE) tren 8 cap = {ratio:.2f}")
chk(ratio > 13, "dong 17", f"'lớn hơn 13 MCSE': ti so nho nhat thuc = {ratio:.2f}")
chk(len(mm) == 8 and all(m > 0 for m, _ in mm), "dong 17", "MM tang o ca tam cap")
chk(all(m > 0 for m, _ in ic) and max(m for m, _ in ic) < min(m for m, _ in mm), "dong 17", "IC tang it hon MM")
for fam in FAM:
    s, p = P(rest, fam, "Size"), P(rest, fam, "Precision")
    claim(f"{fam} giảm size {fmt(-max(s),1)}–{fmt(-min(s),1)}% và tăng precision {fmt(min(p),1)}–{fmt(max(p),1)}%", f"{fam} high_amb/q_mismatch")
    po, so = P(ood, fam, "Precision"), P(ovc, fam, "Size")
    claim(f"{fmt(-max(po),1,True)}–{fmt(-min(po),1,True)}% ({fam})", f"{fam} OOD precision §6")
    claim(f"{fmt(min(so),1,True)}–{fmt(max(so),1,True)}% ({fam})", f"{fam} overconfident size §6")
claim(f"reduces size by {fmt(-max(sz),1)}–{fmt(-min(sz),1)}% and increases precision by {fmt(min(pr),1)}–{fmt(max(pr),1)}%", "EN APS 4 o de")
claim(f"increases by {fmt(min(m for m,_ in mm),3)}–{fmt(max(m for m,_ in mm),3)}", "EN MM")
claim(f"increases by only {fmt(min(m for m,_ in ic),3)}–{fmt(max(m for m,_ in ic),3)}", "EN IC")
chk(all(calc[(c, f)]["Precision"]["diff"][0] < 0 and calc[(c, f)]["IC"]["diff"][0] < 0 and calc[(c, f)]["MM"]["diff"][0] > 0 for c in ood for f in FAM), "dong 39", "OOD: precision giam, IC giam, MM tang o ca 4 cap")
chk(all(calc[(c, f)]["Size"]["diff"][0] > 0 for c in ovc for f in FAM), "dong 39", "overconfident: size tang o ca 4 cap")
chk(len(cells) * len(FAM) * N == 4800, "dong 9", "12 o x 2 ho x 200 seed = 4.800")
print("So muc loi van:", tot - n_tables)

# ---------- 3. (b) vecto U ----------
print("\n== (b) Vecto U ==")
gc = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True).stdout.decode("utf-8")
sim_new, sim_old, run_new = (gc("show", "e08bdbe:dart_icd_v2/simulation.py"), gc("show", "1bd2026:dart_icd_v2/simulation.py"),
                             gc("show", "e08bdbe:experiments/run_v2.py"))
chk("default_rng([method.seed, dataset_seed, stream])" in sim_new, "simulation.py@e08bdbe", "U rut theo [method.seed, dataset_seed, stream]")
chk("default_rng([method.seed, stream])" in sim_old, "simulation.py@1bd2026", "ban cu rut U khong theo dataset seed")
chk('dataset_seed=task["seed"]' in run_new and 'default_rng(task["seed"])' in run_new, "run_v2.py@e08bdbe", "truyen dataset_seed=task['seed']; du lieu sinh tu default_rng(task['seed'])")
h_sim = hashlib.sha256(sim_new.encode("utf-8")).hexdigest()
for cell in cells:
    mn = json.load(open(NEW / cell / "run_metadata.json", encoding="utf-8"))
    chk(mn.get("u_scheme") == "method_dataset_split_v1", f"{cell}/run_metadata.json", f"u_scheme={mn.get('u_scheme')}")
    chk(mn["source_sha256"]["dart_icd_v2/simulation.py"] == h_sim, f"{cell}/run_metadata.json", "hash simulation.py trong metadata khop git show e08bdbe")
    chk(mn["git_commit"].startswith("e08bdbe"), f"{cell}/run_metadata.json", "git_commit = e08bdbe")
    a, _ = raw[(cell, "APS")]
    _, b = raw[(cell, "APS")]
    chk(all(r["randomize"] == "True" and r["method_seed"] == "20260901" for r in b.values()), f"{cell}/simulation_v2_runs.csv", "randomize=True, method_seed=20260901")
    chk(all(r["randomize"] == "False" for r in a.values()), f"{cell}/simulation_v2_runs.csv (goc)", "comparator goc randomize=False")
U = np.array([np.random.default_rng([20260901, s, 1]).uniform(size=150) for s in range(N)])
Dt = np.array([np.random.default_rng(s).uniform(size=150) for s in range(N)])
cm = np.corrcoef(U)[np.triu_indices(N, 1)]
cx = np.array([np.corrcoef(U[s], Dt[s])[0, 1] for s in range(N)])
print(f"  U moi: {len({u.tobytes() for u in U})}/200 vecto khac nhau; |r| max giua cac seed {np.abs(cm).max():.3f}; "
      f"|r| max giua U va luong du lieu cung seed {np.abs(cx).max():.3f}")
chk(len({u.tobytes() for u in U}) == N, "tinh lai U", "200 vecto U khac nhau theo dataset seed")
chk(np.abs(cm).max() < 0.4 and np.abs(cx).max() < 0.4, "tinh lai U", "U khong tuong quan ro giua seed va voi luong du lieu (|r|<0.4, n=150)")

# ---------- 4. (c) seed, (d) cung input ----------
print("\n== (c)(d) Seed va input ==")
for (cell, fam), (a, b) in raw.items():
    chk(sorted(a) == sorted(b) == list(range(N)), f"{cell} {fam}", "seed 0-199 o ca hai khoi")
    same = ("hierarchy", "scenario", "n_labels", "n_test", "n_calibration", "alpha", "delta")
    chk(all(a[s][k] == b[s][k] for s in range(N) for k in same), f"{cell} {fam}", "hierarchy/scenario/n/alpha/delta cung nhau theo seed")
rs = [np.corrcoef(d["Size"]["x"], d["Size"]["y"])[0, 1] for d in calc.values()]
rsh = [np.corrcoef(d["Size"]["x"], np.roll(d["Size"]["y"], 1))[0, 1] for d in calc.values()]
print(f"  corr(size goc, size DEV018) ghep dung seed: min {min(rs):.3f}, trung vi {np.median(rs):.3f}; dich 1 seed: max |r| {np.abs(rsh).max():.3f}")
KEYS = ["hierarchies", "scenarios", "repetitions", "seed_offset", "n_calibration", "n_test", "alpha_values", "delta_values"]
SRC_DIFF = {"dart_icd_v2/simulation.py", "experiments/run_v2.py"}
for cell in cells:
    mo = json.load(open(OLD / cell / "run_metadata.json", encoding="utf-8"))
    mn = json.load(open(NEW / cell / "run_metadata.json", encoding="utf-8"))
    so, sn = mo["config_snapshot"], mn["config_snapshot"]
    chk(all(so.get(k) == sn.get(k) for k in KEYS), f"{cell}/run_metadata.json", "config_snapshot (hierarchies..delta) khop")
    chk(mo["n_test"] == mn["n_test"] and mo["n_calibration_values"] == mn["n_calibration_values"] and mo["paired_datasets"] == mn["paired_datasets"] == N, f"{cell}/run_metadata.json", "n_test/n_cal/paired_datasets khop")
    diff = {k for k in mo["source_sha256"] if mo["source_sha256"][k] != mn["source_sha256"].get(k)}
    chk(diff <= SRC_DIFF, f"{cell}/run_metadata.json", f"nguon khac nhau ngoai du kien: {diff - SRC_DIFF}")
    ms_o = {m["name"]: m for m in mo["method_specs"]}; ms_n = {m["name"]: m for m in mn["method_specs"]}
    for a_, b_ in FAM.values():
        chk(all(ms_o[a_][k] == ms_n[b_][k] for k in ["family", "calibration_mode", "gamma", "grid_size", "raps_lambda", "k_reg", "max_complexity"]), f"{cell}", f"tham so {a_} vs {b_} khop (tru randomize)")
    print(f"  {cell}: goc@{mo['git_commit'][:7]} dirty={mo['git_dirty']} hashseed={mo.get('PYTHONHASHSEED')}; "
          f"DEV018@{mn['git_commit'][:7]} dirty={mn['git_dirty']} hashseed={mn.get('PYTHONHASHSEED')}; nguon khac: {sorted(diff)}")
lf = lambda p: hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
imp = json.load(open(IMPACT, encoding="utf-8"))["input_sha256_lf"]
for k, v in imp.items():
    p = ROOT / k.replace("\\", "/")
    chk(p.exists() and lf(p) == v, k, "hash LF khop IMPACT JSON")
sup = json.load(open(NEW / "SUPPLEMENTARY_RUN.json", encoding="utf-8"))
raw_h = lambda p: hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")).hexdigest()  # ban cu dung hash CRLF
for c in sup["cells"]:  # SUPPLEMENTARY_RUN.json: hash tren byte nguyen goc
    chk(raw_h(NEW / c["cell"] / "simulation_v2_runs.csv") == c["raw_sha256"], c["cell"], "raw khop SUPPLEMENTARY_RUN.json (CRLF)")
    chk(raw_h(NEW / c["cell"] / "run_metadata.json") == c["metadata_sha256"], c["cell"], "metadata khop SUPPLEMENTARY_RUN.json (CRLF)")
print(f"  hash LF tinh lai: {len(imp)} muc IMPACT + {2*len(sup['cells'])} muc SUPPLEMENTARY_RUN.json (CRLF cu)")

# ---------- 5. tuyen bo moi truong / bien nhan §2 ----------
print("\n== Tuyen bo §2 cua bao cao ==")
m = re.search(r"Run date: (\S+).*?Python: (\S+) NumPy: (\S+)", NUMLOG.read_text(encoding="utf-8"), re.S)
print("  log NUMPY_CHECK dan o §2:", m.groups())
ln = next(i for i, l in enumerate(lines, 1) if "Ngày 19/10 chạy lại" in l)
chk(m.groups() == ("2026-10-19", "3.13.0", "2.5.3"), f"dong {ln}",
    f"bao cao ghi chay 19/10, Python 3.13.0 / NumPy 2.5.3; log duoc dan ghi ngay {m.group(1)}, Python {m.group(2)}, NumPy {m.group(3)}")
sha = hashlib.sha256(REPORT.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cj = json.load(open(CHECK, encoding="utf-8"))
chk(sha == cj["new_sha256"], "V1_5_CHECK_v1.0.json:new_sha256", f"hash bao cao hien tai {sha[:12]} vs bien nhan {cj['new_sha256'][:12]}")
chk(len(lines) == 164, "bao cao", f"so dong {len(lines)} (de bai: 164)")

print(f"\nKET QUA: {ok}/{tot} muc khop; {len(bad)} sai lech")
for w, t in bad:
    print(" -", w, "|", t)
