"""Refresh report from verified existing analysis, without rerunning experiments."""
import hashlib,json
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent;ROOT=D.parents[2];F=D.parent/'file_nop'
a=json.loads((D/'20260918_WP3B_ANALYSIS_v1.1.json').read_text(encoding='utf-8'))
for name,h in a['source_sha256_lf'].items():
    assert hashlib.sha256((ROOT/name.replace('\\','/')).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h,name
meta=[]
for p in sorted((ROOT/'results/wp3b_confirmatory_20260911').glob('*/run_metadata.json')):
    m=json.loads(p.read_text(encoding='utf-8'));meta.append(dict(path=p.relative_to(ROOT).as_posix(),commit=m.get('git_commit'),dirty=m.get('git_dirty'),hashseed=m.get('pythonhashseed',m.get('PYTHONHASHSEED')),started=m.get('started_at_utc')))
counts=[]
for grid in ('of_record','supplementary'):
 for dist in ('ID','OOD'):
    rs=[r for r in a['method_cell_risks'] if r['grid']==grid and r['distribution']==dist]
    counts.append(dict(grid=grid,distribution=dist,method_cells=len(rs),flagged_cells=sum(any(x['flag'] is True for x in r['own_risks']) for r in rs),unassessable_cells=sum(any(x['flag'] is None for x in r['own_risks']) for r in rs)))
evidence=dict(metadata=meta,risk_counts=counts,source_analysis='20260918_WP3B_ANALYSIS_v1.1.json',raw_hashes_verified=len(a['source_sha256_lf']))
(D/'20260923_WP3B_REPORT_EVIDENCE_v1.2.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
text='''# WP3B — Báo cáo baseline v1.2

Ngày cập nhật thực tế: 23/09/2026. Bản này cập nhật trạng thái/quy tắc và tổng hợp
bằng chứng v1.1 đã kiểm hash; không tạo lưới mô phỏng mới hoặc thay of-record.

## 1. Đã làm

DEV-008 đã nghiệm thu theo quyết định 3 ngày 16/09; DEV-012 giữ of-record và generator.
DEV-018 đã có bản vá ứng viên, năm kiểm bắt buộc xanh, toàn suite ứng viên 212 kiểm OK.
Chưa có chữ ký Bá Thành, nên production U và lưới randomized bổ sung chưa triển khai.
Gói rà: [DEV-018](20260922_DEV018_GOI_RA_SOAT_v0.1.md).

`decision_report.py` in Python/NumPy runtime. Replay trước/sau trong cùng runtime
cho hai CSV byte-identical; kết quả lịch sử không bị ghi đè.

### Provenance lưới bổ sung cũ

'''
text+=f"Đọc {len(meta)} metadata: git_dirty=true {sum(m['dirty'] is True for m in meta)}/{len(meta)}, thiếu PYTHONHASHSEED {sum(m['hashseed'] is None for m in meta)}/{len(meta)}.\n"
text+='Commit trong metadata: '+', '.join(f"`{k}` ({v} khối)" for k,v in Counter(m['commit'] for m in meta).items())+'.\n'
text+='''Commit khi dirty không mô tả trọn mã chạy; dùng source hashes đi kèm để truy vết.
Không suy cùng seed số học thành cùng dataset giữa các lần chạy lịch sử.

### Số ô có cờ theo ID/OOD

Cờ: mean risk riêng > giới hạn riêng + 2 MCSE, mô tả theo 200 seed, không phải G2
hoặc kiểm định đã hiệu chỉnh đa so sánh. Đếm theo ô phương pháp, có thể đồng thời có
rủi ro khác không đánh giá được. Partial-max giữ n/a khi thiếu target đầy đủ.

| Lưới | Phân phối | Ô phương pháp | Có ít nhất một cờ | Có target n/a |
|---|---|---:|---:|---:|
'''
for r in counts:text+=f"| {r['grid']} | {r['distribution']} | {r['method_cells']} | {r['flagged_cells']} | {r['unassessable_cells']} |\n"
text+='''
Chi tiết số đo giữ tại các bảng v1.1 (mỗi comparator in cả intersection_coverage và missed_expert_mass):

- [Of-record ID](20260918_WP3B_RISKS_of_record_ID_v1.1.md), [OOD](20260918_WP3B_RISKS_of_record_OOD_v1.1.md).
- [Bổ sung ID](20260918_WP3B_RISKS_supplementary_ID_v1.1.md), [OOD](20260918_WP3B_RISKS_supplementary_OOD_v1.1.md).
- [Ablation of-record](20260918_WP3B_RISK_ABLATION_of_record_v1.1.md), [bổ sung](20260918_WP3B_RISK_ABLATION_supplementary_v1.1.md).

CP chỉ so cạnh nhau; không so hơn/kém HNCS về size, không đưa CP vào G2.
Không tạo verdict riêng. Các số A/B một ô và suy biến trong v1.1 vẫn là chẩn đoán có giới hạn.

## 2. Cách kiểm chứng

Kiểm hash LF toàn bộ raw được tham chiếu bởi analysis v1.1 trước khi tổng hợp số ô;
không đọc all_runs.csv. Receipt: `../du_lieu/20260923_WP3B_REPORT_EVIDENCE_v1.2.json`.
Replay: `../du_lieu/20260923_WEEK02_VERIFICATION_v0.1.json`.
Log toàn suite ứng viên: `../du_lieu/20260922_DEV018_FULL_SUITE_CANDIDATE_v0.2.txt`.
Suite trên production U cũ còn đỏ ở ba kiểm mới theo thiết kế test-first.

## 3. Chưa làm được

Chưa chạy randomized trên mọi ô sau sửa U vì chưa có chữ ký rà độc lập.
Không khôi phục hash seed lịch sử; không suy target partial-max từ aggregate recall.
Chưa gửi gói rà hoặc ghi ngày/chữ ký thay người phụ trách.

## 4. Giả định đã dùng

MCSE tính giữa dataset seed, giữ phân biệt lưới of-record và supplementary.
Nguyên nhân U cố định: `dart_icd_v2/simulation.py::build_case_sequences` tại nguồn
29cfb28, dòng 317 dùng `[method.seed, stream]`; dataset_seed chưa đi vào RNG đó.
Ứng viên thêm dataset_seed, stream calibration=1/test=2, APS/RAPS chung U.

## 5. Kết quả âm / điều không như mong đợi

Randomized U cũ có cờ rủi ro ID; A/B một ô không chứng minh mọi ô sẽ đạt sau vá.
Dual trùng mass-only trong các cấu hình đã kiểm; không chứng minh hai ràng buộc luôn tương đương.
CP có suy biến; OOD không có tuyên bố bảo đảm; mô phỏng không là bằng chứng lâm sàng.
Lần toàn suite ứng viên đầu lỗi thiếu tệp tham chiếu; log lỗi được giữ cùng log kiểm lại.

## 6. Đề xuất việc tiếp theo

Bá Thành rà độc lập gói DEV-018. Khi đủ điều kiện, áp dụng patch và chạy chỉ randomized
vào thư mục bổ sung mới, ghi PYTHONHASHSEED/runtime và đủ metadata; giữ nguyên khóa gamma.
Minh Hiền điều phối tiến độ; vai nghiệm thu WP3B vẫn thuộc Bá Thành.
'''
(F/'20260923_WP3B_BASELINE_REPORT_v1.2.md').write_text(text,encoding='utf-8',newline='\n')
print(json.dumps(evidence['risk_counts'],indent=2))
