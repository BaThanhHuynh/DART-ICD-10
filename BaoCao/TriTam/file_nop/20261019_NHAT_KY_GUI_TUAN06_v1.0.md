# Nhật ký gửi và lưu trữ tuần 06 — việc 6.1

Ngày lập: 19/10/2026. Trí Tâm; AI hỗ trợ đối chiếu hồ sơ, kiểm bản sao, dọn nhánh và soạn nhật ký. Nguồn Git được kiểm tại main `7b82d311ae135842cb8659b3965634c85012c81f`.

## 1. Đã làm

| Hồ sơ / sự kiện | Ngày và kênh gửi thực tế | Xác nhận nhận / trạng thái |
|---|---|---|
| Ghi chú áp DEV-018 | Trí Tâm không nhớ ngày/kênh gửi trực tiếp; nhớ đã commit | Đóng mục chờ xác nhận: biên bản 12/10 v1.6 QĐ2 dẫn ghi chú và nghiệm thu bản áp; QĐ3 nghiệm thu kết quả bổ sung |
| Đính chính “17/20 đồng thuận độc lập” | Trí Tâm không nhớ ngày/kênh gửi trực tiếp | Đóng mục chờ xác nhận: biên bản 16/10 v1.7 QĐ2 xác nhận đã nhận đính chính |
| WP3B v1.4, commit 9aeb637 | Ngày/kênh gửi trực tiếp chưa xác định | Biên bản 16/10 v1.7 QĐ2 xác nhận đã nhận; QĐ1 đã áp lời văn vào tài liệu nhóm. R4/R5 còn xử lý tại việc 6.4b |
| Phiếu title/abstract 30 v0.2 gửi Hiền lần đầu | Không nhớ ngày/kênh gửi ban đầu; không suy từ ngày commit | Theo phiếu tuần 05 và tuần 06, Hiền xác nhận nhận ngày 13/10/2026 |
| Phiếu kết quả 30 bài của Hiền gửi Tâm | Tối 13/10/2026 qua Zalo | Trí Tâm xác nhận ngày 14/10. Đây là chiều nhận kết quả, không phải ngày gửi phiếu ban đầu |
| Bản sao lưu tuần 03 | Đã vào main qua commit 94bd332 | Phiếu tuần 06 ghi Hiền kiểm ngày 17/10: 12/12 tệp khớp byte, bundle hợp lệ, chín tip khớp; cho xóa chín nhánh tuần 03 và sáu nhánh tuần 04 |

Nguồn: [biên bản v1.6](../../BaThanh/file_nop/20261012_BIEN_BAN_QUYET_DINH_v1.6.md), [biên bản v1.7](../../BaThanh/file_nop/20261016_BIEN_BAN_QUYET_DINH_v1.7.md), phiếu `PhieuGopY_20261017_TriTam_Tuan06.docx` do Trí Tâm cung cấp và [nhật ký tuần 05](20261014_NHAT_KY_GUI_TUAN05_v1.0.md). Xác nhận của Hiền ngày 17/10 được dẫn từ phiếu giao việc, không giả lập tin nhắn riêng.

Đã thêm ghi chú có ngày ở cuối README bản sao lưu và PROVENANCE_CHECK v1.0, giữ nguyên toàn bộ nội dung lịch sử trước ghi chú.

## 2. Cách kiểm chứng

Ngày 19/10 đã fetch origin trước thao tác. Main và origin/main cùng commit nêu trên. Kiểm lại 12 tệp sao lưu: SHA-256 byte nguyên bản và Git blob đều khớp bảng README. `git bundle verify` trả exit 0; SHA-256 bundle là `155f611babef4444c7c3ba4ba0e8266700508e8fd1b532985915ecf363660d39`.

Chín tip tuần 03 khớp README. Tám tip đã là tổ tiên main; riêng week03-report được bảo toàn bằng bundle tăng thêm (hai commit 965596d, 738f675), với commit nền 1993230 đã nằm trong main. Sáu tip tuần 04 đều là tổ tiên main.

Đã xóa nguyên tử đúng 15 nhánh remote dưới đây bằng `git push --atomic origin --delete ...`, exit 0. Sau đó `git ls-remote --heads origin` và `git branch -r` không còn nhánh tritam/*. Không xóa nhánh local hoặc worktree phụ; không xóa tệp sao lưu. Không commit hoặc đẩy commit sản phẩm thay Trí Tâm.

| Nhánh đã xóa trên origin | Tip trước xóa | Tổ tiên main |
|---|---|---|
| tritam/week03-dev018-fix | 748ad23a5820e611d4e09992520ef0ce3845b871 | Có |
| tritam/week03-dev018-rerun | 346085c5ae01dc52af72ef2852cebe530ea49f9b | Có |
| tritam/week03-dev018-seed-contract | e08bdbe06c5ed491e66f5a14e2f8cc615412444b | Có |
| tritam/week03-dev018-tests | e870a5eec6b6cddf7ab09b2c2012e1eebde37c3c | Có |
| tritam/week03-dev018-validation | 1473381095e4fc665c6ffaa71d58153a12f920db | Có |
| tritam/week03-report | 738f67554880abdf77536a49f78c5bcae7b92047 | Không; đã giữ trong bundle |
| tritam/week03-restore-records | 96e5ecbf17a6d94938d1aa77536122aa8065a9d6 | Có |
| tritam/week03-wp2-fulltext | 1993230b694a538870562cdd0bd83b0fadb86134 | Có |
| tritam/week03-wp2-provenance | 31a39d8013e5127221b8e8895ca320e99d3ff2a8 | Có |
| tritam/week04-close-week03 | 4b793132e5098adf36727ab605e45adfffcdb843 | Có |
| tritam/week04-dev018-application | 3000303181f56a49c5d118b5c0d0a69e3200e76a | Có |
| tritam/week04-dev018-lf-receipt | 7651a26ab8dc264a1f58c0b0d8bb244f7960ebde | Có |
| tritam/week04-wp2-matrix | 8d07a10bb26cf2f168aa228dba6a56f4d7deb503 | Có |
| tritam/week04-wp2-provenance | 4baf3206dfeed6ea5be037adf26d2f53c3efb543 | Có |
| tritam/week04-wp3b-impact | 9ba415b78e58405e38c16e94aee08c8545386d46 | Có |

Remote sau kiểm còn main, MinhHien, VanHoang và wp1-wp3-baseline-and-lock. Main vẫn là 7b82d311ae135842cb8659b3965634c85012c81f.

## 3. Chưa làm được

Không khôi phục được ngày/kênh gửi lịch sử mà Trí Tâm không nhớ; ghi thiếu đúng thực tế, không cần bịa ngày để đóng mục xác nhận. Ba bất đồng 610/141/589 chưa có kết quả trao đổi trực tiếp, thuộc việc 6.2. Nhật ký này không chứng nhận hoàn thành cả tuần 06.

## 4. Giả định đã dùng

Xác nhận bằng văn bản của nhóm đủ đóng mục chờ nhận dù ngày gửi trực tiếp chưa biết. Ngày biên bản là ngày xác nhận trong hồ sơ, không mặc định là ngày gửi. Phê duyệt dọn nhánh theo phiếu tuần 06 chỉ áp dụng 15 nhánh đã liệt kê.

## 5. Kết quả âm / điều không như mong đợi

Lần fetch trong sandbox gặp lỗi getaddrinfo; lần chạy có quyền mạng hoàn tất thành công. Nội dung cũ trong README và PROVENANCE_CHECK đã lỗi thời về trạng thái nhưng được giữ làm lịch sử; ghi chú mới chỉ nối thêm. Không suy xác nhận nhận WP3B v1.4 thành hoàn tất sửa R4/R5.

## 6. Việc tiếp theo

Trí Tâm kiểm và commit ba tệp của việc 6.1. Tiếp theo xử lý hồ sơ kappa 6.3 trong khi Trí Tâm trao đổi trực tiếp ba bất đồng với Hiền ở 6.2. Không thay phản hồi gốc bằng kết quả hòa giải.
