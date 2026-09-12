"""Run the approved supplemental grid into a fresh directory, without tuning."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'results/wp3b_confirmatory_20260911'


def main():
    configs = sorted((ROOT / 'configs/wp3b').glob('*.json'))
    lock_path = ROOT / 'governance/LOCKED_PARAMETERS.json'
    locked = json.loads(lock_path.read_text(encoding='utf-8'))['selected_gamma']
    assert len(configs) == 12
    fingerprints = {}
    for path in configs:
        config = json.loads(path.read_text(encoding='utf-8'))
        assert (config['repetitions'], config['seed_offset'], config['n_calibration'], config['n_test']) == (200, 0, 150, 300)
        assert config['alpha_values'] == [0.1] and config['delta_values'] == [0.2]
        assert len(config['hierarchies']) == len(config['scenarios']) == 1
        h = config['hierarchies'][0]
        key = f"{h['shape']}_{h['n_labels']}|{config['scenarios'][0]}"
        assert len(config['methods']) == 19
        for method in config['methods']:
            if method['family'] == 'hncs':
                assert method['gamma'] == locked[key]['gamma']
        fingerprints[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    OUT.mkdir(exist_ok=False)
    approval = dict(recorded_at_utc=datetime.now(timezone.utc).isoformat(),
                    approval_source='User relayed BaThanh approval in this task on 2026-09-11; DEV-008 approved with conditions. Repository pending annotations are historical.',
                    conditions=['200 seeds 0..199; calibration 150; test 300; locked gamma; new output only',
                                'CP versus dual CRC: side-by-side with intersection_coverage and missed_expert_mass; no set-size superiority claim',
                                'CP excluded from G2; any verdict must reuse decision_report._verdict',
                                'Check automatic exploratory status and metadata before closing DEV-006'],
                    git_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                    locked_parameters_sha256=hashlib.sha256(lock_path.read_bytes()).hexdigest(),
                    configs_sha256=fingerprints)
    (OUT / 'approval_and_preflight.json').write_text(json.dumps(approval, indent=2) + '\n', encoding='utf-8')
    env = {**os.environ, 'MPLBACKEND': 'Agg', 'PYTHONHASHSEED': '0', 'PYTHONIOENCODING': 'utf-8',
           'MPLCONFIGDIR': str(Path(os.environ['TEMP']) / 'dart_wp3b_mpl_20260911')}
    for path in configs:
        assert hashlib.sha256(path.read_bytes()).hexdigest() == fingerprints[str(path.relative_to(ROOT))]
        output = OUT / path.stem
        assert not output.exists()
        print('START', path.stem, datetime.now(timezone.utc).isoformat(), flush=True)
        with (OUT / (path.stem + '.log')).open('x', encoding='utf-8') as log:
            subprocess.run([sys.executable, '-u', 'experiments/run_v2.py', '--config', str(path), '--output', str(output)],
                           cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        print('DONE', path.stem, flush=True)
    subprocess.run([sys.executable, 'experiments/compare_baselines.py', '--runs', str(OUT),
                    '--output-dir', str(OUT / 'analysis')], cwd=ROOT, env=env, check=True)
    print('COMPLETE: raw grid and automatic supplementary analysis', flush=True)


if __name__ == '__main__':
    main()
