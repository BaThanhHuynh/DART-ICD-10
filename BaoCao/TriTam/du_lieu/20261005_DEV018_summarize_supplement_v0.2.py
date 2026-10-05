"""Verify the separate LF receipt; never rewrite historical results.

Usage: python this_file.py --output NEW_PATH.json
No Git dependency: works in a clean archive with the reviewed receipt included.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import statistics

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'results/wp3b_dev018_supplementary_20260929'
RECEIPT = OUT / '20261005_SUPPLEMENTARY_RUN_LF_v1.0.json'


def lf(data):
    return data.replace(b'\r\n', b'\n')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(root=ROOT):
    out = root / OUT.relative_to(ROOT)
    receipt = json.loads((root / RECEIPT.relative_to(ROOT)).read_text(encoding='utf-8'))
    require(receipt['normalization'] == 'CRLF_to_LF_only', 'Unknown hash normalization')
    for item in receipt['files']:
        path = root / item['path']
        require(path.resolve().is_relative_to(root.resolve()), 'Unsafe receipt path')
        require(digest(lf(path.read_bytes())) == item['sha256_lf'], f"LF hash mismatch: {item['path']}")
    manifest = json.loads((out / 'SUPPLEMENTARY_RUN.json').read_text(encoding='utf-8'))
    require(manifest['status'] == 'complete' and len(manifest['cells']) == 12, 'Incomplete grid')
    expected = {f'unbalanced_{n}__{s}' for n in (30, 40) for s in
                ('high_ambiguity', 'id_moderate', 'long_tail', 'ood_cross_chapter', 'overconfident_shift', 'q_mismatch')}
    require({c['cell'] for c in manifest['cells']} == expected, 'Wrong or duplicate cells')
    required = {str((out / 'SUPPLEMENTARY_RUN.json').relative_to(root)).replace('\\', '/'),
                'governance/LOCKED_PARAMETERS.json'}
    for cell in manifest['cells']:
        for name in ('simulation_v2_runs.csv', 'run_metadata.json', 'simulation_v2_summary.csv'):
            required.add((out / cell['cell'] / name).relative_to(root).as_posix())
        required.add((out / 'configs' / (cell['cell'] + '.json')).relative_to(root).as_posix())
        meta = json.loads((out / cell['cell'] / 'run_metadata.json').read_text(encoding='utf-8'))
        required.update(meta['source_sha256'])
    paths = [item['path'] for item in receipt['files']]
    require(len(paths) == len(set(paths)) and set(paths) == required, 'Incomplete or duplicate receipt inventory')
    summary = []
    for cell in manifest['cells']:
        folder = out / cell['cell']
        meta = json.loads((folder / 'run_metadata.json').read_text(encoding='utf-8'))
        require(meta['git_commit'] == manifest['source_commit'], 'Wrong source revision')
        require(meta['PYTHONHASHSEED'] == '0' and meta['numpy_version'] == '2.5.3'
                and meta['python_version'].startswith('3.13.'), 'Wrong recorded runtime')
        require(meta['repetitions'] == 200 and meta['seed_offset'] == 0
                and meta['n_calibration_values'] == [150] and meta['n_test'] == 300, 'Wrong design')
        with (folder / 'simulation_v2_runs.csv').open(encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        require(len(rows) == 400, 'Wrong row count')
        require({r['method'] for r in rows} == {'aps_rand_dual', 'raps_rand_dual'}, 'Wrong methods')
        require(all(float(r['alpha']) == .1 and float(r['delta']) == .2
                    and int(r['n_calibration']) == 150 and int(r['n_test']) == 300
                    and r['hierarchy'] + '__' + r['scenario'] == cell['cell'] for r in rows), 'Mixed design')
        for method in ('aps_rand_dual', 'raps_rand_dual'):
            rs = [r for r in rows if r['method'] == method]
            require(len(rs) == 200 and {int(r['seed']) for r in rs} == set(range(200)), 'Duplicate or missing seed')
            metrics = {}
            for metric in ('intersection_coverage', 'missed_expert_mass', 'average_set_size'):
                xs = [float(r[metric]) for r in rs]
                require(all(math.isfinite(x) for x in xs), 'Nonfinite metric')
                metrics[metric] = {'mean': statistics.mean(xs), 'mcse': statistics.stdev(xs) / math.sqrt(200)}
            summary.append({'cell': cell['cell'], 'method': method, 'seeds': 200, 'metrics': metrics})
    return {'classification': 'supplementary', 'of_record': False,
            'source_commit': manifest['source_commit'], 'cells': 12, 'rows': 4800,
            'exploratory_small_sample': False, 'receipt': RECEIPT.relative_to(ROOT).as_posix(),
            'interpretation': 'Descriptive only; no OOD guarantee; not scientific acceptance.', 'summary': summary}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    require(not args.output.exists(), 'Refusing to overwrite output')
    result = verify()
    with args.output.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('Verified LF receipt, 12 cells, 4800 rows; supplementary summary written.')
