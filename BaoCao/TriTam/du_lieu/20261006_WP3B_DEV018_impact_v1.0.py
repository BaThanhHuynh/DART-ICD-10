"""Read-only paired DEV-018 impact analysis. No simulations or merged all_runs inputs.

Usage: python this_file.py --output NEW_JSON
"""
import argparse, ast, csv, hashlib, json, math, statistics, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NEW = ROOT / 'results/wp3b_dev018_supplementary_20260929'
BASE = ROOT / 'results/wp3b_confirmatory_20260911'
METRICS = ['average_set_size', 'set_precision', 'intersection_coverage', 'missed_expert_mass']
SCENARIOS = ['high_ambiguity','id_moderate','long_tail','ood_cross_chapter','overconfident_shift','q_mismatch']

def sha(path):
    return hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()

def stat(values):
    if len(values)!=200 or not all(math.isfinite(x) for x in values):
        raise ValueError('Expected 200 finite paired observations')
    return {'mean':statistics.mean(values),'mcse':statistics.stdev(values)/math.sqrt(len(values))}

def select(path, method):
    with path.open(encoding='utf-8-sig',newline='') as f: allrows=list(csv.DictReader(f))
    rows=[r for r in allrows if r['method']==method]
    if len(rows)!=200 or {int(r['seed']) for r in rows}!=set(range(200)):
        raise ValueError(f'Missing/duplicate seeds: {path} {method}')
    return {int(r['seed']):r for r in rows}

def generator_ast(commit):
    src=subprocess.check_output(['git','show',commit+':dart_icd_v2/simulation.py'],cwd=ROOT,text=True,encoding='utf-8')
    nodes=ast.parse(src).body
    names={'_zipf_weights','_frequency_group','_choose_related_label','_simulate_latent_supported','_simulate_annotators','_distractor_for_mode','_model_probabilities','generate_cases','Scenario','SyntheticCase'}
    found={n.name:ast.dump(n,include_attributes=False) for n in nodes if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in names}
    if len(found)!=len(names): raise ValueError('Missing generator definition')
    return found

def analyze():
    manifest=json.loads((NEW/'SUPPLEMENTARY_RUN.json').read_text())
    expected={f'unbalanced_{n}__{s}' for n in [30,40] for s in SCENARIOS}
    if manifest['status']!='complete' or {r['cell'] for r in manifest['cells']}!=expected or len(manifest['cells'])!=12:
        raise ValueError('Incomplete supplementary manifest')
    hashes={}; records=[]; provenance=[]; checked_commits={}
    config_keys=['hierarchies','scenarios','repetitions','seed_offset','n_calibration','n_test','alpha_values','delta_values']
    invariant=['seed','scenario','hierarchy','n_labels','tree_shape','n_calibration','n_test','alpha','delta','family','calibration_mode','grid_size','raps_lambda','k_reg','gamma']
    for cell in sorted(expected):
        nm=NEW/cell/'run_metadata.json';bm=BASE/cell/'run_metadata.json'
        nmeta=json.loads(nm.read_text());bmeta=json.loads(bm.read_text())
        for k in config_keys:
            if nmeta['config_snapshot'][k]!=bmeta['config_snapshot'][k]:raise ValueError(f'Config mismatch {cell} {k}')
        if nmeta['numpy_version']!=bmeta['numpy_version'] or nmeta['python_version']!=bmeta['python_version']:raise ValueError('Runtime mismatch')
        if str(nmeta['PYTHONHASHSEED'])!='0':raise ValueError('Unexpected new hashseed')
        for k in ['dart_icd_v2/core.py','dart_icd_v2/hierarchy.py','configs/scenarios.json']:
            if nmeta['source_sha256'][k]!=bmeta['source_sha256'][k]:raise ValueError('Dataset dependency mismatch '+k)
        pair=(bmeta['git_commit'],nmeta['git_commit'])
        if pair not in checked_commits:
            if generator_ast(pair[0])!=generator_ast(pair[1]):raise ValueError('Generator AST differs')
            checked_commits[pair]=True
        nr=NEW/cell/'simulation_v2_runs.csv';br=BASE/cell/'simulation_v2_runs.csv'
        legacy=next(x['raw_sha256'] for x in manifest['cells'] if x['cell']==cell)
        raw=nr.read_bytes().replace(b'\r\n',b'\n')
        if legacy not in {hashlib.sha256(raw).hexdigest(),hashlib.sha256(raw.replace(b'\n',b'\r\n')).hexdigest()}:raise ValueError('New raw manifest mismatch')
        for path in [nm,bm,nr,br]:hashes[str(path.relative_to(ROOT))]=sha(path)
        provenance.append({'cell':cell,'baseline_commit':pair[0],'supplement_commit':pair[1],'baseline_dirty':bmeta['git_dirty'],'supplement_dirty':nmeta['git_dirty'],'baseline_hashseed':bmeta.get('PYTHONHASHSEED'),'supplement_hashseed':nmeta['PYTHONHASHSEED'],'matched_dataset_config':True,'matched_generator_AST':True})
        for family in ['aps','raps']:
            newmethod=family+'_rand_dual';basemethod=family+'_dual'
            x=select(nr,newmethod);y=select(br,basemethod)
            for seed in range(200):
                for key in invariant:
                    if x[seed][key]!=y[seed][key]:raise ValueError(f'Pair mismatch {cell} {seed} {key}')
                if x[seed]['n_calibration']!='150' or x[seed]['n_test']!='300' or float(x[seed]['alpha'])!=.1 or float(x[seed]['delta'])!=.2:raise ValueError('Unexpected confirmatory size/level')
                if x[seed]['randomize']!='True' or y[seed]['randomize']!='False':raise ValueError('Wrong randomization contrast')
            rec={'cell':cell,'new_method':newmethod,'baseline_method':basemethod,'n_pairs':200,'metrics':{}}
            for metric in METRICS:
                a=[float(x[i][metric]) for i in range(200)];b=[float(y[i][metric]) for i in range(200)]
                sa,sb=stat(a),stat(b);delta=stat([u-v for u,v in zip(a,b)])
                if sb['mean']!=0:
                    ratio=sa['mean']/sb['mean'];influence=[100*(u-ratio*v)/sb['mean'] for u,v in zip(a,b)]
                    relative={'percent':100*(ratio-1),'mcse_percentage_points_delta_method':stat(influence)['mcse']}
                else:relative=None
                rec['metrics'][metric]={'new':sa,'baseline':sb,'paired_difference':delta,'relative_ratio_of_means':relative}
            records.append(rec)
    return {'date':'2026-10-06','classification':'supplementary','of_record':False,'rerun_performed':False,'rows':records,'paired_method_cells':24,'dataset_cells':12,'seed_range':[0,199],'total_paired_comparisons':4800,'mcse_definition':'sample SD across 200 seeds (ddof=1) / sqrt(200); paired difference uses within-seed subtraction. Relative percentage is ratio of means, not mean per-seed percentage; MCSE via paired delta-method influence. No multiple-comparison adjustment.','dataset_pairing_basis':'Matched dataset configs, runtime, dependency hashes and generator AST at recorded commits; paired seed join authorized in task4.6. Historical runs are dirty and baseline PYTHONHASHSEED missing: no new byte-level dataset replay claimed.','input_sha256_lf':hashes,'provenance':provenance,'comparators_not_in_G2':True,'verdict_generated':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True,type=Path);args=p.parse_args()
    if args.output.exists():raise FileExistsError('Refusing overwrite')
    result=analyze()
    with args.output.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
    print('PASS: 12 cells, 24 contrasts, 4800 matched seed comparisons; four metrics; no simulation rerun.')
