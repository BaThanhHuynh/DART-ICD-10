"""Validate each completed cell and summarize both risks without cross-run pooling."""
from pathlib import Path
import csv, json, hashlib, statistics
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'BaoCao/TriTam/du_lieu'
OUT=ROOT/'results/wp3b_dev018_supplementary_20260929'
manifest=json.loads((OUT/'SUPPLEMENTARY_RUN.json').read_text())
assert manifest['status']=='complete' and len(manifest['cells'])==12
summary=[]
for cell in manifest['cells']:
    p=OUT/cell['cell']/'simulation_v2_runs.csv'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cell['raw_sha256']
    metadata_path=OUT/cell['cell']/'run_metadata.json'
    assert hashlib.sha256(metadata_path.read_bytes()).hexdigest()==cell['metadata_sha256']
    meta=json.loads(metadata_path.read_text(encoding='utf-8'))
    assert meta['PYTHONHASHSEED']=='0' and meta['numpy_version']=='2.5.3'
    assert meta['python_version'].startswith('3.13.0')
    assert meta['git_commit']==manifest['source_commit']
    assert meta['repetitions']==200 and meta['seed_offset']==0
    assert meta['n_calibration_values']==[150] and meta['n_test']==300
    cfg=OUT/'configs'/(cell['cell']+'.json')
    assert hashlib.sha256(cfg.read_bytes()).hexdigest()==meta['config_sha256']
    for name, digest in meta['source_sha256'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    rows=list(csv.DictReader(p.open(encoding='utf-8')))
    assert len(rows)==400
    assert {r['method'] for r in rows}=={'aps_rand_dual','raps_rand_dual'}
    assert all(float(r['alpha'])==.1 and float(r['delta'])==.2 for r in rows)
    assert all(int(r['n_calibration'])==150 and int(r['n_test'])==300 for r in rows)
    for name in sorted({r['method'] for r in rows}):
        rs=[r for r in rows if r['method']==name]
        assert len(rs)==200 and {int(r['seed']) for r in rs}==set(range(200))
        values={}
        for metric in ('intersection_coverage','missed_expert_mass','average_set_size'):
            xs=[float(r[metric]) for r in rs]
            values[metric]={'mean':statistics.mean(xs),'mcse':statistics.stdev(xs)/len(xs)**.5}
        summary.append({'cell':cell['cell'],'method':name,'seeds':200,'metrics':values})
result={'classification':'supplementary','of_record':False,'source_commit':manifest['source_commit'],
        'cells':12,'rows':4800,'runtime':'Python3.13.0/NumPy2.5.3/PYTHONHASHSEED=0',
        'exploratory_small_sample':False,'interpretation':'Descriptive results only; no OOD guarantee; no cross-runtime comparison to historical data.',
        'summary':summary}
p=D/'20260929_DEV018_SUPPLEMENT_SUMMARY_v0.1.json'
with p.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
lines=['# DEV-018 — Kết quả chạy bổ sung ngày 29/09/2026','','Ghi chú kỹ thuật do AI soạn; không thay báo cáo tuần của Trí Tâm.',
       '', '12 ô × 200 seed × 2 phương pháp = 4.800 dòng. Hiệu chỉnh150/kiểm300, seed0–199. Chỉ APS/RAPS randomized, chế độ dual CRC. Không đổi raw of-record.',
       '', 'Runtime chuẩn Python3.13.0/NumPy2.5.3, PYTHONHASHSEED=0. Commit: '+manifest['source_commit']+'.',
       'Đây là kết quả supplementary; kiểm cỡ mẫu xác nhận đạt, không phải khối exploratory nhỏ. Metadata gốc giữ nguyên, gồm git_dirty phản ánh các tệp mới chưa commit.',
       '', '| Ô | Phương pháp | Intersection coverage | Missed expert mass |', '|---|---|---:|---:|']
for row in summary:
    m=row['metrics'];lines.append(f"| {row['cell']} | {row['method']} | {m['intersection_coverage']['mean']:.6f} | {m['missed_expert_mass']['mean']:.6f} |")
lines+=['','Nguồn: results/wp3b_dev018_supplementary_20260929/SUPPLEMENTARY_RUN.json; mỗi ô có raw, config, metadata và log riêng. JSON summary cùng ngày lưu mean/MCSE.',
        '', 'Giới hạn: chưa so ghép cặp với khối cũ; DEV-012 có thể làm dữ liệu khác giữa runtime. Không kết luận hơn/kém HNCS hoặc bảo đảm OOD. Không đưa CP comparator vào G2. Chưa coi là nghiệm thu khoa học hoặc đã gửi cho Bá Thành.']
p=ROOT/'BaoCao/TriTam/file_nop/20260929_DEV018_SUPPLEMENT_REPORT_v0.1.md'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(lines)+'\n')
print('Verified 12 cells, 4800 rows; summary and technical report saved.')
