"""Separate-process probe: fixed NumPy seed, varied Python hash seed; no source edits."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))


def child():
    import numpy as np
    from dart_icd_v2.hierarchy import build_synthetic_hierarchy
    from dart_icd_v2.simulation import generate_cases
    from experiments.run_v2 import _scenario_objects, _task_worker
    scenario = _scenario_objects(['high_ambiguity'])['high_ambiguity']
    spec = build_synthetic_hierarchy(30,'unbalanced')
    rng = np.random.default_rng(0)
    cases = generate_cases(spec,150,scenario,rng,'calibration') + generate_cases(spec,300,scenario,rng,'test')
    canonical = [dict(primary=c.primary,supported=sorted(c.supported),plausibility=c.plausibility,
                      probabilities=c.probabilities,latent_supported=sorted(c.latent_supported)) for c in cases]
    fingerprint = hashlib.sha256(json.dumps(canonical,sort_keys=True).encode()).hexdigest()
    config = json.loads((ROOT/'configs/wp3b/unbalanced_30__high_ambiguity.json').read_text())
    old = json.loads((ROOT/'configs/confirmatory/unbalanced_30__high_ambiguity.json').read_text())
    scenarios = json.loads((ROOT/'configs/scenarios.json').read_text())
    task = dict(n_labels=30,shape='unbalanced',scenario='high_ambiguity',scenario_values=scenarios['high_ambiguity'],
                seed=0,n_calibration=150,n_test=300,methods=config['methods'],alpha=0.1,delta=0.2)
    rows = _task_worker(task)
    task['methods'] = old['methods']
    old_rows = _task_worker(task)
    by_method = {r['method']:r for r in rows}
    assert all(r == by_method[r['method']] for r in old_rows)
    print(json.dumps({'hash_seed':os.environ['PYTHONHASHSEED'],'case_sha256':fingerprint,
                      'method_addition_invariance_seed0':True,'flat':by_method['flat_dual']},sort_keys=True))


def main():
    runs=[]
    for seed in ['0','0','1']:
        env={**os.environ,'PYTHONHASHSEED':seed,'MPLBACKEND':'Agg','PYTHONIOENCODING':'utf-8'}
        p=subprocess.run([sys.executable,str(Path(__file__).resolve()),'child'],cwd=ROOT,env=env,capture_output=True,text=True,check=True)
        runs.append(json.loads(p.stdout))
    assert runs[0] == runs[1]
    assert runs[0]['case_sha256'] != runs[2]['case_sha256']
    import csv
    raw=next(r for r in csv.DictReader((ROOT/'results/wp3b_confirmatory_20260911/unbalanced_30__high_ambiguity/simulation_v2_runs.csv').open()) if r['method']=='flat_dual' and r['seed']=='0')
    for metric in ['intersection_coverage','missed_expert_mass','average_set_size','set_precision']:
        assert float(raw[metric]) == runs[0]['flat'][metric]
    result={'status':'hashseed_sensitivity_reproduced','numpy_dataset_seed':0,'calibration':150,'test':300,
            'same_hashseed_repeat_exact':True,'adding_methods_preserves_original_methods_in_each_process':True,
            'hash0_matches_completed_grid_seed0':True,
            'mechanism':'simulation._simulate_annotators consumes rng.random() while iterating unsorted latent_supported frozenset; hash iteration can assign draws to different labels.',
            'historical_hashseed':'unknown: old metadata did not record it; this probe does not prove the sole cause of every historical difference',
            'runs':runs}
    target=ROOT/'BaoCao/TriTam/du_lieu/20260912_WP3B_HASHSEED_PROBE_v1.0.json'
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='runs'},indent=2))


if __name__=='__main__':
    child() if len(sys.argv)>1 else main()
