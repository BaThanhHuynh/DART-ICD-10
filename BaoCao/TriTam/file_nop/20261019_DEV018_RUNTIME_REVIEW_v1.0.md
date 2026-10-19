# DEV-018 — Điều kiện runtime của test_6, việc 6.4

Ngày 19/10/2026. Trí Tâm; AI hỗ trợ sửa và kiểm. Căn cứ phiếu tuần 06 và biên bản 12/10 v1.6 QĐ2.

## 1. Đã làm

Chỉ sửa test_6 trong tests/test_randomized_u.py: so phần major.minor của Python thực tế và Python ghi trong fixture. Python 3.13.0 và 3.13.15 cùng được xem là 3.13. NumPy vẫn phải khớp chính xác 2.5.3 và PYTHONHASHSEED vẫn phải là chuỗi "0". Thông báo bỏ qua nêu rõ major.minor. Không sửa fixture, snapshot, mã sản phẩm hoặc kết quả mô phỏng.

## 2. Cách kiểm chứng

Dữ liệu kiểm: [RUNTIME_CHECK v1.0](../du_lieu/20261019_DEV018_RUNTIME_CHECK_v1.0.json).

- Thực tế Python 3.13.0, NumPy 2.5.3, PYTHONHASHSEED=0: toàn bộ 264 tests, 20.945s, OK, không bỏ qua. Snapshot thật đã chạy.
- Thực tế môi trường Python 3.10, NumPy 2.2.6, hash seed 0: tám test DEV-018, 2.506s, OK, một bỏ qua. Lý do nêu required ('3.13', '2.5.3', '0') và got ('3.10', '2.2.6', '0').
- Bảy ca kiểm điều kiện bằng mock: 3.13.0/3.13.15 được gọi snapshot; 3.12/3.14, sai NumPy, hash seed 1 và hash seed thiếu đều bỏ qua. Các ca mock không phải chạy thật Python 3.13.15 và không chứng minh snapshot trên bản vá đó.
- Fixture khớp HEAD sau chuẩn hóa LF; JSON lưu thêm SHA-256 byte hiện tại.

Lệnh chạy đầy đủ trên môi trường có sẵn:

```powershell
$env:PYTHONHASHSEED = "0"
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

## 3. Chưa làm được

Máy chưa có .venv313 hoặc Python 3.13.15. Đã thử cài riêng qua uv, nhưng công cụ trả "No download found for request: cpython-3.13.15-windows-x86_64-none". Đây là giới hạn nguồn tải của công cụ hiện có, không kết luận phiên bản đó không tồn tại. Còn thiếu lần chạy thực tế đầy đủ trên Python 3.13.15 / NumPy 2.5.3 / hash seed 0 theo phiếu. Việc 6.4 chưa đủ bằng chứng đóng hoàn toàn.

## 4. Giả định đã dùng

Phê duyệt chỉ nới số bản vá Python, không nới NumPy hoặc hash seed. Nếu snapshot lệch trên runtime được phép thì test phải fail, không tái sinh fixture để làm xanh.

## 5. Kết quả âm / giới hạn

Không có runtime 3.13.15 để chứng minh khả năng tái lập trên bản vá đích. Kiểm mock chỉ chứng minh điều kiện cho phép hoặc bỏ qua. Lần dò runtime bằng uv trong sandbox gặp lỗi quyền cache; thử cài với thư mục runtime/cache riêng ngoài sandbox vẫn không tìm thấy bản tải.

## 6. Đề nghị rà và bước tiếp

Trí Tâm commit gói để Thành rà. Thành hoặc máy có .venv313 chạy toàn bộ suite với NumPy 2.5.3 và PYTHONHASHSEED=0, gửi log không skip để bổ sung bằng chứng phiên bản mới. Không ghi Thành đã nhận báo cáo này trước khi có xác nhận.
