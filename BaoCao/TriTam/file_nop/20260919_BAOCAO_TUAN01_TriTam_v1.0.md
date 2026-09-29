# Báo cáo tuần 01 — Trí Tâm — WP2 và WP3 bổ sung

**Cập nhật sau báo cáo:** Trí Tâm đã đọc và duyệt các đề xuất trình bày, gồm tám bài gần miền. Phiếu hiện hành v0.5 có 28 quyết định được duyệt, còn 602 chờ. Xem [biên nhận bổ sung](20260916_WP2_XAC_NHAN_8_BAI_TriTam_v0.1.md); các số dưới đây giữ trạng thái trước phê duyệt để truy vết.

Thực hiện và tổng hợp **16/09/2026**; 19/09 là mốc nộp được giao, không phải ngày đã làm. AI hỗ trợ trích xuất, phân tích, soạn báo cáo và đề xuất; các phần cần quyết định/đọc của con người được ghi riêng. Trạng thái: **hoàn thành phần phân tích và chuẩn bị; WP2 còn dở**.

## 1. Đã làm

| Hạng mục | Kết quả thực tế | Sản phẩm |
|---|---|---|
| Protocol WP2 | v1.1: siết PubMed, lọc arXiv, Q13–15, provenance AI, quy tắc mẫu 10% | [Protocol](20260916_WP2_SEARCH_PROTOCOL_v1.1.md) |
| Governance/DOCX | Đề xuất bảo toàn impact đã duyệt; so byte/XML bản 31/07, chọn giải thích thay vì suy đoán lưu nhầm | [Hồ sơ](20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md) |
| Export mới | PubMed 15/15; arXiv 6/15 truy vấn hoàn tất, sau đó HTTP 429 | [Log thật](../du_lieu/20260917_WP2_DATABASE_EXPORTS_v0.4/search_log.json) |
| Registry | Giữ 606 mã, thêm WP2-607…630; giữ nguyên mã đã cấp ở lượt tải từng phần; không có conflict định danh | [Registry v0.4](../du_lieu/20260917_WP2_RECORD_REGISTRY_v0.4.json) |
| Phiếu Trí Tâm | 630 mã, 20 quyết định từ đề xuất AI đã được người dùng chấp thuận, 610 chờ; tám đề xuất mới chưa duyệt | [Phiếu](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.4.csv) |
| Phiếu Bá Thành | Giữ nguyên 606 dòng cũ, thêm 24 mã với decision trống | [Phiếu](../du_lieu/20260919_WP2_SCREENING_BaThanh_v0.4.csv) |
| Consensus | Ghi xác nhận mới ngày 16/09, giữ 18/2 và provenance AI; không chứng minh đọc độc lập | [Consensus](../du_lieu/20260917_WP2_SCREENING_CONSENSUS_v1.1.csv) |
| Đọc mù | Chuẩn bị 30 title/abstract, mapping/seed riêng; chưa gửi | [Phiếu mù](../du_lieu/20260917_WP2_BLIND_READING_30_v0.1.csv), [bàn giao và lời đính chính](20260917_WP2_BAN_GIAO_DOC_MU_v0.1.md) |
| WP3B v1.1 | Phân tích hai raw grid, risk ablation, cờ mục tiêu riêng, suy biến, A/B U một ô | [Báo cáo chính](20260918_WP3B_BASELINE_REPORT_v1.1.md) |
| Hồ sơ quyết định | DEV-012 A/B, deviation U, F-01 theo xác nhận Hiền 15/09 | [DEV-012](20260918_WP3B_DEV012_QUYET_DINH_v0.1.md), [U](20260918_WP3B_DE_XUAT_DEVIATION_U_v0.1.md), [F-01](20260918_F01_COMPARISON_PROTOCOL_v1.1.md) |

### PRISMA từng phần, không phải sơ đồ tổng kết cuối

PubMed mới có 41 lượt xuất hiện qua truy vấn, tương ứng 39 PMID duy nhất: 16 khớp mã cũ và 23 mã mới. Sau hơn 9 giờ, resume arXiv lấy được Q01–Q06: 179 lượt xuất hiện, 175 ID duy nhất trong sáu truy vấn này; Q07 bị HTTP 429 nên Q08–Q15 chưa chạy. Tổng arXiv đầy đủ vẫn là **null**, không phải 175 hay 0.

Hai nguồn đã tải có 220 lượt xuất hiện, 214 bản ghi duy nhất trong từng nguồn, 213 mã sau nối giữa nguồn: 189 khớp registry cũ và 24 mã mới. Registry hiện có 630; 417 mã cũ không xuất hiện trong phần truy vấn mới vẫn được giữ. Bản chụp trước resume ở `du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/` bảo toàn 629 mã, phiếu và số liệu từng phần cũ. Chưa có gói đọc mù nào được gửi trước cập nhật này.

Tập lõi hiện tại có 185 mã; 20 đã được người dùng chấp thuận đề xuất AI, 165 còn chờ quyết định. Còn 445 mã ngoài lõi. Regex công khai nhận diện 142 mã CP trong WP2-021…606, khác con số xấp xỉ 144 trong phiếu giao việc; không dùng regex để tự loại bài. Tất cả số và biểu thức nằm trong [PRISMA partial JSON](../du_lieu/20260917_WP2_PRISMA_PARTIAL_v0.4.json).

### Kết quả WP3B cần chú ý

Flat/HNCS/CRSVP có ngưỡng dual trùng mass trên mọi seed của các ô đã kiểm; không chứng minh dual luôn tương đương mass. Randomized APS/RAPS có cờ rủi ro ID ở bốn ô, tổng tám ô phương pháp. Chẩn đoán U tại 30/id_moderate dùng 200 dataset ghép cặp cho thấy cách rút U làm thay đổi kết quả. Đây là chẩn đoán, không thay of-record; bảng mean/MCSE, CP suy biến và giới hạn target nằm trong báo cáo WP3B.

## 2. Cách kiểm chứng

- Kiểm CSV qua công cụ bảng tính rồi kiểm độc lập bằng `20260919_WEEK01_verify_v0.1.py`; hash LF của bốn phiếu được lưu trong receipt.
- Đọc raw từng ô, kiểm 200 seed duy nhất 0–199, 14/19 phương pháp. Không dùng `all_runs.csv`.
- Nhánh U cố định khớp sáu metric với lưới bổ sung cũ trên toàn bộ 200 seed × hai phương pháp. Chẩn đoán dùng cùng dữ liệu cho hai nhánh.
- Hash code, lock, governance và raw hai lưới giữ nguyên. Báo cáo DOCX cũ không bị sửa. Thay đổi tracked sẵn có chỉ là `.gitignore`; sản phẩm tuần là tệp mới.

Trích output thật của [receipt kiểm tra](../du_lieu/20260919_WEEK01_VERIFICATION_v0.1.json):

```text
status: passed
registry: 630
old_ids_preserved: 606
new_ids: 24
decisions_approved: 20
decision_pending: 610
draft_suggestions_pending: 8
blind_records: 30
governance_and_production_hashes_unchanged: true
raw_grids_hashes_unchanged: true
```

Script phân tích và raw/summary/metadata được dẫn trong báo cáo WP3B. Không chạy lại bộ test production vì không sửa production; kiểm phù hợp ở đây là cấu trúc, ghép cặp, số liệu và tính bất biến artifact.

## 3. Chưa làm được

- arXiv v1.1: sau resume lấy được sáu truy vấn rồi gặp HTTP 429; cần resume phần còn lại khi dịch vụ cho phép. Hiện 21/30 truy vấn PubMed/arXiv hoàn tất.
- 610 quyết định còn trống, gồm 165 mã lõi; tám đề xuất AI đang chờ người dùng xét. Chưa hoàn tất sàng lọc lõi hoặc đọc độc lập của người dùng.
- Chưa có lượt đọc mù trả về, chưa kiểm tay 10% tập loại mới. Chưa gửi lời đính chính cho nhóm.
- Chưa có quyết định của Bá Thành về DEV-012/U/governance; không tự vá bộ sinh, chọn lại gamma, chạy toàn lưới hoặc sửa CSV governance.
- Không đọc toàn văn bài mới tuần này; ma trận v0.3 cũ được giữ, chưa nghiệm thu novelty. Bốn cơ sở dữ liệu thiếu quyền truy cập vẫn thiếu và ngoài phạm vi tuần; ACL legacy giữ nguyên, không gọi là export v1.1.

## 4. Giả định đã dùng

- Lượt tìm mới giữ cutoff 09/09 để phân biệt thay đổi truy vấn với mở rộng thời gian; thời gian tải thực ghi trong log ngày 16/09.
- Khớp định danh chính xác, không fuzzy; bản cũ không được tìm lại không tự thành exclude.
- Chấp thuận AI là một sự kiện thật của người dùng, nhưng không tương đương tự đọc. Cả hai phiếu lịch sử đều có AI hỗ trợ.
- MCSE tính giữa seed; A/B giữ dữ liệu ghép cặp. OOD chỉ là số đo thực nghiệm; không có claim lâm sàng hoặc novelty đã được duyệt.

## 5. Kết quả âm / điều không như mong đợi

- arXiv bị giới hạn truy cập; chưa thể cung cấp PRISMA đầy đủ.
- Bộ lọc truy vấn vẫn có thể trả bài không liên quan, nên không dùng số hit hoặc regex như quyết định sàng lọc.
- Câu “17/20 đồng thuận độc lập” không được chứng minh bởi hai phiếu AI-assisted; cần đính chính cách diễn giải.
- Randomized U và CP suy biến có kết quả âm; aggregate partial-max không đủ kiểm target riêng trong mọi ô, phải ghi n/a.
- DOCX 31/07 giữ nội dung thân khi nối văn bản nhưng header/footer và cấu trúc XML có thay đổi; không thể kết luận chỉ đổi nén hoặc không thay bố cục.

## 6. Đề xuất việc tiếp theo

1. Trí Tâm xem [tám gợi ý gần miền](20260917_WP2_DE_XUAT_AI_8_BAI_GAN_MIEN_v0.1.md), tiếp tục phần lõi còn lại; lưu rõ mức AI hỗ trợ và quyết định thực tế.
2. Người dùng gửi riêng phiếu mù và lời đề nghị đính chính; không gửi mapping/decision cho người đọc trước khi họ chốt.
3. Resume arXiv bằng script có log khi hết 429; đối chiếu bản ghi mới, cấp tiếp mã sau 630. Trước reconcile tiếp, tạo checkpoint mới từ registry hiện hành và dùng nó làm nguồn mã; không tái tạo từ 606 hoặc checkpoint 629 làm đổi mã đã phát hành.
4. Khi có tập loại mới đã được người đọc xác nhận, lập mẫu ceil(10%) và kiểm tay thật theo protocol.
5. Bá Thành duyệt phương án DEV-012 và U trước thay production; người dùng kiểm sản phẩm rồi tự commit/push. Chưa coi báo cáo này là nghiệm thu toàn bộ tuần.
