"""Three explicitly separate comparisons: raw bytes, LF bytes, keyed CSV strings."""
import csv
import hashlib
import io
import json
import math
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiments.decision_report import load_runs


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compare(a, b, keys):
    left, right = a.read_bytes(), b.read_bytes()
    def keyed(data):
        rows = list(csv.DictReader(io.StringIO(data.decode('utf-8'), newline='')))
        result = {tuple(row[k] for k in keys): row for row in rows}
        assert len(result) == len(rows), 'Duplicate keys'
        return result
    old, new = keyed(left), keyed(right)
    assert old.keys() == new.keys(), 'Missing/extra row keys'
    differences = []
    for key in sorted(old):
        assert old[key].keys() == new[key].keys(), 'Schema changed'
        for field in old[key]:
            if old[key][field] != new[key][field]:
                differences.append(dict(key=key, field=field, original=old[key][field], replay=new[key][field]))
    return dict(original=str(a.relative_to(ROOT)), replay=str(b.relative_to(ROOT)),
                raw_sha256=[sha(left), sha(right)], raw_equal=left == right,
                lf_sha256=[sha(left.replace(b'\r\n', b'\n')), sha(right.replace(b'\r\n', b'\n'))],
                lf_equal=left.replace(b'\r\n', b'\n') == right.replace(b'\r\n', b'\n'),
                row_count=len(old), keyed_string_differences=differences)


def main():
    official = ROOT / 'results/confirmatory'
    replay = ROOT / 'results/scratch/wp3b_f01_20260911'
    results = {name: compare(official / name, replay / name, keys) for name, keys in [
        ('decision_table.csv', ['hierarchy', 'scenario']),
        ('paired_comparisons.csv', ['hierarchy', 'scenario', 'comparison', 'metric'])]}
    rows = load_runs(official)
    selected = [r for r in rows if r['hierarchy'] == 'unbalanced_30' and r['scenario'] == 'overconfident_shift' and r['method'] == 'flat_dual']
    values = [float(r['set_precision']) for r in selected]
    assert len(values) == 200
    orders = {'file_order': values, 'ascending_value': sorted(values), 'descending_value': sorted(values, reverse=True),
              'ascending_seed': [float(r['set_precision']) for r in sorted(selected, key=lambda r: int(r['seed']))]}
    sums = {key: dict(mean=sum(v) / len(v), rounded=round(sum(v) / len(v), 6)) for key, v in orders.items()}
    sums['fsum'] = dict(mean=math.fsum(values) / len(values), rounded=round(math.fsum(values) / len(values), 6))
    naive = 0.0
    for value in values:
        naive += value
    sums['naive_left_fold_pre312_probe'] = dict(mean=naive / len(values), rounded=round(naive / len(values), 6))
    report = dict(git_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                  python=sys.version, platform=platform.platform(), comparisons=results, rounding_probe=sums,
                  raw_input_sha256={str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in sorted(official.glob('*/simulation_v2_runs.csv'))},
                  comparison_rule='Raw byte equality for immutable artifacts; CRLF-to-LF only for portable serialization comparison; keyed strings with no numeric tolerance for content. Report all three separately.',
                  agreement_status='Proposed common rule; MinhHien acknowledgement not received. No official artifact or analysis code changed.')
    out = ROOT / 'BaoCao/TriTam/du_lieu/20260911_F01_VERIFICATION_v1.0.json'
    out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(dict(comparisons=results, rounding_probe=sums), indent=2))


if __name__ == '__main__':
    main()
