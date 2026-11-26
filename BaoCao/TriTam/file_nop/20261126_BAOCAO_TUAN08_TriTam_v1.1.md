- **Đã làm**<br>Bổ sung abstract và nguồn cho đủ 9 bài<br>Thêm mục CHANGELOG ngày 16/11<br>Lập PRISMA phần nhận diện, kèm lệnh kiểm số.<br>Chuẩn bị nhật ký gửi, tin nhắn cho anh Thành và bản nháp báo cáo tuần.<br>Kiểm hash registry khớp bản khóa
- **Chưa xong**<br>Baseline v1.7<br>Tập huấn B1 và trả lời Q6–Q7.<br>ACM còn chờ thông tin phản hồi
- **Cần hỗ trợ**<br>trả lời Q1–Q7, xác nhận tình trạng ACM và rà các sản phẩm.<br>rà lại hình thức hướng dẫn

# Báo cáo tuần 08 · Trí Tâm · v1.1 · 26/11/2026

Bản bổ sung BS3 thay [báo cáo v1.0](20261125_BAOCAO_TUAN08_TriTam_v1.0.md). Ba phần mở đầu chép lời Tâm tự diễn đạt lại ngày 26/11, chỉ định dạng xuống dòng.

Tâm thông báo ngày 26/11 rằng Bá Thành đã ủy quyền công việc cho Minh Hiền; từ nay Tâm gửi và làm việc với Minh Hiền. Câu nhắc tin gửi anh Thành trong phần mở đầu mô tả phần chuẩn bị trước khi đổi đầu mối. Nhật ký và công việc tiếp theo dưới đây áp dụng đầu mối Minh Hiền.

Căn cứ Git lúc soạn là main 0bc40c5, gồm báo cáo v1.0 và bốn commit tuần 08. Các bản bổ sung ngày 26/11 nằm trong lượt thay đổi này. Việc 1 và 3 đã nộp ngày 25/11, trễ 5 ngày so với hạn 20/11; việc 5 nộp ngày 25/11, trước hạn 26/11.

## 1. Đã làm

| Việc | Sản phẩm / căn cứ | Đã làm · kiểm bằng cách nào · trạng thái |
|---|---|---|
| 0 | [Nhật ký tuần 08 v1.1](20261126_NHAT_KY_GUI_TUAN08_v1.1.md) | Soạn tin báo vướng · đối chiếu phiếu tuần 08 và xác nhận Tâm · PENDING gửi Minh Hiền và biên nhận |
| 1 | [9 abstract bổ sung](../du_lieu/20261125_WP2_LEGACY_SEED_ABSTRACT_v1.0.csv), commit c5a07de | Trích nguyên văn từ nguồn · kiểm 9 ID, 5 cột, title, URL và hash registry · PASS kỹ thuật; chờ rà |
| 2 | [Hướng dẫn của Bá Thành](../../BaThanh/file_nop/20261118_NHAN_XET_TRI_TAM_v1.2.md), phiếu tuần 08 | Đối chiếu yêu cầu baseline · Tâm xác nhận chưa có Q1–Q5 · PENDING câu trả lời trước lượt chạy |
| 3 | [CHANGELOG mục 16/11](../../../CHANGELOG.md), commit 720ea4f | Thêm bốn phần · đối chiếu DEV-052–054 và diff 22 dòng thêm, 0 dòng xóa · PASS kỹ thuật; chờ rà |
| 4 | [Guideline v2.2](20261116_WP2_SCREENING_GUIDELINE_v2.2.md) | Kiểm kết quả Hiền rà 25/11 · FAIL hình thức; PENDING sửa và Q6–Q7 trước B1 |
| 5 | [PRISMA v1.0](20261125_WP2_PRISMA_v1.0.md), commit c5c7cef | Lập phần nhận diện · chạy lại lệnh nhúng và so đầu ra · PASS số registry; PENDING lượt đọc kép và rà |
| 6 / BS3 | Báo cáo này | Chép ba phần Tâm tự diễn đạt và cập nhật đầu mối · đối chiếu tin nhắn, Git và nhật ký · PASS chuẩn bị; chờ gửi và rà |
| BS1 | [Nhật ký v1.1](20261126_NHAT_KY_GUI_TUAN08_v1.1.md) | Ghi Minh Hiền là người nhận theo thông tin ủy quyền Tâm cung cấp, trễ hạn việc 1/3 và ba commit · đối chiếu chat và Git · PENDING ngày gửi thực tế, nội dung đã gửi và biên nhận |
| BS2 | [PRISMA v1.1](20261126_WP2_PRISMA_v1.1.md) | Tách luồng cơ sở dữ liệu và nguồn khác · chạy 23 số trực tiếp, so đầu ra và kiểm nguồn nhóm trùng/false · PASS kiểm kỹ thuật; chờ rà |

## 2. Cách kiểm chứng

Registry v2.2 có SHA-256 6916916c7ba221fa4e81b19f1a00ca08a44024d060fb10caf3ffc056ff165adf, khớp DEV-053.
Tệp abstract có đúng WP2-006, 007, 008, 009, 012, 016, 017, 018, 019; title lấy từ registry; mỗi dòng có nguồn và ngày lấy 2026-11-25.

CHANGELOG được kiểm diff chỉ thêm dòng. Bản bổ sung PRISMA v1.1 tính trực tiếp 730 → 717 → 705 → 698 cho cơ sở dữ liệu, 9 → 9 cho nguồn khác; hai luồng gặp nhau ở bước sàng lọc. Lệnh kiểm xác nhận 12 mã thừa đều là IEEE trùng arXiv, 7 mã false đều là IEEE (6 sau mốc, 1 thiếu ngày). PRISMA kèm lệnh Python qua PowerShell; lệnh chạy lại trả kết quả khớp khối JSON đã ghi. Các đường dẫn sản phẩm đã kiểm tồn tại.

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
| Minh Hiền, theo thông tin ủy quyền Tâm cung cấp ngày 26/11 | Chờ Tâm báo | Chưa xác nhận | Chưa xác nhận | Chưa xác nhận |

Nhật ký v1.1 ghi đầu mối mới và trạng thái gửi cùng căn cứ là lời Tâm ngày 26/11.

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

Tâm gửi Minh Hiền tình trạng các việc và đường dẫn commit, ghi lại ngày/kênh cùng xác nhận.
Khi có câu trả lời và đủ điều kiện, triển khai baseline v1.7 và B1. Minh Hiền là đầu mối xử lý các câu hỏi và việc rà lại hướng dẫn theo thông tin ủy quyền Tâm cung cấp.

AI hỗ trợ — Codex, các phiên ngày 25–26/11/2026; mã phiên bản mô hình cụ thể chưa xác minh. Codex trích xuất abstract, tính số, soạn phần thân và kiểm tài liệu. Tâm đã xem bản tóm tắt gợi ý trước đó và tự diễn đạt lại ba phần mở đầu ngày 26/11; Codex chép nguyên văn lời mới, chỉ định dạng. Các xác nhận ngày gửi và quyết định điều phối chờ người phụ trách.

Đã tổng hợp báo cáo tuần 08 · đối chiếu main 0bc40c5 cùng các bản bổ sung ngày 26/11, kiểm liên kết, hash và bằng chứng từng việc · PASS chuẩn bị; PENDING nghiệm thu và gửi.
