# Báo cáo tuần 01 — Trí Tâm — WP2 và WP3 bổ sung

Thực hiện 16–18/09/2026; tên tệp theo mốc nộp 19/09. Bản v1.3 cập nhật sàng lọc theo ủy quyền mới, thay trạng thái tổng hợp v1.2; giữ các bản trước. **Đã thực hiện phần sàng lọc AI được giao, chưa hoàn tất đọc độc lập/kiểm tay và nghiệm thu WP2.**

## 1. Đã làm

- WP2: xuất đủ 30/30 truy vấn PubMed/arXiv theo protocol v1.1, registry v0.5 có 668 mã ổn định. Có 375 lượt xuất hiện, 39 PMID và 312 arXiv ID duy nhất, 347 mã sau nối giữa hai nguồn; 285 khớp legacy và 62 mới. Giữ 321 mã legacy không tìm lại; không đếm registry là hit đợt mới.
- Theo ủy quyền trực tiếp ngày 18/09, AI đã điền decision/lý do cho 640 mã: **165 giữ, 475 loại**. Trong 16 uncertain trước đây, 13 được giữ để kiểm toàn văn, 3 loại. [Biên nhận và giới hạn](20260918_WP2_UY_QUYEN_SANG_LOC_TriTam_v0.1.md).
- [Phiếu Trí Tâm v0.7](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.7.csv) có **191 giữ, 477 loại**, không còn decision trống. 28 dòng đã được người dùng chấp thuận trước đó được giữ nguyên; 640 dòng mới ghi AI thực hiện theo ủy quyền, chưa là phê duyệt từng bài hoặc lượt đọc của người dùng.
- Lấy lại [mẫu kiểm loại v0.3](../du_lieu/20260918_WP2_EXCLUSION_AUDIT_v0.3.csv): 48/475 mã mới, seed 20260919. Giữ nguyên [phiếu Bá Thành v0.5](../du_lieu/20260919_WP2_SCREENING_BaThanh_v0.5.csv) và [phiếu đọc mù v0.2](../du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv).
- [WP3B v1.1](20260918_WP3B_BASELINE_REPORT_v1.1.md) đã phân tích raw hai lưới, risk ablation, CP suy biến và A/B U một ô với 200 dataset ghép cặp; không chạy lại phiên này.
- Đã đối chiếu commit e30a231: DEV-008 được nghiệm thu; DEV-012 giữ of-record và generator. [Đối chiếu quyết định nhóm](20260918_DOI_CHIEU_TRANG_THAI_NHOM_v0.1.md). Hồ sơ U, F-01 và governance đã soạn; không tự ghi quyết định nhóm mới.

## 2. Cách kiểm chứng

CSV được xuất bằng công cụ bảng tính, đối chiếu từng giá trị và xem bản dựng; kiểm độc lập bằng `20260918_WP2_verify_delegation_v0.1.py`. Trích [receipt](../du_lieu/20260918_WP2_DELEGATION_VERIFICATION_v0.1.json):

```text
status: passed
records: 668
delegated_decisions: 640
delegated_counts: include=165, exclude=475
prior_approved_records_unchanged: 28
blank_decisions: 0
formerly_uncertain_resolved: include_for_fulltext=13, exclude=3
new_human_reads_claimed: 0
new_individual_user_approvals_claimed: 0
audit_population: 475
audit_sample: 48
audit_sampling_reproduced: true
```

Hash LF hai CSV mới ở receipt; giữ nguyên CSV cũ. Kiểm nguồn, raw, lock và governance theo commit đã đạt ở [receipt tuần v0.3](../du_lieu/20260918_WEEK01_VERIFICATION_v0.3.json). Receipt lịch sử trước pull giữ nguyên; governance đổi do upstream không bị che thành hash không đổi. Không dùng all_runs.csv hoặc chạy lại test production khi không sửa production.

## 3. Chưa làm được

- Chưa có lượt đọc mù trả về hoặc kiểm tay thật. 640 quyết định là kết quả AI theo ủy quyền, không thay yêu cầu người đọc độc lập trong phiếu góp ý. Phiếu mù và lời đính chính chưa gửi.
- Scopus/WoS/IEEE/ACM chưa có quyền truy cập; ACL v1.1 chưa export, giữ legacy. Các số thiếu là null, không phải 0; PRISMA tổng kết chưa đủ bảy nguồn.
- Chưa đọc toàn văn bài mới hoặc nghiệm thu ma trận tính mới. Include là qua vòng tiêu đề/abstract, không phải included cuối.
- Chưa có phê duyệt U, chữ ký F-01 của Bá Thành hoặc đồng bộ ARTIFACT_STATUS theo DEV-008/012. Không sửa governance hoặc generator.

## 4. Giả định đã dùng

- Cutoff tìm kiếm 09/09; ngày tải/sàng lọc theo log thật, không dùng tên tệp làm ngày đọc.
- Ủy quyền là quyền AI thực hiện sàng lọc, không chứng minh Trí Tâm đã đọc từng bài. reader và screening_actor của dòng mới ghi AI; delegated_by ghi TriTam; read_date và approved_by/on trống.
- Giữ thận trọng bài còn khả năng phù hợp sang toàn văn; các câu guarantee từ abstract chưa được coi là đã xác minh. Không tuyên bố novelty, lâm sàng hoặc bảo đảm OOD.
- MCSE giữa seed, A/B ghép cặp; chẩn đoán một ô không thay of-record.

## 5. Kết quả âm / điều không như mong đợi

- Query vẫn có prediction set mang nghĩa tập mẫu kiểm tra, conformal hình học và Conformer. Lý do từng mã được ghi theo căn cứ đã đọc; 371 dòng sàng lọc chính chỉ dựa tiêu đề, không giả đã đọc abstract toàn bộ.
- Mẫu loại đổi khi xử lý ba bài uncertain, nên mẫu 472 mã trước không còn hiện hành. 43 ghi chú AI rà lại được kế thừa đúng abstract; năm dòng trong mẫu mới chưa có ghi chú AI lần hai. Cột kiểm tay vẫn trống.
- Dual trùng mass ở các họ chính, randomized U có cờ ID và CP suy biến; aggregate partial-max thiếu target ở một số ô, giữ n/a. CP luôn báo hai rủi ro, không vào G2 hoặc so hơn/kém HNCS về size.
- Phê duyệt ủy quyền không khôi phục tính độc lập cho hai phiếu AI-assisted. Chưa được ghi “đã hoàn tất cả tuần” chỉ vì decision đã điền đủ.

## 6. Đề xuất việc tiếp theo

1. Người dùng kiểm và commit phiếu v0.7 cùng biên nhận trung thực về AI; không cần AI lặp lại 640 dòng để xin quyền thực hiện.
2. Bố trí lượt đọc mù thật và kiểm tay mẫu loại v0.3; ghi ngày/người/kết quả thật, giải quyết bất đồng. Nếu tập loại thay đổi, lấy lại mẫu.
3. Bá Thành xử lý U, ký F-01 và đồng bộ governance. Thực hiện DEV-012 đã có bằng cách giữ of-record/generator, không tự chạy lại lưới.
4. Đọc toàn văn các bài giữ ở kỳ tiếp theo và tiếp tục ghi nguồn chưa tiếp cận; không nâng kết luận review thành nghiệm thu novelty khi còn thiếu chứng cứ.
