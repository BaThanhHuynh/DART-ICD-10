"""Search authoritative ACL XML at the website's 2026-09-09 snapshot."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'BaoCao/TriTam/du_lieu/20260923_WP2_ACL_EXPORT_v0.4'
REV = '3ea0b566dfaee462915563ef1bd0f6586257b384'
URL = f'https://codeload.github.com/acl-org/acl-anthology/zip/{REV}'
QUERIES = runpy.run_path(str(Path(__file__).with_name('20260917_WP2_export_public_v0.4.py')))['QUERIES']


def content(element):
    return ''.join(element.itertext()) if element is not None else ''


def normalize(value):
    return re.sub(r'[^\w]+', ' ', unicodedata.normalize('NFKC', value).casefold()).strip()


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    assert not list(OUT.glob('Q*_records.json')), 'Do not overwrite existing exports'
    cached = Path(os.environ['TEMP']) / f'dart_acl_{REV}.zip'
    if not cached.exists():
        with urllib.request.urlopen(URL, timeout=60) as response, cached.open('xb') as target:
            while block := response.read(1024 * 1024):
                target.write(block)
    print('Downloaded ACL snapshot', cached.stat().st_size, flush=True)
    queries = [[] for _ in QUERIES]
    input_hashes = {}
    searched = 0
    with zipfile.ZipFile(cached) as archive:
        for name in archive.namelist():
            if '/data/xml/' not in name or not name.endswith('.xml'):
                continue
            raw = archive.read(name)
            input_hashes[name.split('/data/xml/')[1]] = hashlib.sha256(raw).hexdigest()
            collection = ET.fromstring(raw)
            for volume in collection.findall('volume'):
                for paper in volume.findall('paper'):
                    searched += 1
                    title = content(paper.find('title'))
                    abstract = content(paper.find('abstract'))
                    haystack = ' ' + normalize(title + ' ' + abstract) + ' '
                    hits = [i for i, branches in enumerate(QUERIES) if any(all(' ' + normalize(term) + ' ' in haystack for term in branch) for branch in branches)]
                    if not hits:
                        continue
                    record = dict(anthology_id=paper.findtext('url'), title=title, abstract=abstract,
                                  authors=[' '.join(a.itertext()) for a in paper.findall('author')],
                                  year=volume.findtext('meta/year'), month=volume.findtext('meta/month'),
                                  doi=paper.findtext('doi'), source_xml=name.split('/data/xml/')[1],
                                  raw_paper_xml=ET.tostring(paper, encoding='unicode'))
                    for i in hits:
                        queries[i].append(record)
    log = dict(database='ACL Anthology', channel='direct_authoritative_xml_snapshot', snapshot_commit=REV,
               snapshot_source='https://aclanthology.org/info/development/', download_url=URL,
               retrieved_at_utc=datetime.now(timezone.utc).isoformat(), archive_sha256=hashlib.sha256(cached.read_bytes()).hexdigest(),
               xml_sha256=input_hashes, searched_paper_records=searched,
               matching_rule='Casefold NFKC; punctuation to spaces; exact phrase token spans; AND within branch, OR between branches; title+abstract only. No stemming. September 9 snapshot, no lower-year filter. Publication dates retained for screening.', queries=[])
    for i, records in enumerate(queries):
        qid = f'Q{i+1:02d}'
        (OUT / f'{qid}_records.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        log['queries'].append(dict(query_id=qid, branches=QUERIES[i], total_hits=len(records), exported_records=len(records), status='complete'))
        print(qid, len(records), flush=True)
    (OUT / 'search_log.json').write_text(json.dumps(log, indent=2) + '\n', encoding='utf-8')
