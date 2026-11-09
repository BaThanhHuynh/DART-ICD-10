# WP2 — tìm kiếm IEEE/ACM, 09/11/2026 (7.5)

IEEE: đã chạy Q01–Q15 bằng Command Search, Document Title OR Abstract cho từng cụm. ACM: PENDING quyền Advanced Search; chưa gửi truy vấn. Không suy ra tình trạng thuê bao của UTH.

Trong SEARCH_LOG, hits_before_cutoff là số giao diện trả về **trước khi áp bộ lọc ngày**. Không áp giới hạn ngày trong UI; dùng ngày xuất bản đến hết 09/09/2026 khi nhập registry. Tìm hồi cứu tháng 11 không chứng minh bài đã được lập chỉ mục tại ngày cutoff. Giữ kết quả máy tìm kiếm, không tự loại vì nội dung. Không dùng kết quả để đưa ra quyết định sàng lọc.

62 lượt (8 RIS kèm metadata/abstract nếu có; 7 truy vấn hiển thị không có kết quả). Q07 xuất lần đầu dạng plain text rồi chạy lại để lấy RIS; giữ hai bản, chỉ đếm RIS. 59 DOI duy nhất: 52 đủ điều kiện ngày, 6 sau hạn, 1 chờ ngày. 3/52 trùng DOI với mã cũ; 49 mã mới WP2-671–719. Các nghi trùng theo tiêu đề giữ riêng, chờ kiểm tay. Giữ nguyên nội dung 670 dòng cũ; nguồn IEEE bổ sung cho mã cũ tra trong DEDUP_LOG và date_and_identity_check.

Nguồn ngày: RIS PY cho các năm trước 2026; dữ liệu Crossref theo đúng 28 DOI (không tìm công trình mới); trường IEEE Date of Publication cho 13 ngày Crossref thiếu chi tiết. DOI 10.1109/ICACT70625.2026.11748740: Crossref 2026-09, ngày IEEE thêm vào thư viện 03/11 không phải ngày xuất bản. Chờ xác minh, không tự nhập hoặc chốt loại.

ACM DL hiển thị Basic Edition và Advanced Search (Premium feature); không thay bằng tìm Anywhere. 15 dòng ACM là kế hoạch chưa chạy, không có số hit. Scopus/WoS: not searched / access limitation. Chưa có PRISMA_FINAL. Khi có quyền ACM: chạy Q01–Q15 từ SEARCH_LOG, giữ khái niệm và trường Title/Abstract; ghi cú pháp thực, phạm vi collection, bộ lọc ngày và giới hạn wildcard, lưu tệp xuất gốc. Phát hành registry/log phiên bản kế tiếp, không ghi đè.

Một dòng nộp: Xuất IEEE và nối registry · kiểm 62 bản ghi RIS/59 DOI, SHA-256 từng bản xuất và 670 dòng cũ · PASS kiểm cấu trúc IEEE; PENDING ACM, một ngày xuất bản, kiểm tay nghi trùng và duyệt độc lập.
