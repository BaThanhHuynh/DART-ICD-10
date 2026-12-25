"""WP2 agreement between the two blind readers, version 1.0 (GVHD 2026-11-05 section 3.3; DEV-049).

Two commands:

  kappa       read two LOCKED reader forms (format of 20261108_WP2_reader_form_v1.0.py) and
              report, on one scope, the 3x3 confusion matrix, raw agreement and Cohen's kappa
              with a 95% paired bootstrap CI, the denominator stated.
                --pham-vi chinh     every eligible record of the registry minus the training set
                --pham-vi tap-huan  the training set only (B1) -- a separate number, never pooled
  tai-lap-cu  recompute the 2026-10-19 report (BaoCao/TriTam/.../20261019_WP2_KAPPA_REPORT_v1.0.json)
              from its own pairs and check kappa, agreement and both CIs. The old report stays
              unchanged as history; this only proves the method here is the same.

Rules kept on purpose:
  * before adjudication: only forms whose SHA-256 is in the lock log are read;
  * 'uncertain' is a third label -- never merged into exclude, never dropped;
  * no sampling: a record in scope without a label from BOTH readers stops the run;
  * kappa is undefined when p_e = 1: reported as such, never set to 0; bootstrap
    replicates with p_e = 1 are counted and left out of the kappa quantiles only.
The bootstrap (seed and resample count fixed below, before any real data exists) resamples
whole records with both labels together: numpy PCG64, percentile 2.5/97.5, quantile 'linear'
-- the procedure of the 2026-10-19 report, so the two are comparable.

Needs openpyxl and numpy: run with the system Python (the repo .venv has no openpyxl).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("reader_form", HERE / "20261108_WP2_reader_form_v1.0.py")
rf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rf)

LABELS = ("include", "exclude", "uncertain")
SEED = 20261108
RESAMPLES = 100_000
OLD_LABELS = {"giữ": "include", "loại": "exclude", "chưa chắc": "uncertain"}


class KappaError(Exception):
    pass


# --- arithmetic ----------------------------------------------------------------

def confusion(pairs: list[tuple[str, str]]) -> list[list[int]]:
    """Rows = reader A, columns = reader B, both in LABELS order."""
    m = [[0] * 3 for _ in LABELS]
    for a, b in pairs:
        m[LABELS.index(a)][LABELS.index(b)] += 1
    return m


def cohen(m: list[list[int]]) -> dict:
    n = sum(map(sum, m))
    if n == 0:
        raise KappaError("mau so = 0: khong co cap nhan nao trong pham vi")
    rows = [sum(r) for r in m]
    cols = [sum(m[i][j] for i in range(3)) for j in range(3)]
    po = Fraction(sum(m[i][i] for i in range(3)), n)
    pe = Fraction(sum(r * c for r, c in zip(rows, cols)), n * n)
    kappa = None if pe == 1 else (po - pe) / (1 - pe)
    return {"n": n, "row_totals": rows, "column_totals": cols, "observed_agreement": po,
            "chance_agreement": pe, "kappa": kappa}


def bootstrap(pairs: list[tuple[str, str]], resamples: int, seed: int) -> dict:
    """Paired record bootstrap, vectorised; identical procedure to the 2026-10-19 report."""
    codes = np.array([[LABELS.index(a), LABELS.index(b)] for a, b in pairs])
    n = len(codes)
    rng = np.random.Generator(np.random.PCG64(seed))
    sample = codes[rng.integers(0, n, size=(resamples, n))]           # (B, n, 2)
    a, b = sample[..., 0], sample[..., 1]
    po = (a == b).mean(axis=1)
    pa = np.stack([(a == k).mean(axis=1) for k in range(3)], axis=1)
    pb = np.stack([(b == k).mean(axis=1) for k in range(3)], axis=1)
    pe = (pa * pb).sum(axis=1)
    defined = ~np.isclose(pe, 1.0, rtol=0, atol=1e-12)
    kappa = (po[defined] - pe[defined]) / (1 - pe[defined])
    q = [.025, .975]
    return {"method": "paired record bootstrap; percentile 2.5% / 97.5%; numpy quantile linear",
            "resamples": resamples, "seed": seed, "generator": "numpy.random.PCG64",
            "undefined_kappa_replicates": int((~defined).sum()),
            "observed_agreement_ci95": np.quantile(po, q, method="linear").tolist(),
            "kappa_ci95": (np.quantile(kappa, q, method="linear").tolist() if kappa.size else None)}


def summarise(pairs: list[tuple[str, str]], resamples: int, seed: int) -> dict:
    m = confusion(pairs)
    c = cohen(m)
    return {"denominator_n": c["n"], "labels": list(LABELS), "confusion_matrix": m,
            "row_totals": c["row_totals"], "column_totals": c["column_totals"],
            "observed_agreement": float(c["observed_agreement"]),
            "observed_agreement_exact": str(c["observed_agreement"]),
            "chance_agreement": float(c["chance_agreement"]),
            "kappa": None if c["kappa"] is None else float(c["kappa"]),
            "kappa_exact": None if c["kappa"] is None else str(c["kappa"]),
            "kappa_undefined_reason": "p_e = 1" if c["kappa"] is None else None,
            "ci95": bootstrap(pairs, resamples, seed)}


# --- reading locked forms ------------------------------------------------------

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_form(form: Path, log: Path) -> tuple[str, dict[str, tuple[str, bool]]]:
    """(reader_id, record_id -> (decision, prior_exposure)) of a form found in the lock log."""
    digest = sha256(form)
    with log.open(encoding="utf-8", newline="") as f:
        if not any(e["file"] == form.name and e["sha256"] == digest for e in csv.DictReader(f)):
            raise KappaError(f"{form.name}: SHA-256 khong co trong nhat ky khoa - chi tinh tren phieu "
                             "da khoa, truoc phan xu")
    wb = load_workbook(form, read_only=True, data_only=True)
    rows = list(wb[rf.SHEET].iter_rows(values_only=True))
    wb.close()
    header = [rf.text(h) for h in rows[0]]
    i = {name: header.index(name) for name in ("record_id", "reader_id", "decision", "prior_exposure")}
    labels: dict[str, tuple[str, bool]] = {}
    readers = set()
    for raw in rows[1:]:
        rid = rf.text(raw[i["record_id"]])
        if not rid:
            continue
        labels[rid] = (rf.text(raw[i["decision"]]).lower(), rf.text(raw[i["prior_exposure"]]).lower() == "true")
        readers.add(rf.text(raw[i["reader_id"]]))
    return next(iter(readers)), labels


def scope_ids(registry: Path, training: Path | None, scope: str) -> list[str]:
    eligible = [r["record_id"].strip() for r in rf.read_registry(registry)]
    train = set()
    if training is not None:
        train = {line.strip() for line in training.read_text(encoding="utf-8-sig").splitlines() if line.strip()}
        unknown = sorted(train - set(eligible))
        if unknown:
            raise KappaError(f"danh sach tap huan co {len(unknown)} ma khong co trong registry: {unknown[:3]}")
    if scope == "tap-huan":
        if not train:
            raise KappaError("--pham-vi tap-huan can --tap-huan <danh sach ma>")
        return [r for r in eligible if r in train]
    return [r for r in eligible if r not in train]


def run_kappa(a: Path, b: Path, registry: Path, log: Path, scope: str, training: Path | None,
              resamples: int = RESAMPLES, seed: int = SEED) -> dict:
    reader_a, la = read_form(a, log)
    reader_b, lb = read_form(b, log)
    if reader_a == reader_b:
        raise KappaError(f"hai phieu cung reader_id {reader_a!r}")
    ids = scope_ids(registry, training, scope)
    missing = [r for r in ids if la.get(r, ("",))[0] not in LABELS or lb.get(r, ("",))[0] not in LABELS]
    if missing:
        raise KappaError(f"{len(missing)}/{len(ids)} ban ghi trong pham vi thieu nhan cua it nhat mot "
                         f"nguoi doc (vd. {', '.join(missing[:5])}) - khong chon mau, dung")
    pairs = [(la[r][0], lb[r][0]) for r in ids]
    out = summarise(pairs, resamples, seed)
    out.update({
        "scope": scope, "stage": "truoc phan xu (phieu da khoa)",
        "row_reader": reader_a, "column_reader": reader_b,
        "forms_sha256": {a.name: sha256(a), b.name: sha256(b)},
        "registry_sha256": sha256(registry),
        "training_ids_excluded": 0 if scope == "tap-huan" else
        len(rf.read_registry(registry)) - len(ids),
        "prior_exposure_true": {reader_a: sum(la[r][1] for r in ids), reader_b: sum(lb[r][1] for r in ids)},
        "uncertain_rule": "uncertain la nhan thu ba; khong gop vao exclude, khong bo",
    })
    return out


def markdown(r: dict) -> str:
    m = r["confusion_matrix"]
    lines = [f"Pham vi: {r['scope']} · {r['stage']} · mau so n = {r['denominator_n']}",
             f"Hang = {r['row_reader']}, cot = {r['column_reader']}", "",
             "| A \\ B | include | exclude | uncertain | tong |", "|---|---:|---:|---:|---:|"]
    for lab, row, tot in zip(LABELS, m, r["row_totals"]):
        lines.append(f"| {lab} | {row[0]} | {row[1]} | {row[2]} | {tot} |")
    lines.append(f"| tong | {' | '.join(map(str, r['column_totals']))} | {r['denominator_n']} |")
    ci = r["ci95"]
    k = "khong xac dinh (p_e = 1)" if r["kappa"] is None else f"{r['kappa']:.4f} ({r['kappa_exact']})"
    kci = "-" if ci["kappa_ci95"] is None else f"[{ci['kappa_ci95'][0]:.4f}; {ci['kappa_ci95'][1]:.4f}]"
    lines += ["", f"Dong thuan tho: {r['observed_agreement_exact']} = {r['observed_agreement']:.4f} "
              f"CI95 [{ci['observed_agreement_ci95'][0]:.4f}; {ci['observed_agreement_ci95'][1]:.4f}]",
              f"Cohen kappa: {k} CI95 {kci} · {ci['resamples']} lan, seed {ci['seed']}, "
              f"{ci['undefined_kappa_replicates']} lan p_e = 1 da loai khoi phan vi kappa"]
    return "\n".join(lines)


# --- reproduce the 2026-10-19 report -------------------------------------------

def reproduce_old(report: Path) -> list[str]:
    old = json.loads(report.read_text(encoding="utf-8"))
    pairs = [(OLD_LABELS[p["TriTam_original"]], OLD_LABELS[p["MinhHien_original"]]) for p in old["original_pairs"]]
    ci = old["ci95"]
    new = summarise(pairs, ci["resamples"], ci["seed"])
    problems = []
    if new["kappa_exact"] != old["kappa_exact_fraction"]:
        problems.append(f"kappa {new['kappa_exact']} != {old['kappa_exact_fraction']}")
    if new["confusion_matrix"] != old["confusion_matrix"]:
        problems.append("bang dem khac")
    for key in ("kappa_ci95", "observed_agreement_ci95"):
        if not np.allclose(new["ci95"][key], ci[key], rtol=0, atol=1e-12):
            problems.append(f"{key} {new['ci95'][key]} != {ci[key]}")
    return problems


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("kappa")
    k.add_argument("--doc-a", type=Path, required=True, help="phieu da khoa cua nguoi doc A (hang)")
    k.add_argument("--doc-b", type=Path, required=True, help="phieu da khoa cua nguoi doc B (cot)")
    k.add_argument("--registry", type=Path, required=True)
    k.add_argument("--log", type=Path, required=True, help="nhat ky khoa phieu")
    k.add_argument("--pham-vi", choices=("chinh", "tap-huan"), required=True)
    k.add_argument("--tap-huan", type=Path, help="danh sach ma tap huan, moi dong mot ma")
    k.add_argument("--output", type=Path, required=True, help="tep JSON moi (khong ghi de)")
    o = sub.add_parser("tai-lap-cu")
    o.add_argument("--bao-cao", type=Path, required=True)
    a = p.parse_args(argv)
    if a.cmd == "tai-lap-cu":
        problems = reproduce_old(a.bao_cao)
        for pr in problems:
            print(f"  LECH  {pr}")
        print("TAI LAP BAO CAO 19/10: " + ("FAIL" if problems else "PASS (kappa, bang dem, hai CI khop)"))
        return 1 if problems else 0
    if a.output.exists():
        print(f"DUNG: {a.output} da ton tai - khong ghi de", file=sys.stderr)
        return 1
    try:
        r = run_kappa(a.doc_a, a.doc_b, a.registry, a.log, a.pham_vi, a.tap_huan)
    except KappaError as exc:
        print(f"DUNG: {exc}", file=sys.stderr)
        return 1
    a.output.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(markdown(r))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
