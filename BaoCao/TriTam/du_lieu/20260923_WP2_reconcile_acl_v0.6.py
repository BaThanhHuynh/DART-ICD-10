"""Append ACL records after exact normalized title or authoritative identifier matching."""
import csv,json,re,unicodedata,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent;E=D/'20260923_WP2_ACL_EXPORT_v0.4'
def j(n):return json.loads((D/n).read_text(encoding='utf-8'))
def c(n):
 with (D/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
norm=lambda s:re.sub(r'[^\w]','',unicodedata.normalize('NFKC',s).casefold())
reg=j('20260917_WP2_RECORD_REGISTRY_v0.5.json');s=c('20260923_WP2_SCREENING_TriTam_v0.10.csv');b=c('20260919_WP2_SCREENING_BaThanh_v0.5.csv')
unique={}
for p in sorted(E.glob('Q*_records.json')):
 for r in json.loads(p.read_text(encoding='utf-8')):
  k=r['anthology_id'];unique.setdefault(k,dict(record=r,queries=[]))['queries'].append(p.name[:3])
mapping=[]
for aid,item in unique.items():
 r=item['record'];hits=[x for x in reg if norm(x['title'])==norm(r['title']) or aid in json.dumps(x,ensure_ascii=False) or (r.get('doi') and r['doi'] in json.dumps(x,ensure_ascii=False))]
 assert len(hits)<=1,(aid,'identity conflict')
 new=not hits
 if new:
  rid=f'WP2-{max(int(x["record_id"].split("-")[1]) for x in reg)+1:03}'
  target=dict(record_id=rid,title=r['title'],provenance=[],identity_keys=['acl:'+aid]);reg.append(target)
  url='https://aclanthology.org/'+aid+'/'
  n=dict.fromkeys(s[0],'');n.update(record_id=rid,title=r['title'],abstract=r['abstract'],source_url=url,full_text_url=url.rstrip('/')+'.pdf',review_status='awaiting_human_read',priority='new_ACL_Q14',human_read_date_status='not_reported');s.append(n)
  n=dict.fromkeys(b[0],'');n.update(record_id=rid,title=r['title'],authors='; '.join(r['authors']),year=r['year'],source_url=url,reader='BaThanh',full_text_url=url.rstrip('/')+'.pdf',notes='New ACL metadata only; decision/read_date blank.');b.append(n)
 else:target=hits[0];rid=target['record_id']
 target['provenance'].append(dict(database='ACL Anthology',database_id=aid,query_ids=item['queries'],export='20260923_WP2_ACL_EXPORT_v0.4',snapshot_commit='3ea0b566dfaee462915563ef1bd0f6586257b384',**r))
 mapping.append(dict(anthology_id=aid,record_id=rid,new=new,queries=item['queries']))
save('20260923_WP2_RECORD_REGISTRY_v0.6.json',reg)
save('20260923_WP2_ACL_RECONCILIATION_v0.2.json',dict(matches=mapping,registry_total=len(reg),matching='normalized title OR exact ACL ID/DOI, conflicts rejected',query_occurrences=sum(len(x['queries']) for x in unique.values()),unique=len(unique)))
jobs=[dict(name='Screening11',dest='20260923_WP2_SCREENING_TriTam_v0.11.csv',rows=s),dict(name='BaThanh06',dest='20260923_WP2_SCREENING_BaThanh_v0.6.csv',rows=b)]
Path('C:/Users/Tam/AppData/Local/Temp/dart_wp2_20260909/audit_confirmation_input.json').write_text(json.dumps(jobs,ensure_ascii=False),encoding='utf-8')
p=j('20260923_WP2_PRISMA_PARTIAL_v0.8.json')
p.update(registry_total=len(reg),decision_pending=sum(not x['decision'] for x in s),acl_v1_1_identified=len(unique),acl_query_occurrences=sum(len(x['queries']) for x in unique.values()),acl_snapshot_paper_records=127851,acl_new_ids=[x['record_id'] for x in mapping if x['new']],acl_matching_existing_ids=[x['record_id'] for x in mapping if not x['new']],acl_scope='15 protocol v1.1 queries, title+abstract exact normalized phrases on pinned official 2026-09-09 snapshot; not website search or fulltext search',status='three_public_sources_exported_four_access_unconfirmed_review_partial')
p['database_query_completion']['ACL Anthology']=dict(complete=15,planned=15)
p['complete_database_unique_totals']['ACL Anthology']=len(unique)
p['fresh_unique_mapped_records_scope']='PubMed/arXiv original batch only; ACL counted separately with cross-registry reconciliation.'
save('20260923_WP2_PRISMA_PARTIAL_v0.9.json',p)
print(json.dumps(mapping,ensure_ascii=False))
