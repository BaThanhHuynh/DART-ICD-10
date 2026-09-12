"""Cache public full texts for reading; retain retrieval provenance separately."""
import hashlib
import json
import os
from pathlib import Path
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
CACHE = Path(os.environ['TEMP']) / 'dart_wp2_fulltext_20260911'
URLS = {
    '001': 'https://proceedings.mlr.press/v204/javanmardi23a/javanmardi23a.pdf',
    '002': 'https://arxiv.org/pdf/2307.09302v2',
    '003': 'https://arxiv.org/pdf/2411.04852v2',
    '004': 'https://arxiv.org/pdf/2501.19038v3',
    '005': 'https://arxiv.org/pdf/2208.02814v4',
    '006': 'https://arxiv.org/pdf/2101.02703v3',
    '007': 'https://arxiv.org/pdf/2110.01052v5',
    '008': 'https://proceedings.neurips.cc/paper/2020/file/244edd7e85dc81602b7615cd705545f5-Paper.pdf',
    '009': 'https://arxiv.org/pdf/2009.14193v5',
    '010': 'https://raw.githubusercontent.com/mlresearch/v286/main/assets/fuchs25a/fuchs25a.pdf',
    '011': 'https://proceedings.mlr.press/v204/lienen23a/lienen23a.pdf',
    '012': 'https://ojs.aaai.org/index.php/AAAI/article/view/33853/36008',
    '013': 'https://arxiv.org/pdf/2508.13288v1',
    '014': 'https://arxiv.org/pdf/2602.20151v1',
    '015': 'https://arxiv.org/pdf/2608.26529v1',
    '016': 'https://www.jmlr.org/papers/volume25/23-0253/23-0253.pdf',
    '017': 'https://arxiv.org/pdf/2007.03114',
    '018': 'https://arxiv.org/pdf/2202.13415v5',
    '019': 'https://aclanthology.org/2021.naacl-main.204.pdf',
    '020': 'https://arxiv.org/pdf/2502.18050v1',
}


def fetch(item):
    code, url = item
    record = dict(record_id='WP2-' + code, requested_url=url, retrieved_at_utc=datetime.now(timezone.utc).isoformat())
    try:
        path = CACHE / (code + '.pdf')
        request = urllib.request.Request(url, headers={'User-Agent': 'DART-ICD-WP2-literature-review/0.3'})
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read()
            record.update(final_url=response.url, content_type=response.headers.get('Content-Type'))
        assert raw.startswith(b'%PDF'), 'Response is not a PDF'
        path.write_bytes(raw)
        pages = [p.extract_text() for p in PdfReader(path).pages]
        (CACHE / (code + '.txt')).write_text('\n'.join(f'\n=== PAGE {i + 1} ===\n' + text for i, text in enumerate(pages)), encoding='utf-8')
        record.update(status='retrieved_not_yet_reviewed', sha256=hashlib.sha256(raw).hexdigest(), pages=len(pages), text_characters=sum(map(len,pages)))
    except Exception as exc:
        record.update(status='retrieval_failed', error=f'{type(exc).__name__}: {exc}')
    print(record['record_id'], record['status'], flush=True)
    return record


if __name__ == '__main__':
    CACHE.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        records = list(pool.map(fetch, URLS.items()))
    (ROOT / 'BaoCao/TriTam/du_lieu/20260911_WP2_FULLTEXT_RETRIEVAL_v0.3.json').write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')
