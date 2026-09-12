"""Direct public database retrieval. Raw responses are immutable evidence, not web hit counts."""
import hashlib
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'BaoCao/TriTam/du_lieu/20260911_WP2_DATABASE_EXPORTS_v0.3'
QUERIES = [
    [['partial labels', 'conformal']], [['partially labeled', 'conformal prediction']],
    [['ambiguous ground truth', 'conformal']], [['credal', 'conformal']], [['hierarchical', 'conformal']],
    [['representation complexity', 'conformal prediction']], [['conformal risk control']],
    [['diagnosis', 'coding', 'conformal']], [['selective prediction', 'medical text']],
    [['expert disagreement', 'label distribution']],
    [[x, 'conformal'] for x in ['set-valued target', 'set target', 'acceptable labels']],
    [[x, 'conformal'] for x in ['multiple risks', 'multi-risk', 'risk controlling prediction sets']],
]


def fetch(url, target):
    request = urllib.request.Request(url, headers={'User-Agent': 'DART-ICD-WP2-literature-review/0.3'})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
    with target.open('xb') as handle:
        handle.write(raw)
    return raw


def main():
    OUT.mkdir(exist_ok=False)
    log = []
    for db in ['pubmed', 'arxiv']:
        for index, branches in enumerate(QUERIES, 1):
            qid = f'Q{index:02d}'
            entry = dict(database=db, query_id=qid, started_at_utc=datetime.now(timezone.utc).isoformat(),
                         cutoff='2026-09-09', lower_year_limit=None, status='started', total_hits=None, exported_records=None)
            try:
                if db == 'pubmed':
                    query = '(' + ' OR '.join('(' + ' AND '.join(f'"{term}"[Title/Abstract]' for term in branch) + ')' for branch in branches) + ') AND ("1800/01/01"[Date - Publication] : "2026/09/09"[Date - Publication])'
                    url = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?' + urllib.parse.urlencode(dict(db='pubmed', term=query, retmode='json', retmax=9999))
                    entry.update(query=query, url=url, field='Title/Abstract')
                    data = json.loads(fetch(url, OUT / f'{db}_{qid}_esearch.json'))['esearchresult']
                    entry['total_hits'] = int(data['count'])
                    entry['query_translation'] = data.get('querytranslation')
                    ids = data['idlist']
                    entry['record_ids'] = ids
                    entry['exported_records'] = len(ids)
                    if ids:
                        time.sleep(0.4)
                        url2 = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?' + urllib.parse.urlencode(dict(db='pubmed', id=','.join(ids), retmode='xml'))
                        raw = fetch(url2, OUT / f'{db}_{qid}_records.xml')
                        root = ET.fromstring(raw)
                        assert len(root) == len(ids), 'Incomplete PubMed XML export'
                    entry['status'] = 'complete' if len(ids) == entry['total_hits'] else 'incomplete_export'
                else:
                    query = '(' + ' OR '.join('(' + ' AND '.join(f'all:"{term}"' for term in branch) + ')' for branch in branches) + ') AND submittedDate:[199101010000 TO 202609092359]'
                    entry.update(query=query, field='All fields')
                    all_ids = []
                    start = 0
                    while True:
                        url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(dict(search_query=query, start=start, max_results=100, sortBy='submittedDate', sortOrder='ascending'))
                        entry.setdefault('urls', []).append(url)
                        raw = fetch(url, OUT / f'{db}_{qid}_{start:05d}.xml')
                        root = ET.fromstring(raw)
                        total = int(root.findtext('{http://a9.com/-/spec/opensearch/1.1/}totalResults'))
                        ids = [e.findtext('{http://www.w3.org/2005/Atom}id') for e in root.findall('{http://www.w3.org/2005/Atom}entry')]
                        entry['total_hits'] = total
                        all_ids.extend(ids)
                        if len(all_ids) >= total:
                            break
                        assert ids, 'Empty page before total reached'
                        start += len(ids)
                        time.sleep(3.1)
                    entry.update(record_ids=all_ids, exported_records=len(all_ids), status='complete')
            except Exception as exc:
                entry.update(status='retrieval_failed', error=f'{type(exc).__name__}: {exc}')
            entry['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
            log.append(entry)
            (OUT / 'search_log.json').write_text(json.dumps(log, indent=2) + '\n', encoding='utf-8')
            print(db, qid, entry['status'], entry['total_hits'], flush=True)
            time.sleep(3.1 if db == 'arxiv' else 0.4)
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir() if p.is_file()}
    (OUT / 'sha256.json').write_text(json.dumps(hashes, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
