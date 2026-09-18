"""Check delegated decisions, retained history, and resampled audit."""
import csv, hashlib, json, math, random
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
D=Path(__file__).resolve().parent
def read(n):
    with (D/n).open(encoding='utf-8-sig',newline='') as f: out=list(csv.DictReader(f))
    assert all(None not in r and all(v is not None for v in r.values()) for r in out)
    return out
def sha(n): return hashlib.sha256((D/n).read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()
old=read('20260919_WP2_SCREENING_TriTam_v0.6.csv')
new=read('20260919_WP2_SCREENING_TriTam_v0.7.csv')
assert len(old)==len(new)==668
assert [r['record_id'] for r in old]==[r['record_id'] for r in new]
ledger=json.loads((D/'20260918_WP2_DELEGATED_SCREENING_v0.1.json').read_text(encoding='utf-8'))
assert ledger['source_sha256']==hashlib.sha256((D/'20260919_WP2_SCREENING_TriTam_v0.6.csv').read_bytes()).hexdigest()
lm={r['record_id']:r for r in ledger['records']}
kept=0
for a,b in zip(old,new):
    if a['decision']:
        assert all(b[k]==v for k,v in a.items()),a['record_id']
        kept+=1
    else:
        assert b['reader']=='AI (delegated by TriTam)' and b['screening_actor']=='AI'
        assert b['delegated_by']=='TriTam' and b['delegated_on']=='2026-09-18'
        assert not b['approved_by'] and not b['approved_on'] and not b['read_date']
        assert b['review_status']=='delegated_AI_screening_pending_human_validation'
        assert b['decision']==lm[b['record_id']]['decision'] and b['reason']==lm[b['record_id']]['reason']
        for k in ('record_id','title','abstract','source_url','full_text_url','ai_evidence_basis','ai_evidence_text'):
            assert a[k]==b[k],(a['record_id'],k)
assert kept==28
assert Counter(r['decision'] for r in new)=={'include':191,'exclude':477}
assert Counter(r['decision'] for r in lm.values())=={'include':165,'exclude':475}
resolved=[lm[r['record_id']] for r in old if r['ai_suggested_decision']=='uncertain']
assert len(resolved)==16 and Counter(r['decision'] for r in resolved)=={'include':13,'exclude':3}
audit=json.loads((D/'20260918_WP2_EXCLUSION_AUDIT_v0.3.json').read_text(encoding='utf-8'))
pop=sorted(r['record_id'] for r in lm.values() if r['decision']=='exclude')
assert len(pop)==475 and audit['population_ids']==pop
assert audit['sample_ids']==random.Random(20260919).sample(pop,math.ceil(.1*len(pop)))
ac=read('20260918_WP2_EXCLUSION_AUDIT_v0.3.csv')
assert ac==audit['records'] and len(ac)==48
assert all(not r[k] for r in ac for k in ('human_check','human_reason','human_checked_by','human_checked_on'))
prior=json.loads((D/'20260918_WEEK01_VERIFICATION_v0.3.json').read_text(encoding='utf-8'))
for n,h in prior['csv_sha256_lf'].items(): assert sha(n)==h,n
receipt=dict(checked_at_utc=datetime.now(timezone.utc).isoformat(),status='passed',records=668,
 delegated_decisions=640,delegated_counts={'include':165,'exclude':475},prior_approved_records_unchanged=28,
 total_counts={'include':191,'exclude':477},blank_decisions=0,unresolved_at_title_abstract_stage=0,
 formerly_uncertain_resolved={'include_for_fulltext':13,'exclude':3},new_human_reads_claimed=0,
 new_individual_user_approvals_claimed=0,human_validation_pending=640,human_audit_completed=0,
 audit_population=475,audit_sample=48,audit_sampling_reproduced=True,
 old_csvs_BaThanh_and_consensus_scope_unchanged=True,
 output_sha256_lf={n:sha(n) for n in ('20260919_WP2_SCREENING_TriTam_v0.7.csv','20260918_WP2_EXCLUSION_AUDIT_v0.3.csv')})
(D/'20260918_WP2_DELEGATION_VERIFICATION_v0.1.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
