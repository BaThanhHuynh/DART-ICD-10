"""Prepare JSON authoring inputs and receipts; CSVs are authored with artifact-tool."""
import csv, hashlib, json, re
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
def read(name):
    with (D/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,obj):
    (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old=read('20260919_WP2_SCREENING_TriTam_v0.7.csv')
sample=read('20260918_WP2_EXCLUSION_AUDIT_v0.3.csv')
by={r['record_id']:r for r in old}
flag=[r['record_id'] for r in old if r['ai_evidence_basis']=='title_only' and 'conformal' in r['abstract'].lower() and re.search('uncertaint|coverage|calibrat|quantile|predict',r['abstract'],re.I)]
expected=['WP2-'+x for x in '094 112 125 127 142 144 149 213 238 256 290 319 334 336 351 411 430 454 503 514 551 552'.split()]
assert sorted(flag)==expected
assert all(by[x]['decision']=='exclude' and by[x]['screening_actor']=='AI' for x in flag)
sampleby={r['record_id']:r for r in sample}
assert len(sampleby)==48 and set(flag)&set(sampleby)=={'WP2-127'}
audit=[]
for rid in sorted(set(flag)|set(sampleby)|{'WP2-334'}):
    r=by[rid]
    a=dict(sampleby[rid]) if rid in sampleby else dict.fromkeys(sample[0],'')
    a.update(record_id=rid,title=r['title'],abstract=r['abstract'],source_url=r['source_url'],proposed_reason=r['reason'])
    a['nguon_chon']='ca_hai' if rid in flag and rid in sampleby else 'mau_48' if rid in sampleby else 'co_22'
    a['original_decision']=r['decision']
    a['selection_rule_version']='MinhHien_reply_received_20260923'
    audit.append(a)
assert len(audit)==69
reasons={
'WP2-010':'Đối chiếu CP làm sạch candidate labels trong huấn luyện PLL; khác xuất tập acceptable.',
'WP2-011':'Đối chiếu credal pseudo-label tự sinh và CP; khác q_sup do chuyên gia cung cấp.',
'WP2-013':'Đối chiếu CP phân cấp; không đồng nhất với target bất đồng chuyên gia và dual risk.',
'WP2-014':'Đối chiếu CRC cho loss không đơn điệu; lưu ý điều kiện stability.',
'WP2-015':'Đối chiếu multi-expert CRC trong LLM judging; không phải chuyên gia lâm sàng.',
'WP2-020':'Đối chiếu y văn bản và abstention; không gán bảo đảm CP/dual-CRC cho HUQ-2.'}
screen=[]
for r in old:
    n=dict(r)
    n.update(ai_delegated_decision=r['decision'] if r['screening_actor']=='AI' else '',
      ai_delegated_reason=r['reason'] if r['screening_actor']=='AI' else '',
      prior_decision=r['decision'],prior_reason=r['reason'],prior_reader=r['reader'],
      prior_screening_actor=r['screening_actor'],prior_decision_origin=r['decision_origin'],
      human_reported_decision='include' if r['record_id'] in reasons else '',
      human_reported_reason=reasons.get(r['record_id'],''),human_review_scope='abstract' if r['record_id'] in reasons else '',
      human_confirmation_received_on='2026-09-22' if r['record_id'] in reasons else '',
      human_read_date_status='confirmed_20260923' if r['record_id'] in reasons else 'not_reported')
    n.update(decision='',reason='',reader='',read_date='',screening_actor='',decision_origin='',
      review_status='human_abstract_confirmed' if r['record_id'] in reasons else 'awaiting_human_read')
    if r['record_id'] in reasons:
        n.update(decision='include',reason=reasons[r['record_id']],reader='TriTam',read_date='2026-09-22',screening_actor='TriTam',decision_origin='human_abstract_review_after_AI_notes',ai_assist='AI prepared notes and transcribed; TriTam read abstract and confirmed decision')
    screen.append(n)
tiers=[]
for r in old:
    if r['decision']!='include':continue
    p=r['priority']
    tier='T1' if p in ('old20','near_domain8') else 'T2' if p in ('CP_vocabulary','new_Q13_Q15') else 'T3'
    tiers.append(dict(record_id=r['record_id'],title=r['title'],tier=tier,
      tier_basis='priority_v0.7='+p,assignment_origin='AI_priority_only_not_new_screening',
      abstract=r['abstract'],source_url=r['source_url'],full_text_url=r['full_text_url'],
      human_abstract_confirmation='include' if r['record_id'] in reasons else ''))
assert len(tiers)==191
matrix=read('20260912_WP2_NOVELTY_MATRIX_v0.3.csv')
draft=[]
for r in matrix:
    rid=re.search(r'WP2-\d+',r['Công trình']).group()
    draft.append(dict(r,review_scope='abstract' if rid in reasons else 'inherited_v0.3_not_rechecked',
      human_abstract_note=reasons.get(rid,''),human_reader='TriTam' if rid in reasons else '',
      human_read_date='2026-09-22' if rid in reasons else '',verified_by='',status='draft_of_record_v0.3_unchanged'))
assert set(reasons)<=set(re.search(r'WP2-\d+',r['Công trình']).group() for r in matrix)
jobs=[dict(name='Screening',dest='20260923_WP2_SCREENING_TriTam_v0.8.csv',rows=screen),
dict(name='Audit69',dest='20260923_WP2_EXCLUSION_AUDIT_v0.4.csv',rows=audit),
dict(name='Tier191',dest='20260923_WP2_INCLUDE_TIERS_v0.1.csv',rows=tiers),
dict(name='MatrixDraft',dest='20260923_WP2_NOVELTY_MATRIX_DRAFT_v0.4.csv',rows=draft)]
save('20260923_WP2_AUTHOR_INPUT_v0.8.json',jobs)
prisma=json.loads((D/'20260917_WP2_PRISMA_PARTIAL_v0.5.json').read_text(encoding='utf-8'))
prisma.update(updated_on='2026-09-23',status='partial_AI_screening_human_validation_in_progress',
 decision_pending=662,decision_pending_definition='Six human abstract decisions dated 2026-09-22; 662 lack a verified human read.',
 ai_delegated_decisions=dict(Counter(r['decision'] for r in old if r['screening_actor']=='AI')),
 historical_screening_totals=dict(Counter(r['decision'] for r in old)),
 human_abstract_confirmations_received=6,human_abstract_confirmed_ids=list(reasons),
 independent_human_reads_verified=0,manual_audit_unique=69,manual_random_sample=48,
 manual_targeted_only=21,manual_completed=sum(bool(r['human_check']) for r in audit),
 manual_10_percent_check_status='prepared_69_unique_awaiting_human_results',
 manual_random_false_exclusion_rate=None,manual_targeted_false_exclusion_rate=None,
 manual_alert_threshold_count=4,manual_alert_denominator=69,
 reading_scope_change='TriTam reports MinhHien accepts abstract reading, 2026-09-23; attached reply only addresses audit selection.',
 fulltext_completion_claimed=False)
save('20260923_WP2_PRISMA_PARTIAL_v0.6.json',prisma)
receipt=dict(flagged=flag,random_sample=list(sampleby),overlap=['WP2-127'],unique=69,
 tier_counts=dict(Counter(r['tier'] for r in tiers)),human_abstract_confirmed=list(reasons),
 source_hashes={n:hashlib.sha256((D/n).read_bytes()).hexdigest() for n in ['20260919_WP2_SCREENING_TriTam_v0.7.csv','20260918_WP2_EXCLUSION_AUDIT_v0.3.csv','20260912_WP2_NOVELTY_MATRIX_v0.3.csv']})
save('20260923_WP2_PREPARATION_RECEIPT_v0.1.json',receipt)
print(json.dumps({k:v for k,v in receipt.items() if k not in ('random_sample','source_hashes')},ensure_ascii=False))
