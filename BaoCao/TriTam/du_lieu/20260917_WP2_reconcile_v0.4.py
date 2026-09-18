"""Extend immutable IDs, prepare extraction-only reading sheets and blind sample."""
import csv
import hashlib
import json
import math
import random
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3];D=ROOT/'BaoCao/TriTam/du_lieu';F=ROOT/'BaoCao/TriTam/file_nop'
OUT=D/'20260917_WP2_DATABASE_EXPORTS_v0.4'
OLD=D/'20260911_WP2_RECORD_REGISTRY_v0.3.json'
CHECKPOINT=D/'20260916_WP2_PARTIAL_CHECKPOINT/20260917_WP2_RECORD_REGISTRY_v0.4.json'
CP=r'\bconformal[\s-]+(?:prediction|inference|risk|classification|regression)\b|\b(?:prediction|predictive)[\s-]+sets?\b|\brisk[\s-]+controlling[\s-]+prediction\b'
PRIORITY={'WP2-'+s for s in ['114','542','109','518','153','579','028','328']}
SUGGESTIONS={
'WP2-114':('include','Medical summarization có hai controller omission/hallucination; liên quan (c),(d). Giữ để đọc toàn văn, chưa xác minh guarantee từ abstract.'),
'WP2-542':('include','Abstract nêu multimodal EHR, ICD và multi-label conformal; gần miền (b),(d). Cần rà cấu trúc hierarchy và mức guarantee, không suy ra từ tên.'),
'WP2-109':('include','So RCPS/CRC per-organ recall dưới domain shift, nêu kết quả âm; liên quan (c) và giới hạn OOD. Không chuyển sang guarantee DART.'),
'WP2-518':('include','FDR/FNR medical segmentation bằng CRC, liên quan (c). Abstract trộn kỳ vọng và xác suất cao; giữ để kiểm toàn văn ở tuần sau.'),
'WP2-153':('include','Loss-controlling prediction phân biệt risk kỳ vọng với loss của test object; liên quan (c) và phép đối chiếu guarantee. Cần kiểm định nghĩa chính xác.'),
'WP2-579':('include','Two-stage risk control dùng LTT/CRC cho ranked retrieval; liên quan (c), khác multi-risk đồng thời và target chuyên gia của DART.'),
'WP2-028':('include','Online risk control và multiple risks, liên quan (c). Guarantee online/time-average cần phân biệt với guarantee từng test và OOD của DART.'),
'WP2-328':('include','K-RCPS đa chiều với tối ưu convex và CT denoising; liên quan (b),(c). Hình ảnh/interval khác output tập ICD; chưa xác minh toàn văn.')}
def sha(p):return hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()
def save(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def text(e):return ''.join(e.itertext()) if e is not None else ''
def norm(s):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',s).casefold())


def main():
    source_registry=CHECKPOINT if CHECKPOINT.exists() else OLD
    registry=json.loads(source_registry.read_text(encoding='utf-8'));assert len(registry)>=606
    stable={r['record_id']:json.loads(json.dumps(r)) for r in registry}
    initial={r['record_id']:json.loads(json.dumps(r)) for r in json.loads(OLD.read_text(encoding='utf-8'))}
    log=json.loads((OUT/'search_log.json').read_text());latest={(e['database'],e['query_id']):e for e in log}
    raw=[]
    for p in sorted(OUT.glob('pubmed_*_records.xml')):
        qid=p.name.split('_')[1]
        assert latest['pubmed',qid]['status']=='complete'
        for e in ET.parse(p).getroot():
            a=e.find('MedlineCitation/Article');pmid=e.findtext('MedlineCitation/PMID')
            ids={x.get('IdType'):x.text for x in e.findall('PubmedData/ArticleIdList/ArticleId')}
            raw.append(dict(database='PubMed',database_id=pmid,query=qid,title=text(a.find('ArticleTitle')),
                abstract=' '.join(text(x) for x in a.findall('Abstract/AbstractText')),
                authors='; '.join(' '.join(filter(None,[x.findtext('ForeName'),x.findtext('LastName'),x.findtext('CollectiveName')])) for x in a.findall('AuthorList/Author')),
                year=a.findtext('Journal/JournalIssue/PubDate/Year') or a.findtext('Journal/JournalIssue/PubDate/MedlineDate') or '',doi=(ids.get('doi') or '').casefold(),arxiv_id='',source_url=f'https://pubmed.ncbi.nlm.nih.gov/{pmid}/',full_text_url='',source_file=str(p.relative_to(ROOT)).replace('\\','/'),export_version='v0.4'))
    atom='{http://www.w3.org/2005/Atom}'
    for p in sorted(OUT.glob('arxiv_Q*.xml')):
        qid=p.name.split('_')[1]
        if latest.get(('arxiv',qid),{}).get('status')!='complete':continue
        for e in ET.parse(p).getroot().findall(atom+'entry'):
            url=e.findtext(atom+'id');aid=re.sub(r'v\d+$','',url.rsplit('/abs/',1)[-1])
            raw.append(dict(database='arXiv',database_id=aid,query=qid,title=' '.join(e.findtext(atom+'title').split()),abstract=e.findtext(atom+'summary'),
                authors='; '.join(x.findtext(atom+'name') for x in e.findall(atom+'author')),year=e.findtext(atom+'published')[:4],doi=(e.findtext('{http://arxiv.org/schemas/atom}doi') or '').casefold(),arxiv_id=aid,
                source_url=url,full_text_url=next((x.get('href') for x in e.findall(atom+'link') if x.get('title')=='pdf'),''),categories=[x.get('term') for x in e.findall(atom+'category')],updated=e.findtext(atom+'updated'),source_file=str(p.relative_to(ROOT)).replace('\\','/'),export_version='v0.4'))
    conflicts=[];mapped=[]
    for p in sorted(raw,key=lambda x:(norm(x['title']),x['database'],x['database_id'],x['query'])):
        keys={'title:'+norm(p['title']),p['database']+':'+p['database_id']}
        if p['doi']:keys.add('doi:'+p['doi'])
        if p['arxiv_id']:keys.add('arxiv:'+p['arxiv_id'])
        found=[r for r in registry if keys&set(r['identity_keys'])]
        if len(found)>1:
            conflicts.append({'source':p,'matching_ids':[r['record_id'] for r in found]});continue
        if found:r=found[0]
        else:
            r=dict(record_id=f'WP2-{len(registry)+1:03d}',title=p['title'],provenance=[],identity_keys=[]);registry.append(r)
        r['identity_keys']=sorted(set(r['identity_keys'])|keys)
        if p not in r['provenance']:r['provenance'].append(p)
        mapped.append((p['database'],p['database_id'],r['record_id']))
    assert all(next(r for r in registry if r['record_id']==k)['title']==v['title'] for k,v in stable.items())
    db_counts={db:len({id_ for d,id_,rid in mapped if d==db}) for db in ['PubMed','arXiv']}
    if not any(e['database']=='arxiv' and e['status']=='complete' for e in latest.values()):db_counts['arXiv']=None
    by_id={r['record_id']:r for r in registry}
    def abstract(r):return next((p['abstract'] for p in reversed(r['provenance']) if p.get('abstract')),'')
    cp={r['record_id'] for r in registry if re.search(CP,r['title']+' '+abstract(r),re.I)}
    old_ids={f'WP2-{i:03d}' for i in range(1,21)}
    nearquery={r['record_id'] for r in registry if any(p.get('export_version')=='v0.4' and p['query'] in ['Q13','Q14','Q15'] for p in r['provenance'])}
    core=old_ids|PRIORITY|cp|nearquery
    approved=json.loads((D/'20260916_WP2_XAC_NHAN_DE_XUAT_TriTam_v0.1.json').read_text(encoding='utf-8'))
    accepted={r['record_id']:r for r in approved['records']}
    screening=[]
    for r in registry:
        rid=r['record_id'];pro=r['provenance'][-1] if r['provenance'] else r.get('old',{})
        a=accepted.get(rid);suggest=SUGGESTIONS.get(rid)
        screening.append(dict(record_id=rid,title=r['title'],abstract=abstract(r),source_url=pro.get('source_url',''),full_text_url=pro.get('full_text_url',''),reader='TriTam',
            decision=a['decision'] if a else '',reason=a['accepted_reason'] if a else '',ai_assist='suggestion' if a or suggest else 'extraction',
            ai_suggested_decision=a['ai_suggested_decision'] if a else suggest[0] if suggest else '',ai_suggested_reason=a['ai_suggested_reason'] if a else suggest[1] if suggest else '',
            approved_by='TriTam' if a else '',approved_on='2026-09-16' if a else '',read_date='',review_blinding='not_blind' if a else '',
            review_status='approved_ai_suggestion_not_independent_read' if a else 'pending_user_review',core='yes' if rid in core else 'no',
            priority='old20' if rid in old_ids else 'near_domain8' if rid in PRIORITY else 'CP_vocabulary' if rid in cp else 'new_Q13_Q15' if rid in nearquery else 'remaining'))
    frame=sorted(rid for rid in core if abstract(by_id[rid]))
    chosen=random.Random(20260917).sample(frame,30)
    blind=[{'title':by_id[rid]['title'],'abstract':abstract(by_id[rid])} for rid in chosen]
    manifest=dict(seed=20260917,algorithm='Python random.Random(seed).sample on sorted unique record IDs',sampling_frame_ids=frame,
        sample_order_ids=chosen,core_ids=sorted(core),core_missing_abstract=sorted(core-set(frame)),note='Keep this mapping internal; recipient CSV contains only title/abstract, no decision or ID. Earlier unsent partial sample retained in checkpoint.',registry_sha256_lf_source=sha(source_registry))
    assert len(blind)==30 and len(set(chosen))==30
    assert {r['record_id'] for r in screening if r['decision']}==old_ids
    counts=Counter(r['priority'] for r in screening)
    complete=sum(e['status']=='complete' for e in latest.values())
    prisma=dict(created_at_utc=datetime.now(timezone.utc).isoformat(),status='public_v1.1_export_complete_review_still_partial' if complete==30 else 'partial_v1.1_export',
        query_count_planned=30,query_count_complete=sum(e['status']=='complete' for e in latest.values()),
        fresh_query_occurrences=len(raw),fresh_database_unique_counts=db_counts,fresh_unique_mapped_records=len({x[2] for x in mapped}),
        database_query_completion={db:dict(complete=sum(e['database']==key and e['status']=='complete' for e in latest.values()),planned=15) for db,key in [('PubMed','pubmed'),('arXiv','arxiv')]},
        database_unique_counts_scope='Observed unique records in completed queries only; incomplete database totals remain unknown',
        complete_database_unique_totals={db:count if all(latest.get((key,f'Q{i:02d}'),{}).get('status')=='complete' for i in range(1,16)) else None for (db,key),count in zip([('PubMed','pubmed'),('arXiv','arxiv')],[db_counts['PubMed'],db_counts['arXiv']])},
        matched_old_ids=len({x[2] for x in mapped}&set(initial)),new_ids=len(registry)-606,registry_total=len(registry),
        legacy_registry_count=606,legacy_records_not_rediscovered=len(set(initial)-{x[2] for x in mapped}),
        ai_suggestions_approved_records=20,independent_human_reads_verified=0,decision_pending=len(registry)-20,
        core_count=len(core),cp_vocabulary_old_new_021_606=len(cp&{f'WP2-{i:03d}' for i in range(21,607)}),priority_counts=dict(counts),
        blind_sample_count=30,manual_10_percent_check_status='not_started_no_new_human_excluded_set',
        scopus_identified=None,web_of_science_identified=None,ieee_identified=None,acm_identified=None,
        acl_v1_1_identified=None,acl_legacy_v0_3_preserved=True,systematic_review_final_included=None,
        identity_conflicts=conflicts,cp_regex=CP,source_sha256_lf={str(p.relative_to(ROOT)).replace('\\','/'):sha(p) for p in [OLD,source_registry,*sorted(OUT.glob('*.xml')),*sorted(OUT.glob('*esearch.json'))]})
    save(D/'20260917_WP2_RECORD_REGISTRY_v0.4.json',registry)
    save(D/'20260917_WP2_PRISMA_PARTIAL_v0.4.json',prisma)
    save(D/'20260917_WP2_REVIEW_INPUTS_v0.4.json',dict(screening=screening,blind=blind))
    save(D/'20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.1.json',manifest)
    lines=['# WP2 — Tám bài gần miền: đề xuất AI chờ duyệt','','Trích xuất title/abstract từ registry, không đọc toàn văn mới; ai_assist=suggestion. Chưa có quyết định của Trí Tâm cho tám bài này.']
    for rid in sorted(PRIORITY):
        r=by_id[rid];p=r['provenance'][0]
        lines+=['',f'## {rid} — {r["title"]}','',SUGGESTIONS[rid][1],'',f"[Nguồn]({p['source_url']}). Đề xuất: **include để đọc toàn văn**, không phải chốt vào ma trận. Người dùng duyệt/sửa: còn trống."]
    (F/'20260917_WP2_DE_XUAT_AI_8_BAI_GAN_MIEN_v0.1.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in prisma.items() if k not in ['source_sha256_lf','identity_conflicts']},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
