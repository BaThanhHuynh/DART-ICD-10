# DART-ICD

Disagreement-aware, risk-controlled set prediction over an ICD-10-like hierarchy,
for Vietnamese symptom-based differential diagnosis.

> **Scope.** Research code. All labels and trees in this repository are
> synthetic. Nothing here is a diagnosis system, a clinical coding system, or a
> real ICD codebook. Simulation results establish statistical behaviour under
> stated synthetic mechanisms; they do not establish clinical validity.

## What this repository contains

| Area | Location | State |
|---|---|---|
| Simulation v2 library | `dart_icd_v2/` | Complete |
| CRSVP hierarchical baseline | `dart_icd_v2/crsvp.py` | Complete (WP3, this release) |
| Experiment runners | `experiments/` | Complete |
| Configurations | `configs/` | Complete |
| Tests | `tests/` | 125 passing |
| Version lock and governance | `governance/` | Complete (WP1) |
| Locked design and analysis protocol | `docs/superpowers/specs/` | Complete |
| Expert pilot data (WP4–WP8) | — | Not started; requires clinicians and ethics approval |

## Quick start

```bash
python -m venv .venv
```

```bash
.venv/Scripts/python.exe -m pip install -e .
```

```bash
.venv/Scripts/python.exe -m unittest discover -s tests -v
```

## Reproducing the confirmatory results

The order matters. Gamma is selected on a validation seed stream that is
disjoint from the confirmatory one, and is locked to a file before any
confirmatory run reads it. Running these out of order would leak the
selection into the comparison.

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/validation_gamma.json --output results/validation_gamma
```

```bash
.venv/Scripts/python.exe experiments/select_gamma.py
```

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/confirmatory_30.json --output results/confirmatory_30
```

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/confirmatory_40.json --output results/confirmatory_40
```

```bash
.venv/Scripts/python.exe experiments/decision_report.py
```

## Governance

`governance/` holds the WP1 version lock:

- `MANIFEST.csv` — every delivered file with SHA-256, owner and description.
  Regenerate with `python governance/generate_manifest.py`; verify without
  rewriting using `--check`.
- `ARTIFACT_STATUS.csv` — what each artifact may and may not be used for.
  Simulation v1 is marked `smoke_test`; the delivered Simulation v2 is marked
  `preliminary_simulation`.
- `DEVIATION_LOG.csv` — every departure from the protocol, with reason, impact
  and approval state.
- `LOCKED_PARAMETERS.json` — the selected gamma per (hierarchy, scenario), the
  selection rule, and the hash of the validation summary it was derived from.

## Directory mapping

The project guidance (section 14.2) prescribes a numbered working-folder
layout. This repository keeps a conventional Python package layout so the code
stays installable and testable, and maps onto that scheme as follows:

| Guidance folder | Here |
|---|---|
| `00_governance/` | `governance/` |
| `06_simulation/` | `dart_icd_v2/`, `configs/`, `experiments/`, `tests/` |
| `08_analysis/` | `results/`, `experiments/decision_report.py` |
| `10_releases/` | git tags plus `governance/MANIFEST.csv` |

Folders `01`–`05`, `07`, `09` cover literature review, codebook, cases,
annotation, adjudication, models and manuscript. Work in progress for those
packages (WP2 search and screening, WP4 codebook draft, WP5 training-case
draft, WP6 dossier draft, WP8 analysis plan, WP11 outline) lives in
`BaoCao/<member>/`; none of it is locked yet. No expert annotation exists.

## Claims this work does not support

- No automated diagnosis, and no clinical coding.
- No conformal guarantee under distribution shift without recalibration.
- No novelty or "first" claim: the systematic review (WP2) has not been done.
- No claim that HNCS is uniformly beneficial. See `docs/DECISION_WP3.md`.
