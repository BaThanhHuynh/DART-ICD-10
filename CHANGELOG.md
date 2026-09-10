# Changelog

Versions from v1.0 onward, per WP1. Changes to code, data, protocol and results
are listed separately so a result change is never mistaken for a code change.

## Unreleased — 2026-09-10

Nothing below is locked. Every governance entry it mentions is still `pending`.

### Code

- WP3-supplement baselines through `build_family_sequence`: LAC grid family,
  opt-in minimum-score set-target CP, partial-max CP, Monte Carlo CP
  (`dart_icd_v2/target_baselines.py`, DEV-008).
- `experiments/run_v2.py` records commit, dirty state, UTC timing, elapsed time
  and source/config hashes in `run_metadata.json` for new runs (DEV-006).
- `experiments/decision_report.py` rejects `all_runs.csv`, partial checkpoints,
  duplicate rows, mixed settings and incomplete seed streams (DEV-009).
- `experiments/analyze_pilot.py` and `experiments/make_fake_pilot.py` (WP8 H3).

### Tests

- 59 to 125 passing.

### Results

- `results/wp3b_smoke_20260910/`: 12 cells × 2 seeds, `smoke_test` only. The
  200-seed supplementary grid has not been run.

### Protocol and docs

- WP2: search protocol v1.0, 20-candidate novelty matrix v0.1, one completed
  AI-assisted screening sheet (v0.2). The second independent reader is still
  missing.
- WP8: statistical analysis plan v0.1 and power analysis v0.1. Not locked.
- WP4/WP5/WP6: AI-prepared drafts for Văn Hoàng in `BaoCao/VanHoang/`: 23
  candidate codes, MedicalGraph coverage audit, codebook draft, 20 synthetic
  training cases, data/ethics dossier. Not reviewed by Văn Hoàng or clinicians.

### Governance

- `governance/MANIFEST.csv` was **not** regenerated; `--check` reports it stale.

## v2.1.1 — 2026-09-05

### Protocol

- Locked `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md`: table 10.2 of the 31/07 guidance as
  numeric thresholds for a 100-case, 3-clinician pilot, signed and dated while
  no pilot case exists.
- Added `BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md`. The allowed/not-allowed claim table is
  binding from today; paper positioning stays open until WP2 delivers the
  novelty matrix.
- Added `BaoCao/BaThanh/file_nop/WP11_MANUSCRIPT_OUTLINE_v0.1.md` with the figure-to-script-to-raw-
  data-to-commit traceability table required by guidance 14.3.

### Governance

- `.gitattributes` pins the working tree to LF. Without it, a Windows checkout
  with `core.autocrlf=true` made `generate_manifest.py --check` fail on an
  untouched clone (DEV-007).
- Regenerated `governance/MANIFEST.csv` (280 files) on that single line-ending
  policy. The previous manifest hashed `configs/` as LF and `results/*.csv` as
  CRLF, so it could not verify on any checkout. No file content changed.
- DEV-006 records that `run_metadata.json` omits the commit hash and run time.
- `ARTIFACT_STATUS.csv` gained rows for the go/no-go rules and the draft gap
  statement.

### Docs

- Added `BaoCao/`, one folder per member with `file_nop/` for the report and
  `du_lieu/` for the data behind it, and moved the leader deliverables into
  `BaoCao/BaThanh/file_nop/`. Section 4.1 of the assignment document and every
  path reference now point there; of-record protocol and results stay in
  `docs/`, `governance/` and `results/`.
- `BaoCao/BaThanh/file_nop/BAOCAO_TONGHOP_2026-09-05.md`: first leader synthesis
  report.
- Corrected the stale test counts: `README.md` said 30 passing and the v2.1.0
  entry below said 7 to 45. The tree runs 59.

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

- 7 to 59 passing.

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
