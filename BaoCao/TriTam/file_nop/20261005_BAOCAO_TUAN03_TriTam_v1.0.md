# Báo cáo tuần 03 Trí Tâm

Ngày lập thực tế 05/10/2026, v1.0. Bổ sung muộn theo việc 4.3 tuần 04.
AI hỗ trợ tổng hợp; Trí Tâm cần đọc lại và chịu trách nhiệm trước khi gửi.
Đối chiếu main 8df0e62 sau PR #11, không merge nhánh week03-report.

## 1 Đã làm

Đường dẫn trong bảng tính từ BaoCao/TriTam/ trừ khi ghi rõ.

| Việc | Kết quả và tệp | Trạng thái còn thiếu |
|---|---|---|
| 3.1 | Test và fixture ở tests/test_randomized_u.py; file_nop/20260929_DEV018_TEST_REVIEW_v0.1.md | Mã đã vào main qua PR #11; không suy thành duyệt đúng vai |
| 3.2 | Hồ sơ kỹ thuật đã có | Chưa có biên nhận gửi và nhận; chưa đạt |
| 3.3a | Seed bắt buộc; file_nop/20260929_DEV018_SEED_CONTRACT_v0.1.md | Ghi chú diff bổ sung 05/10 nằm ở nhánh riêng, chờ Thành |
| 3.3b | results/wp3b_dev018_supplementary_20260929, file_nop/20260929_DEV018_SUPPLEMENT_REPORT_v0.1.md | 4.800 dòng đã chạy; lỗi hash CRLF được xử lý riêng việc 4.2 |
| 3.4 | du_lieu/20260929_WP2_SCREENING_TriTam_v0.13.csv; file_nop/20260929_WP2_SEARCH_PROTOCOL_v1.3.md | Cột human_reported_decision còn giá trị AI; bảy cột cũ cần đưa ra riêng; chưa đạt |
| 3.5 | du_lieu/20260917_WP2_BLIND_READING_30_v0.2.csv | Chuẩn bị bản gửi ngoài repo; chưa gửi/xác nhận, chưa có kappa |
| 3.6 | du_lieu/20260929_WP2_EXCLUSION_AUDIT_v0.7.csv | 66 pass / 1 reinstate / 2 uncertain; nguồn lời giải có Claude hỗ trợ, không tự viết lại; cần làm đúng lượt nhập người theo 4.4 |
| 3.7 | du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.5.csv và FULLTEXT_EXTRACTION_v0.1.json cùng ngày | Main có 24 dòng, sáu Guarantee chưa điền; v0.6 ngoài main không thay việc tự kiểm/tự gõ ở 4.5 |
| 3.8 | du_lieu/20260929_RESTORE_VERIFICATION_v0.1.json | 7 tệp khớp byte; đã gộp PR #11 thay vì PR riêng; nguồn gốc hành động nêu dưới |
| 3.9 | Báo cáo v1.0 này | Nộp muộn, chờ Trí Tâm đọc lại, gửi và người nhận xác nhận |

## 2 Cách kiểm chứng

Phiếu 04/10 ghi 263 tests đạt trên Python 3.10, một skip đúng runtime.
Việc 4.1 ngày 05/10 kiểm lại 263 tests trên Python 3.13.0/NumPy 2.5.3/hash seed 0, OK không skip;
log ở nhánh tritam/week04-dev018-application, chưa gọi là đã có trên main.
Không chạy lại lưới. Receipt và báo cáo supplement trên main ghi 12 ô × 200 seed × 2 phương pháp.
Audit 69 phải tách mẫu 48 và nhóm chủ đích 21; 48/48 pass có cận trên 95% hai phía 7,4%, không chứng minh dưới 5%.
Trạng thái số liệu nêu ở đây không thay xác nhận chất lượng lượt đọc.

## 3 Chưa làm được và nguồn gốc cần khai rõ

Ngày 05/10 Trí Tâm trả lời: “Xoa history/archive de lam gon repo”. Việc xóa có chủ ý
để làm gọn, không phải xóa tình cờ. Việc này đã làm mất hồ sơ cần truy vết;
không tiếp tục xóa tệp đã commit và không tự khôi phục phần nhật ký nhóm đã yêu cầu gỡ.

Về 69 lý do và chữ trong 5 ảnh sáu bài, Trí Tâm xác nhận dùng Claude tóm tắt và
“toi da khong sua phan nao”. Vì vậy không mô tả những câu đó là do Trí Tâm tự gõ
hoặc tự diễn đạt. Phản hồi này không xác định thêm phạm vi trang thực tế đã đọc.
Các dòng nhận định cũ rằng 69 lý do riêng chứng minh lượt viết người cần được đọc cùng
đính chính nguồn gốc này. Không xóa chứng cứ hoặc sửa ngược bản cũ.

Về DOCX ngày 09/09, lời kể đã có: chỉ mở đọc, không chỉnh nội dung. Ngày 05/10,
Trí Tâm xác nhận có bấm lưu và nói rõ là “bam nham”. Ghi nhận thao tác lưu vô ý
theo lời kể, không có chủ ý sửa nội dung. Đây là lời xác nhận của người dùng,
không phải kết luận suy từ metadata.

Chưa có xác nhận người duyệt PR #11 trước merge. Phiếu 04/10 ghi không có dấu vết duyệt
đúng vai trong Git; không suy đó là chứng cứ tuyệt đối không có người duyệt ở kênh khác.
Chưa có kết quả đọc thứ hai của Hiền. Không tính kappa, không tự phân xử bất đồng.

## 4 Giả định và quy tắc áp dụng

Ma trận v0.3 vẫn of-record. Lưới DEV-018 supplementary, không thay kết quả cũ theo DEV-012 phương án A.
Giữ gamma, generator, alpha/delta. Mọi mô phỏng là tổng hợp, không là bằng chứng lâm sàng.
Kappa bộ 30 loại trước 10 bài theo phiếu 04/10; 20 bài còn lại đủ điều kiện ban đầu.
Danh sách nằm ở du_lieu/20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json,
KHÔNG gửi file nội bộ này, mapping hay câu trả lời của Tâm cho Hiền.
Chưa chắc báo riêng từng người; kết quả trước consensus và bất đồng do hai người xử lý.

## 5 Kết quả âm và lệch so với phiếu

PR #11 đã gộp nhiều chủ đề, khác yêu cầu tách PR; không revert hoặc merge thêm nhánh report
để che việc thiếu hồ sơ. Ghi chú áp mã 4.1 và hash 4.2 là hai nhánh riêng từ main.
Báo cáo tuần 03 lập muộn; nhật ký gửi còn thiếu chi tiết đối chiếu. Năm ảnh không đủ để xác nhận
người dùng tự gõ Guarantee; bản chép có thể sai và cần đối chiếu ảnh/PDF khi 4.5.
Human_* còn nguồn AI và giá trị cũ bị giấu trong JSON là lỗi cần sửa 4.4.
Độ phủ dưới OOD giảm mạnh; không chọn lọc ô tốt hoặc tuyên bố bảo đảm OOD.

## 6 Tiếp theo và phân chia người với AI

AI đã hỗ trợ mã/test, tổng hợp, trích xuất, định dạng và soạn báo cáo này.
Claude đã tóm tắt bộ 69 và 5 ảnh, Trí Tâm cho biết không sửa. Trí Tâm gửi phản hồi,
xác nhận nguồn gốc, kiểm tra và commit/push; không suy thêm rằng tự viết nội dung trên.
Theo phiếu mới, Trí Tâm tự mở nguồn, tự gõ decision/lý do/Guarantee/verified_by;
AI không điền thay. Hiền đọc thứ hai và duyệt WP2; Thành duyệt WP3B/mã/test.
Tiếp tục 4.4–4.5 đúng quy tắc, 4.6 phân tích tác động; báo cáo này chưa đóng tuần 03.

## Nhật ký gửi

Ngày 05/10 Trí Tâm làm rõ: “toi da commit len git va nhan cho hai anh roi”.
Ghi nhận đã đưa hồ sơ lên Git và nhắn Hiền/Thành theo lời người dùng; chưa có
ngày gửi thực tế, ứng dụng nhắn tin, danh mục/phiên bản đã gửi hoặc xác nhận nhận.
Không suy ngày trả lời là ngày gửi. Việc đưa lên Git và nhắn báo chưa chứng minh
phiếu 30 đã được gửi ngoài repo theo yêu cầu. Báo cáo v1.0 này hiện chưa được
commit ở lần kiểm tại máy, nên không tự ghi nó là bản đã gửi trước đó.

| Hồ sơ | Người nhận dự kiến | Ngày gửi | Kênh | Người nhận xác nhận | Trạng thái |
|---|---|---|---|---|---|
| Hồ sơ đã commit, chưa xác định từng mục | Minh Hiền và Bá Thành | Chưa cung cấp | Git và nhắn tin, chưa rõ ứng dụng | Chưa cung cấp | Người dùng xác nhận đã commit và nhắn hai anh |
| Phiếu title/abstract 30 | Minh Hiền | Chưa xác định gửi riêng | Chưa xác định | Chưa cung cấp | Cần xác nhận gửi ngoài repo, không kèm mapping/quyết định |
| Đính chính 17/20 | Bá Thành | Chưa xác định | Chưa xác định | Chưa cung cấp | Cần xác nhận tin nhắn có nội dung đính chính |
| Báo cáo tuần 03 v1.0 này | Minh Hiền | Chưa xác định | Chưa xác định | Chưa cung cấp | Đang chuẩn bị tại máy; không suy là bản đã gửi |
| Ghi chú áp DEV-018 | Bá Thành | Chưa có | Chưa có | Chưa có | Có ở nhánh 4.1 |
