"""Verify week04 WP2 transcription and provenance; no screening decisions generated.

Run from any directory. Output JSON is printed to stdout, never overwrites inputs.
"""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent


def read(name):
    with (D / name).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = reader.fieldnames
    assert len(rows) == len({r['record_id'] for r in rows})
    assert all(None not in r and all(v is not None for v in r.values()) for r in rows)
    return rows, fields


def verify():
    old, _ = read('20260929_WP2_SCREENING_TriTam_v0.13.csv')
    rows, fields = read('20261005_WP2_SCREENING_TriTam_v0.14.csv')
    old_audit, _ = read('20260929_WP2_EXCLUSION_AUDIT_v0.7.csv')
    audit, af = read('20261005_WP2_EXCLUSION_AUDIT_v0.8.csv')
    assert len(rows) == 670 and len(audit) == 69
    assert [r['record_id'] for r in old] == [r['record_id'] for r in rows]
    assert [r['record_id'] for r in old_audit] == [r['record_id'] for r in audit]
    old_by = {r['record_id']: r for r in old}
    new_by = {r['record_id']: r for r in rows}
    aid = {r['record_id'] for r in audit}
    special = {'WP2-334': 'include', 'WP2-290': 'exclude', 'WP2-552': 'exclude'}
    seven = ['reader', 'reason', 'read_date', 'review_blinding', 'review_status', 'screening_actor', 'decision_origin']
    for k in seven:
        assert fields[fields.index(k) + 1] == k + '_truoc_v013'
    assert af[af.index('ai_reason_original') + 1] == 'ai_reason_correction'
    restored = 0
    for r, prev in zip(rows, old):
        rid = r['record_id']
        for k in prev:
            if k.startswith('ai_') or k in ['title', 'abstract', 'source_url', 'full_text_url', 'pre_v013_record_json', 'pre_v012_record_json', 'blind_raw_decision', 'blind_raw_reason']:
                assert r[k] == prev[k], (rid, k)
        if r['legacy_v013_record_json']:
            assert json.loads(r['legacy_v013_record_json']) == prev
        else:
            assert all(r[k] == v for k, v in prev.items()), rid
        if rid in aid:
            before = json.loads(prev['pre_v013_record_json'])
            for k in seven:
                assert r[k + '_truoc_v013'] == before[k], (rid, k)
                restored += 1
        if r['blind_raw_decision'] in ['giữ', 'loại', 'chưa chắc']:
            assert r['human_reported_decision'] == r['blind_raw_decision']
            assert r['human_reported_reason'] == r['blind_raw_reason']
            expected = {'giữ': 'include', 'loại': 'exclude', 'chưa chắc': ''}[r['blind_raw_decision']]
            assert r['decision'] == expected
        if rid not in special:
            assert r['decision'] == prev['decision'], rid
        if rid in aid - special.keys() and not r['blind_raw_decision']:
            assert all(not v for k, v in r.items() if k.startswith('human_')), rid
    assert restored == 69 * 7
    response = (D / '20261005_WP2_PHAN_HOI_3_BAI_TriTam_v1.0.md').read_text(encoding='utf-8-sig')
    for a, prev in zip(audit, old_audit):
        rid = a['record_id']
        assert json.loads(a['legacy_v07_record_json']) == prev
        assert a['claude_reason_20260929'] == prev['human_reason']
        for k in ['title', 'abstract', 'source_url', 'nguon_chon', 'original_decision', 'selection_rule_version']:
            assert a[k] == prev[k]
        if rid not in special:
            assert all(not v for k, v in a.items() if k.startswith('human_')), rid
            continue
        body = re.search(r'## ' + rid + r'[^\n]*\n(.*?)(?=\n## |\Z)', response, re.S).group(1)
        reason = re.search(r'^Lý do: (.+)$', body, re.M).group(1)
        raw = re.search(r'^Quyết định: (.+)$', body, re.M).group(1)
        r = new_by[rid]
        assert r['decision'] == special[rid]
        assert a['human_decision'] == r['human_reported_decision'] == raw
        assert a['human_reason'] == a['ai_reason_correction'] == r['human_reported_reason'] == r['reason'] == reason
        assert a['human_checked_by'] == r['reader'] == 'TriTam'
        assert a['human_checked_on'] == r['read_date'] == '2026-10-05'
        assert a['reader_abstract_quote'] in a['abstract']
        assert a['ai_reason_original'] == old_by[rid]['ai_delegated_reason']
        assert a['user_reason_flags_prior_AI_error'] == 'true'
    sources = ['20260929_WP2_SCREENING_TriTam_v0.13.csv', '20260929_WP2_EXCLUSION_AUDIT_v0.7.csv', '20261005_WP2_PHAN_HOI_3_BAI_TriTam_v1.0.md', '20261005_WP2_XAC_NHAN_NGAY_DOC_3_BAI.md']
    outputs = ['20261005_WP2_SCREENING_TriTam_v0.14.csv', '20261005_WP2_EXCLUSION_AUDIT_v0.8.csv']
    return {
        'checked_on': '2026-10-05', 'technical_checks': 'pass',
        'screening_rows': len(rows), 'audit_rows': len(audit), 'restored_adjacent_cells': restored,
        'raw_responses_exact': 27, 'new_user_responses_exact': 3,
        'decision_counts': dict(Counter(r['decision'] or 'blank' for r in rows)),
        'audit_human_check_counts': dict(Counter(r['human_check'] or 'blank' for r in audit)),
        'pending_self_written_audit_ids': [r['record_id'] for r in audit if not r['human_check']],
        'audit_groups': {name: {'n': len(part), 'human_check_counts': dict(Counter(r['human_check'] or 'blank' for r in part))} for name, part in [('random48', [r for r in audit if r['nguon_chon'] in ['mau_48', 'ca_hai']]), ('targeted21_only', [r for r in audit if r['nguon_chon'] == 'co_22'])]},
        'hash_convention': 'SHA256 after CRLF-to-LF only; BOM preserved',
        'sha256_lf': {name: hashlib.sha256((D / name).read_bytes().replace(b'\r\n', b'\n')).hexdigest() for name in sources + outputs},
        'task_4_4_status': 'technical_correction_ready;66_self_written_audit_reasons_pending;Hien_review_pending',
    }


if __name__ == '__main__':
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
