"""Protocol v1.1 retrieval only. Immutable response files, LF hashes, actual timestamps."""
import hashlib
import importlib.util
import json
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'BaoCao/TriTam/du_lieu'
OUT = D / '20260917_WP2_DATABASE_EXPORTS_v0.4'
PROTOCOL = ROOT / 'BaoCao/TriTam/file_nop/20260916_WP2_SEARCH_PROTOCOL_v1.1.md'
spec = importlib.util.spec_from_file_location('legacy_export', D / '20260911_WP2_export_public_v0.3.py')
legacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(legacy)
QUERIES = legacy.QUERIES + [
    [[x, 'conformal'] for x in ['ICD','clinical coding','medical coding','differential diagnosis']],
    [['conformal','multi-label']], [[x,'conformal'] for x in ['label noise','noisy labels']]]
C = '("conformal prediction"[tiab] OR "conformal inference"[tiab] OR "conformal risk"[tiab] OR "prediction set*"[tiab])'


def now(): return datetime.now(timezone.utc).isoformat()
def lf(raw): return raw.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
def sha(raw): return hashlib.sha256(raw).hexdigest()
def save(name, obj): (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def fetch(url, filename, entry):
    target=OUT/filename
    assert not target.exists(), target
    for attempt in range(1,4):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'DART-ICD-WP2/0.4 public literature export'})
            with urllib.request.urlopen(req,timeout=35) as response:
                raw=response.read()
            normalized=lf(raw)
            with target.open('xb') as handle: handle.write(normalized)
            entry.setdefault('responses',[]).append(dict(file=filename,url=url,retrieved_at_utc=now(),
                  transport_sha256=sha(raw),lf_sha256=sha(normalized),attempt=attempt))
            return normalized
        except Exception as exc:
            entry.setdefault('attempt_errors',[]).append(dict(attempt=attempt,url=url,error=str(exc),at_utc=now()))
            if getattr(exc,'code',None)==429 or attempt==3: raise
            time.sleep(3*attempt)


def main():
    resume='--resume' in sys.argv
    OUT.mkdir(exist_ok=resume)
    plan=[]
    for db in ['pubmed','arxiv']:
        for idx,branches in enumerate(QUERIES,1):
            if db=='pubmed':
                query='('+' OR '.join('('+' AND '.join(C if t=='conformal' else f'"{t}"[tiab]' for t in b)+')' for b in branches)+') AND ("1800/01/01"[Date - Publication] : "2026/09/09"[Date - Publication])'
            else:
                query='('+' OR '.join('('+' AND '.join(f'all:"{t}"' for t in b)+')' for b in branches)+') AND (cat:cs.* OR cat:stat.* OR cat:math.ST) AND submittedDate:[199101010000 TO 202609092359]'
            plan.append(dict(database=db,query_id=f'Q{idx:02d}',query=query))
    if not resume:
        save('query_plan.json',dict(created_at_utc=now(),protocol=str(PROTOCOL.relative_to(ROOT)),protocol_sha256_lf=sha(lf(PROTOCOL.read_bytes())),queries=plan))
    log=json.loads((OUT/'search_log.json').read_text()) if resume else []
    complete={(e['database'],e['query_id']) for e in log if e['status']=='complete'}
    rate_limited=set()
    for planned in plan:
        if (planned['database'],planned['query_id']) in complete: continue
        entry={**planned,'started_at_utc':now(),'status':'started','total_hits':None,'exported_records':None}
        db,qid=entry['database'],entry['query_id']
        if db in rate_limited:
            entry.update(status='not_run_rate_limit',error='Remaining queries deferred after HTTP 429; retry later without overwriting raw responses',finished_at_utc=now())
            log.append(entry);save('search_log.json',log);continue
        try:
            if db=='pubmed':
                url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'+urllib.parse.urlencode(dict(db='pubmed',term=entry['query'],retmode='json',retmax=9999))
                result=json.loads(fetch(url,f'{db}_{qid}_esearch.json',entry))['esearchresult']
                entry.update(total_hits=int(result['count']),query_translation=result.get('querytranslation'),warnings=result.get('warninglist'),errors=result.get('errorlist'))
                assert not result.get('errorlist'), 'Query parser error'
                ids=result['idlist'];entry['record_ids']=ids;entry['exported_records']=len(ids)
                assert len(ids)==entry['total_hits'] and len(set(ids))==len(ids), 'Incomplete/duplicate PubMed export'
                if ids:
                    time.sleep(.4)
                    url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'+urllib.parse.urlencode(dict(db='pubmed',id=','.join(ids),retmode='xml'))
                    xml=ET.fromstring(fetch(url,f'{db}_{qid}_records.xml',entry))
                    assert len(xml)==len(ids)
            else:
                ids=[];start=0;total_expected=None
                while True:
                    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=entry['query'],start=start,max_results=100,sortBy='submittedDate',sortOrder='ascending'))
                    xml=ET.fromstring(fetch(url,f'{db}_{qid}_{start:05d}.xml',entry))
                    total=int(xml.findtext('{http://a9.com/-/spec/opensearch/1.1/}totalResults'))
                    assert total_expected in (None,total), 'Count changed while paginating'
                    total_expected=total;entry['total_hits']=total
                    page=[e.findtext('{http://www.w3.org/2005/Atom}id') for e in xml.findall('{http://www.w3.org/2005/Atom}entry')]
                    assert not any('/api/errors' in x for x in page), 'arXiv API error'
                    ids.extend(page)
                    if len(ids)>=total: break
                    assert page, 'Missing page'
                    start+=len(page);time.sleep(3.1)
                entry.update(record_ids=ids,exported_records=len(ids))
                assert len(ids)==total and len(ids)==len(set(ids))
            entry['status']='complete'
        except Exception as exc:
            entry.update(status='retrieval_failed',error=f'{type(exc).__name__}: {exc}')
            if getattr(exc,'code',None)==429: rate_limited.add(db)
        entry['finished_at_utc']=now();log.append(entry);save('search_log.json',log)
        print(db,qid,entry['status'],entry['total_hits'],flush=True)
        time.sleep(3.1 if db=='arxiv' else .4)
    save('sha256_lf.json',{p.name:sha(lf(p.read_bytes())) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='sha256_lf.json'})
    print('COMPLETE queries',sum(x['status']=='complete' for x in log),'of',len(log),flush=True)


if __name__=='__main__': main()
