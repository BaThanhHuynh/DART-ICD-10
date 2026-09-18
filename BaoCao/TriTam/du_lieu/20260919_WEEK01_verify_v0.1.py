"""Read-only checks of week-01 artifacts; writes a separate verification receipt."""
import csv
import hashlib
import json
import random
import math
import statistics
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'BaoCao/TriTam/du_lieu'
def js(name): return json.loads((D/name).read_text(encoding='utf-8'))
def rows(name):
    with (D/name).open(encoding='utf-8-sig', newline='') as f:
        out=list(csv.DictReader(f))
    assert all(None not in r for r in out)
    return out
def sha(path, lf=False):
    b=path.read_bytes()
    if lf:b=b.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
    return hashlib.sha256(b).hexdigest()

old=js('20260911_WP2_RECORD_REGISTRY_v0.3.json')
new=js('20260917_WP2_RECORD_REGISTRY_v0.4.json')
assert len(old)==606 and len(new)==630
assert [r['record_id'] for r in new]==[f'WP2-{i:03}' for i in range(1,631)]
checkpoint=js('20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_RECORD_REGISTRY_v0.4.json')
assert all(a['title']==b['title'] and a['record_id']==b['record_id'] for a,b in zip(checkpoint,new))
assert all(a['title']==b['title'] and a['record_id']==b['record_id'] for a,b in zip(old,new))
tri=rows('20260919_WP2_SCREENING_TriTam_v0.4.csv')
ba=rows('20260919_WP2_SCREENING_BaThanh_v0.4.csv')
assert len(tri)==len(ba)==630
assert [r['record_id'] for r in tri]==[r['record_id'] for r in ba]==[r['record_id'] for r in new]
assert ba[:606]==rows('20260912_WP2_SCREENING_BaThanh_v0.3.csv')
assert all(not r['decision'] for r in ba[606:])
assert sum(bool(r['decision']) for r in tri)==20
assert sum(r['decision']=='include' for r in tri)==18
assert sum(r['decision']=='exclude' for r in tri)==2
assert all(not r['read_date'] for r in tri)
assert all(r['approved_by']=='TriTam' and r['approved_on']=='2026-09-16' for r in tri[:20])
assert all(not r['approved_by'] and not r['approved_on'] for r in tri[20:])
assert sum(bool(r['ai_suggested_decision']) and not r['decision'] for r in tri)==8
con=rows('20260917_WP2_SCREENING_CONSENSUS_v1.1.csv')
conold=rows('20260911_WP2_SCREENING_CONSENSUS_v1.0.csv')
assert len(con)==20
assert [{k:r[k] for k in conold[0]} for r in con]==conold
assert all(r['TriTam_confirmation']=='agree' and r['independent_human_read_verified']=='no' for r in con)
blind=rows('20260917_WP2_BLIND_READING_30_v0.1.csv')
assert len(blind)==30 and list(blind[0])==['title','abstract']
assert blind==js('20260917_WP2_REVIEW_INPUTS_v0.4.json')['blind']
manifest=js('20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json')
assert random.Random(manifest['seed']).sample(manifest['sampling_frame_ids'],30)==manifest['sample_order_ids']
byid={r['record_id']:r for r in tri}
assert blind==[{k:byid[rid][k] for k in ['title','abstract']} for rid in manifest['sample_order_ids']]
audit=js('20260916_GOVERNANCE_DOCX_AUDIT_v0.1.json')
for path,h in audit['governance_sha256_before'].items(): assert sha(ROOT/path)==h,path
for path,h in audit['source_sha256_lf'].items(): assert sha(ROOT/path,True)==h,path
analysis=js('20260918_WP3B_ANALYSIS_v1.1.json')
for path,h in analysis['source_sha256_lf'].items(): assert sha(ROOT/path,True)==h,path
meta=js('20260918_WP3B_RANDOMIZED_U_AB_v0.1/metadata.json')
for path,h in meta['source_sha256_lf'].items(): assert sha(ROOT/path,True)==h,path
assert not meta['fixed_arm_vs_saved_grid_metric_differences']
assert meta['u_cal_unique_by_arm']=={'fixed_u':1,'resampled_u':200}
raw=js('20260918_WP3B_RANDOMIZED_U_AB_v0.1/raw.json')
assert len(raw)==800
lookup={(r['method'],r['arm'],r['seed']):r for r in raw}
assert len(lookup)==800
for seed in range(200):
    block=[r for r in raw if r['seed']==seed]
    assert len(block)==4 and len({r['dataset_sha256'] for r in block})==1
    for arm in ['fixed_u','resampled_u']:
        assert len({r['u_cal_sha256'] for r in block if r['arm']==arm})==1
        assert len({r['u_test_sha256'] for r in block if r['arm']==arm})==1
for row in js('20260918_WP3B_RANDOMIZED_U_AB_v0.1/summary.json'):
    values={arm:[lookup[row['method'],arm,seed]['metrics'][row['metric']] for seed in range(200)] for arm in ['fixed_u','resampled_u']}
    for arm,x in values.items():
        assert math.isclose(sum(x)/200,row[arm]['mean'],abs_tol=1e-12)
        assert math.isclose(statistics.stdev(x)/math.sqrt(200),row[arm]['mcse'],abs_tol=1e-12)
    diffs=[a-b for a,b in zip(values['resampled_u'],values['fixed_u'])]
    assert math.isclose(sum(diffs)/200,row['paired_difference_resampled_minus_fixed'],abs_tol=1e-12)
    assert math.isclose(statistics.stdev(diffs)/math.sqrt(200),row['paired_mcse'],abs_tol=1e-12)
tracked=subprocess.check_output(['git','diff','--name-only'],cwd=ROOT,text=True).splitlines()
assert tracked==['.gitignore'],tracked
files=['20260919_WP2_SCREENING_TriTam_v0.4.csv','20260919_WP2_SCREENING_BaThanh_v0.4.csv','20260917_WP2_SCREENING_CONSENSUS_v1.1.csv','20260917_WP2_BLIND_READING_30_v0.1.csv']
receipt=dict(checked_at_utc=datetime.now(timezone.utc).isoformat(),status='passed',registry=630,old_ids_preserved=606,new_ids=24,checkpoint_ids_preserved=629,
             decisions_approved=20,decision_pending=610,draft_suggestions_pending=8,blind_records=30,
             BaThanh_historical_rows_unchanged=True,consensus_historical_columns_unchanged=True,
             governance_and_production_hashes_unchanged=True,raw_grids_hashes_unchanged=True,
             blind_sampling_reproduced=True,ab_pairing_and_summary_recomputed=True,
             tracked_modifications=tracked,csv_sha256_lf={n:sha(D/n,True) for n in files})
(D/'20260919_WEEK01_VERIFICATION_v0.1.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
