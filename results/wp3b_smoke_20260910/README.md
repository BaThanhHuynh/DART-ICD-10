# WP3B integration smoke — 2026-09-10

**Software verification only. Not confirmatory scientific evidence.**

Twelve original hierarchy/scenario cells; 19 methods; two paired datasets per cell;
seeds 800000–800001; n_calibration=30; n_test=30; alpha=0.1; delta=0.2.
Gamma is copied from `governance/LOCKED_PARAMETERS.json`; validation was not rerun.
Each cell includes the 14 existing methods and five additions: LAC dual CRC,
set-min CP, partial-max CP, and Monte Carlo CP with m=1 / m=10.

CP comparators use the shared LAC grid family but their own documented target
calibration. They do not have the primary dual-risk guarantee. These are grid
adaptations, not exact reproductions of the original training pipelines.

- Each cell: raw run-level CSV, summary, plots and run metadata.
- `analysis/baseline_paired_comparisons.csv`: paired differences against flat dual;
  every estimate is marked exploratory. No keep/drop verdict is made.
- `analysis/comparison_metadata.json`: source block hashes and analysis settings.

The config snapshots retain the proposed full-run settings; effective smoke
overrides appear in the top-level metadata. `git_dirty=true` is intentional:
these results verify uncommitted code for user review. Source SHA-256 values
identify the actual Python/config files used. Do not replace that commit hash
with a later commit or edit historical metadata.

PowerShell reproduction, into a **new output directory**:

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:PYTHONHASHSEED='0'
$env:MPLBACKEND='Agg'
$env:MPLCONFIGDIR=(Join-Path $env:TEMP 'dart-wp3b-matplotlib')
foreach ($configFile in (Get-ChildItem configs/wp3b -Filter '*.json' | Sort-Object Name)) {
    & .venv/Scripts/python.exe experiments/run_v2.py --config $configFile.FullName --output "results/scratch/wp3b_replay/$($configFile.BaseName)" --repetitions 2 --seed-offset 800000 --n-calibration 30 --n-test 30 --workers 2
    if ($LASTEXITCODE -ne 0) { throw "Failed: $($configFile.Name)" }
}
```

Never concatenate into `all_runs.csv` for decision reporting. The primary
decision command with its 200-seed default deliberately rejects this directory.
See `BaoCao/TriTam/file_nop/20260910_WP3B_BASELINE_REPORT_v0.1.md` for test evidence,
limitations and the initial plotting failure/retry.
