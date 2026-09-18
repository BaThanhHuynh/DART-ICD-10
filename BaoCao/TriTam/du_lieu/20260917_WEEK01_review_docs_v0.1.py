"""Build reviewer-facing Markdown from the verified draft; no approvals."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
F=D.parent/'file_nop'
def load(n): return json.loads((D/n).read_text(encoding='utf-8'))
def write(n,s):
    assert len(s.splitlines())<200,n
    (F/n).write_text(s.strip()+'\n',encoding='utf-8',newline='\n')
def cell(s): return str(s).replace('|','\\|').replace('\n',' ').strip()
p=load('20260917_WP2_ALL_AI_SUGGESTIONS_v0.2.json')['records']
v=load('20260917_WEEK01_VERIFICATION_v0.2.json')
assert v['status']=='passed'
links=[]
for i,start in enumerate(range(0,len(p),100),1):
    block=p[start:start+100]
    name=f'20260917_WP2_DE_XUAT_SANG_LOC_phan{i:02}_v0.1.md'
    links.append(f'- [Phần {i}: {block[0]["record_id"]}–{block[-1]["record_id"]} ({len(block)} đề xuất)]({name})')
    lines=[f'# WP2 — Đề xuất sàng lọc, phần {i}', '',
      'Hoàn thiện ngày 17/09/2026. AI hỗ trợ: suggestion. Tất cả các dòng dưới đây CHƯA được người dùng duyệt.',
      'include = giữ để đọc tiếp; exclude = đề xuất loại ở vòng tiêu đề/abstract; uncertain = cần làm rõ. Không phải quyết định toàn văn hoặc nghiệm thu tính mới.',
      'Căn cứ title_only chỉ là tiêu đề; title_abstract đã rà abstract. Abstract và trích đoạn đầy đủ nằm trong phiếu Trí Tâm v0.6.',
      'Không chuyển bảng này cho người đọc mù trước khi họ chốt. [Về trang duyệt](20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md).','',
      '| Mã | Bài / nguồn | Đề xuất | Tiêu chí | Căn cứ | Lý do |','|---|---|---|---|---|---|']
    for r in block:
        lines.append('| '+' | '.join([r['record_id'],f'[{cell(r["title"])}]({r["source_url"]})',r['proposed_decision'],r['criterion'],r['evidence_basis'],cell(r['reason'])])+' |')
    write(name,'\n'.join(lines))
uncertain='\n'.join('| '+r['record_id']+' | '+cell(r['reason'])+' |' for r in p if r['proposed_decision']=='uncertain')
write('20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md',f'''# WP2 — Gói đề xuất để Trí Tâm duyệt

Hoàn thiện ngày **17/09/2026**, sau yêu cầu làm hết phần còn lại rồi người dùng kiểm tra. Trạng thái: **bản nháp chờ duyệt**, không ghi thêm phê duyệt thay người dùng.

## 1. Phạm vi đã chuẩn bị

- Đã xuất đủ 15 truy vấn PubMed và 15 arXiv theo protocol v1.1; registry có 668 mã.
- 28 quyết định đã được Trí Tâm duyệt trước đó được giữ: 26 include, 2 exclude. Đây là chấp thuận gợi ý AI, không chứng minh đọc độc lập.
- Toàn bộ 640 mã còn lại có đề xuất: **152 include, 472 exclude, 16 uncertain**. Cột decision/reason và approved_by/on của các mã này còn trống.
- Căn cứ lượt sàng lọc chính: 269 title/abstract, 371 title_only. Phần lớn tiêu đề ngoài miền là vật lý, vật liệu, cấu dạng phân tử hoặc Conformer. Không nói đã đọc abstract/toàn văn cho dòng chỉ rà tiêu đề.
- Mẫu 48/472 đề xuất loại đã được AI rà lại abstract riêng; người kiểm tay vẫn phải ghi kết quả thật. Hai lượt của AI không phải hai người đọc độc lập.

## 2. Tệp để kiểm tra

| Tệp | Mục đích |
|---|---|
| [Phiếu Trí Tâm v0.6](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.6.csv) | 668 dòng; quyết định đã duyệt và đề xuất chờ duyệt ở các cột khác nhau |
| [Phiếu Bá Thành v0.5](../du_lieu/20260919_WP2_SCREENING_BaThanh_v0.5.csv) | Giữ nguyên 630 dòng cũ, thêm 38 dòng trống decision |
| [Mẫu kiểm loại dự kiến](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv) | 48 dòng, có lý do AI và cột kiểm tay trống; không phải phiếu mù |
| [Hướng dẫn đọc mù v0.2](20260917_WP2_BAN_GIAO_DOC_MU_v0.2.md) | Gói 30 title/abstract riêng, chưa gửi |
| [Biên nhận kiểm tra](../du_lieu/20260917_WEEK01_VERIFICATION_v0.2.json) | Kiểm mã, phê duyệt, nguồn, mẫu và hash |

Danh sách đề xuất dễ đọc, mỗi phần dưới 200 dòng:

{chr(10).join(links)}

## 3. Cách duyệt

Đọc title/abstract, lý do và nguồn ở từng dòng cần xét. Ghi các mã không đồng ý và quyết định thay thế, hoặc nêu rõ tập đề xuất được chấp thuận. Chấp thuận đề xuất là một sự kiện riêng; chỉ ghi read_date khi đã có lượt đọc thật. Không tự điền tên/ngày cho Bá Thành.

152 include chỉ chuyển sang đọc toàn văn tiếp theo, chưa đưa vào số bài cuối của review hoặc tuyên bố baseline/novelty. Các mục survey, thesis, toolkit và bài ứng dụng đã được gắn giới hạn; giữ để truy nguồn không có nghĩa coi chúng là comparator chính. Các cặp có thể cùng công trình như WP2-034/050, WP2-634/656 và luận án WP2-637 cần đối chiếu phiên bản trước đếm công trình cuối.

Nếu tập loại được chốt khác 472 mã, lấy lại mẫu ceil(10%) trên tập loại mới theo seed 20260919; không giữ mẫu cũ để tuyên bố đã đủ 10%. Nếu giữ nguyên tập này, người đọc vẫn phải kiểm 48 dòng và ghi kết quả thật. Xem [hướng dẫn audit](20260917_WP2_KIEM_LOAI_DU_KIEN_v0.1.md).

## 4. Mười sáu trường hợp cần làm rõ phạm vi

| Mã | Điểm cần quyết định |
|---|---|
{uncertain}

## 5. Bảo toàn lịch sử và giới hạn

Nguồn đã hoàn tất có 375 lượt xuất hiện, 347 mã sau nối giữa nguồn; registry 668 còn giữ các bản ghi legacy không tìm lại. Không tính mọi mã registry là hit của đợt mới. Scopus/WoS/IEEE/ACM và ACL v1.1 chưa có export, số lượng vẫn null; PRISMA tổng kết chưa hoàn thành.

Metadata WP2-014/153/579 được bổ sung từ arXiv, giữ bản PubMed trong provenance; quyết định/lý do/người/ngày duyệt không đổi. Hai lý do WP2-071/099 được sửa đúng chủ đề sau rà abstract; không đổi đề xuất exclude. Phiếu v0.5 và gợi ý v0.1 giữ nguyên để truy vết.
''')
write('20260917_WP2_KIEM_LOAI_DU_KIEN_v0.1.md','''# WP2 — Mẫu kiểm loại dự kiến, chưa phải kiểm tay

Chuẩn bị 16/09, hoàn thiện 17/09/2026. Nguồn: 472 đề xuất exclude của AI; chưa phải tập loại đã được người đọc chốt.

## Cách lấy mẫu

Sắp mã tăng dần, dùng Python random.Random(20260919).sample, chọn ceil(472 × 0.1) = 48 không hoàn lại. [JSON](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.json) lưu toàn bộ population, sample, thuật toán và hash abstract; [CSV](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv) để người dùng kiểm.

## Rà lại của AI

AI đã đọc abstract cả 48 mã và giữ đề xuất loại. Hai nhãn lý do quá rộng được sửa: WP2-071 là phương pháp lưới Voronoi/SurfaceNets, WP2-099 là cấu trúc chromatin Hi-C. Không có quyết định người dùng mới được suy ra từ bước này. Kết quả này không ước lượng tỷ lệ sai sót của toàn bộ tập, không chứng minh kiểm tay đã đạt.

## Người kiểm ghi gì

1. Sau khi người dùng chốt tập loại, đối chiếu population với JSON. Nếu khác, tạo mẫu mới cùng quy tắc; giữ mẫu dự kiến này như lịch sử.
2. Đọc tiêu đề/abstract nguồn, đối chiếu tiêu chí (a)–(d) trong protocol v1.1. Ghi human_check = agree/disagree/uncertain; human_reason, human_checked_by và human_checked_on theo thực tế.
3. Nếu phát hiện bài có khả năng phù hợp, mở lại quyết định và ghi biên bản giải quyết. Không chỉ sửa nhãn để khớp với AI.
4. Báo riêng số đã kiểm, bất đồng, chưa rõ và xử lý; chưa có các dữ liệu đó thì để trống, không ghi 0 lỗi như kết quả kiểm tay.

Tệp này có đề xuất/lý do AI nên không được gọi là đọc mù. Tất cả cột human_* hiện để trống. Nếu cần người đọc độc lập, dùng phiếu mù riêng và ghi mức tiếp xúc với kết quả trước đó.
''')
write('20260917_WP2_BAN_GIAO_DOC_MU_v0.2.md','''# WP2 — Bàn giao đọc mù, bản v0.2

Hoàn thiện 17/09/2026. **Chưa gửi; chưa có người đọc trả kết quả.** Bản v0.1 chưa gửi được giữ làm lịch sử. Mẫu v0.2 cập nhật sau khi lấy đủ arXiv, không chọn lại vì biết kết quả người đọc.

## Tệp chuyển cho người đọc

Chỉ chuyển [30 title/abstract](../du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv). Không kèm phiếu Trí Tâm, đề xuất AI, gói audit, registry hoặc mapping nội bộ. Người dùng tự gửi.

Phiếu chỉ có hai cột title và abstract. Người đọc trả số thứ tự dòng dữ liệu 1–30, decision, lý do, ngày thực đọc, ai_assist thực tế và thông tin đã tiếp xúc quyết định của người khác hay chưa. Không dùng số dòng Excel có tính header làm số thứ tự bản ghi.

## Lấy mẫu và giới hạn

Python random.Random(20260917).sample lấy 30 mã từ khung 215 mã lõi có abstract, sắp ID tăng dần. Chín mã lõi thiếu abstract vẫn ở registry, không bị loại khỏi review. Khung lõi là cách ưu tiên đọc, không phải quyết định đủ điều kiện; mẫu có thể chứa bài không liên quan.

Mapping chỉ lưu nội bộ ở du_lieu/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json. Đây là mẫu title/abstract, không phải 30 lượt đọc toàn văn. Nếu người đọc đã nhìn quyết định trong repo, ghi rõ điều đó; không tự coi nhãn blind là bằng chứng độc lập.

## Lời đính chính để Trí Tâm gửi — bản nháp

> Anh Thành, em đề nghị sửa diễn giải “17/20 đồng thuận độc lập”. Hai phiếu ban đầu đều có AI hỗ trợ nên số khớp không chứng minh hai lượt đọc độc lập. Em đã chấp thuận đề xuất AI cho 20 bài và tám bài gần miền ngày 16/09, có ghi provenance riêng. Consensus 20 bài giữ 18/2; tám bài bổ sung chưa có xác nhận consensus mới của hai người. Gói 30 title/abstract v0.2 đã chuẩn bị để làm lượt đọc mới và báo mức che giấu thực tế. Xin giữ số liệu lịch sử nhưng đính chính diễn giải độc lập.

Đoạn trên chưa được gửi và không phải sự đồng ý của người nhận. Phê duyệt gợi ý AI không thay lượt đọc độc lập hoặc kiểm tay 10%.
''')
write('20260917_PHIEU_QUYET_DINH_BaThanh_v0.1.md','''# Các quyết định trình Bá Thành — bản chưa ký

Chuẩn bị ngày 17/09/2026 từ phân tích đã có. Trí Tâm/AI chỉ soạn hồ sơ; chưa ghi nhận quyết định của Bá Thành, chưa gửi.

| Vấn đề | Nội dung cụ thể để quyết | Nguồn |
|---|---|---|
| DEV-012 | Chọn A: giữ of-record và ghi ngoại lệ; hoặc B: sửa thứ tự RNG/số học, validation gamma mới rồi confirmatory mới | [So sánh A/B và khuyến nghị](20260918_WP3B_DEV012_QUYET_DINH_v0.1.md) |
| Randomized U | Có duyệt chuyển sang U theo dataset seed không; phạm vi áp dụng và phối hợp với DEV-012 để tránh chạy lại hai lần | [Đề xuất deviation](20260918_WP3B_DE_XUAT_DEVIATION_U_v0.1.md), [bằng chứng A/B](20260918_WP3B_BASELINE_REPORT_v1.1.md) |
| DEV-006/008, DOCX | Chốt dòng/cột governance theo đề xuất, giữ impact đã duyệt; chấp nhận giải thích thay đổi DOCX hay yêu cầu xử lý khác | [Audit và đề xuất](20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md) |
| F-01 | Áp dụng ba tầng so đã được Hiền xác nhận 15/09; không đồng nhất đồng thuận phương pháp với bytewise equality | [Protocol v1.1](20260918_F01_COMPARISON_PROTOCOL_v1.1.md) |
| WP2 | Ghi nhận đính chính AI-assisted, bố trí lượt đọc mù và giải quyết 16 trường hợp phạm vi | [Gói duyệt](20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md) |

## Biên bản quyết định để trống

- DEV-012 — chọn A/B: __________
- U — đồng ý/không đồng ý/yêu cầu bổ sung, phạm vi: __________
- Governance — dòng/cột được duyệt và điều kiện: __________
- DOCX — chấp thuận giải thích hoặc hướng xử lý: __________
- WP2 — người đọc/điều kiện và phạm vi cần chốt: __________
- Người quyết định, ngày, bằng chứng phê duyệt: __________

Không diễn giải việc Trí Tâm duyệt các đề xuất WP2 là Bá Thành đã chọn A/B hoặc cho sửa production. Hiện giữ generator, gamma, hai lưới và CSV governance nguyên trạng. Phần tiếp theo chỉ thực hiện đúng phạm vi được quyết.
''')
print('Reviewer documents generated: 7 proposal parts, index, audit guidance, blind handover, decision form.')
