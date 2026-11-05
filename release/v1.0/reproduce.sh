#!/bin/sh
# Chạy lại lượt xác nhận WP3 trên bản sạch.  Dùng:  sh release/v1.0/reproduce.sh [thư-mục-làm-việc]
# Chạy từ gốc repo, sau khi tag v1.0-wp3-confirmatory đã có.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${1:-./repro_work}"; mkdir -p "$WORK"; WORK="$(cd "$WORK" && pwd)"
TAG=v1.0-wp3-confirmatory            # trỏ commit 6a230b7

# 0. Bản sạch + venv mới. Chuẩn: Python 3.13 + numpy 2.5.3 (biên bản v1.5 QD2).
mkdir -p "$WORK/src" && git archive "$TAG" | tar -x -C "$WORK/src"
python3.13 -m venv "$WORK/venv" 2>/dev/null || python -m venv "$WORK/venv"
PY="$WORK/venv/Scripts/python.exe"; [ -x "$PY" ] || PY="$WORK/venv/bin/python"
"$PY" -m pip install -q numpy==2.5.3
cd "$WORK/src" && "$PY" -m pip install -q -e .
cp -r configs/confirmatory ../ref_configs; cp -r governance ../ref_governance; cp -r results/confirmatory ../ref_confirmatory   # giữ bản of-record để so khớp
"$PY" --version; "$PY" -m pip freeze

# Seed: PYTHONHASHSEED=0 là BẮT BUỘC (sinh ca tổng hợp đi qua frozenset, phụ thuộc hash seed).
# validation: seed_offset=900000, 40 lần lặp · xác nhận: seed 0..199, 200 lần lặp · α=0,10 · δ=0,20.
export PYTHONHASHSEED=0 PYTHONIOENCODING=utf-8

# 1. Test. Bản git archive không có .git nên test_generate_manifest báo 1 lỗi môi trường (đã biết).
"$PY" -m unittest discover -s tests || echo "(kỳ vọng: 264 test, 1 lỗi test_generate_manifest do thiếu .git, 1 skip)"

# 2. Bốn bước §3 AGENTS.md, ĐÚNG THỨ TỰ. Đầu ra thô vào ../out.
"$PY" experiments/run_v2.py --config configs/validation_gamma.json --output ../out/validation_gamma   # ~40 phút (4 luồng)
# select_gamma/make_confirmatory_configs chỉ nhận đường dẫn trong cây mã: chép kết quả validation vào bản sạch.
cp ../out/validation_gamma/simulation_v2_summary.csv ../out/validation_gamma/run_metadata.json results/validation_gamma/
"$PY" experiments/select_gamma.py                 # ghi governance/LOCKED_PARAMETERS.json của bản sạch
"$PY" experiments/make_confirmatory_configs.py     # ghi configs/confirmatory/*.json
# Không dùng run_confirmatory.sh: nó BỎ QUA ô đã có summary, mà bản git archive đã chứa sẵn kết quả of-record.
# Chạy với config của of-record (γ khoá cũ) để tách việc «tái lập ô» khỏi việc «chọn lại γ» (5/12 ô γ khác khi chọn lại).
for cfg in ../ref_configs/*.json; do         # 12 ô x ~7-10 phút (4 luồng) ~ 2 giờ
  n=$(basename "$cfg" .json)
  "$PY" experiments/run_v2.py --config "$cfg" --output "../out/confirmatory/$n" > /dev/null
done
"$PY" experiments/decision_report.py --runs ../out/confirmatory --output-dir ../out/decision

# 3. So khớp với of-record. Dung sai số học: KHÔNG có (REPRODUCE.md mục 4); in chênh lệch tuyệt đối lớn nhất.
"$PY" - <<'PYEOF'
import csv, json
L = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))
g = lambda p: json.load(open(p))["selected_gamma"]
a, b = g("governance/LOCKED_PARAMETERS.json"), g("../ref_governance/LOCKED_PARAMETERS.json")
print("gamma khoa khac of-record o:", [k for k in b if a[k]["gamma"] != b[k]["gamma"]] or "khong o nao")
K = lambda r: (r["hierarchy"], r["scenario"], r["comparison"], r["metric"])
new, ref = L("../out/decision/paired_comparisons.csv"), {K(r): r for r in L("../ref_confirmatory/paired_comparisons.csv")}
by = {}
for r in new:
    o = ref[K(r)]; s = by.setdefault(r["comparison"], [0, 0, 0.0, 0.0])
    d = abs(float(r["mean_difference"]) - float(o["mean_difference"])); m = float(o["mcse"] or 0)
    s[0] += 1; s[1] += r["verdict"] == o["verdict"]; s[2] = max(s[2], d); s[3] = max(s[3], d / m if m else 0)
print("comparison | n | verdict_equal | max|dMean| | max|dMean|/MCSE_ref")
for c, s in sorted(by.items()): print(c, *s, sep=" | ")
dt = {(r["hierarchy"], r["scenario"]): r for r in L("../ref_confirmatory/decision_table.csv")}
for r in L("../out/decision/decision_table.csv"):
    o = dt[(r["hierarchy"], r["scenario"])]
    print(r["hierarchy"], r["scenario"], "decision_table", "KHOP" if r == o else "KHAC: " + str({k: (o[k], r[k]) for k in r if r[k] != o[k]}))
PYEOF
