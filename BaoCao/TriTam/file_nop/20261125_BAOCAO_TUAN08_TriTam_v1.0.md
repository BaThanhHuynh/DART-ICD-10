- **Đã làm:** Bổ sung abstract nguyên văn và nguồn cho đủ 9 bài legacy_seed. Thêm mục CHANGELOG ngày 16/11 theo DEV-052, 053, 054. Lập PRISMA phần nhận diện, kèm lệnh kiểm số. Các bước sàng lọc đang chờ đọc kép. Chuẩn bị nhật ký gửi, tin nhắn cho anh Thành và bản nháp báo cáo tuần. Kiểm hash registry khớp bản khóa; 267 test báo OK, 1 test được bỏ qua.
- **Chưa xong:** Baseline v1.7 chờ anh Thành trả lời Q1–Q5. Tập huấn B1 chờ hướng dẫn được rà PASS và trả lời Q6–Q7. ACM còn chờ thông tin phản hồi thư viện từ anh Thành. Báo cáo tuần chờ ba dòng của Tâm. Commit/push và lần gửi tài liệu tuần này chưa được xác nhận.
- **Cần hỗ trợ:** Anh Thành trả lời Q1–Q7, xác nhận tình trạng ACM và rà các sản phẩm. Anh Hiền rà lại hình thức hướng dẫn sau khi anh Thành sửa.

# Báo cáo tuần 08 · Trí Tâm · 25/11/2026

Cập nhật sau ba đoạn Tâm gửi ngày 25/11 — đã nhận phần mở đầu và hoàn tất bản báo cáo này để Tâm kiểm, commit. Các gói việc 1, 3, 5 và nhật ký đã có trên GitHub main tại 686dc6272d95801ca5a3ef8f4bc6ee0a2410610a, kiểm trực tiếp bằng git ls-remote origin refs/heads/main. Ngày/kênh gửi trực tiếp Bá Thành và xác nhận nhận vẫn chờ Tâm báo.

## 1. Đã làm

| Việc | Sản phẩm / căn cứ | Đã làm · kiểm bằng cách nào · trạng thái |
|---|---|---|
| 0 | [Nhật ký tuần 08](20261125_NHAT_KY_GUI_TUAN08_v1.0.md), commit 686dc62 | Soạn tin báo vướng · đối chiếu phiếu tuần 08 và xác nhận Tâm · PENDING gửi trực tiếp và biên nhận |
| 1 | [9 abstract bổ sung](../du_lieu/20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv), commit c5a07de | Trích nguyên văn từ nguồn · kiểm 9 ID, 5 cột, title, URL và hash registry · PASS kỹ thuật; chờ rà |
| 2 | [Hướng dẫn của Bá Thành](../../BaThanh/file_nop/20261118_NHAN_XET_TRI_TAM_v1.2.md), phiếu tuần 08 | Đối chiếu yêu cầu baseline · Tâm xác nhận chưa có Q1–Q5 · PENDING câu trả lời trước lượt chạy |
| 3 | [CHANGELOG mục 16/11](../../../CHANGELOG.md), commit 720ea4f | Thêm bốn phần · đối chiếu DEV-052–054 và diff 22 dòng thêm, 0 dòng xóa · PASS kỹ thuật; chờ rà |
| 4 | [Guideline v2.2](20261116_WP2_SCREENING_GUIDELINE_v2.2.md) | Kiểm kết quả Hiền rà 25/11 · FAIL hình thức; PENDING sửa và Q6–Q7 trước B1 |
| 5 | [PRISMA v1.0](20261125_WP2_PRISMA_v1.0.md), commit c5c7cef | Lập phần nhận diện · chạy lại lệnh nhúng và so đầu ra · PASS số registry; PENDING lượt đọc kép và rà |
| 6 | Báo cáo này | Nhận nội dung Tâm gửi, tổng hợp trạng thái · kiểm commit và liên kết dẫn chứng · PASS chuẩn bị; chờ Tâm commit/gửi |

## 2. Cách kiểm chứng

Registry v2.2 có SHA-256 6916916c7ba221fa4e81b19f1a00ca08a44024d060fb10caf3ffc056ff165adf, khớp DEV-053.
Tệp abstract có đúng WP2-006, 007, 008, 009, 012, 016, 017, 018, 019; title lấy từ registry; mỗi dòng có nguồn và ngày lấy 2026-11-25.

CHANGELOG được kiểm diff chỉ thêm dòng. PRISMA kèm lệnh Python qua PowerShell; lệnh chạy lại trả kết quả khớp khối JSON đã ghi. Các đường dẫn sản phẩm đã kiểm tồn tại.

Lần kiểm thử của phiên chuẩn bị ngày 25/11, trên main 07de449 cùng các tệp mới sau đó được commit thành bốn commit ở trên:

```text
Ran 267 tests in 44.422s
OK (skipped=1)
```

Các test áp dụng cho mã repo; kiểm riêng CSV, hash và số PRISMA là bằng chứng cho tài liệu tuần này.

## 3. Chưa làm được và nhật ký gửi

Baseline v1.7 chờ Q1–Q5 về fingerprint, phạm vi phương pháp/commit, môi trường, thư mục kết quả và hạn mới.
B1 chờ guideline được rà PASS và Q6–Q7 về nhãn/mã U và người chọn bài mới.
Tâm báo ngày 25/11 chưa nhận thông tin phản hồi thư viện UTH từ Bá Thành về ACM.
Các số sàng lọc tiêu đề/abstract, toàn văn và tổng hợp của lượt mới đều PENDING đọc kép.

| Người nhận | Ngày gửi thực tế | Kênh | Tệp thực gửi | Xác nhận nhận |
|---|---|---|---|---|
| Bá Thành | Chờ Tâm báo | Chưa xác nhận | Chưa xác nhận | Chưa xác nhận |

Nhật ký v1.0 phản ánh lúc chuẩn bị trước commit. Trạng thái bốn commit được cập nhật ở đầu báo cáo này.

## 4. Giả định và cách tính

Dùng registry v2.2 đã khóa; một nhóm duplicate_group tương ứng một công trình theo kết quả kiểm tay BS3.
Tổng theo source_database là các lượt nguồn đã vào registry, còn số xuất thô trước registry chờ đối soát riêng.
Tệp bổ sung abstract chỉ chuẩn hóa khoảng trắng của văn bản trích từ nguồn. WP2-012 dùng metadata Crossref do nhà xuất bản cung cấp theo DOI 10.1609/aaai.v39i16.33853.

## 5. Kết quả âm và giới hạn

Trang AAAI chặn truy cập; lấy được abstract WP2-012 qua Crossref.
Registry có 726 mã nhưng còn 12 mã thừa giữa các nhóm, tương ứng 714 công trình; 719 mã eligible tương ứng 707 công trình.
Sáu bản IEEE sau cutoff và một bản thiếu ngày giữ false theo DEV-053. Chín legacy_seed được ghi trong nguồn khác.
ACM chưa có lượt truy vấn thực chạy; Scopus/WoS ghi hạn chế truy cập. B1 và số liệu sàng lọc của lượt mới còn chờ.

## 6. Đề xuất tiếp theo và AI hỗ trợ

Tâm gửi thẳng Bá Thành tình trạng các việc và đường dẫn commit, ghi lại ngày/kênh cùng xác nhận.
Khi có câu trả lời và đủ điều kiện, triển khai baseline v1.7 và B1. Hiền rà lại hình thức sau khi Thành sửa guideline.

AI hỗ trợ — Codex, phiên ngày 25/11/2026; mã phiên bản mô hình cụ thể chưa xác minh. Codex trích xuất abstract, tính số, soạn bản nháp và kiểm tài liệu. Ba đoạn đầu là nội dung Tâm gửi lại từ bản tóm tắt Codex trong chat; chỉ chuẩn hóa bố cục để trình bày. Các xác nhận ngày gửi và quyết định điều phối chờ đúng người.

Đã tổng hợp báo cáo tuần 08 · đối chiếu main 686dc62, kiểm liên kết, hash và bằng chứng từng việc · PASS chuẩn bị; PENDING nghiệm thu và gửi.
