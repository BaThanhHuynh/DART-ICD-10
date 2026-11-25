# Tuần 08 · Nhật ký gửi và kiểm sản phẩm · 25/11/2026

Nguồn phân công là [hướng dẫn 18/11 v1.2](../../BaThanh/file_nop/20261118_NHAN_XET_TRI_TAM_v1.2.md) và phiếu tuần 08 ngày 25/11.

| Việc | Sản phẩm và cách kiểm | Trạng thái |
|---|---|---|
| 0 | Soạn nội dung báo ba việc quá hạn và Q1–Q7 ở dưới | PENDING Tâm gửi thẳng Bá Thành |
| 1 | [9 abstract](../du_lieu/20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv), đúng 9 ID và 5 cột quy định; title khớp registry; abstract trích từ nguồn HTML/metadata, chỉ chuẩn hóa khoảng trắng | PASS kiểm dữ liệu; chờ rà |
| 2 | Q1–Q5 đang chờ theo xác nhận Tâm ngày 25/11 | PENDING baseline v1.7 |
| 3 | CHANGELOG mục 16/11, đủ 4 phần; đối chiếu DEV-052–054; kiểm diff chỉ thêm dòng | PASS kiểm nội dung; chờ commit và rà |
| 4 | Guideline v2.2 rà FAIL ngày 25/11; Q6–Q7 chưa có trả lời theo Tâm | PENDING mở B1 |
| 5 | [PRISMA v1.0](20261125_WP2_PRISMA_v1.0.md), kèm lệnh và đầu ra tính từ registry | PASS số registry; PENDING dữ liệu bước sau và rà |
| 6 | Khung báo cáo trong outputs/week08-20261125, ba dòng đầu chờ Tâm viết | PENDING phát hành |

Registry v2.2 có SHA-256 6916916c7ba221fa4e81b19f1a00ca08a44024d060fb10caf3ffc056ff165adf khi bắt đầu và sau khi tạo sản phẩm.

Abstract WP2-012 lấy từ metadata do nhà xuất bản cung cấp cho Crossref (DOI 10.1609/aaai.v39i16.33853), do trang AAAI báo Access Denied. Các abstract còn lại lấy từ arXiv, NeurIPS, JMLR, trang tác giả MIT và ACL. URL từng nguồn nằm trong CSV. Những từ chỉ đóng góp của tác giả trong abstract là nguyên văn nguồn.

Kiểm cuối ngày 25/11 tại main 07de449 và các thay đổi chưa commit: 9 abstract đúng mẫu; 22 dòng CHANGELOG thêm, 0 dòng xóa; lệnh nhúng PRISMA chạy lại khớp đầu ra; liên kết tệp tồn tại. unittest discover -s tests chạy 267 test, OK (skipped=1), 44.422 giây.

## Nội dung để Tâm gửi trực tiếp Bá Thành

Anh Thành ơi, hôm nay 25/11 em đang xử lý ba việc quá hạn. Việc 1 đã bổ sung đủ 9 abstract ở tệp riêng và kiểm hash registry khớp DEV-053. Việc 3 đã thêm mục CHANGELOG 16/11 theo DEV-052–054. Việc 2 đang chờ anh chốt Q1–Q5 trong phiếu tuần 08 để chạy đúng fingerprint, phạm vi phương pháp/commit, môi trường, chỗ ghi kết quả và hạn mới. Em đã chuẩn bị PRISMA phần nhận diện; các bước đọc kép đang chờ B1.

Nhờ anh trả lời giúp Q1–Q5, Q6 về ba nhãn/mã U và Q7 về người chọn 20 bài mới. Anh cũng xác nhận giúp thư viện UTH đã phản hồi ACM sau hạn 23/11 chưa. Hiện em chưa nhận được thông tin này. Em sẽ gửi đường dẫn commit sau khi đẩy từng việc lên.

## Nhật ký thực gửi

| Người nhận | Ngày | Kênh | Tệp thực gửi | Xác nhận nhận |
|---|---|---|---|---|
| Bá Thành | Chờ Tâm báo | Chưa xác nhận | Chưa xác nhận | Chưa xác nhận |

AI hỗ trợ — Codex trong phiên ngày 25/11/2026, trích xuất nguồn, tính số, soạn văn bản và kiểm tệp. Mã phiên bản mô hình cụ thể chưa xác minh trong phiên; phần xác nhận người đọc và quyết định điều phối chờ đúng người.

Đã chuẩn bị tài liệu và tin gửi · kiểm dữ liệu, đường dẫn và đối chiếu lời Tâm · PASS chuẩn bị; PENDING gửi thực tế, ba dòng báo cáo và biên nhận.
