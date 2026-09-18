"""Read-only validation of the final review package; emits its own receipt."""
import csv
import hashlib
import json
import math
import random
import re
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'BaoCao/TriTam/du_lieu'
E=D/'20260917_WP2_DATABASE_EXPORTS_v0.4'
def js(p): return json.loads(p.read_text(encoding='utf-8'))
def read(n):
    with (D/n).open(encoding='utf-8-sig',newline='') as f: out=list(csv.DictReader(f))
    assert all(None not in r and all(v is not None for v in r.values()) for r in out),n
    return out
def sha(p,lf=True):
    b=p.read_bytes()
    if lf: b=b.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
    return hashlib.sha256(b).hexdigest()

latest={}
for r in js(E/'search_log.json'): latest[r['database'],r['query_id']]=r
assert set(latest)=={(db,f'Q{i:02}') for db in ('pubmed','arxiv') for i in range(1,16)}
assert all(r['status']=='complete' and r['total_hits']==r['exported_records'] for r in latest.values())
assert sum(r['exported_records'] for r in latest.values())==375
for n,h in js(E/'sha256_lf.json').items(): assert sha(E/n)==h,n
fresh={'PubMed':set(),'arXiv':set()}
occ={'PubMed':0,'arXiv':0}
for db in ('pubmed','arxiv'):
    for i in range(1,16):
        r=latest[db,f'Q{i:02}']
        if db=='pubmed':
            ids=js(E/f'pubmed_Q{i:02}_esearch.json')['esearchresult']['idlist']
            if ids:
                root=ET.parse(E/f'pubmed_Q{i:02}_records.xml').getroot()
                assert set(ids)=={x.findtext('./MedlineCitation/PMID') for x in root.findall('PubmedArticle')}
            label='PubMed'
        else:
            ids=[]
            for p in sorted(E.glob(f'arxiv_Q{i:02}_*.xml')):
                root=ET.parse(p).getroot()
                ids.extend(re.sub(r'v\d+$','',x.findtext('{http://www.w3.org/2005/Atom}id').split('/abs/')[-1]) for x in root.findall('{http://www.w3.org/2005/Atom}entry'))
            label='arXiv'
        assert len(ids)==r['exported_records'],(db,i)
        occ[label]+=len(ids);fresh[label].update(ids)
assert {k:len(v) for k,v in fresh.items()}=={'PubMed':39,'arXiv':312}
registry=js(D/'20260917_WP2_RECORD_REGISTRY_v0.5.json')
prior=js(D/'20260917_WP2_RECORD_REGISTRY_v0.4.json')
assert len(registry)==668 and len(prior)==630
assert [r['record_id'] for r in registry]==[f'WP2-{i:03}' for i in range(1,669)]
assert all(a['record_id']==b['record_id'] and a['title']==b['title'] for a,b in zip(prior,registry))
mapped=[];seen={'PubMed':set(),'arXiv':set()}
for r in registry:
    sources=[p for p in r['provenance'] if '20260917_WP2_DATABASE_EXPORTS_v0.4' in p.get('source_file','')]
    if sources: mapped.append(r['record_id'])
    for p in sources: seen[p['database']].add(p['database_id'])
assert seen==fresh and len(mapped)==347
assert sum(int(x[4:])<=606 for x in mapped)==285
tri=read('20260919_WP2_SCREENING_TriTam_v0.6.csv')
oldtri=read('20260919_WP2_SCREENING_TriTam_v0.5.csv')
ba=read('20260919_WP2_SCREENING_BaThanh_v0.5.csv')
oldba=read('20260919_WP2_SCREENING_BaThanh_v0.4.csv')
assert len(tri)==len(ba)==668 and ba[:630]==oldba
assert all(not r['decision'] for r in ba[630:])
assert [r['record_id'] for r in tri]==[r['record_id'] for r in ba]==[r['record_id'] for r in registry]
assert all(not r['read_date'] for r in tri)
assert Counter(r['decision'] for r in tri)=={'':640,'include':26,'exclude':2}
approved_metadata_refresh=[]
for r in oldtri:
    if r['decision']:
        new=tri[int(r['record_id'][4:])-1]
        changed={k for k,v in r.items() if new[k]!=v}
        assert changed <= {'abstract','source_url','full_text_url'},(r['record_id'],changed)
        if changed: approved_metadata_refresh.append(dict(record_id=r['record_id'],fields=sorted(changed)))
proposals=js(D/'20260917_WP2_ALL_AI_SUGGESTIONS_v0.2.json')['records']
assert len(proposals)==640
counts=Counter(p['proposed_decision'] for p in proposals)
assert counts=={'include':152,'exclude':472,'uncertain':16}
for p in proposals:
    r=tri[int(p['record_id'][4:])-1]
    assert not r['decision'] and not r['reason'] and not r['approved_by'] and not r['approved_on']
    assert r['ai_assist']=='suggestion' and r['ai_suggested_decision']==p['proposed_decision']
    assert r['ai_suggested_reason']==p['reason'] and r['ai_evidence_basis']==p['evidence_basis']
    ev=p['evidence_text'];src=r['title'] if p['evidence_basis']=='title_only' else r['abstract']
    assert ev and ev.replace('\n',' ') in src.replace('\n',' '),(p['record_id'],'evidence')
    assert p['source_url']==r['source_url'] and p['source_url'].startswith(('https://','http://'))
blind=read('20260917_WP2_BLIND_READING_30_v0.2.csv')
manifest=js(D/'20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json')
assert len(blind)==30 and list(blind[0])==['title','abstract']
assert random.Random(manifest['seed']).sample(manifest['sampling_frame_ids'],30)==manifest['sample_order_ids']
byid={r['record_id']:r for r in tri}
assert blind==[{k:byid[id_][k] for k in ('title','abstract')} for id_ in manifest['sample_order_ids']]
audit=js(D/'20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json')
ex=sorted(p['record_id'] for p in proposals if p['proposed_decision']=='exclude')
assert audit['population_ids']==ex
assert random.Random(audit['seed']).sample(ex,math.ceil(len(ex)*.1))==audit['sample_ids']
auditcsv=read('20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv')
assert len(auditcsv)==48 and [r['record_id'] for r in auditcsv]==audit['sample_ids']
for r,c in zip(audit['records'],auditcsv):
    assert all(r[k]==v for k,v in c.items())
    assert r['ai_second_check']=='supports_exclusion_AI_only'
    assert all(not r[k] for k in ('human_check','human_reason','human_checked_by','human_checked_on'))
    assert r['abstract_sha256']==hashlib.sha256(r['abstract'].encode()).hexdigest()
    assert r['abstract']==byid[r['record_id']]['abstract']
gov=js(D/'20260916_GOVERNANCE_DOCX_AUDIT_v0.1.json')
# Governance advanced in an upstream commit; preserve old receipt and verify
# the current files against that specific committed state, not a new blind hash.
upstream='e30a231'
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
assert head.startswith(upstream),head
governance_changes=[]
for p,h in gov['governance_sha256_before'].items():
    rel=p.replace(chr(92),'/')
    blob=subprocess.check_output(['git','show',upstream+':'+rel],cwd=ROOT)
    expected=hashlib.sha256(blob.replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()
    assert sha(ROOT/p)==expected,p
    if sha(ROOT/p,False)!=h:
        governance_changes.append(dict(path=rel,previous_sha256=h,current_sha256=sha(ROOT/p,False),source_commit=head))
with (ROOT/'governance/DEVIATION_LOG.csv').open(encoding='utf-8-sig',newline='') as stream:
    deviations={r['id']:r for r in csv.DictReader(stream)}
assert 'Scientifically accepted on 2026-09-16' in deviations['DEV-008']['impact']
assert 'keep the of-record results; do not change the generator' in deviations['DEV-012']['approved_by']
for obj in [gov,js(D/'20260918_WP3B_ANALYSIS_v1.1.json'),js(D/'20260918_WP3B_RANDOMIZED_U_AB_v0.1/metadata.json')]:
    for p,h in obj['source_sha256_lf'].items(): assert sha(ROOT/p)==h,p
tracked=subprocess.check_output(['git','diff','--name-only'],cwd=ROOT,text=True).splitlines()
assert tracked==['.gitignore'],tracked
subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
names=['20260919_WP2_SCREENING_TriTam_v0.6.csv','20260919_WP2_SCREENING_BaThanh_v0.5.csv','20260917_WP2_BLIND_READING_30_v0.2.csv','20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv']
receipt=dict(checked_at_utc=datetime.now(timezone.utc).isoformat(),status='passed',completed_public_queries=30,
 query_occurrences=occ,unique_per_database={k:len(v) for k,v in fresh.items()},cross_database_mapped_unique=len(mapped),
 registry=668,prior_ids_preserved=630,previously_approved_decisions_preserved=28,new_approvals=0,
 pending_decisions=640,proposal_counts=dict(counts),approved_metadata_refresh=approved_metadata_refresh,first_pass_evidence_basis_counts=dict(Counter(p['evidence_basis'] for p in proposals)),
 blind_sample_reproduced=True,blind_frame_count=len(manifest['sampling_frame_ids']),blind_records=30,
 provisional_exclusion_sample_reproduced=True,provisional_exclusion_sample=48,ai_second_look_records=48,human_audit_records_completed=0,
 BaThanh_historical_rows_preserved=630,new_BaThanh_decisions=0,production_hashes_unchanged=True,governance_matches_reviewed_upstream_commit=True,governance_changes_since_prior_receipt=governance_changes,head=head,DEV008_scientifically_accepted=True,DEV012_keep_of_record_generator_unchanged=True,
 raw_grids_hashes_unchanged=True,tracked_modifications=tracked,csv_sha256_lf={n:sha(D/n) for n in names})
(D/'20260918_WEEK01_VERIFICATION_v0.3.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
