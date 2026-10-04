# Báo cáo Trí Tâm — sàng lọc WP2 ngày 10/09/2026

## 1. Đã làm

Đọc tiêu đề/tóm tắt trên nguồn gốc của 20 ứng viên và điền `decision`, `read_date`, `notes` trong `BaoCao/TriTam/du_lieu/20260910_WP2_SCREENING_TriTam_v0.2.csv`. Kết quả: **19 include, 1 uncertain, 0 exclude**. `include` chỉ là giữ để đọc toàn văn.

Cột `reader` giữ `TriTam` theo yêu cầu. Trợ lý thực hiện đọc và sàng lọc theo ủy quyền rõ ràng của Trí Tâm; từng dòng ghi `AI-assisted` và URL thực tế đã đọc. Không mô tả đây là lượt đọc độc lập do Trí Tâm trực tiếp thực hiện. Đây là thay đổi cách thực hiện so với mục 5.4 của protocol ban đầu, được ghi nhận theo chỉ đạo của người dùng trong phiên này; không giả lập hai người đọc hay đồng thuận.

Bản v0.1 giữ nguyên để truy vết; **dùng bản v0.2 cho phần đã điền**. Phiếu Bá Thành giữ nguyên. Lý do từng bài và nguồn lưu thêm trong `20260910_WP2_SCREENING_RATIONALE_TriTam_v0.2.json`.

## 2. Cách kiểm chứng

CSV được nhập/sửa qua Artifact Tool, kiểm hình trước/sau trên vùng quyết định và đọc lại bằng bộ đọc CSV độc lập. Log: `BaoCao/TriTam/du_lieu/20260910_WP2_SCREENING_VERIFICATION_v0.2.txt`.

Kết quả kiểm thực tế: đủ 20 ID duy nhất, 11 cột; giữ nguyên thông tin thư mục và reader; mọi dòng có decision hợp lệ, ngày đọc và ghi nhận hỗ trợ AI; phiếu Bá Thành còn trống, bản Trí Tâm v0.1 còn nguyên. Hash đầu ra nằm trong log. Không chạy lại unit tests thuật toán vì phiên này không sửa mã.

## 3. Chưa làm được

Chưa có quyết định của Bá Thành, đối chiếu bất đồng hoặc hoàn thành đọc toàn văn cho cả bộ. Chưa chốt ma trận v1.0, không thêm số PRISMA hay đổi trạng thái thành hai lượt đọc của con người. Không thay thế việc tìm/export bảy cơ sở dữ liệu.

## 4. Giả định đã dùng

Áp dụng tiêu chí trong protocol v1.0. APS/RAPS giữ theo ngoại lệ công trình nền tảng; các baseline phương pháp không bị loại chỉ vì ngoài y tế. Bài về shift giữ để đối chiếu giả định guarantee. Sàng lọc ở mức title/abstract nên chưa xác nhận mọi công thức/điều kiện lý thuyết. Ngày đọc là ngày trợ lý truy cập nguồn; mốc tuyển công trình vẫn 09/09/2026.

## 5. Kết quả âm / điều không như mong đợi

**WP2-019 = uncertain.** Bài dùng phân phối nhãn người gán làm tác vụ phụ trong NLP. Có giá trị nền về disagreement, nhưng abstract chưa xác lập liên hệ trực tiếp với CP/CRC, hierarchy hoặc medical theo tiêu chí giữ. Chờ chốt vai trò tài liệu nền hay ma trận chính; không ép `include` để đủ số lượng. [Nguồn: Fornaciari et al., abstract](https://aclanthology.org/2021.naacl-main.204/).

Một số năm trong phiếu là năm preprint đầu, trong khi URL hiện trả bản sửa sau đó. Giữ thư mục gốc và ghi version đã đọc vào notes khi cần. Chưa coi mức bao phủ nguồn là đủ cho systematic review. Thư viện bảng tính lần đầu không được tìm thấy vì thiếu junction trong thư mục tạm; tạo lại liên kết đến runtime được cung cấp rồi xuất và kiểm tra thành công.

## 6. Đề xuất việc tiếp theo

Bá Thành điền phiếu riêng trước khi xem kết quả này. Sau đó ghép quyết định theo `record_id`, giữ cả hai quyết định gốc và ghi lý do giải quyết. Trước khi báo cáo hai người đọc độc lập, cần phản ánh đúng việc lượt này do trợ lý hỗ trợ theo ủy quyền. Không tự commit/push.
