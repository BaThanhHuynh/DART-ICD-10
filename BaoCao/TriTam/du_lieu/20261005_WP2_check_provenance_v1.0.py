"""Read-only diagnostics for week04 task4.4; never fill human decisions.

Usage: python this_file.py --output NEW_PATH.json
"""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'BaoCao/TriTam/du_lieu'
FIELDS = ('reader', 'reason', 'read_date', 'review_blinding', 'review_status',
          'screening_actor', 'decision_origin')


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if len({r['record_id'] for r in rows}) != len(rows):
        raise ValueError('Duplicate record IDs')
    return rows


def inspect():
    rows = read_csv(D / '20260929_WP2_SCREENING_TriTam_v0.13.csv')
    audit = read_csv(D / '20260929_WP2_EXCLUSION_AUDIT_v0.7.csv')
    by_id = {r['record_id']: r for r in rows}
    blind = []
    semantic = {'giữ': 'include', 'loại': 'exclude', 'chưa chắc': 'uncertain'}
    for r in rows:
        if r['blind_raw_decision'] not in semantic:
            continue
        raw = r['blind_raw_decision']
        # Compare existing values only; no decision is assigned to the source row.
        blind.append({'record_id': r['record_id'], 'raw_response': raw,
                      'stored_human_reported_decision': r['human_reported_decision'],
                      'ai_resolution_after_read': r['ai_resolution_after_read'],
                      'differs_from_raw_semantics': r['human_reported_decision'] != semantic[raw]})
    restore = []
    for a in audit:
        r = by_id[a['record_id']]
        previous = json.loads(r['pre_v013_record_json'])
        if previous['record_id'] != r['record_id']:
            raise ValueError('Prior ID mismatch')
        restore.append({'record_id': r['record_id'], 'columns': {
            k: {'current': r[k], k + '_truoc_v013': previous[k]} for k in FIELDS}})
    if len(rows) != 670 or len(audit) != 69 or len(blind) != 27:
        raise ValueError('Unexpected input population')
    return {'status': 'diagnostic_not_final_screening', 'screening_rows': len(rows),
            'audit_rows': len(audit), 'blind_responses': blind,
            'raw_semantic_mismatch_count': sum(x['differs_from_raw_semantics'] for x in blind),
            'seven_columns_recoverable': restore,
            'pending_human_decision_ids': ['WP2-334', 'WP2-290', 'WP2-552'],
            'source_disclosure': 'User stated 2026-10-05: Claude summarized 69 reasons and five images; user made no edits.',
            'human_authorship_certified': False}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    if args.output.exists():
        raise FileExistsError('Refusing to overwrite diagnostic')
    result = inspect()
    with args.output.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f"670 rows; 69 prior records recoverable; {result['raw_semantic_mismatch_count']} raw-response mismatches; source CSVs unchanged.")
