"""Audit the complete supplementary grid and build descriptive report evidence.

No simulation/source changes, no CP verdicts, no pooled all_runs.csv input.
"""
import csv
import hashlib
import json
import math
import statistics
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiments import decision_report as dr

OUT = ROOT / 'results/wp3b_confirmatory_20260911'
D = ROOT / 'BaoCao/TriTam/du_lieu'
F = ROOT / 'BaoCao/TriTam/file_nop'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p):
    return list(csv.DictReader(p.open(encoding='utf-8-sig', newline='')))


def main():
    rows = dr.load_runs(OUT)
    dr.validate_runs(rows, 200, 0)
    assert len(rows) == 45600
    approval = json.loads((OUT / 'approval_and_preflight.json').read_text())
    lock = ROOT / 'governance/LOCKED_PARAMETERS.json'
    assert sha(lock) == approval['locked_parameters_sha256']
    gammas = json.loads(lock.read_text())['selected_gamma']
    metadata = []
    reference_hashes = None
    for path in sorted(OUT.glob('*/run_metadata.json')):
        m = json.loads(path.read_text())
        assert m['metadata_schema_version'] == 2 and m['git_error'] is None
        assert len(m['git_commit']) == 40 and isinstance(m['git_dirty'], bool)
        assert datetime.fromisoformat(m['finished_at_utc']) > datetime.fromisoformat(m['started_at_utc'])
        assert m['elapsed_seconds'] > 0 and m['python_version'] and m['numpy_version']
        assert (m['paired_datasets'], m['methods'], m['total_rows'], m['repetitions'], m['seed_offset'], m['n_test']) == (200,19,3800,200,0,300)
        assert m['n_calibration_values'] == [150]
        config = ROOT / 'configs/wp3b' / (path.parent.name + '.json')
        assert sha(config) == m['config_sha256'] == approval['configs_sha256'][str(config.relative_to(ROOT))]
        assert json.loads(config.read_text()) == m['config_snapshot']
        for source, digest in m['source_sha256'].items():
            assert sha(ROOT / source) == digest, source
        if reference_hashes is None:
            reference_hashes = m['source_sha256']
        assert m['source_sha256'] == reference_hashes
        metadata.append({'cell': path.parent.name, 'git_commit': m['git_commit'],
                         'started_at_utc': m['started_at_utc'], 'finished_at_utc': m['finished_at_utc'],
                         'elapsed_seconds': m['elapsed_seconds'], 'metadata_sha256': sha(path),
                         'raw_sha256': sha(path.parent / 'simulation_v2_runs.csv')})
    assert len(metadata) == 12
    groups = defaultdict(list)
    for row in rows:
        assert (int(row['n_calibration']), int(row['n_test'])) == (150,300)
        assert (float(row['alpha']),float(row['delta'])) == (0.1,0.2)
        if row['family'] == 'hncs':
            assert float(row['gamma']) == gammas[row['hierarchy']+'|'+row['scenario']]['gamma']
        if row['calibration_mode'].endswith('_cp'):
            assert dr._method_role(row) is None, 'CP entered primary role'
        groups[row['hierarchy'],row['scenario'],row['method']].append(row)
    assert len(groups) == 228 and all({int(r['seed']) for r in g} == set(range(200)) for g in groups.values())
    paired = read(OUT / 'analysis/baseline_paired_comparisons.csv')
    assert len(paired) == 1512
    assert all(int(r['n_paired']) == 200 and r['analysis_status'] == 'supplementary_estimates_pending_scientific_review' for r in paired)
    assert all(math.isfinite(float(r['mcse'])) and float(r['mcse']) >= 0 for r in paired)
    assert 'verdict' not in paired[0]
    # Independent SD/sqrt(n) check on every paired metric, with explicit seed join.
    for r in paired:
        left = {int(x['seed']): float(x[r['metric']]) for x in groups[r['hierarchy'],r['scenario'],r['method']]}
        right = {int(x['seed']): float(x[r['metric']]) for x in groups[r['hierarchy'],r['scenario'],r['baseline']]}
        diffs = [left[s]-right[s] for s in range(200)]
        assert math.isclose(statistics.mean(diffs),float(r['mean_difference']),rel_tol=1e-10,abs_tol=1e-12)
        assert math.isclose(statistics.stdev(diffs)/math.sqrt(200),float(r['mcse']),rel_tol=1e-10,abs_tol=1e-12)
    cm = json.loads((OUT / 'analysis/comparison_metadata.json').read_text())
    for path, digest in cm['sources'].items():
        assert sha(Path(path) if Path(path).is_absolute() else ROOT / path) == digest
    assert cm['report_source_sha256'] == sha(ROOT / 'experiments/compare_baselines.py')
    assert cm['decision_source_sha256'] == sha(ROOT / 'experiments/decision_report.py')
    primary = read(OUT / 'primary_decision/decision_table.csv')
    old_primary = read(ROOT / 'results/confirmatory/decision_table.csv')
    primary_equal = primary == old_primary
    # Old method results must be invariant to adding methods and scheduling order.
    key = lambda r: (r['hierarchy'],r['scenario'],r['method'],r['seed'])
    current = {key(r): r for r in rows}
    old_rows = dr.load_runs(ROOT / 'results/confirmatory')
    differences = []
    checked = 0
    for old in old_rows:
        new = current.get(key(old))
        if new is None:
            raise AssertionError('Missing original method '+str(key(old)))
        checked += 1
        for field in set(old) & set(new):
            if old[field] != new[field]:
                differences.append({'key': key(old), 'field': field, 'old':old[field], 'new':new[field]})
    summaries = []
    for (h,s,method), group in sorted(groups.items()):
        stats = {}
        for metric in dr.OBJECTIVES:
            vals = [float(r[metric]) for r in sorted(group,key=lambda x:int(x['seed']))]
            stats[metric] = {'mean':statistics.mean(vals),'mcse':statistics.stdev(vals)/math.sqrt(200)}
        summaries.append({'hierarchy':h,'scenario':s,'method':method,'calibration_mode':group[0]['calibration_mode'], 'n':200,'metrics':stats})
    decision_differences = [{'hierarchy':a['hierarchy'],'scenario':a['scenario'],'field':k,'old':b[k],'new':a[k]}
                            for a,b in zip(primary,old_primary) for k in a if a[k] != b[k]]
    primary_main_equal = all(a['hncs_vs_flat']==b['hncs_vs_flat'] and a['hncs_vs_crsvp_r3']==b['hncs_vs_crsvp_r3'] for a,b in zip(primary,old_primary))
    evidence = {'verified_at_utc':datetime.now(timezone.utc).isoformat(), 'status':'structural_checks_passed_historical_reproduction_requires_review',
                'cells':12,'methods_per_cell':19,'rows':len(rows),'seed_range':[0,199],
                'metadata_complete':True,'same_computational_source_hashes_all_cells':True,
                'locked_gamma_and_config_hashes_unchanged':True,'exploratory_automatically_off':True,
                'paired_rows':len(paired),'all_paired_mcse_independently_checked':True,
                'cp_excluded_from_primary_roles':True,'new_verdict_function_added':False,
                'primary_decisions_equal_of_record':primary_equal,
                'primary_main_classifications_equal_of_record':primary_main_equal,
                'decision_field_differences':decision_differences,
                'original_rows_checked':checked,'original_shared_field_differences_count':len(differences),
                'original_shared_field_differences_first_20':differences[:20],
                'metadata':metadata, 'source_sha256':reference_hashes,
                'primary_decision_sha256':sha(OUT / 'primary_decision/decision_table.csv'),
                'side_by_side_summaries':summaries}
    (D / '20260912_WP3B_VERIFICATION_v1.0.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    body=['# WP3B v1.0 — Số đo đặt cạnh nhau — 2026-09-12','',
          'Mỗi ô là mean ± MCSE của 200 seed. MCSE = sample SD giữa các giá trị theo seed / sqrt(200). Đây không phải khoảng bảo đảm conformal hoặc khoảng tin cậy đồng thời.', '',
          'Mọi dòng đều in intersection_coverage và missed_expert_mass. CP và dual CRC khác mục tiêu/cách hiệu chỉnh; không diễn giải kích thước thành ưu thế của họ tập, không dùng CP cho G2. OOD chỉ là số đo thực nghiệm. Dữ liệu hoàn toàn tổng hợp.', '',
          'Nguồn: results/wp3b_confirmatory_20260911/*/simulation_v2_runs.csv. Giá trị đầy đủ và hash trong 20260912_WP3B_VERIFICATION_v1.0.json.', '']
    last = None
    for r in summaries:
        cell=(r['hierarchy'],r['scenario'])
        if cell!=last:
            body += [f'## {cell[0]} / {cell[1]}','', '| Method | Calibration | intersection_coverage | missed_expert_mass | average_set_size | average_tree_complexity |', '|---|---|---:|---:|---:|---:|']
            last=cell
        vals=[f"{r['metrics'][m]['mean']:.6f} ± {r['metrics'][m]['mcse']:.6f}" for m in ['intersection_coverage','missed_expert_mass','average_set_size','average_tree_complexity']]
        body.append('| '+ ' | '.join([r['method'],r['calibration_mode'],*vals])+' |')
    (F / '20260912_WP3B_SIDE_BY_SIDE_v1.0.md').write_text('\n'.join(body)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in evidence.items() if k not in ['metadata','source_sha256','side_by_side_summaries','original_shared_field_differences_first_20']},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
