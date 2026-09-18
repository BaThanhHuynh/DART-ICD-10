"""Record delegated AI screening honestly; no human reading or consensus claim."""
import csv, hashlib, json, math, random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
D=Path(__file__).resolve().parent
SOURCE=D/'20260919_WP2_SCREENING_TriTam_v0.6.csv'
with SOURCE.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
RESOLVED={
226:('include','Giữ sang toàn văn theo (a)/(b): có thuật toán tạo conformal prediction sets đa biến và finite-sample assurances. Cần kiểm hình dạng miền/độ phức tạp; không đồng nhất Polya-tree với cây nhãn ICD.'),
278:('include','Giữ thận trọng sang toàn văn: abstract nêu conformal coverage trong dự đoán grading/survival đa phương thức. Cần kiểm tập đầu ra và calibration; chưa xem là comparator chính hoặc bằng chứng lâm sàng DART.'),
321:('include','Giữ thận trọng sang toàn văn: transductive CP và chọn nhóm dự đoán độ tin cậy cao có thể liên quan selective prediction (c). Cần kiểm abstention/risk và phân biệt confidence với guarantee.'),
358:('include','Giữ sang toàn văn theo liên hệ (b)/(c): cấu trúc quyết định hai tầng và out-of-sample guarantees từ CP. Cần xác định loss/feasibility target, không coi là tập chẩn đoán.'),
365:('include','Giữ sang toàn văn theo (a)/(b): Mondrian CP cho phân phối đa biến và anomaly localization theo cấu trúc pair-copula. Cần kiểm miền chấp nhận và guarantee; không đồng nhất với phân cấp nhãn.'),
388:('include','Giữ làm nền phương pháp (b): conformal clustering nhiều significance levels và anomaly detection. Cần phân biệt cây cluster với cây nhãn, không coi là baseline phân loại ICD gốc.'),
402:('include','Giữ sang toàn văn theo liên hệ (a): hợp nhất nguồn đo noisy/biased, posterior latent target và MC conformal intervals. Cần kiểm vai trò calibration ground truth và so với phân phối chuyên gia; không suy ra tương đương.'),
403:('include','Giữ thận trọng sang toàn văn: abstract nêu cơ chế UQ tạo prediction intervals có coverage. Cần kiểm đây là đóng góp set prediction hay ứng dụng CP thuần túy; hierarchy transformer không tự thỏa tiêu chí cây nhãn.'),
464:('include','Giữ sang toàn văn theo liên hệ (a): dữ liệu chia reliability tiers, weighting và CP có dự đoán ambiguous. Cần kiểm calibration dưới nhãn kém tin cậy; không mặc định có noise-robust guarantee.'),
478:('include','Giữ sang toàn văn theo (c): conformal outlier detection với false-alarm rate do người dùng đặt và sliding-window coverage. Cần đối chiếu điều kiện phụ thuộc thời gian và target risk.'),
510:('include','Giữ thận trọng sang toàn văn: abstract nêu conformal sets sau hierarchical pooling giữa đơn vị; cần kiểm cấu trúc dữ liệu và coverage theo nhóm, chưa coi là hierarchical label prediction.'),
571:('exclude','Loại theo abstract: bộ artifact minh bạch/provenance cho clinical NLP và benchmark ICD nhiều nhãn; không nêu bất đồng chuyên gia, set/credal prediction hoặc CRC/selective risk theo (a)–(d). Coding đơn thuần không đủ tiêu chí (d).'),
649:('include','Giữ sang toàn văn theo liên hệ (a): conformal intervals trên đồ thị không gian và phân tích undercoverage/label noise. Giữ kết quả âm; cần kiểm cấu trúc miền và giả định calibration, chưa xác nhận guarantee tác giả nêu.'),
653:('include','Giữ sang toàn văn theo liên hệ (a): cân bằng aleatoric/epistemic uncertainty và đánh giá predictive set size. Cần kiểm cách tạo sets/coverage và vai trò CP comparator; tối ưu NLL không tự là CRC.'),
658:('exclude','Loại theo abstract: điều khiển ngưỡng classifier đa nhãn để tạo báo cáo theo ROC. Không mô tả calibrated prediction sets/CRC hoặc bất đồng chuyên gia; thay đổi sensitivity/specificity không tự là kiểm soát risk theo (c).'),
664:('exclude','Loại theo abstract: chẩn đoán fixed-threshold classifier EC và đề nghị post-hoc conformal calibration như safeguard; không trình bày phương pháp/kết quả set calibration, risk control hoặc target bất đồng. Không loại vì kết quả âm; căn cứ là đóng góp thực tế chưa đáp ứng (a)–(d).'),
}
ledger=[]
for r in rows:
    if r['decision']:
        r.update(screening_actor='previous_record_see_provenance',decision_origin='previous_user_approval',delegated_by='',delegated_on='')
        continue
    n=int(r['record_id'][4:]);before=r['ai_suggested_decision']
    decision,reason=RESOLVED.get(n,(before,r['ai_suggested_reason']))
    assert decision in ('include','exclude')
    r.update(reader='AI (delegated by TriTam)',decision=decision,reason=reason,ai_assist='suggestion',ai_suggested_decision=decision,ai_suggested_reason=reason,
             approved_by='',approved_on='',read_date='',review_status='delegated_AI_screening_pending_human_validation',
             screening_actor='AI',decision_origin='explicit_user_delegation_2026-09-18',delegated_by='TriTam',delegated_on='2026-09-18')
    if n in RESOLVED: r['ai_reviewed_on']='2026-09-18'
    ledger.append(dict(record_id=r['record_id'],previous_suggestion=before,decision=decision,reason=reason,source_url=r['source_url'],
                       evidence_basis=r['ai_evidence_basis'],screening_actor='AI',delegated_by='TriTam',human_read_verified=False))
assert len(ledger)==640 and len(RESOLVED)==16
old=json.loads((D/'20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json').read_text(encoding='utf-8'))
oldmap={r['record_id']:r for r in old['records']}
excluded=sorted(r['record_id'] for r in ledger if r['decision']=='exclude')
sample=random.Random(20260919).sample(excluded,math.ceil(.1*len(excluded)))
byid={r['record_id']:r for r in rows};audit=[]
for id_ in sample:
    r=byid[id_];oldr=oldmap.get(id_)
    reuse=bool(oldr and oldr['abstract']==r['abstract'])
    audit.append(dict(record_id=id_,title=r['title'],abstract=r['abstract'],source_url=r['source_url'],proposed_reason=r['reason'],
        ai_second_check=oldr['ai_second_check'] if reuse else '',ai_second_check_reason=oldr['ai_second_check_reason'] if reuse else '',
        human_check='',human_reason='',human_checked_by='',human_checked_on=''))
def save(n,x): (D/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
save('20260918_WP2_DELEGATED_SCREENING_v0.1.json',dict(created_at_utc=datetime.now(timezone.utc).isoformat(),
 authorization_quote='phan nay toi giao ban lam',scope='640 title/abstract screening decisions by AI under TriTam responsibility; not human reading or team acceptance',
 source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),counts=dict(Counter(r['decision'] for r in ledger)),records=ledger))
save('20260918_WP2_DELEGATED_AUTHOR_INPUT_v0.1.json',dict(screening=rows,audit=audit))
save('20260918_WP2_EXCLUSION_AUDIT_v0.3.json',dict(status='sample_of_delegated_AI_exclusions_pending_human_validation',seed=20260919,
 scope='475 newly delegated exclusions; two old approved exclusions are outside this new batch',population_ids=excluded,sample_ids=sample,records=audit,human_audit_completed=False))
print(json.dumps(dict(new_decisions=Counter(r['decision'] for r in ledger),total=Counter(r['decision'] for r in rows),audit=len(audit),ai_second_checks_reused=sum(bool(r['ai_second_check']) for r in audit)),ensure_ascii=False))
