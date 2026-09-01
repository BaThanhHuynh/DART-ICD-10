# Changelog

Versions from v1.0 onward, per WP1. Changes to code, data, protocol and results
are listed separately so a result change is never mistaken for a code change.

## v2.1.0 — 2026-09-01

### Protocol

- Locked the WP1/WP3 design and analysis plan in
  `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` **before** running the
  confirmatory grid.
- Gamma selection is now leak-free: it runs on a seed stream disjoint from the
  confirmatory one (`seed_offset`), uses the pre-registered utility
  `U(C) = E|C| + lambda_T E[R_T(C)] + lambda_E E|C \ A_sup|`, and is written to
  `governance/LOCKED_PARAMETERS.json` before any confirmatory config exists.
  `select_gamma.py` refuses to lock when the validation offset overlaps the
  confirmatory stream.

### Code

- Added `dart_icd_v2/crsvp.py`: CRSVP and CRSVP-r from Mortier et al., AISTATS
  2026 (arXiv:2501.19038v3), exposed as nested families so DART's dual-risk CRC
  calibrates them on identical datasets and seeds.
- Eq. 8 is solved by an additive-cost tree knapsack instead of the paper's
  composition enumeration (see DEV-001). Roughly 20x faster than a naive port
  and verified equal to exhaustive enumeration.
- Added randomized APS/RAPS variants (`randomize`, `seed` on `MethodSpec`).
- Added `seed_offset` to the runner and recorded it in `run_metadata.json`.
- Result rows now carry `max_complexity` and `randomize`, so every row is
  traceable to the method that produced it.
- Added `experiments/select_gamma.py`, `experiments/make_confirmatory_configs.py`
  and `experiments/decision_report.py`.

### Governance

- Added `governance/`: manifest generator with `--check`, `ARTIFACT_STATUS.csv`
  marking Simulation v1 as `smoke_test` and the delivered Simulation v2 as
  `preliminary_simulation`, and `DEVIATION_LOG.csv`.

### Results

- Existing result directories are untouched. New runs write to
  `results/validation_gamma/` and `results/confirmatory/`.
- 30- and 40-label blocks raised from 50 and 10 repetitions to 200.

### Tests

- 7 to 45 passing.

## v2.0.0

- Replaced the v1 easy synthetic generator.
- Added 12/30/40-label balanced and unbalanced trees.
- Added 1–3 label expert sets and noisy multi-annotator aggregation.
- Added long-tail, q mismatch, OOD, temperature shift, and annotation-noise scenarios.
- Added APS/RAPS-like score families.
- Added risk ablations and subgroup coverage metrics.
- Added paired Monte Carlo summaries, MCSE, Pareto analysis, sharding, checkpoints, and merge tooling.
- Executed 200-repetition 12-label confirmation blocks and 30/40-label scale checks.

## v1.0.0

- Prototype core: hierarchy, HNCS closure, dual-risk calibration, annotation
  validation, Simulation v1. Simulation v1 is a smoke test and is not
  experimental evidence.
