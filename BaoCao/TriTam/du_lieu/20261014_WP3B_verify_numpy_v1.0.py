"""Independent NumPy check of saved impact statistics; works without Git history.
Run from any directory. Requires raw results and saved impact JSON in repo layout.
Does not re-certify generator AST or dataset pairing; those remain the v1.0 checks.
"""
import csv, hashlib, json, platform
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'BaoCao/TriTam/du_lieu/20261006_WP3B_DEV018_IMPACT_v1.0.json'
def sha(p):return hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
def main():
 d=json.loads(P.read_text(encoding='utf-8')); errors=[]; count=0; worst=0.; relcount=0
 for name,expected in d['input_sha256_lf'].items():
  if sha(ROOT/name)!=expected:raise ValueError('Input hash differs: '+name)
 assert len(d['rows'])==24
 for rec in d['rows']:
  arrays=[]
  for directory,method in [('wp3b_dev018_supplementary_20260929',rec['new_method']),('wp3b_confirmatory_20260911',rec['baseline_method'])]:
   with (ROOT/'results'/directory/rec['cell']/'simulation_v2_runs.csv').open(encoding='utf-8-sig',newline='') as f: rows=[r for r in csv.DictReader(f) if r['method']==method]
   assert len(rows)==200 and {int(r['seed']) for r in rows}==set(range(200))
   arrays.append(sorted(rows,key=lambda r:int(r['seed'])))
  for metric,stats in rec['metrics'].items():
   a,b=[np.array([float(r[metric]) for r in rows]) for rows in arrays]
   assert np.isfinite(a).all() and np.isfinite(b).all()
   for name,x in [('new',a),('baseline',b),('paired_difference',a-b)]:
    for field,value in [('mean',float(x.mean())),('mcse',float(x.std(ddof=1)/np.sqrt(200)))]:
     err=abs(value-stats[name][field]);worst=max(worst,err);count+=1
     if err>1e-12:errors.append((rec['cell'],metric,name,field,err))
   ratio=a.mean()/b.mean(); influence=100*(a-ratio*b)/b.mean()
   for field,value in [('percent',100*(ratio-1)),('mcse_percentage_points_delta_method',influence.std(ddof=1)/np.sqrt(200))]:
    err=abs(float(value)-stats['relative_ratio_of_means'][field]);worst=max(worst,err);relcount+=1
    if err>1e-12:errors.append((rec['cell'],metric,field,err))
 assert count==576 and relcount==192
 print('Independent raw-data NumPy verification')
 print('Python:',platform.python_version(),'NumPy:',np.__version__)
 print('Impact JSON SHA256 LF:',sha(P))
 print('Input LF hashes matched:',len(d['input_sha256_lf']))
 print('Method-cell contrasts: 24; paired seeds per contrast: 200')
 print('Mean/MCSE values checked:',count)
 print('Relative effect/MCSE values checked:',relcount)
 print('Maximum absolute difference:',format(worst,'.17g'))
 print('Tolerance: 1e-12; failures:',len(errors))
 print('Scope: numerical verification only; no Git calls, no simulations, no source/data writes.')
 if errors:raise AssertionError(errors)
 print('PASS')
if __name__=='__main__':main()
