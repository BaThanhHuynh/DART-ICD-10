#!/bin/sh
set -e
cd "D:/codevstdio/repo/DART-ICD-10"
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
