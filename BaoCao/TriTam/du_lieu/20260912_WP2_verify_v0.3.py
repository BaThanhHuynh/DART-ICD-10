"""Check exported WP2 tables and compile traceable full-text notes (no CSV writes)."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'BaoCao/TriTam/du_lieu'
F = ROOT / 'BaoCao/TriTam/file_nop'


def read(name):
    return list(csv.DictReader((D / name).open(encoding='utf-8-sig', newline='')))


def main():
    notes = json.loads((D / '20260912_WP2_fulltext_notes_v0.3.json').read_text(encoding='utf-8'))
    retrieval = {r['record_id']: r for r in json.loads((D / '20260911_WP2_FULLTEXT_RETRIEVAL_v0.3.json').read_text())}
    original = json.loads((D / '20260911_WP2_SCREENING_INPUTS_v0.3.json').read_text(encoding='utf-8'))
    for rows in original.values():
        for row in rows:
            if 'null' in row:
                assert row['record_id'] == 'WP2-016' and row['reader'] == 'TriTam'
                row['notes'] = ','.join([row['notes'], *row.pop('null')]).removesuffix('"')
    consensus = read('20260911_WP2_SCREENING_CONSENSUS_v1.0.csv')
    ids = {r['record_id'] for r in consensus if r['final_decision'] == 'include'}
    assert ids == {r['id'] for r in notes['records']} and len(ids) == 18
    assert {r['record_id'] for r in consensus if r['final_decision'] == 'exclude'} == {'WP2-018', 'WP2-019'}
    tables = {}
    for reader in ('TriTam', 'BaThanh'):
        rows = read(f'20260912_WP2_SCREENING_{reader}_v0.3.csv')
        expected = [{k: '' if v is None else str(v) for k, v in row.items()} for row in original[reader]]
        assert rows == expected, 'Source preservation failed'
        assert len(rows) == 606 and len({r['record_id'] for r in rows}) == 606
        assert all(r['decision'] == '' and r['read_date'] == '' for r in rows[20:])
        assert all(r['reader'] == reader for r in rows)
        tables[reader] = rows
    assert [r['record_id'] for r in tables['TriTam']] == [r['record_id'] for r in tables['BaThanh']]
    matrix = read('20260912_WP2_NOVELTY_MATRIX_v0.3.csv')
    assert len(matrix) == 18 and all(len(r) == 9 for r in matrix)
    assert {r['Công trình'].split(' ')[0] for r in matrix} == ids
    body = ['# WP2 — Đối chiếu toàn văn v0.3 — Trí Tâm — 2026-09-12', '', notes['assistance'] + '.', '', notes['scope'], '',
            'Tệp retrieval ghi trạng thái tại lúc tải, không phải trạng thái rà hiện hành. Kết quả rà nằm trong tài liệu này và fulltext_notes v0.3. Nguồn PDF được nhận diện bằng URL và SHA-256; cache PDF cục bộ không đưa lên Git.', '']
    for item in notes['records']:
        source = retrieval[item['id']]
        assert source['status'] == 'retrieved_not_yet_reviewed' and source['pages'] > 0
        m = next(r for r in matrix if r['Công trình'].startswith(item['id'] + ' '))
        assert source['final_url'] in m['Công trình']
        body += [f"## {item['id']} — include", '', f"[Toàn văn]({source['final_url']}) · SHA-256 `{source['sha256']}`", '',
                 f"Phần đối chiếu: {item['sections']}.", '']
        for col, value in zip(notes['columns'], item['values']):
            body += [f'**{col}:** {value}', '']
    body += ['## Hai bài chuyển sang tài liệu nền', '']
    for item in notes['excluded_background']:
        body += [f"- **{item['id']} — exclude:** {item['reason']} [Toàn văn]({retrieval[item['id']]['final_url']})", '']
    (F / '20260912_WP2_FULLTEXT_REVIEW_v0.3.md').write_text('\n'.join(body) + '\n', encoding='utf-8')
    result = {'status': 'passed', 'matrix_rows': 18, 'matrix_columns': 9, 'each_screening_rows': 606,
              'new_blank_decisions_per_sheet': 586, 'original_decisions_preserved': True, 'same_ids_both_sheets': True,
              'original_notes_csv_repair': 'TriTam WP2-016 comma overflow rejoined; trailing unmatched quote removed; historical source unchanged',
              'consensus_preserved_and_confirmed': True, 'fulltext_urls_and_hashes_linked': True,
              'independent_human_reads_established': False,
              'outputs_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(D.glob('20260912_WP2_*v0.3.csv'))}}
    (D / '20260912_WP2_VERIFICATION_v0.3.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
