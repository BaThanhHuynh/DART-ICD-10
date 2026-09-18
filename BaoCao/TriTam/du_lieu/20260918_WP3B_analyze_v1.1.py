"""Read-only scientific reanalysis of archived run-level files. No new verdict rule."""
import csv
import hashlib
import json
import math
import statistics
from collections import Counter,defaultdict
from datetime import datetime,timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'BaoCao/TriTam/du_lieu'
F=ROOT/'BaoCao/TriTam/file_nop'
GRIDS={'of_record':ROOT/'results/confirmatory','supplementary':ROOT/'results/wp3b_confirmatory_20260911'}
METRICS=['intersection_coverage','missed_expert_mass','acceptable_recall','whole_label_rate','average_set_size','average_tree_complexity']
def sha(p): return hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')).hexdigest()
def stats(x): return {'mean':statistics.mean(x),'mcse':statistics.stdev(x)/math.sqrt(len(x))}


def main():
    ablations=[];risks=[];hashes={};paired_metric_mismatches=[]
    for label,grid in GRIDS.items():
        files=sorted(grid.glob('*/simulation_v2_runs.csv'));assert len(files)==12
        groups=defaultdict(list)
        for path in files:
            hashes[str(path.relative_to(ROOT))]=sha(path)
            for row in csv.DictReader(path.open(encoding='utf-8')):
                groups[row['hierarchy'],row['scenario'],row['method']].append(row)
        assert len(groups)==12*(14 if label=='of_record' else 19)
        for (h,s,m),rows in sorted(groups.items()):
            assert len(rows)==200 and {int(r['seed']) for r in rows}==set(range(200))
            row=rows[0];mode=row['calibration_mode'];measures={metric:stats([float(r[metric]) for r in rows]) for metric in METRICS}
            assert len({r['is_ood'] for r in rows})==1
            own=[]
            if mode in ['dual','intersection','set_min_cp']:
                ic=measures['intersection_coverage'];risk=1-ic['mean'];limit=float(row['alpha'])
                own.append(dict(metric='intersection_miss',mean=risk,mcse=ic['mcse'],limit=limit,flag=risk>limit+2*ic['mcse'],status='observed'))
            if mode in ['dual','mass','mc_cp']:
                mm=measures['missed_expert_mass'];limit=float(row['delta'])
                own.append(dict(metric='missed_expert_mass',**mm,limit=limit,flag=mm['mean']>limit+2*mm['mcse'],status='observed'))
            if mode=='partial_max_cp':
                all_recall_one=all(float(r['acceptable_recall'])==1.0 for r in rows)
                own.append(dict(metric='all_supported_miss',mean=0.0 if all_recall_one else None,mcse=0.0 if all_recall_one else None,limit=float(row['alpha']),flag=False if all_recall_one else None,status='zero_failures_implied_by_all_recall_one' if all_recall_one else 'not_identifiable_from_saved_aggregates'))
            assert own
            risks.append(dict(grid=label,hierarchy=h,scenario=s,method=m,mode=mode,distribution='OOD' if int(row['is_ood']) else 'ID',n_seeds=200,
                              metrics=measures,own_risks=own,
                              degenerate_seed_count=sum(float(r['whole_label_rate'])==1.0 for r in rows),
                              degenerate_seed_percent=100*sum(float(r['whole_label_rate'])==1.0 for r in rows)/200))
            if mode=='dual':
                counts=Counter('greater' if float(r['t_intersection'])>float(r['t_mass']) else 'equal' if float(r['t_intersection'])==float(r['t_mass']) else 'less' for r in rows)
                a=dict(grid=label,hierarchy=h,scenario=s,method=m,family=row['family'],max_complexity=row['max_complexity'],n=200,
                       t_int_greater=counts['greater'],t_int_equal=counts['equal'],t_int_less=counts['less'],
                       dual_index_equals_mass_count=sum(float(r['t_final'])==float(r['t_mass']) for r in rows))
                ablations.append(a)
                # Validate aggregate identity against actual mass-only methods where present.
                candidates=[v for (hh,ss,mm),v in groups.items() if (hh,ss)==(h,s) and v[0]['calibration_mode']=='mass' and all(v[0].get(k)==row.get(k) for k in ['family','gamma','max_complexity','randomize','method_seed','grid_size','raps_lambda','k_reg'])]
                if candidates:
                    assert len(candidates)==1
                    other={int(x['seed']):x for x in candidates[0]}
                    for r in rows:
                        if float(r['t_final'])==float(r['t_mass']):
                            for metric in METRICS:
                                if r[metric]!=other[int(r['seed'])][metric]: paired_metric_mismatches.append((label,h,s,m,r['seed'],metric))
    assert not paired_metric_mismatches
    primary=[a for a in ablations if a['family'] in ['flat','hncs','crsvp']]
    assert all(a['dual_index_equals_mass_count']==200 for a in primary)
    flagged=[r for r in risks if r['grid']=='supplementary' and r['distribution']=='ID' and 'rand' in r['method'] and any(x['flag'] is True for x in r['own_risks'])]
    result=dict(created_at_utc=datetime.now(timezone.utc).isoformat(),status='read_only_descriptive_reanalysis',source_sha256_lf=hashes,
                risk_flag_rule='Observed own-risk mean > own limit + 2 MCSE across 200 seeds; descriptive flag, not multiplicity-adjusted test or G2 verdict',
                degeneracy_definition='A dataset seed is degenerate iff whole_label_rate == 1: full label space for every test case',
                partial_max_limitation='Saved acceptable_recall is a fractional average, not P(all supported covered); cannot compute full-target failure flags from aggregates',
                ablations=ablations,method_cell_risks=risks,flat_hncs_crsvp_dual_equals_mass_all_seeds=True,
                actual_mass_only_shared_metric_differences=paired_metric_mismatches,
                randomized_ID_flagged_method_cells=[{k:r[k] for k in ['hierarchy','scenario','method']} for r in flagged])
    (D/'20260918_WP3B_ANALYSIS_v1.1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    ab=['# WP3B v1.1 — Risk ablation từ dữ liệu đã lưu','','Ngày thực thi ghi trong JSON; tên tệp theo mốc giao việc. Đếm theo seed, không theo từng ca test.', '',
        '| Grid | Cell | Họ/phương pháp dual | t_int > t_mass | bằng | nhỏ hơn | dual index = mass / 200 |','|---|---|---|---:|---:|---:|---:|']
    for a in ablations:
        ab.append('| '+' | '.join(map(str,[a['grid'],a['hierarchy']+'/'+a['scenario'],a['method'],a['t_int_greater'],a['t_int_equal'],a['t_int_less'],a['dual_index_equals_mass_count']]))+' |')
    ab+=['','Flat/HNCS/CRSVP: dual trùng ngưỡng mass ở toàn bộ seed trong cả hai lưới. Các mass-only hiện có cũng khớp metric với dual khi ngưỡng bằng. Đây là tính chất của lưới này, không chứng minh hai ràng buộc luôn tương đương.']
    for label in GRIDS:
        subset=ab[:6]+[line for line in ab[6:] if line.startswith('| '+label+' |')]+ab[-2:]
        (F/f'20260918_WP3B_RISK_ABLATION_{label}_v1.1.md').write_text('\n'.join(subset)+'\n',encoding='utf-8',newline='\n')
    (F/'20260918_WP3B_RISK_ABLATION_v1.1.md').write_text('# WP3B — Risk ablation\n\n- [Of-record](20260918_WP3B_RISK_ABLATION_of_record_v1.1.md)\n- [Lưới bổ sung](20260918_WP3B_RISK_ABLATION_supplementary_v1.1.md)\n\nBằng chứng tính trực tiếp từ raw trong 20260918_WP3B_ANALYSIS_v1.1.json.\n',encoding='utf-8')
    # Split ID/OOD and historical/new tables: each note under 200 lines.
    for label in GRIDS:
        for dist in ['ID','OOD']:
            lines=[f'# WP3B v1.1 — Vi phạm và suy biến — {label} — {dist}','',
                'Hai cột rủi ro là mean ± MCSE. Cờ chỉ theo mục tiêu riêng; n/a là thiếu chỉ số đủ để kiểm, không phải đạt. OOD là số đo thực nghiệm. Suy biến = tỷ lệ seed trả toàn bộ nhãn trên mọi ca test. Không dùng bảng này làm G2 hoặc xếp hạng CP với dual CRC.', '',
                '| Cell | Method | intersection_coverage | missed_expert_mass | Cờ mục tiêu riêng | % seed suy biến |', '|---|---|---:|---:|---|---:|']
            for r in risks:
                if (r['grid'],r['distribution'])!=(label,dist):continue
                values=[]
                for metric in ['intersection_coverage','missed_expert_mass']:
                    st=r['metrics'][metric];values.append(f"{st['mean']:.6f} ± {st['mcse']:.6f}")
                flags=', '.join(x['metric']+': '+('n/a' if x['flag'] is None else 'flag' if x['flag'] else 'không cờ') for x in r['own_risks'])
                lines.append('| '+' | '.join([r['hierarchy']+'/'+r['scenario'],r['method'],*values,flags,f"{r['degenerate_seed_percent']:.1f}"] )+' |')
            (F/f'20260918_WP3B_RISKS_{label}_{dist}_v1.1.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'ablations':len(ablations),'method_cells':len(risks),'primary_dual_mass_all':True,'randomized_ID_flags':result['randomized_ID_flagged_method_cells'],
                      'q_mismatch_cp_degenerate':[(r['hierarchy'],r['method'],r['degenerate_seed_count']) for r in risks if r['grid']=='supplementary' and r['scenario']=='q_mismatch' and r['mode'].endswith('_cp')]},indent=2))


if __name__=='__main__':main()

