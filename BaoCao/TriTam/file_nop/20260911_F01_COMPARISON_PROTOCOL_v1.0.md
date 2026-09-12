# F-01 — Đối chiếu tái lập và quy tắc đề nghị dùng chung

Ngày: 11/09/2026. Người thực hiện: Trí Tâm, có AI hỗ trợ. Trạng thái: đề nghị Minh Hiền xác nhận; chưa ghi là hai bên đã thống nhất.

## 1. Đã làm

Chạy lại `decision_report.py` trên đúng 12 khối raw of-record, xuất riêng vào `results/scratch/wp3b_f01_20260911/`. Giữ nguyên mã phân tích và artifact đã khoá. Kiểm bằng `BaoCao/TriTam/du_lieu/20260911_F01_verify_v1.0.py`; bằng chứng đầy đủ, commit, phiên bản Python và hash đầu vào tại `20260911_F01_VERIFICATION_v1.0.json` trong cùng thư mục.

Đề nghị dùng ba phép kiểm có tên riêng, không gộp thành một chữ “khớp”:

1. **Byte nguyên bản:** SHA-256 trực tiếp; áp dụng cho tính toàn vẹn artifact bất biến.
2. **Byte sau chuẩn hoá LF:** chỉ thay CRLF bằng LF; không xoá khoảng trắng, BOM, không sắp xếp dòng hay làm tròn số. Áp dụng cho so định dạng xuất đa nền tảng.
3. **Nội dung CSV theo khoá:** kiểm schema, khoá duy nhất, đủ tập khoá; so từng chuỗi trường chính xác. Khoá bảng quyết định là `(hierarchy, scenario)`; bảng ghép cặp thêm `(comparison, metric)`. Liệt kê tất cả khác biệt trước khi đánh giá mức ảnh hưởng; không dùng tolerance để giấu lệch.

## 2. Cách kiểm chứng

Trên Python 3.13.0 của Tâm, hai bảng khác byte nguyên bản vì CRLF/LF, nhưng cùng hash sau LF và không có trường nội dung khác. Bảng quyết định có 12 dòng; bảng ghép cặp có 336 dòng. Hash LF lần này trùng hash of-record mà Minh Hiền đã ghi trong log 09/09.

**Không chỉ là quy tắc so:** log Minh Hiền ghi Python 3.10.6; máy Tâm dùng Python 3.13.0. Python đổi thuật toán cộng `float` của `sum` từ 3.12 để tăng độ chính xác ([tài liệu Python, mục sum](https://docs.python.org/3/library/functions.html#sum)). Đây là khác biệt môi trường cần ghi cùng quy tắc LF.

Trên cùng 200 giá trị `set_precision` của `flat_dual`, ô `unbalanced_30/overconfident_shift`:

| Phép cộng | Trung bình | Làm tròn 6 chữ số |
|---|---:|---:|
| `sum` Python 3.13 | 0.4633625 | 0.463363 |
| `math.fsum` | 0.4633625 | 0.463363 |
| Vòng cộng tuần tự `total += value` | 0.46336249999999984 | 0.463362 |

Vòng cộng tuần tự tái hiện đúng số Minh Hiền báo. Hai dòng chịu ảnh hưởng dùng cùng baseline: `hncs_minus_flat/set_precision` và `crsvp_r3_minus_flat/set_precision`. Vì vậy kết quả 0 dòng lệch của Tâm và 2 dòng lệch của Minh Hiền có thể cùng đúng trên hai runtime; không thể kết luận F-01 đã biến mất chỉ từ máy Tâm.

## 3. Chưa làm được

Chưa nhận xác nhận của Minh Hiền về quy tắc chung hoặc bản replay/hash đầu vào hiện tại của Hiền. Chưa chạy chính runtime Python 3.10.6; vòng cộng tuần tự là phép kiểm cơ chế, không phải thay thế một lượt tái lập trên runtime ấy. Không sửa thuật toán cộng hoặc bảng đã khoá trong phiên này.

## 4. Giả định đã dùng

Log Minh Hiền ngày 09/09 phản ánh đúng runtime lượt kiểm của Hiền. Hai bên cần so cùng commit và cùng hash từng raw input; thông tin đó có trong JSON mới của Tâm để đối chiếu.

## 5. Kết quả âm

Byte nguyên bản không khớp trên Windows. Việc chuẩn hoá LF đủ cho lượt Python 3.13 này nhưng không giải quyết khác biệt cộng số giữa runtime. Bằng chứng hiện có không cho phép đóng F-01 như đã tái lập byte trên mọi môi trường.

## 6. Đề xuất việc tiếp theo

Minh Hiền chạy cùng script trên replay của mình, đối chiếu commit, raw hashes và phiên bản Python; xác nhận quy tắc ba tầng ở mục 1. Bá Thành quyết định ghi ngoại lệ tái lập số cho artifact lịch sử hay duyệt thay đổi tổng số ổn định trong một phiên bản mới. Không tự thay artifact of-record để làm hash khớp.
