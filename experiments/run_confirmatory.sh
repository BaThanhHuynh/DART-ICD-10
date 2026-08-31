#!/bin/sh
# Run the twelve confirmatory blocks, one per (hierarchy, scenario) cell.
# Blocks that already have a completed summary are skipped, so an interrupted
# sweep can be resumed without recomputing finished cells.
#
# Run experiments/select_gamma.py and experiments/make_confirmatory_configs.py
# first: this script reads configs that carry the locked gamma.
set -e
cd "$(dirname "$0")/.."
for cfg in configs/confirmatory/*.json; do
  name=$(basename "$cfg" .json)
  if [ -f "results/confirmatory/$name/simulation_v2_summary.csv" ]; then
    echo "SKIP $name (already done)"
    continue
  fi
  echo "START $name"
  .venv/Scripts/python.exe experiments/run_v2.py --config "$cfg" \
    --output "results/confirmatory/$name" > /dev/null
  echo "DONE $name"
done
echo "ALL CONFIRMATORY BLOCKS COMPLETE"
