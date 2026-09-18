"""Finalize AI-only second look and reviewer documents; never approve decisions."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

D = Path(__file__).resolve().parent
F = D.parent / 'file_nop'
def load(n): return json.loads((D/n).read_text(encoding='utf-8'))
def save(n, x): (D/n).write_text(json.dumps(x, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')

# These abstracts were read in the conversation. Specific subjects record the
# second look, including corrections to the first-pass lexical reason labels.
SUBJECTS = {
450:'token hóa cấu trúc protein bằng geometric byte-pair encoding',
79:'lắp ráp nanocellulose cho vật liệu nhiệt điện',
562:'ràng buộc conformal trong lý thuyết hấp dẫn Einstein–Gauss–Bonnet/Lovelock',
274:'vi cấu trúc điện cực và cảm biến áp suất iontronic',
106:'lớp phủ kim loại và tương tác quang học chiral của cấu trúc Bouligand',
553:'mạng cấu dạng peptide và động học gấp protein',
463:'hệ phương trình Einstein và cấu trúc post-Newtonian',
529:'encoder Swin/Conformer cho nhận dạng khẩu hình',
577:'mọc graphene trên scaffold ống nano oxit',
541:'mô phỏng nhiễu loạn từ thủy động lực và sự hình thành sao',
265:'phương trình Fokker–Planck cho chuyển động Brown và nhiệt độ biến động',
305:'backmapping polystyrene từ blob đến mô hình nguyên tử',
513:'xúc tác quang ZnO/Cu2O trên cấu trúc cánh bướm',
401:'phân tích mạng cấu trúc và động học protein',
231:'cơ sở phần tử H(div) cho phương trình từ thủy động lực',
56:'xấp xỉ alignment trong process mining; conformance là khớp tiến trình',
619:'phân loại nguồn gốc trà bằng HPLC/SVM; prediction set là tập mẫu kiểm tra',
60:'mode graviton và không gian Hilbert trong hiệu ứng Hall lượng tử',
322:'đám mây khí tốc độ cao trong quầng thiên hà',
76:'quan sát đám mây hồng ngoại tối và phân mảnh hình thành sao',
385:'mạng đồ thị đa mức dự đoán thuộc tính phân tử',
35:'trọng số đa giáo viên trong knowledge distillation; conforming operators là toán tử thỏa tiên đề',
251:'aerogel dysprosia/silica mang và giải phóng thuốc',
421:'cấu dạng vòng polymer, nhánh và tiếp xúc nội chuỗi',
494:'hydrogel tự lắp ráp từ tương tác polymer–hạt nano',
36:'autoencoder cho trạng thái metastable/cấu dạng phân tử',
295:'tương tác excluded volume trong dung dịch polymer bottlebrush',
22:'điện cực Sb phủ indium cho lưu trữ natri',
42:'màng silicon và tích hợp thiết bị điện tử cấy ghép mềm',
484:'lớp xúc tác đơn nguyên tử cho điện tổng hợp H2O2',
472:'mạng visibility và tính fractal của lưu lượng khách Expo 2010',
363:'tensor sensitivity trong mạng nguyên tử dự đoán năng lượng cấu dạng',
607:'phân loại chất lượng dược liệu bằng chemometrics; prediction set là tập mẫu kiểm tra',
439:'điện cực carbon/polymer và điện dung siêu tụ',
197:'tinh thể magnon và mode spin-wave trong cấu trúc nano cong',
383:'thế thống kê và mô hình năng lượng các đoạn protein',
218:'chiều không gian spline trên hierarchical T-mesh',
583:'lớp oxit cho tích hợp hệ quang hợp nhân tạo',
396:'chế tạo nanochannel và phân tích điện hóa chọn lọc ion',
127:'beam tracking/codebook cho mảng anten conformal trên UAV',
502:'vật liệu từ tơ tằm cho thiết bị điện tử mềm',
99:'phân cụm Hi-C và tổ chức nhiễm sắc thể; conformation là cấu trúc chromatin',
257:'điện cực hydroxide có khuyết oxy cho siêu tụ',
346:'self-avoiding walks mô tả cấu dạng polymer trên mạng fractal',
555:'mô phỏng cơ học gấp vỏ não bằng phần tử hữu hạn',
80:'mực kim loại và chiếu laser conformal tạo vật dẫn in 3D',
71:'Voronoi/SurfaceNets tạo lưới hình học từ point clouds có nhãn',
612:'gọi kiểu gene tetraploid bằng phân cụm; prediction set là mẫu đánh giá',
}
audit=load('20260916_WP2_EXCLUSION_AUDIT_DRAFT_v0.1.json')
assert {int(r['record_id'][4:]) for r in audit['records']} == set(SUBJECTS)
now=datetime.now(timezone.utc).isoformat()
for r in audit['records']:
    r['ai_second_check']='supports_exclusion_AI_only'
    r['ai_second_check_reason']='Đọc abstract: '+SUBJECTS[int(r['record_id'][4:])]+'. Mục tiêu này nằm ngoài (a)–(d); chưa đọc toàn văn. Đây là rà lại của AI, không phải kiểm tay/đọc độc lập của người.'
    r['ai_second_checked_at_utc']=now
    r['abstract_sha256']=hashlib.sha256(r['abstract'].encode()).hexdigest()
    assert all(not r[k] for k in ('human_check','human_reason','human_checked_by','human_checked_on'))
audit['ai_second_look_completed_at_utc']=now
audit['human_audit_completed']=False
save('20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json',audit)
inp=load('20260916_WP2_SCREENING_AUTHOR_INPUT_v0.1.json')
inp['audit']=audit['records']
# Correct two overly broad first-pass reason labels without changing decisions.
corrections={99:('molecular_structure','Abstract mô tả phân cụm Hi-C và cấu trúc nhiễm sắc thể; conformation là tổ chức chromatin, không phải conformal prediction.'),71:('numerics','Abstract mô tả tạo lưới Voronoi/SurfaceNets từ point clouds có nhãn; conformal mesh là tính tương thích hình học, không phải tập nhãn có bảo đảm thống kê.')}
proposals=load('20260916_WP2_ALL_AI_SUGGESTIONS_v0.1.json')
for p in proposals['records']:
    n=int(p['record_id'][4:])
    if n in corrections:
        p['criterion'],p['reason']=corrections[n]
        p['reason']+=' Chủ đề: '+p['title']
        p['evidence_basis']='title_abstract'
        p['evidence_text']=next(r['abstract'] for r in audit['records'] if r['record_id']==p['record_id'])
        p['ai_reviewed_on']='2026-09-17'
byid={p['record_id']:p for p in proposals['records']}
for r in inp['screening']:
    p=byid.get(r['record_id'])
    if p and int(r['record_id'][4:]) in corrections:
        r.update(ai_suggested_reason=p['reason'],ai_criterion=p['criterion'],ai_evidence_basis=p['evidence_basis'],ai_evidence_text=p['evidence_text'],ai_reviewed_on=p['ai_reviewed_on'])
for r in inp['audit']:
    r['proposed_reason']=byid[r['record_id']]['reason']
audit['records']=inp['audit']
save('20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json',audit)
proposals['finalized_at_utc']=now
save('20260917_WP2_ALL_AI_SUGGESTIONS_v0.2.json',proposals)
save('20260917_WP2_SCREENING_AUTHOR_INPUT_v0.2.json',inp)
print('AI-only second look: 48 abstracts; human fields blank; two reason labels corrected.')
