"""Deduplicate retrieved database records and prepare source-linked screening inputs."""
import csv
import hashlib
import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'BaoCao/TriTam/du_lieu'
PUBLIC = DATA / '20260911_WP2_DATABASE_EXPORTS_v0.3'
ACL = DATA / '20260911_WP2_ACL_EXPORT_v0.3'


def text(element):
    return ''.join(element.itertext()) if element is not None else ''


def normalized(title):
    return re.sub(r'[^\w]', '', unicodedata.normalize('NFKC', title).casefold())


def read_csv(name):
    with (DATA / name).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle))


def main():
    old = read_csv('20260910_WP2_SCREENING_TriTam_v0.2.csv')
    ba = read_csv('20260909_WP2_SCREENING_BaThanh_v0.1.csv')
    raw = []
    for path in sorted(PUBLIC.glob('pubmed_*_records.xml')):
        for item in ET.parse(path).getroot():
            article = item.find('MedlineCitation/Article')
            pmid = item.findtext('MedlineCitation/PMID')
            ids = {n.get('IdType'): n.text for n in item.findall('PubmedData/ArticleIdList/ArticleId')}
            raw.append(dict(database='PubMed', database_id=pmid, query=path.name.split('_')[1],
                            title=text(article.find('ArticleTitle')), abstract=' '.join(text(e) for e in article.findall('Abstract/AbstractText')),
                            authors='; '.join(' '.join(filter(None,[a.findtext('ForeName'),a.findtext('LastName'),a.findtext('CollectiveName')])) for a in article.findall('AuthorList/Author')),
                            year=article.findtext('Journal/JournalIssue/PubDate/Year') or article.findtext('Journal/JournalIssue/PubDate/MedlineDate') or '',
                            doi=(ids.get('doi') or '').casefold(), arxiv_id='', source_url=f'https://pubmed.ncbi.nlm.nih.gov/{pmid}/', full_text_url='', source_file=str(path.relative_to(ROOT))))
    atom = '{http://www.w3.org/2005/Atom}'
    for path in sorted(PUBLIC.glob('arxiv_Q*.xml')):
        for item in ET.parse(path).getroot().findall(atom+'entry'):
            url = item.findtext(atom+'id')
            aid = re.sub(r'v\d+$', '', url.rsplit('/abs/',1)[-1])
            pdf = next((e.get('href') for e in item.findall(atom+'link') if e.get('title') == 'pdf'), '')
            raw.append(dict(database='arXiv', database_id=aid, query=path.name.split('_')[1],
                            title=' '.join(item.findtext(atom+'title').split()), abstract=item.findtext(atom+'summary'),
                            authors='; '.join(e.findtext(atom+'name') for e in item.findall(atom+'author')),
                            year=item.findtext(atom+'published')[:4], doi=(item.findtext('{http://arxiv.org/schemas/atom}doi') or '').casefold(),
                            arxiv_id=aid, source_url=url, full_text_url=pdf, source_file=str(path.relative_to(ROOT))))
    for path in sorted(ACL.glob('Q*_records.json')):
        for item in json.loads(path.read_text(encoding='utf-8')):
            aid = item['anthology_id']
            raw.append(dict(database='ACL Anthology', database_id=aid, query=path.name.split('_')[0],
                            title=item['title'], abstract=item['abstract'], authors='; '.join(item['authors']), year=item['year'],
                            doi=(item['doi'] or '').casefold(), arxiv_id='', source_url=f'https://aclanthology.org/{aid}/',
                            full_text_url=f'https://aclanthology.org/{aid}.pdf', source_file=str(path.relative_to(ROOT))))
    # Union by exact normalized title, DOI, arXiv id or database id. No fuzzy automatic merge.
    records = []
    for row in old:
        match = re.search(r'arxiv.org/(?:abs|html)/(\d+\.\d+)', row['source_url'])
        records.append(dict(record_id=row['record_id'], title=row['title'], old=row, provenance=[],
                            identity_keys={'title:'+normalized(row['title'])} | ({'arxiv:'+match[1]} if match else set())))
    for row in sorted(raw, key=lambda r:(r['database'],r['database_id'],r['query'])):
        keys = {'title:'+normalized(row['title']), row['database']+':'+row['database_id']}
        if row['doi']:
            keys.add('doi:'+row['doi'])
        if row['arxiv_id']:
            keys.add('arxiv:'+row['arxiv_id'])
        matches = [r for r in records if r['identity_keys'] & keys]
        if len(matches) > 1:
            # Bridge two previously disjoint exports, preserving an original ID if present.
            matches.sort(key=lambda r: r.get('record_id') or 'ZZZ')
            main_record = matches[0]
            for other in matches[1:]:
                assert not other.get('record_id'), 'Conflicting original identities require manual review'
                main_record['provenance'].extend(other['provenance'])
                main_record['identity_keys'].update(other['identity_keys'])
                records.remove(other)
        elif matches:
            main_record = matches[0]
        else:
            main_record = dict(title=row['title'], provenance=[], identity_keys=set())
            records.append(main_record)
        main_record['identity_keys'].update(keys)
        main_record['provenance'].append(row)
    new = sorted([r for r in records if not r.get('record_id')], key=lambda r:normalized(r['title']))
    for index, record in enumerate(new,21):
        record['record_id'] = f'WP2-{index:03d}'
    for r in records:
        r['identity_keys'] = sorted(r['identity_keys'])
    records.sort(key=lambda r:r['record_id'])
    db_unique = Counter(db for db, id_ in {(r['database'],r['database_id']) for r in raw})
    matched_old = sum(bool(r['provenance']) for r in records if 'old' in r)
    unique_direct = sum(bool(r['provenance']) for r in records)
    result = dict(status='partial_3_of_7_databases; new_records_await_screening',
                  database_unique_counts=dict(db_unique), raw_query_occurrences=len(raw),
                  identified_database_records=sum(db_unique.values()), duplicates_across_databases=sum(db_unique.values())-unique_direct,
                  unique_direct_records=unique_direct, original_discovery_records=20, original_rediscovered=matched_old,
                  original_discovery_only=20-matched_old, new_records=len(new), combined_unique_records=len(records),
                  title_abstract_screened_original=20, title_abstract_pending_new=len(new),
                  initial_consensus_kept=18, initial_consensus_excluded=2,
                  full_text_retrieved_initial=20, full_text_review_target=18,
                  scopus_identified=None, web_of_science_identified=None, ieee_identified=None, acm_identified=None,
                  full_review_included_total=None,
                  dedup_rule='Exact normalized title / DOI / arXiv ID / database ID; no fuzzy merge. Original 20 IDs preserved. New IDs assigned once by sorted normalized title.',
                  source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for d in [PUBLIC,ACL] for p in sorted(d.iterdir()) if p.is_file()})
    (DATA / '20260911_WP2_PRISMA_PARTIAL_v0.3.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    (DATA / '20260911_WP2_RECORD_REGISTRY_v0.3.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    sheets = {}
    for reader, original in [('TriTam',old),('BaThanh',ba)]:
        rows = [dict(r) for r in original]
        for r in new:
            source = r['provenance'][0]
            rows.append(dict(record_id=r['record_id'], title=r['title'], authors=source['authors'],year=source['year'],
                             source_url=source['source_url'],reader=reader,decision='',exclusion_reason='',read_date='',
                             full_text_url=source['full_text_url'],notes='New direct-database record; not screened. Abstract and all provenance in 20260911_WP2_RECORD_REGISTRY_v0.3.json.'))
        sheets[reader] = rows
    (DATA / '20260911_WP2_SCREENING_INPUTS_v0.3.json').write_text(json.dumps(sheets,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='source_sha256'},indent=2))


if __name__ == '__main__':
    main()
