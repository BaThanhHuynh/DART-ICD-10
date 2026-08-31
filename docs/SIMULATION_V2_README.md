# DART-ICD Simulation v2

Simulation v2 replaces the v1 software smoke test with a configurable research simulation framework for disagreement-aware, risk-controlled prediction sets over a synthetic ICD-like hierarchy.

> Research-only. All labels and trees are synthetic. Nothing in this package is a diagnosis system or a real ICD codebook.

## What v2 adds

- Balanced and unbalanced trees with 12, 30, or 40 labels.
- Expert-supported sets of size 1–3.
- Simulated multiple annotators with omissions, additions, and plausibility allocations.
- Long-tail class distributions and rare-label model penalties.
- Model–expert mismatch and structured errors within block, within chapter, and across chapters.
- ID and OOD source-shift scenarios.
- Temperature shift that affects APS/RAPS while leaving rank-only families unchanged.
- Flat, HNCS, APS, and RAPS-like nested families.
- Intersection-only, expert-mass-only, and dual-risk ablations.
- Macro, worst-label, rare-group, and ambiguity-stratified coverage.
- Paired simulation runs, Monte Carlo standard errors, and Pareto-frontier output.
- Separate validation and full-paper configuration files.

## Install and test

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Run the bundled validation grid

```bash
python experiments/run_v2.py \
  --config configs/validation.json \
  --output results/validation
```

## Run a quicker check

```bash
python experiments/run_v2.py \
  --config configs/validation.json \
  --output results/quick \
  --repetitions 2 --n-calibration 100 --n-test 150
```

## Full paper grid

`configs/full_paper_grid.json` contains the preregistration-scale factor levels:

- 12/30/40 labels;
- balanced and unbalanced trees;
- 7 scenarios;
- 100/200/300/500 calibration cases;
- alpha = 0.05/0.10/0.15;
- delta = 0.05/0.10/0.20/0.30;
- a dense HNCS gamma grid;
- 500 repetitions and 2,000 test cases.

The complete Cartesian product is intentionally large. For a paper, pre-register selected factorial blocks or run it on a compute cluster. Do not select gamma or methods on test results.

## Interpretation

Simulation v2 evaluates software behavior and statistical properties under explicit synthetic mechanisms. It does not establish clinical validity. OOD scenarios report empirical risk only; conformal guarantees are not claimed under distribution shift.

## Sharded execution and checkpoints

Large blocks should be sharded. Each runner writes a partial checkpoint every ten completed paired datasets.

```bash
for i in 0 1 2 3 4 5 6 7; do
  python experiments/run_v2.py \
    --config configs/paper_blocks/block_A_primary.json \
    --n-shards 8 --shard-index "$i" \
    --output "results/block_A/shard_$(printf '%03d' "$i")" &
done
wait

python experiments/merge_shards.py \
  --input-root results/block_A \
  --output results/block_A/merged
```
