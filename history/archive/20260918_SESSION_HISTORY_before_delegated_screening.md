# Lịch sử phiên và bàn giao — Trí Tâm

## Đọc trước khi tiếp tục

Phiên gần nhất: 2026-09-18, cập nhật trạng thái nhóm và kiểm gói trước commit.
Bàn giao mới ở mục ngay dưới; các mục trạng thái cũ phía sau giữ để truy nguồn lịch sử.
Kiểm Git và nguồn liên quan trước khi tiếp tục; không quét lại toàn repo mặc định.
Quy tắc ở ../AGENTS.md và ../rules/; bài học ở ../KNOWLEDGE.md.

## Bàn giao hiện hành — 18/09/2026

- Người dùng giao chủ động làm phần có thể làm, tự kiểm rồi commit; đã ghi nguyên tắc vào AGENTS.
- HEAD đã sang e30a231. DEV-008 đã nghiệm thu; DEV-012 giữ of-record, không sửa generator.
  Không tiếp tục trình A/B hoặc chạy lại thí nghiệm như thể quyết định còn thiếu.
- Báo cáo hiện hành: BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.2.md.
- Đối chiếu nguồn/quyết định và phần còn chờ: file_nop/20260918_DOI_CHIEU_TRANG_THAI_NHOM_v0.1.md.
- Kiểm cũ v0.2 dừng do governance upstream đổi; không ghi đè receipt cũ để che lệch.
  Receipt mới du_lieu/20260918_WEEK01_VERIFICATION_v0.3.json passed, đối chiếu governance với commit cụ thể.
- WP2 CSV giữ nguyên các phiên bản bên dưới; chưa có lượt đọc mù/kiểm tay trả về.
- Còn U, chữ ký F-01, đồng bộ ARTIFACT_STATUS và quyết định từng đề xuất WP2.
  Gói chuẩn bị sẵn sàng kiểm/commit; chưa ghi toàn bộ tuần đã hoàn tất. Không commit/push thay người dùng.
- Đường dẫn rút gọn có tiền tố BaoCao/TriTam/. Các mục bên dưới là bàn giao lịch sử.

## Bàn giao lịch sử — 17/09/2026

- Người dùng yêu cầu làm hết việc còn lại rồi duyệt; chưa có phê duyệt mới cho gói mở rộng.
- Đọc BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.1.md và
  file_nop/20260917_WP2_GOI_DUYET_SANG_LOC_v0.1.md trước khi tiếp tục.
- Export PubMed/arXiv đã hoàn tất; KHÔNG tải lại hoặc chạy lại reconcile cũ.
  Registry hiện hành: du_lieu/20260917_WP2_RECORD_REGISTRY_v0.5.json; mã cũ ổn định.
- Phiếu TriTam v0.6 và BaThanh v0.5 (tiền tố 20260919_WP2_SCREENING_) đã xuất.
  Mọi mã chưa duyệt có gợi ý riêng; decision/người/ngày duyệt còn trống. Giữ các phê duyệt cũ.
- Đọc mù: du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv, chưa gửi.
  Mapping v0.2 chỉ nội bộ; không gửi gói gợi ý/audit cho người đọc mù.
- Audit dự kiến: du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv/JSON.
  AI đã rà abstract của mẫu; cột human_* trống, chưa được coi là kiểm tay.
- Receipt mới: du_lieu/20260917_WEEK01_VERIFICATION_v0.2.json, passed.
  Nguồn/quyết định/mẫu/CSV/hash raw/code/governance đã kiểm; không chạy lại WP3B/A/B.
- Phiếu trình Bá Thành: file_nop/20260917_PHIEU_QUYET_DINH_BaThanh_v0.1.md, chưa ký/gửi.
- Việc tiếp cần phản hồi thật: duyệt WP2, đọc mù/kiểm tay, quyết định nhóm DEV-012/U/governance.
  Không làm toàn văn bài mới, sửa production hoặc chạy lưới khi chưa đổi phạm vi tuần.
- Đường dẫn rút gọn trên có tiền tố BaoCao/TriTam/. Chưa commit/push; người dùng tự làm.

## Bàn giao lịch sử — tuần 01, 16/09/2026

- Cập nhật sau bàn giao: người dùng nói “oke toi duyet tat ca nha, toi da doc r”.
  Đã chấp thuận tám đề xuất gần miền; phiếu TriTam hiện hành là du_lieu/20260919_WP2_SCREENING_TriTam_v0.5.csv.
  Biên nhận: file_nop/20260916_WP2_XAC_NHAN_8_BAI_TriTam_v0.1.md và JSON cùng tên.
  Giữ v0.4 và số liệu trước phê duyệt; không chạy lại reconcile cũ để ghi đè quyết định mới.
  Người dùng đã đọc nội dung trình bày; không suy thành đọc toàn văn/độc lập hoặc duyệt thay Bá Thành.

- Đọc báo cáo tổng: BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.0.md.
  Tên sản phẩm theo mốc giao việc 16–19/09; thời gian thực hiện trong log là 16/09.
- WP3B phân tích raw hai lưới và A/B U đã xong. Không chạy lại hoặc ghi đè.
  Báo cáo: file_nop/20260918_WP3B_BASELINE_REPORT_v1.1.md, phụ lục được liên kết trong đó.
  Dữ liệu A/B: du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/, đã có raw/summary/metadata/hash.
  Chẩn đoán không thay of-record; DEV-012/U chưa được Bá Thành quyết, không tự sửa production.
- WP2 protocol v1.1 và export PubMed v0.4 xong; resume arXiv sau hơn 9 giờ lấy được Q01–06,
  Q07 lại HTTP 429, đã dừng; không chạy lại sáu truy vấn hoàn tất.
  Thư mục export: du_lieu/20260917_WP2_DATABASE_EXPORTS_v0.4/. Chưa đủ PRISMA cuối.
  Không tải lại PubMed; arXiv chỉ resume sau khi hết giới hạn, tránh retry liên tục.
- Registry v0.4 và hai phiếu v0.4 đã xuất, mã mới sau 606 được cấp ổn định.
  Nếu nối export sau này, tạo checkpoint mới từ registry v0.4 hiện hành làm nguồn mã;
  script hiện dùng checkpoint 629 của lần resume này, không dùng nguyên nó cho đợt sau.
  Checkpoint lần này ở du_lieu/20260916_WP2_PARTIAL_CHECKPOINT/, không xóa/ghi đè.
- 20 đề xuất cũ đã được người dùng duyệt ngày 16/09, cập nhật phiếu/consensus với provenance AI.
  Không ghi ngày đọc toàn văn hoặc independent-human-read. Tám đề xuất gần miền đã được duyệt ở cập nhật trên.
  Phần lõi còn lại chưa sàng lọc xong; không suy từ regex thành quyết định.
- Phiếu mù 30 title/abstract đã chuẩn bị, seed/mapping nội bộ riêng; chưa gửi/nhận kết quả.
  file_nop/20260917_WP2_BAN_GIAO_DOC_MU_v0.1.md có lời đề nghị đính chính 17/20, chưa gửi.
  Chưa có tập loại mới đã xác nhận để làm audit tay 10%.
- Governance/DOCX: đã audit và viết đề xuất, không sửa CSV hoặc DOCX; không suy đoán ý định lưu nhầm.
- F-01: ĐÃ có xác nhận Hiền ngày 15/09, xem file_nop/20260918_F01_COMPARISON_PROTOCOL_v1.1.md.
  Mục “chưa xác nhận” bên dưới là trạng thái cũ, không dùng cho việc tiếp theo.
- Kiểm cuối: du_lieu/20260919_WEEK01_VERIFICATION_v0.1.json; mã nguồn/lock/governance/raw giữ nguyên.
  Đã kiểm bảng tính, lấy mẫu mù, ghép cặp và tính lại summary A/B; git diff --check đạt.
- HEAD lúc làm: 72e6098, đã có thay đổi người dùng push trước đó. Chưa commit/push phiên này.
  .gitignore là tracked modification sẵn có của phiên tổ chức sổ; sản phẩm tuần chưa tracked.

Các đường dẫn file_nop/du_lieu ở mục này có tiền tố BaoCao/TriTam/.
Việc tiếp: tiếp tục các mã chưa có đề xuất; người dùng tự gửi phiếu mù; resume arXiv khi khả dụng;
Bá Thành quyết DEV-012/U/governance. Không tự ghi đã hoàn thành cả tuần.

## Mục tiêu và ủy quyền còn hiệu lực

- WP2 và WP3 bổ sung theo phân công Bá Thành, Trí Tâm phụ trách.
- Ủy quyền AI điền phiếu ở phiên trước không áp dụng cho tuần 01: phiếu mới yêu cầu Trí Tâm tự ghi decision/lý do và xác nhận consensus. Không ghi tên/ngày như thể người dùng đã tự đọc.
- Người dùng tự kiểm tra, commit/push. Không gửi tin cho thành viên khác thay người dùng.
- Người dùng xác nhận chưa có quyền truy cập Scopus/WoS/IEEE/ACM trong phiên trước.

## Công việc tuần 01 mới nhận ngày 16/09

Nguồn: C:/Users/Tam/Downloads/PhieuGopY_20260915_TriTam_Tuan01.docx.
Đã đọc toàn bộ đoạn và bảng trong document.xml; không có comments/footnotes/endnotes.
Hạn nộp theo phiếu: 19/09/2026. Các ngày 16–18/09 là mốc gợi ý.
Phiếu góp ý là nguồn phân công, không phải bằng chứng mọi số liệu/đồng thuận nêu trong đó đã được kiểm lại.

1. Protocol WP2 v1.1: chính sách AI, ai_assist none/extraction/suggestion; sửa PubMed
   theo cụm CP, giới hạn category arXiv, thêm Q13–Q15 gần miền; quy tắc loại đồng âm và kiểm tay mẫu 10%.
   Giữ v1.0, ghi lý do/ngày/ảnh hưởng thay đổi; đầu ra 20260916_WP2_SEARCH_PROTOCOL_v1.1.md.
2. Đề xuất governance DEV-006/008, bảo toàn impact đã duyệt; không tự sửa CSV governance.
   Kiểm docx 31/07 ở commit 0a42c37 so với 894ab6c, khôi phục nếu lưu nhầm hoặc giải thích.
   Người dùng tự commit riêng nếu cần khôi phục. Đầu ra 20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md.
3. Export PubMed/arXiv v0.4 theo protocol mới, thư mục 20260917_WP2_DATABASE_EXPORTS_v0.4.
   Giữ mã registry cũ; mã mới từ WP2-607, hash sau LF; nguồn chưa truy cập vẫn null.
4. Trí Tâm tự đọc lại WP2-015/018/019 và xác nhận consensus v1.1 có tên/ngày thật.
   AI chuẩn bị mẫu và phiếu mù 30 bản ghi (title/abstract, seed chọn mẫu), không có quyết định của Tâm.
   Chuẩn bị lời đề nghị đính chính “17/20”; chưa gửi cho Bá Thành/Minh Hiền khi chưa được yêu cầu gửi.
5. WP3B v1.1 từ raw đã có: risk ablation theo họ/ô trên hai lưới; vi phạm mean quá mục tiêu 2 MCSE
   theo đúng target, tách ID/OOD; tỷ lệ seed suy biến CP; âm randomized-U và A/B riêng 30/id_moderate.
   A/B cố định U so với U rút lại mỗi lặp trên cùng 200 dataset; không sửa production code/artifact cũ.
   Mọi số trong phiếu phải tính lại, không chép làm kết quả kiểm chứng.
6. Hồ sơ đề xuất: DEV-012 phương án A/B và các chỗ duyệt set; deviation U dùng
   default_rng([method.seed,dataset_seed,stream]); chưa vá hoặc chạy lại biến thể trước duyệt.
   F-01 v1.1: phiếu ghi đã thống nhất 15/09, bổ sung phân loại trường quyết định/mô tả;
   đối chiếu chứng cứ của Hiền trước khi trình bày chi tiết đồng thuận.
7. Chuẩn bị phiếu TriTam v0.4 có ai_assist; người dùng tự sàng lọc phần lõi:
   bài cũ, WP2-114/542/109/518/153/579/028/328, nhóm từ vựng CP và truy vấn mới.
   Không điền decision hoặc lý do thay người dùng; chưa đọc để trống, thống kê phần chuyển tuần sau.
8. Báo cáo tuần sáu mục, kết quả âm không trống, tách AI hỗ trợ và phần người dùng thật sự đã làm.

Giới hạn tuần: không sửa bộ sinh, không chạy lại toàn lưới, không đổi alpha/delta/gamma;
không tự ghi governance; không làm toàn văn bài mới hoặc bốn nguồn thiếu quyền truy cập.
Ngày 16/09, người dùng yêu cầu AI soạn trước quyết định/lý do để người dùng đọc và xét duyệt.
Được soạn ai_suggested_decision/ai_suggested_reason; không coi là người dùng đã duyệt hay đọc độc lập.
Đã tạo BaoCao/TriTam/file_nop/20260916_WP2_DE_XUAT_AI_20_BAI_CHO_DUYET_v0.1.md
và JSON cùng tên trong du_lieu, dựa trên ghi chú toàn văn cũ, không tuyên bố lượt đọc mới.
Ngày 16/09 người dùng trả lời “toi dong y voi quyet dinh nay”, duyệt bản đề xuất trên.
Đã ghi riêng decision được duyệt, approved_by/on và lý do AI được chấp thuận tại
BaoCao/TriTam/du_lieu/20260916_WP2_XAC_NHAN_DE_XUAT_TriTam_v0.1.json,
kèm biên nhận Markdown cùng tên trong file_nop; không sửa dự thảo hoặc consensus lịch sử.
Ba bài lệch được xác nhận theo đề xuất. Không suy ra tự đọc độc lập hay tự viết lý do;
human_reason/reviewed_by/reviewed_on vẫn trống. Chưa đáp ứng yêu cầu tự đọc chỉ bằng việc duyệt AI.
Chưa chạy A/B/export mới hoặc hoàn tất các sản phẩm tuần 01 còn lại.
Bước bắt đầu: đọc protocol v1.0 và kiểm Git/docx liên quan để làm việc 1–2 trước.

## Trạng thái đã bàn giao ngày 12/09

### C1. Việc của tôi

| Mã việc | Nội dung | Trạng thái | Sản phẩm / nguồn hiện hành |
|---|---|---|---|
| A1 | Protocol tìm kiếm | Đã xuất trực tiếp nguồn công khai; PRISMA một phần, nguồn cần quyền truy cập còn thiếu. Không tính nguồn chưa xuất thành không có bài | BaoCao/TriTam/file_nop/20260912_WP2_BAOCAO_TriTam_v0.3.md; du_lieu/20260911_WP2_PRISMA_PARTIAL_v0.3.json |
| A2 | Sàng lọc có AI hỗ trợ | Đã xác nhận quyết định consensus theo ủy quyền; mở rộng cả hai phiếu bằng mã mới, decision mới để trống. Cả hai phiếu AI-assisted, không coi là hai lượt đọc độc lập | BaoCao/TriTam/du_lieu/20260912_WP2_SCREENING_TriTam_v0.3.csv; 20260912_WP2_SCREENING_BaThanh_v0.3.csv |
| A3 | Ma trận đối sánh | Đã đối chiếu toàn văn và xuất v0.3; chưa nghiệm thu novelty, còn cờ lý thuyết và bản ghi mới chưa sàng lọc | BaoCao/TriTam/du_lieu/20260912_WP2_NOVELTY_MATRIX_v0.3.csv; file_nop/20260912_WP2_FULLTEXT_REVIEW_v0.3.md |
| B1–B3 | Baseline bổ sung, test, xác nhận | Đã chạy đủ và kiểm cấu trúc, exploratory tự tắt. Có lỗi tái lập phụ thuộc hash seed (DEV-012); chưa thay of-record. CP chỉ đặt cạnh nhau kèm hai rủi ro, không vào G2 | results/wp3b_confirmatory_20260911/; BaoCao/TriTam/file_nop/20260912_WP3B_BASELINE_REPORT_v1.0.md |
| DEV-006 | Commit và thời gian trong metadata | Đã đóng phần sửa metadata cho lượt mới sau kiểm đủ lưới; không backfill dữ liệu cũ, không đồng nghĩa đóng DEV-012 | governance/DEVIATION_LOG.csv; BaoCao/TriTam/du_lieu/20260912_WP3B_VERIFICATION_v1.0.json |
| DEV-012 | Bộ sinh phụ thuộc Python hash seed | Đã tái hiện bằng process riêng; chưa sửa generator/gamma. Cần rà tác động tới validation và xác nhận lịch sử | BaoCao/TriTam/du_lieu/20260912_WP3B_HASHSEED_PROBE_v1.0.json |
| F-02 | Đầu vào báo cáo quyết định | Đã thêm kiểm tra, tái lập kết luận cũ; người dùng đã commit/push | experiments/decision_report.py; tests/test_decision_input.py; commit 6427a63 |

## Việc còn dở / bước tiếp theo

- DEV-012: chờ rà tác động hash seed và quyết định phạm vi xử lý generator/validation/gamma.
  Chưa thay of-record bằng lưới bổ sung. Không tự suy ra người phụ trách đã duyệt.
- F-01: đề xuất quy tắc so đã có; chưa ghi nhận Minh Hiền xác nhận.
- WP2: thiếu export bốn nguồn cần quyền truy cập; bản ghi mới còn decision trống.
  Cần rà các cờ lý thuyết trong ghi chú toàn văn và kiểm người dùng trước nghiệm thu.
- Manifest chưa đạt tại lần kiểm trước; xem log, không tái sinh để che sai lệch.

## Kiểm chứng và sản phẩm của phiên trước

- Báo cáo WP3B: BaoCao/TriTam/file_nop/20260912_WP3B_BASELINE_REPORT_v1.0.md.
- Kiểm lưới/metadata: BaoCao/TriTam/du_lieu/20260912_WP3B_VERIFICATION_v1.0.json.
- Báo cáo WP2: BaoCao/TriTam/file_nop/20260912_WP2_BAOCAO_TriTam_v0.3.md.
- Kiểm WP2: BaoCao/TriTam/du_lieu/20260912_WP2_VERIFICATION_v0.3.json.
- Manifest: BaoCao/TriTam/du_lieu/20260912_MANIFEST_CHECK_v1.0.txt.
- Bàn giao: BaoCao/TriTam/du_lieu/20260912_HANDOFF_CHECK_v1.0.json.
- Các đường dẫn trên tính từ gốc repo; bảng C1 giữ nguyên ký hiệu rút gọn của sổ cũ.

## Nhật ký tóm tắt

- 09/09: đọc phân công, lập protocol WP2, chuẩn bị phiếu và ma trận ban đầu.
- 10/09: baseline adaptations, metadata, bảo vệ đầu vào quyết định; tests/smoke.
  Người dùng ủy quyền điền phiếu Trí Tâm và tự commit/push phần công việc lúc đó.
- 11–12/09: nhận consensus, xuất nguồn công khai, đối chiếu toàn văn, mở rộng phiếu;
  chạy lưới bổ sung, đóng phần metadata DEV-006, phát hiện DEV-012, lưu báo cáo.
- 12/09: cung cấp gợi ý commit. Chưa có xác nhận trong hội thoại rằng người dùng đã push lần này.
- 16/09: người dùng yêu cầu AGENTS ngắn, rules riêng, history/SESSION_HISTORY.md và KNOWLEDGE.md.
  Đã chuyển sổ, giữ nguyên bản cũ theo các phần lưu trữ, kiểm giới hạn dòng và nội dung bảo toàn.
  Không chạy lại thí nghiệm hoặc thay đổi kết luận nghiên cứu trong phiên tổ chức sổ.
- 16/09: tiếp nhận phiếu tuần 01, cập nhật phạm vi/giới hạn và yêu cầu người dùng tự sàng lọc.

## Lưu trữ nguyên văn trước chuyển đổi

Chỉ mở phần cần thiết; nối các phần theo thứ tự sẽ khôi phục nguyên byte AGENTS.md cũ.
SHA-256 bản gốc: `259d0d0882552a5d2532b8cfd4bf4eff6f38fdb8f68d278e064e428f8470bdde`.

- [Bản gốc phần 1](archive/20260916_AGENTS_legacy_part01.md)
- [Bản gốc phần 2](archive/20260916_AGENTS_legacy_part02.md)
