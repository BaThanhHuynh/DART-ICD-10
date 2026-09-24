"""Build an isolated review candidate; never patch the working production tree."""
import difflib
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'BaoCao/TriTam/du_lieu'
C=ROOT/'results/scratch/dev018_review_candidate_20260922'
assert not C.exists(),'Do not overwrite a prior candidate'
C.mkdir(parents=True)
for name in ('dart_icd_v2','experiments','tests','configs','governance'):
    shutil.copytree(ROOT/name,C/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for name in ('pyproject.toml','README.md'):
    shutil.copy2(ROOT/name,C/name)
for name in ('results/confirmatory/decision_table.csv',
             'BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md',
             'docs/DECISION_WP3.md'):
    (C/name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT/name,C/name)
paths=['dart_icd_v2/simulation.py','experiments/run_v2.py']
patches=[];hashes={}
for name in paths:
    src=(ROOT/name).read_text(encoding='utf-8')
    dst=src
    if name.endswith('simulation.py'):
        dst=dst.replace('    split: str,\n) -> list[tuple[frozenset[str], ...]]:', '    split: str,\n    dataset_seed: int = 0,\n) -> list[tuple[frozenset[str], ...]]:')
        dst=dst.replace('seed, so a run is reproducible and the two splits never share draws.', 'and dataset seeds, so dataset repetitions resample U while APS/RAPS\n    with the same method seed retain common draws within each split.')
        dst=dst.replace('np.random.default_rng([method.seed, stream])','np.random.default_rng([method.seed, dataset_seed, stream])')
        dst=dst.replace('spec, calibration_cases, method, "calibration"\n', 'spec, calibration_cases, method, "calibration", dataset_seed=dataset_seed\n')
        dst=dst.replace('build_case_sequences(spec, test_cases, method, "test")','build_case_sequences(spec, test_cases, method, "test", dataset_seed=dataset_seed)')
    else:
        dst=dst.replace('spec, calibration_cases, method, "calibration"\n','spec, calibration_cases, method, "calibration", dataset_seed=task["seed"]\n')
        dst=dst.replace('build_case_sequences(spec, test_cases, method, "test")','build_case_sequences(spec, test_cases, method, "test", dataset_seed=task["seed"])')
    assert dst!=src,name
    (C/name).write_text(dst,encoding='utf-8',newline='\n')
    patches.extend(difflib.unified_diff(src.splitlines(True),dst.splitlines(True),fromfile='a/'+name,tofile='b/'+name))
    hashes[name]=dict(before=hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),candidate=hashlib.sha256((C/name).read_bytes()).hexdigest())
(D/'20260922_DEV018_CANDIDATE_v0.1.patch').write_text(''.join(patches),encoding='utf-8',newline='\n')
(D/'20260922_DEV018_CANDIDATE_v0.1.json').write_text(json.dumps(dict(status='isolated_review_candidate_not_production_not_signed',source_commit='29cfb28',hashes=hashes),indent=2)+'\n',encoding='utf-8')
print('Candidate prepared in ignored scratch; production U code unchanged.')
