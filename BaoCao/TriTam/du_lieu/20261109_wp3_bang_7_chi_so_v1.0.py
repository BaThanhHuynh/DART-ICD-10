"""7.4: reproduce the published paired-table projection; never rerun a simulation."""
import argparse
import csv
import io
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "results/confirmatory"
OUT = HERE / "20261109_WP3_HNCS_7_CHI_SO_v1.0.csv"
FIELDS = "comparison hierarchy scenario metric baseline_mean mean_difference mcse relative_change_pct verdict".split()
COMPS = ["hncs_minus_flat", "hncs_minus_crsvp_r3"]
TREES = ["unbalanced_30", "unbalanced_40"]
SCENARIOS = "id_moderate long_tail high_ambiguity q_mismatch overconfident_shift ood_cross_chapter".split()
METRICS = "average_set_size average_tree_complexity extraneous_burden set_precision intersection_coverage missed_expert_mass whole_label_rate".split()


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table():
    rows = [r for r in read(SOURCE / "paired_comparisons.csv") if r["comparison"] in COMPS]
    key = lambda r: tuple(r[k] for k in FIELDS[:4])
    lookup = {key(r): r for r in rows}
    require(len(rows) == len(lookup) == 168 and set(lookup) == set(product(COMPS, TREES, SCENARIOS, METRICS)), "Incomplete or duplicate grid")
    require(all(r["n_paired"] == "200" for r in rows), "Pair count mismatch")
    expected = [(10, 46, 28, 0), (21, 40, 17, 6)]
    for comp, want in zip(COMPS, expected):
        counts = Counter(r["verdict"] for r in rows if r["comparison"] == comp)
        require(tuple(counts[v] for v in ("better","indistinguishable","negligible","worse")) == want, comp)
    for tree, mm, mcse, pct, ic in zip(TREES, ["0.081718","0.078754"], ["0.002187","0.001985"], ["97.2445","92.7132"], ["-0.004617","-0.005433"]):
        row = lookup[COMPS[1],tree,"q_mismatch","missed_expert_mass"]
        require([row[k] for k in ["mean_difference","mcse","relative_change_pct"]] == [mm,mcse,pct], tree)
        require(lookup[COMPS[1],tree,"q_mismatch","intersection_coverage"]["mean_difference"] == ic, tree)
    d = read(SOURCE / "decision_table.csv")
    require(Counter(r["hncs_vs_flat"] for r in d) == {"beneficial":2,"neutral":10} and {r["hierarchy"] for r in d if r["hncs_vs_flat"]=="beneficial" and r["scenario"]=="q_mismatch"} == set(TREES), "Flat policy changed")
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, FIELDS, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the saved file without writing")
    args = parser.parse_args()
    payload = table()
    if args.check:
        require(OUT.read_bytes().replace(b"\r\n", b"\n") == payload, "Saved CSV differs from source projection")
    else:
        with OUT.open("xb") as f:
            f.write(payload)
    print("PASS: 168 paired rows; 0 worse vs flat, 6 vs CRSVP-3")
