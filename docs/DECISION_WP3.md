# WP3 decision: keep HNCS as a conditional variant

- **Date:** 2026-09-01
- **Evidence:** 12 confirmatory cells (2 hierarchies x 6 scenarios), 200 paired
  datasets each, alpha = 0.10, delta = 0.20.
- **Protocol:** locked in `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md`
  before the runs. Gamma was locked in `governance/LOCKED_PARAMETERS.json`
  before the confirmatory configs existed.
- **Verdict:** Table 10, row 2 — *conditional policy*.

## Decision

**HNCS is beneficial in 2 of 12 cells and harmful in none.** Both beneficial
cells are `q_mismatch`, the pre-specified model-expert mismatch condition.

Under Table 10 this is the "beneficial only in a pre-specified mismatch group"
row: keep HNCS as a variant or conditional policy, not as the unconditional
primary method, and report every cell including the unfavourable ones.

## The headline result, and why it differs from the 31/07 report

The earlier analysis found HNCS *harmful* in `high_ambiguity` (+22.97% set
size, +36.44% extraneous burden on the 30-label tree). That result is not
reproduced here. It was an artifact of running HNCS at gamma = 4.0 in a
scenario where gamma was never selected on validation data.

When gamma is selected on a disjoint validation stream under the pre-registered
utility, `high_ambiguity` selects gamma = 0.75 (30 labels) and gamma = 0.0 (40
labels). At those values the HNCS closure stops penalising representation
complexity and degenerates toward the flat family, so the harm disappears:

| Cell | Metric | HNCS - flat | MCSE | Verdict |
|---|---|---|---|---|
| unbalanced_30 / high_ambiguity | set size | +0.0145 (+0.36%) | 0.0052 | negligible |
| unbalanced_30 / high_ambiguity | tree complexity | -0.0423 (-1.07%) | 0.0050 | negligible |

**The negative result in the earlier report was a hyperparameter-selection
artifact, not a property of HNCS.** This does not weaken the guidance's
insistence on reporting negative results — it strengthens it, because the
finding only became visible once gamma selection was made leak-free.

## Where HNCS genuinely helps: q_mismatch

Against the flat baseline (200 paired datasets, mean difference +/- MCSE):

| Hierarchy | Set size | Tree complexity | Extraneous burden | Set precision |
|---|---|---|---|---|
| unbalanced_30 | **-16.84%** | **-54.77%** | **-23.78%** | **+29.75%** |
| unbalanced_40 | **-11.07%** | **-62.55%** | **-15.47%** | **+33.80%** |

All four are improvements simultaneously, so this is a genuine multi-objective
gain rather than a tree-complexity reduction paid for elsewhere. It closely
reproduces the earlier report's 30-label figures (-16.72%, -55.05%, +30.08%),
now at 200 repetitions instead of 50 and with MCSE reported.

**Against the nearest published hierarchical baseline** (CRSVP-3, Mortier et
al., AISTATS 2026):

| Hierarchy | Set size | Tree complexity | Extraneous burden | Set precision |
|---|---|---|---|---|
| unbalanced_30 | **-32.33%** | **-7.30%** | **-39.86%** | **+23.63%** |
| unbalanced_40 | **-32.30%** | **-10.32%** | **-38.25%** | **+29.45%** |

HNCS Pareto-dominates CRSVP-3 in both `q_mismatch` cells and in
`unbalanced_40 / overconfident_shift`. It is worse than CRSVP-3 in neither
`q_mismatch` cell.

> **Correction 2026-11-16 (DEV-052).** The two sentences above read only the four
> efficiency metrics of this table. On the seven-metric comparison HNCS is **not**
> Pareto-better than CRSVP-3 in `q_mismatch`: missed expert mass rises +97% / +93%
> (trees 30 / 40), still inside the locked δ = 0.20 on the mean. Six paired
> differences are worse in all. Read
> `BaoCao/TriTam/file_nop/20261113_DECISION_WP3_v2.1.md` for the corrected wording.
> Code, locked results and the WP3 conclusion (HNCS as a conditional variant) are
> unchanged.

## What may and may not be claimed

**May be claimed.** Under model-expert mismatch on 30- and 40-label unbalanced
trees, at equal dual-risk targets, HNCS produces smaller, structurally simpler
and more precise prediction sets than both a flat top-k family and CRSVP-3,
with paired MCSE supporting each difference.

**May not be claimed.**

- Not a general algorithmic advantage. HNCS is indistinguishable from flat in
  10 of 12 cells. In easy in-distribution conditions the constraint is not
  binding at all: `flat`, `hncs` at gamma = 0 and `crsvp_r3` produce
  *bit-identical* predictions in `id_moderate` and `long_tail`.
- Not a novelty claim. WP2 has not been done.
- Nothing clinical. All evidence is synthetic.
- No OOD guarantee. See below.

## Secondary findings

**CRSVP at r = 1 is unusable on these trees.** It returns the entire label
space in 37-85% of cases depending on scenario (whole-label rate 0.618 in
`unbalanced_30 / high_ambiguity`, 0.849 in `ood_cross_chapter`). This is the
pathology the source paper itself describes for r = 1, and reproducing it is
evidence that the implementation is faithful rather than evidence against the
method. CRSVP-3 is the meaningful comparator; CRSVP-1 should be reported but
never used as the baseline.

**Randomization matters more than the choice of set family.** In the DEV-018
supplementary comparison against the matching non-randomized family, APS changes
mean set size by −63.8% to −68.7% and precision by +143.3% to +173.9% across
`id_moderate` and `long_tail` on both trees, but missed expert mass rises
by +0.043 to +0.070 (absolute) in all eight family × cell pairs there, while
intersection coverage rises by only +0.006 to +0.011. Under `high_ambiguity` and
`q_mismatch`, size falls by 11–24% and precision rises by 31–64%. Under
`ood_cross_chapter`, precision falls by 24.1–30.8% (APS) and 25.7–32.1% (RAPS).
Under `overconfident_shift`, mean set size rises by 45.6–50.2% (APS) and
44.1–46.4% (RAPS). Ranges are min–max over cells, not confidence intervals;
per-cell MCSEs are in WP3B report v1.4. These supplementary results do not
replace the of-record grid. The figures quoted here before came
from a single draw of the randomization vector U, shared by every cell, tree
and seed (decision minutes v1.6, QD3), so they are superseded by the
supplementary figures; they remain in `results/wp3b_confirmatory_20260911/` and
in git history, not deleted. Both variants are reported.

This resolves item 1 of `docs/KNOWN_LIMITATIONS.md`, and it means the earlier
observation of 0.990 coverage at alpha = 0.10 was substantially attributable to
the missing randomization term rather than to dual-risk calibration alone.

**Score-based families collapse under overconfident shift; rank-based families
do not.** In `unbalanced_30 / overconfident_shift`, APS and RAPS reach 0.254
and 0.259 intersection coverage against a 0.90 target, while flat, HNCS and
CRSVP-3 hold 0.959. Ranks are invariant to the temperature change; cumulative
probability scores are not. This is a property of the stress test, not a
general superiority of rank-based methods.

**All methods fail under cross-chapter OOD, as they must.** Coverage falls to
0.53 for the rank-based families against a 0.90 target. CRSVP-1 appears to
"achieve" 0.888, but only by returning 26.5 of 30 labels in 85% of cases. No
conformal guarantee survives distribution shift without recalibration, and none
is claimed.

## Reproducing this

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/validation_gamma.json --output results/validation_gamma
```

```bash
.venv/Scripts/python.exe experiments/select_gamma.py
```

```bash
sh experiments/run_confirmatory.sh
```

```bash
.venv/Scripts/python.exe experiments/decision_report.py
```

Outputs: `results/confirmatory/paired_comparisons.csv` (336 rows) and
`results/confirmatory/decision_table.csv` (12 rows).
