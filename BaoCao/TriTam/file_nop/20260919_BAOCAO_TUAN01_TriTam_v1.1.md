# Báo cáo tuần 01 — Trí Tâm — WP2 và WP3 bổ sung

Thực hiện 16–17/09/2026; 19/09 là mốc nộp theo phân công. Bản v1.1 thay trạng thái tổng hợp v1.0, giữ các bản cũ để truy vết. **Đã hoàn thiện phần phân tích và gói đề xuất có thể chuẩn bị; còn chờ duyệt, đọc mù và kiểm tay thật.** AI hỗ trợ nguồn, phân tích, sàng lọc đề xuất và soạn tài liệu; không ghi nhận các phần con người chưa thực hiện.

## 1. Đã làm

| Hạng mục | Kết quả và sản phẩm hiện hành |
|---|---|
| Protocol WP2 | [v1.1](20260916_WP2_SEARCH_PROTOCOL_v1.1.md): truy vấn siết lại, nhóm gần miền, chính sách AI và mẫu kiểm loại |
| Export công khai | Hoàn tất PubMed 15/15 và arXiv 15/15; [log từng lần thử](../du_lieu/20260917_WP2_DATABASE_EXPORTS_v0.4/search_log.json) giữ cả lỗi 429 trước đó |
| Registry | [v0.5](../du_lieu/20260917_WP2_RECORD_REGISTRY_v0.5.json): 668 mã, giữ ổn định 630 mã đã cấp, nối thêm 38 mã |
| Phiếu Trí Tâm | [v0.6](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.6.csv): giữ 28 quyết định đã duyệt; 640 mã còn lại có đề xuất AI riêng |
| Phiếu Bá Thành | [v0.5](../du_lieu/20260919_WP2_SCREENING_BaThanh_v0.5.csv): 630 dòng cũ nguyên vẹn, thêm 38 mã với decision trống |
| Gói duyệt | [Trang duyệt và bảy phần đề xuất](20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md): 152 giữ, 472 loại, 16 cần làm rõ; tất cả chưa duyệt |
| Kiểm loại | [Mẫu dự kiến 48 dòng](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv), AI đã rà lại abstract; cột kiểm tay của người trống |
| Đọc mù | [Phiếu 30 title/abstract v0.2](../du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv), [hướng dẫn và lời đính chính](20260917_WP2_BAN_GIAO_DOC_MU_v0.2.md); chưa gửi |
| WP3B | [Báo cáo v1.1](20260918_WP3B_BASELINE_REPORT_v1.1.md): phân tích raw hai lưới, risk ablation, CP suy biến, chẩn đoán A/B U ghép cặp 200 dataset ở một ô |
| Governance/DOCX | [Audit và đề xuất](20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md); không sửa CSV governance hoặc DOCX lịch sử |
| Quyết định nhóm | [Phiếu trình Bá Thành](20260917_PHIEU_QUYET_DINH_BaThanh_v0.1.md) liên kết DEV-012 A/B, U, governance và F-01 đã đối chiếu xác nhận Hiền 15/09 |

### Số liệu tìm kiếm và sàng lọc

Đợt truy vấn v1.1 có 375 lượt xuất hiện: PubMed 41, arXiv 334. Trong từng nguồn có 39 PMID và 312 arXiv ID duy nhất; nối giữa nguồn còn 347 mã (bốn trùng giữa hai nguồn). Trong đó 285 khớp registry legacy 606, 62 là mã mới. Registry tổng 668 còn giữ 321 mã legacy không được tìm lại, không tự loại chúng. Đây là số liệu xuất thật, không phải 668 hit của đợt mới.

Lõi ưu tiên có 224 mã, gồm 28 đã duyệt và 196 chưa duyệt. Toàn bộ phần chưa duyệt cả trong/ngoài lõi đã có đề xuất, không chỉ nhóm regex CP. Căn cứ chính gồm 269 dòng title/abstract và 371 dòng title_only; lượt AI rà mẫu 48 abstract được ghi riêng. Bốn mã ngoài nhóm từ vựng được đề xuất giữ sau đọc abstract: WP2-152/225/457/574. Regex ưu tiên không phải tiêu chí loại tự động.

28 quyết định cũ gồm 26 include, 2 exclude và đều là chấp thuận đề xuất AI có provenance. [Consensus v1.1](../du_lieu/20260917_WP2_SCREENING_CONSENSUS_v1.1.csv) vẫn chỉ có 20 bài lịch sử, 18/2; không tự thêm đồng thuận Bá Thành cho tám bài gần miền. 152 đề xuất include mới chỉ để đọc tiếp, chưa phải số bài cuối hoặc ma trận tính mới được nghiệm thu.

[PRISMA partial v0.5](../du_lieu/20260917_WP2_PRISMA_PARTIAL_v0.5.json) ghi đủ hai nguồn mới. Scopus/WoS/IEEE/ACM và ACL v1.1 vẫn null; ACL legacy giữ nguyên. Không gọi đây là PRISMA đầy đủ bảy cơ sở dữ liệu.

## 2. Cách kiểm chứng

Đã kiểm CSV bằng công cụ bảng tính, đối chiếu từng giá trị sau ghi và xem bản dựng. Sau đó chạy kiểm độc lập trên CSV/JSON/XML: đọc lại phản hồi PubMed/arXiv, tái tính số xuất hiện/ID duy nhất, so mã cũ, quyết định/người/ngày phê duyệt, bảo toàn phiếu Bá Thành và tái lấy hai mẫu theo seed. Trích output thật của [receipt v0.2](../du_lieu/20260917_WEEK01_VERIFICATION_v0.2.json):

```text
status: passed
completed_public_queries: 30
registry: 668
prior_ids_preserved: 630
previously_approved_decisions_preserved: 28
new_approvals: 0
pending_decisions: 640
proposal_counts: exclude=472, include=152, uncertain=16
blind_sample_reproduced: true
provisional_exclusion_sample: 48
human_audit_records_completed: 0
governance_and_production_hashes_unchanged: true
raw_grids_hashes_unchanged: true
```

Lệnh kiểm: `.venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260917_WEEK01_verify_v0.2.py`; `git diff --check` đạt. Mã băm LF bốn CSV mới nằm trong receipt. Metadata WP2-014/153/579 bổ sung abstract/URL arXiv so với phiếu trước, còn quyết định và phê duyệt nguyên vẹn; nguồn PubMed cũ giữ trong registry.

WP3B đã được kiểm ghép cặp và tính lại summary A/B ở [receipt trước](../du_lieu/20260919_WEEK01_VERIFICATION_v0.1.json). Lần này chỉ kiểm lại hash raw/code/lock, không chạy lại thí nghiệm. Nhánh fixed U khớp sáu metric của lưới cũ trên hai phương pháp × 200 seed; không dùng all_runs.csv. Không sửa production nên không chạy lại bộ test production không liên quan.

## 3. Chưa làm được

- 640 đề xuất chưa được người dùng duyệt; 16 trường hợp cần quyết phạm vi. Chưa có lượt đọc mù trả về hoặc kiểm tay 10% thật. AI chuẩn bị đủ phiếu không thay các công việc này.
- Chưa gửi lời đính chính/gói mù; người dùng tự gửi. Không ghi cuộc họp/consensus mới của Bá Thành nếu chưa có kết quả.
- Chưa có quyết định nhóm về DEV-012/U/governance; giữ nguyên generator, alpha/delta/gamma và artifact lịch sử.
- Không đọc toàn văn bài mới tuần này; ma trận v0.3 cũ giữ nguyên. Bốn nguồn thiếu quyền truy cập nằm ngoài phạm vi tuần và vẫn thiếu; ACL chưa export theo v1.1.
- Không kiểm được target partial-max đầy đủ ở mọi ô từ aggregate đã lưu; giữ n/a. A/B U chỉ ở một ô, chưa thay of-record.

## 4. Giả định đã dùng

- Giữ cutoff tìm kiếm 09/09/2026; thời gian tải và hoàn thiện tài liệu ghi theo log thật 16–17/09. Tên tệp theo mốc giao việc không phải ngày đọc.
- Khớp định danh chính xác; các bản nhiều phiên bản/luận án liên quan còn phải đối chiếu trước đếm công trình cuối. Không coi không tìm lại là exclude.
- Phê duyệt AI được ghi là phê duyệt AI; read_date trống khi chưa có lượt đọc thật. Hai phiếu lịch sử đều AI-assisted, không chứng minh hai người đọc độc lập.
- MCSE giữa seed và so A/B ghép cặp. OOD là số đo thực nghiệm, mô phỏng không là chứng cứ lâm sàng; chưa nghiệm thu novelty.

## 5. Kết quả âm / điều không như mong đợi

- Truy vấn chặt hơn vẫn có đồng âm: “prediction set” có thể là tập mẫu kiểm tra, “conformal” là lớp phủ/hình học, “Conformer” là kiến trúc mạng. Mẫu rà AI phát hiện hai lý do gắn nhóm quá rộng ở WP2-071/099, đã sửa theo abstract.
- arXiv từng trả 429 và làm chậm tiến độ; đã resume xong, giữ log thất bại. Hạn chế hiện tại là nguồn bị thiếu và sàng lọc chưa được con người chốt, không còn là arXiv chưa tải.
- Đồng thuận lịch sử “17/20” không chứng minh đọc độc lập; đã soạn lời đính chính nhưng chưa gửi.
- Dual trùng mass ở các họ chính của lưới đã kiểm; randomized U có cờ ID, CP suy biến ở q_mismatch và aggregate thiếu target partial-max. Báo cáo CP luôn kèm intersection_coverage và missed_expert_mass, không đưa CP vào G2 hoặc kết luận hơn/kém HNCS về size.
- Nội dung thân DOCX khi nối văn bản giữ nguyên nhưng XML/header/footer có thay đổi; không thể kết luận chỉ đổi nén hoặc bố cục không đổi.

## 6. Đề xuất việc tiếp theo

1. Trí Tâm duyệt gói sàng lọc; ghi mã cần sửa, giữ uncertain nếu chưa đủ căn cứ. Không tự chuyển cả gói thành quyết định khi chưa có phản hồi.
2. Gửi riêng phiếu mù v0.2 và nhận kết quả thật. Chốt tập loại rồi xác nhận/lấy lại mẫu 10%, kiểm tay và ghi xử lý bất đồng.
3. Bá Thành quyết DEV-012/U/governance theo phiếu trình. Chỉ thực hiện thay đổi production trong phạm vi được duyệt, dùng thư mục kết quả mới nếu cần chạy.
4. Chuyển bài include đã được duyệt sang kế hoạch đọc toàn văn kỳ sau; không công bố novelty hoặc PRISMA cuối khi còn thiếu nguồn/quyết định. Người dùng kiểm rồi tự commit/push.
