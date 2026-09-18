"""Bounded diagnostic A/B requested in week 01; production code stays unchanged."""
import csv
import hashlib
import json
import math
import os
import statistics
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
import numpy as np
from dart_icd_v2.families import build_family_sequence
from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.core import evaluate_predictions
from dart_icd_v2.simulation import MethodSpec, generate_cases, build_case_sequences, calibrate_case_sequences, _extra_metrics
from experiments.run_v2 import _scenario_objects

OUT=ROOT/'BaoCao/TriTam/du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1'
CONFIG=ROOT/'configs/wp3b/unbalanced_30__id_moderate.json'
METRICS=['intersection_coverage','missed_expert_mass','average_set_size','average_tree_complexity','set_precision','whole_label_rate']
def sha(b): return hashlib.sha256(b.replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()


def fresh_sequences(spec,cases,method,seed,split):
    stream={'calibration':1,'test':2}[split]
    us=np.random.default_rng([method.seed,seed,stream]).uniform(size=len(cases))
    seq=[build_family_sequence(spec.hierarchy,c.probabilities,method.family,gamma=method.gamma,
         grid_size=method.grid_size,raps_lambda=method.raps_lambda,k_reg=method.k_reg,
         max_complexity=method.max_complexity,u=float(u)) for c,u in zip(cases,us)]
    return seq,hashlib.sha256(us.tobytes()).hexdigest()


def worker(seed):
    spec=build_synthetic_hierarchy(30,'unbalanced')
    scenario=_scenario_objects(['id_moderate'])['id_moderate']
    rng=np.random.default_rng(seed)
    cal=generate_cases(spec,150,scenario,rng,'calibration')
    test=generate_cases(spec,300,scenario,rng,'test')
    dataset_hash=hashlib.sha256(json.dumps([{'p':c.probabilities,'s':sorted(c.supported),'q':c.plausibility} for c in cal+test],sort_keys=True).encode()).hexdigest()
    config=json.loads(CONFIG.read_text())
    methods=[MethodSpec(**m) for m in config['methods'] if m.get('randomize')]
    assert len(methods)==2
    out=[]
    for method in methods:
        for arm in ['fixed_u','resampled_u']:
            if arm=='fixed_u':
                cs=build_case_sequences(spec,cal,method,'calibration');ts=build_case_sequences(spec,test,method,'test')
                hashes=[hashlib.sha256(np.random.default_rng([method.seed,st]).uniform(size=n).tobytes()).hexdigest() for st,n in [(1,150),(2,300)]]
            else:
                cs,hc=fresh_sequences(spec,cal,method,seed,'calibration');ts,ht=fresh_sequences(spec,test,method,seed,'test');hashes=[hc,ht]
            index,details=calibrate_case_sequences(spec,cs,cal,method,.1,.2,dataset_seed=seed)
            preds=[frozenset(s[index]) for s in ts]
            metrics=evaluate_predictions(preds,[c.supported for c in test],[c.plausibility for c in test],spec.hierarchy)
            metrics.update(_extra_metrics(preds,test))
            out.append(dict(seed=seed,method=method.name,arm=arm,dataset_sha256=dataset_hash,u_cal_sha256=hashes[0],u_test_sha256=hashes[1],calibrated_index=index,metrics=metrics,calibration=details))
    return out


def main():
    assert os.environ.get('PYTHONHASHSEED')=='0', 'Start with explicit hash seed'
    OUT.mkdir(exist_ok=False)
    start=datetime.now(timezone.utc).isoformat();tick=time.perf_counter()
    tracked=[*sorted((ROOT/'dart_icd_v2').glob('*.py')),ROOT/'experiments/run_v2.py',ROOT/'configs/scenarios.json',CONFIG,ROOT/'governance/LOCKED_PARAMETERS.json']
    source={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in tracked}
    rows=[]
    with (OUT/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as handle, ProcessPoolExecutor(max_workers=4) as pool:
        futures={pool.submit(worker,seed):seed for seed in range(200)}
        for i,future in enumerate(as_completed(futures),1):
            block=future.result();rows.extend(block)
            handle.write(json.dumps(block,ensure_ascii=False)+'\n');handle.flush()
            if i%20==0: print('Completed',i,'/200 paired datasets',flush=True)
    rows.sort(key=lambda r:(r['seed'],r['method'],r['arm']))
    assert len(rows)==800
    assert all(len({r['dataset_sha256'] for r in rows if r['seed']==s})==1 for s in range(200))
    original=list(csv.DictReader((ROOT/'results/wp3b_confirmatory_20260911/unbalanced_30__id_moderate/simulation_v2_runs.csv').open()))
    lookup={(r['method'],int(r['seed'])):r for r in original}
    differences=[]
    for r in rows:
        if r['arm']=='fixed_u':
            for m in METRICS:
                if r['metrics'][m]!=float(lookup[r['method'],r['seed']][m]): differences.append((r['method'],r['seed'],m))
    summary=[]
    for method in sorted({r['method'] for r in rows}):
        for metric in METRICS:
            arms={a:{r['seed']:r['metrics'][metric] for r in rows if r['method']==method and r['arm']==a} for a in ['fixed_u','resampled_u']}
            stats={a:{'mean':statistics.mean(x.values()),'mcse':statistics.stdev(x.values())/math.sqrt(200)} for a,x in arms.items()}
            diffs=[arms['resampled_u'][s]-arms['fixed_u'][s] for s in range(200)]
            summary.append(dict(method=method,metric=metric,n_paired=200,**stats,paired_difference_resampled_minus_fixed=statistics.mean(diffs),paired_mcse=statistics.stdev(diffs)/math.sqrt(200)))
    assert all(sha(p.read_bytes())==source[str(p.relative_to(ROOT))] for p in tracked)
    meta=dict(status='diagnostic_not_confirmatory_replacement',started_at_utc=start,finished_at_utc=datetime.now(timezone.utc).isoformat(),elapsed_seconds=time.perf_counter()-tick,
        git_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),git_dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True)),
        python=sys.version,numpy=np.__version__,PYTHONHASHSEED='0',dataset_seeds=list(range(200)),n_calibration=150,n_test=300,alpha=.1,delta=.2,
        source_sha256_lf=source,script_sha256_lf=sha(Path(__file__).read_bytes()),u_scheme={'fixed':'[method.seed,stream]','resampled':'[method.seed,dataset_seed,stream]'},
        fixed_arm_vs_saved_grid_metric_differences=differences,
        u_cal_unique_by_arm={a:len({r['u_cal_sha256'] for r in rows if r['arm']==a}) for a in ['fixed_u','resampled_u']})
    for name,data in [('raw.json',rows),('summary.json',summary),('metadata.json',meta)]:
        (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    (OUT/'sha256_lf.json').write_text(json.dumps({p.name:sha(p.read_bytes()) for p in sorted(OUT.iterdir()) if p.is_file()},indent=2)+'\n',encoding='utf-8',newline='\n')
    print('DONE; fixed arm metric differences:',len(differences),flush=True)


if __name__=='__main__': main()
