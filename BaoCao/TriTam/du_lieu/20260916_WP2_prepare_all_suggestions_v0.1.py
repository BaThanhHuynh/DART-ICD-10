"""Materialize AI title/abstract screening proposals, never human decisions.

Core abstracts and all remaining titles were reviewed in the conversation.
Explicit overrides preserve topic-specific judgements; lexical categories below
organize reasons/evidence, not final decisions. No full texts were read this week.
"""
import csv
import hashlib
import json
import math
import random
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
D=Path(__file__).resolve().parent
F=D.parent/'file_nop'
SOURCE=D/'20260917_WP2_REVIEW_INPUTS_v0.5.json'
data=json.loads(SOURCE.read_text(encoding='utf-8'))
rows=data['screening']
def rid(i):return f'WP2-{i:03d}'
def save(name,obj):
    (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

# These overrides were assigned after reading the complete exported abstracts.
OVERRIDES={
96:('include','c-background','Benchmark cho thấy CP thất bại khi chuyển protein; giữ làm đối chiếu giới hạn OOD, không coi là baseline mới.'),
152:('include','a/c','CSForest tạo dự đoán tập và abstain bằng tập rỗng dưới label shift; từ vựng ban đầu bỏ sót conformalization/Jackknife+aB.'),
225:('include','a','Credal set bao phủ dự đoán mô hình cloud được chưng cất; target là phân phối mô hình, không tự coi là phân phối nhãn chuyên gia đúng.'),
457:('include','b-background','Khoảng hạng task/leaderboard có conformal và cấu trúc phân cấp; giữ nền phương pháp, phân biệt hierarchy dữ liệu với hierarchy nhãn ICD.'),
574:('include','b-background','Dự báo năng lượng có sequential conformalized quantile regression và biểu diễn phân cấp; giữ đối chiếu nền, không phải baseline tập nhãn.'),
34:('include','b-background','Group-aware CP cho dữ liệu bệnh viện; hierarchy của nhóm quan sát khác cây nhãn. Cần kiểm khả năng trùng công trình WP2-050 ở vòng toàn văn.'),
50:('include','b-background','CP khoảng nằm viện với dữ liệu bệnh viện phân nhóm; abstract gần WP2-034. Giữ mã riêng, đánh cờ possible study duplicate thay vì tự gộp.'),
159:('include','b-background','CP với phụ thuộc thời gian/cross-section; giữ đối chiếu kiểu coverage và giới hạn longitudinal, không coi là ICD set baseline.'),
226:('uncertain','scope','Hierarchical Polya-tree là mô hình mật độ; abstract chưa rõ đóng góp về structured output/set target theo (a)–(d). Cần người dùng xét phạm vi.'),
321:('uncertain','scope','Phân loại ASD với transductive CP và clustering ensemble; chưa rõ bài giải quyết tập nhãn có cấu trúc hay chỉ phân loại nhị phân với confidence.'),
358:('uncertain','scope','Hierarchical mixed-integer optimization dùng CP cho hiệu năng ngoài mẫu; chưa rõ có đối sánh về tập dự đoán hoặc target risk của review.'),
365:('uncertain','scope','Mondrian CP hỗ trợ phát hiện bất thường bằng copula; hierarchy ở cấu trúc mô hình, chưa rõ structured prediction set hay risk control liên quan.'),
388:('uncertain','scope','Conformal clustering nhiều mức, không phải phân loại tập nhãn; cần quyết định có giữ làm nền theo (b) hay ngoài phạm vi.'),
390:('exclude','outside_scope','Dự báo dịch dengue bằng ensemble/Bayesian và conformal inference; abstract không nêu set target, cấu trúc tập nhãn, CRC hay bất đồng chuyên gia theo (a)–(d).'),
402:('uncertain','scope','Hợp nhất nhiều cảm biến không có ground truth huấn luyện và MC conformal; cần phân biệt latent regression với phân phối nhãn/bất đồng chuyên gia.'),
464:('uncertain','scope','Tiers độ tin cậy dữ liệu và CP genotoxicity có thể hữu ích cho nhãn không chắc chắn; chưa rõ cơ chế hiệu chỉnh cho noise hoặc ambiguous target.'),
478:('uncertain','scope','Conformal outlier detection kiểm false alarm; cần xét có thuộc risk control của (c), tránh đồng nhất mọi pipeline hierarchical với tập nhãn phân cấp.'),
510:('uncertain','scope','CP đặt sau Bayesian pooling giữa doanh nghiệp; hierarchy là mô hình, abstract chưa cho thấy structured set output phù hợp (b).'),
567:('include','c-survey','Survey có CRC trong tác tử; giữ để truy tài liệu gốc, không đưa như baseline gốc vào ma trận.'),
589:('include','c-survey','Review UQ, CP và CRC; giữ nguồn truy tài liệu/nền, không coi là phương pháp baseline riêng.'),
610:('exclude','outside_scope','CQR cho hiệu ứng điều trị đột quỵ; ICD dùng định nghĩa outcome, không phải bài toán coding/differential set hay bất đồng chuyên gia. Không thỏa rõ (a)–(d).'),
617:('exclude','homonym_prediction_set','So sánh xác suất sống từ mã chấn thương ICD-9/AIS; prediction sets là nhóm dự báo kiểm định, không có CP/CRC hay dự đoán tập mã.'),
618:('include','a/b-survey','Review CP multi-label và các kiểu guarantee; giữ để truy phương pháp gốc, không xem survey là baseline độc lập.'),
621:('include','a/b','Nested CP chuyển multiclass sang multi-label patient subtyping; giữ để kiểm định nghĩa nhãn và guarantee ở vòng toàn văn.'),
627:('exclude','outside_scope','Phân biệt u vú lành/ác bằng ResNet và ensemble voting; prediction set là tập dữ liệu test. Abstract không mô tả CP/CRC hoặc bất đồng chuyên gia.'),
630:('exclude','homonym_conformity','Sinh trò chơi theo archetype/narrative-conforming graph; không phải conformal prediction hay structured prediction sets có kiểm soát rủi ro.'),
631:('include','a-near','Hiệu chỉnh CP với nhãn nhiễu và noise level; giữ để phân biệt corrupted singleton với acceptable set.'),
632:('include','a/b','Cross-conformal cho multi-label và độ tin cậy của label subsets; cần kiểm loại guarantee, không suy ra hiệu lực split CP thông thường.'),
633:('exclude','homonym_conformity','VLM unsupervised multi-label recognition, conform là sự phù hợp phân phối nhãn; không nêu CP/CRC hay dự đoán vùng tin cậy.'),
634:('include','a-near','Adaptive CP dưới random label contamination, trực tiếp liên quan nhãn không hoàn hảo; cần kiểm mô hình nhiễu.'),
635:('include','c-near','RAPS tối ưu coverage theo strata kích thước tập trên ảnh y tế; giữ kiểm cơ chế calibration/stratification, chưa xác minh guarantee từ abstract.'),
636:('exclude','homonym_conformity','Schema compliance/validation-repair ICD/FHIR; conforming là đúng định dạng, không kiểm soát rủi ro tập chẩn đoán hoặc bất đồng chuyên gia.'),
637:('include','a-thesis','Luận án về calibration/noise-aware CP; giữ để truy các công trình gốc và chống đếm đôi với WP2-631/640/645.'),
638:('include','a-near','CP dùng chọn trọng số/prune dữ liệu noisy/imbalanced; giữ kiểm liên hệ nhãn không hoàn hảo, không mặc định có guarantee target DART.'),
639:('include','a-near','Conformal margin trong học noisy labels; giữ để kiểm noisy target và tác động tập dự đoán, phân biệt training loss với CRC.'),
640:('include','a-near','NACP ước lượng ngưỡng clean label từ calibration noisy; abstract nêu finite-sample cho uniform noise.'),
641:('include','a/c','Multi-label CP hạn chế false positives và tối ưu true positive rate; đối sánh target cost/coverage, không đồng nhất missed expert mass.'),
642:('include','a/b','Rule-based multi-label CP hiệu chỉnh conformity của candidate rules; giữ đọc tiếp về vùng label sets.'),
643:('exclude','homonym_conformity','Liệt kê shortest walks theo regular path query; multi-label là cạnh đồ thị, conforms là thỏa truy vấn. Không CP/CRC.'),
644:('include','a/c','BCOPS dưới label noise và abstention cho outlier; giữ cả kết quả âm về nhiễu.'),
645:('include','a-near','Regression CP với calibration noisy và ngưỡng clean; liên quan nhãn nhiễu, khác target tập ICD.'),
646:('exclude','outside_scope','Ensemble RAKEL/set covering cho multi-label; coverage là phủ tổ hợp labels để dựng ensemble, không statistical coverage của CP/CRC.'),
647:('include','a/c','Noise-robust online CP cho uniform noise biết rate; guarantee online cần tách khỏi split finite-sample DART.'),
648:('exclude','homonym_conformity','Sinh ảnh GAN theo thuộc tính/mask; conform là phù hợp thị giác, không statistical conformal.'),
649:('uncertain','scope','CP flood mapping báo undercoverage và gợi ý label noise; chưa rõ đóng góp phương pháp theo (a)–(c), giữ chờ xét thay vì loại do kết quả âm.'),
650:('include','c/d','Severity-weighted differential-diagnosis risk, conformal sets và hỏi thông tin tuần tự; rất gần miền, cần đọc toàn văn để phân biệt target/guarantee.'),
651:('exclude','homonym_conformity','RiskyDiff sinh ảnh khó có category conformity; conformity là khớp nhãn điều kiện, không CP hoặc calibrated risk guarantee.'),
652:('exclude','outside_scope','So sánh MRI/PET cho phân loại Alzheimer; conforms là phù hợp tri thức lâm sàng, không dự đoán tập/CRC hay bất đồng chuyên gia.'),
653:('uncertain','scope','JUCAL hiệu chỉnh aleatoric/epistemic bằng NLL; CP được nêu làm comparator. Cần xét có đóng góp phù hợp credal/set target, không tự gọi là CRC.'),
654:('include','a/c','Lý thuyết CP/risk control dưới noisy labels, phân biệt coverage nhãn clean với noisy; nền quan trọng cho target chuyên gia.'),
655:('include','a/b','Single-positive multi-label supervision và calibrated set output; gần partial labels, cần kiểm giả định ground truth.'),
656:('include','a-near','Noise-adaptive conformal classification với marginal coverage; kiểm khả năng liên hệ phiên bản WP2-634 trước đếm hai công trình.'),
657:('include','d-resource','Toolkit clinical tasks/coding và UQ có CP; giữ làm nguồn đối sánh triển khai/dataset, không coi toolkit là baseline lý thuyết.'),
658:('uncertain','scope','Threshold-controlled radiology reports có multi-label và sensitivity/specificity, nhưng không CP/CRC hay expert disagreement trong abstract; cần xét tiêu chí (d).'),
659:('include','a/c','Robust conformalized selection dưới contaminated calibration, FDR bất đối xứng; abstract nói asymptotic, không ghi finite-sample thay tác giả.'),
660:('exclude','homonym_conformity','Thiết kế baffle biventricular repair và CFD; anatomically conformal là hình học, multi-labeled domain không phải tập dự đoán.'),
661:('include','a/c','Set-valued treatment policy, learning-to-defer và conformal/noisy-label construction; giữ đối sánh ambiguity/target.'),
662:('exclude','homonym_conformer','StutterFuse dùng Conformer encoder và multi-label classifier; Conformer là kiến trúc mạng, không conformal guarantee.'),
663:('exclude','homonym_conformity','Học noisy labels với giả định Gaussian; conforms là tuân phân phối mô hình, không CP/CRC hoặc set target.'),
664:('uncertain','scope','EC multi-label threshold diagnostic đề nghị CP safeguard; abstract chưa rõ CP được thực hiện/đánh giá hay chỉ đề xuất tương lai.'),
665:('exclude','homonym_conformity','Biểu diễn lời giải đại số và strategy conformity; không UQ conformal hoặc tiêu chí (a)–(d).'),
666:('exclude','homonym_conformity','GAN sinh wallpaper phù hợp thẩm mỹ; multi-label semantics không tạo vùng dự đoán có statistical coverage.'),
668:('exclude','homonym_conformity','RCAL phục hồi Gaussian representation dưới long-tail/noise; conform là giả định phân phối, không conformal risk/prediction.'),
571:('uncertain','d-scope','Clinical NLP provenance và ICD labels, không nêu bất đồng chuyên gia; giữ để người dùng xét có cần nguồn nền (d), không tự xem là novelty comparator.'),
}
CHEM={607,608,609,611,612,613,614,615,616,619,620,622,623,624,625,626,628,629}
for i in CHEM:
    OVERRIDES[i]=('exclude','homonym_prediction_set','Abstract mô tả phân loại/QSAR/chemometrics hoặc genotype và chia calibration/training/prediction set. Prediction set là tập mẫu kiểm tra, không phải tập nhãn dự đoán có bảo đảm CP/CRC; ngoài (a)–(d).')

# Ambiguous title-only cases remain uncertain rather than being excluded by absence of a keyword.
TITLE_UNCERTAIN={32,35,46,56,58,59,63,66,75,78,93,98,101,132,203,204,215,222,223,232,234,253,262,271,278,291,294,297,299,301,312,323,326,327,341,343,354,357,359,391,403,417,438,445,446,447,452,462,473,475,479,490,498,501,504,506,534,549,586,591,596,606}
ABSTRACT_READ_NONCORE={24,59,66,101,152,174,189,225,327,355,457,475,479,501,568,571,574,596,606}
# Second pass: complete abstracts were read for every initially uncertain title.
# Ordinary point predictors, architecture hierarchies and geometric conformance
# are outside the set-prediction/CRC review; three cases retain a closer link.
ABSTRACT_READ_NONCORE |= TITLE_UNCERTAIN
for n in sorted(TITLE_UNCERTAIN-{278,312,403}):
    abstract=rows[n-1]['abstract'].replace('\n',' ').strip()
    first=re.split(r'(?<=[.!?])\s+',abstract)[0]
    OVERRIDES[n]=('exclude','outside_scope_abstract',
        'Sau rà abstract: bài tập trung '+first+' Phân cấp nằm ở biểu diễn/thuật toán hoặc bài toán ứng dụng; abstract không đặt mục tiêu dự đoán tập/credal, CRC/selective risk hay bất đồng chuyên gia y khoa theo (a)–(d).')
OVERRIDES[278]=('uncertain','scope','PathGen có conformal coverage cho grading/survival nhưng abstract chưa rõ structured set/target risk; giữ chờ xét phạm vi thay vì loại chỉ do từ vựng.')
OVERRIDES[312]=('include','c-near','Forward-collision warning kết hợp CQR và adaptive risk threshold; giữ đối chiếu biến uncertainty thành quyết định, chưa coi risk heuristic là CRC guarantee.')
OVERRIDES[403]=('uncertain','scope','Conformally calibrated prediction intervals cho neutrino; hierarchy ở transformer, cần xét có đóng góp set/risk phù hợp hay CP ứng dụng thuần túy.')
CATEGORIES=[
 ('physics_geometry',r'quantum|conformal field|cosmolog|black hole|spacetime|gravity|gravit|Einstein|galax|galactic|stellar|star.form|neutrino|supersym|Yang.Mills|dilaton|Coulomb|chiral|holograph|brane|Schwarzschild|Ward identities|p.adic|curvature|bootstrap|CFT|AdS|light.dark|inflation','Vật lý/hình học/thiên văn; conformal/hierarchical chỉ đối xứng hoặc cấu trúc vật lý, không phải UQ tập dự đoán.'),
 ('materials_devices',r'coat|electrod|nan[ooi]|hydrogel|polymer|supercapac|anode|cathode|battery|batteries|lithium|membrane|synthes|fabricat|photonic|photocatal|photovolta|gas sens|textile|microsphere|interconnect|porous|aerogel|TiO|ZnO|Si/|MXene|surface|elastomer|meta.?surface|thermoelectric|bioelectronic|silk|strain|oxide|gold patch|implant','Vật liệu/thiết bị/chế tạo; conformal là phủ/bám hình học và hierarchy là cấu trúc vật liệu, ngoài mục tiêu thống kê (a)–(d).'),
 ('molecular_structure',r'protein|molecul|biomacromol|biomolecul|conformation|conformer generation|folding|chromosom|chromatin|Hi.C|ligand|DNA|peptide|epitope|proteome|proteasome|force field|genotoxic','Cấu trúc/phân tử/sinh học vật lý; conformation và hierarchy mô tả cấu dạng/tổ chức, không phải conformal prediction.'),
 ('numerics',r'finite.element|finite element|Galerkin|mesh|spline|isogeometric|Helmholtz|H\(div\)|biharmonic|curl|spectral element|Argyris|Hellan|FEM|shape functions|elastostatic','Phân tích số/FEM/mesh/spline; conforming chỉ tính tương thích hình học/không gian hàm, ngoài review dự đoán tập.'),
 ('clinical_nonconformal',r'radiotherap|radiation|dose|dosimet|bleeding|wound|tumor|cancer|hepatocellular|osteo|salivary|brai[n]|EEG','Ứng dụng y sinh/điều trị hoặc mô hình điểm; tiêu đề không đặt bài toán tập nhãn có kiểm soát rủi ro/bất đồng chuyên gia. Không loại chỉ vì là y học; căn cứ là mục tiêu cụ thể ở tiêu đề.'),
 ('speech_conformer',r'conformer|speech|lip reading|speaker|audio','Mô hình speech/audio hoặc kiến trúc Conformer; không phải phương pháp conformal UQ theo tiêu đề.'),
]

def evidence(r):
    sentences=re.split(r'(?<=[.!?])\s+',r['abstract'].replace('\n',' '))
    p=re.compile(r'conformal|credal|risk.control|prediction set|selective|label noise|multi.label',re.I)
    return next((s for s in sentences if p.search(s)),r['abstract'] or r['title'])

proposals=[]
for r in rows:
    if r['decision']:continue
    n=int(r['record_id'][4:]);basis='title_abstract' if r['core']=='yes' or n in ABSTRACT_READ_NONCORE else 'title_only'
    if n in OVERRIDES:decision,criterion,reason=OVERRIDES[n]
    elif r['core']=='yes':
        t=r['title']+' '+r['abstract']
        if re.search(r'credal|ambiguous ground truth|partial.label',t,re.I):
            criterion='a';reason='Abstract có target credal/nhãn không đơn trị hoặc ground truth mơ hồ; giữ để đối chiếu kiểu target và coverage ở toàn văn.'
        elif re.search(r'conformal risk|risk.controlling|selective prediction|selective classification|conformal cost',t,re.I):
            criterion='c';reason='Abstract mô tả CRC/RCPS, kiểm soát loss hoặc selective prediction; giữ để trích target risk và điều kiện bảo đảm, không suy ra đúng guarantee từ abstract.'
        else:
            criterion='b-background';reason='Abstract có conformal inference và cấu trúc phân cấp/multi-label/structured output; giữ đọc tiếp, phân biệt hierarchy dữ liệu/mô hình với hierarchy nhãn.'
        decision='include'
    elif n in TITLE_UNCERTAIN:
        decision,criterion,reason='uncertain','scope_title_only','Tiêu đề có cấu trúc/phương pháp có thể gần (b)–(d), nhưng chưa đủ căn cứ xác nhận tập dự đoán hoặc target risk. Giữ chờ rà abstract/toàn văn, không loại do thiếu từ khóa CP.'
    else:
        match=next(((label,msg) for label,p,msg in CATEGORIES if re.search(p,r['title'],re.I)),None)
        decision='exclude';criterion,reason=match if match else ('outside_scope_title','Tiêu đề xác định một bài toán ứng dụng/kiến trúc/thuật toán khác, không phải mục tiêu set/credal prediction, CRC hoặc bất đồng chuyên gia y khoa của review. Đề xuất loại ở vòng tiêu đề, chưa kết luận từ toàn văn.')
    ev=r['title'] if basis=='title_only' else evidence(r)
    reason+=' Chủ đề: '+r['title']
    r.update(ai_suggested_decision=decision,ai_suggested_reason=reason,ai_assist='suggestion',review_status='pending_user_review')
    proposals.append(dict(record_id=r['record_id'],title=r['title'],proposed_decision=decision,criterion=criterion,reason=reason,
        evidence_basis=basis,evidence_text=ev,source_url=r['source_url'],abstract_available=bool(r['abstract']),core=r['core'],
        ai_reviewed_on='2026-09-16',human_decision='',human_reason='',human_reviewed_on=''))
assert len(proposals)==640 and all(not r['human_decision'] for r in proposals)
assert sum(bool(r['decision']) for r in rows)==28
byproposal={r['record_id']:r for r in proposals}
for r in rows:
    p=byproposal.get(r['record_id'])
    r.update(ai_evidence_basis=p['evidence_basis'] if p else 'previous_approval',ai_evidence_text=p['evidence_text'] if p else '',ai_criterion=p['criterion'] if p else '',ai_reviewed_on='2026-09-16' if p else '')

excluded=sorted(p['record_id'] for p in proposals if p['proposed_decision']=='exclude')
sample=random.Random(20260919).sample(excluded,math.ceil(.1*len(excluded)))
audit=[]
byid={r['record_id']:r for r in rows}
for id_ in sample:
    p=byproposal[id_];r=byid[id_]
    audit.append(dict(record_id=id_,title=r['title'],abstract=r['abstract'],source_url=r['source_url'],proposed_reason=p['reason'],
        ai_second_check='',ai_second_check_reason='',human_check='',human_reason='',human_checked_by='',human_checked_on=''))
save('20260916_WP2_ALL_AI_SUGGESTIONS_v0.1.json',dict(created_at_utc=datetime.now(timezone.utc).isoformat(),status='draft_waiting_user_approval',source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),records=proposals))
save('20260916_WP2_SCREENING_AUTHOR_INPUT_v0.1.json',dict(screening=rows,blind=data['blind'],audit=audit))
save('20260916_WP2_EXCLUSION_AUDIT_DRAFT_v0.1.json',dict(status='provisional_sample_from_AI_proposed_exclusions_not_human_audit',seed=20260919,algorithm='random.Random(seed).sample(sorted IDs, ceil(0.1*N))',population_ids=excluded,sample_ids=sample,records=audit))
counts=Counter(p['proposed_decision'] for p in proposals)
summary=dict(registry=len(rows),already_approved=28,proposals=len(proposals),proposed_decision_counts=dict(counts),core_proposals=sum(p['core']=='yes' for p in proposals),
 evidence_basis_counts=dict(Counter(p['evidence_basis'] for p in proposals)),provisional_audit_size=len(audit),independent_human_read_count_verified=0,
 export_queries_completed=30,export_queries_planned=30,approved_decisions_added_this_turn=0)
save('20260916_WP2_DRAFT_PROGRESS_v0.1.json',summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
