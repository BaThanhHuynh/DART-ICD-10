# DEV-018 — Bản vá sau chữ ký 26/09

Chuẩn bị ngày 29/09/2026. Ghi chú kỹ thuật do AI soạn, không thay báo cáo tuần của Trí Tâm.

## Căn cứ và phạm vi

Biên bản Bá Thành `20260926_BIEN_BAN_QUYET_DINH_v1.4.md`, quyết định 1, đã ký ứng viên DEV-018 và cho áp dụng. Nhánh `tritam/week03-dev018-fix` nối từ commit test `e870a5e`; PR phần này đặt base là `tritam/week03-dev018-tests` khi PR test chưa được gộp, sau đó chuyển base sang main. Không tự merge.

- RNG dùng [method.seed, dataset_seed, stream], giữ U chung APS/RAPS và stream calibration/test riêng.
- dataset_seed của build_case_sequences là đối số bắt buộc; cả bốn nơi gọi truyền seed.
- run_metadata ghi PYTHONHASHSEED (null nếu không đặt), u_scheme=method_dataset_split_v1.
- u_scheme là nhãn provenance, chưa phải tùy chọn chạy cơ chế U cũ; tái lập lịch sử dùng revision cũ.
- Bỏ expectedFailure của test 1–3; bổ sung kiểm quên dataset_seed và kiểm metadata qua runner thật.
- Không đổi generator, gamma, governance hoặc raw of-record.

## Kiểm chứng

Trên Python 3.13.0 / NumPy 2.5.3 / PYTHONHASHSEED=0, suite checkout đạt 243 tests, OK.
Bản export từ HEAD cộng bốn tệp sửa được kiểm riêng. Lần đầu test manifest lỗi vì kế thừa ignore của repo cha; đã khởi tạo Git riêng trong thư mục kiểm, không sửa test/manifest. Kết quả lần sau ghi tại `../du_lieu/20260929_DEV018_FIX_CLEAN_SUITE_v0.2.txt`; log thất bại trước đó giữ riêng để truy vết.

## Còn làm

- Chưa kiểm môi trường nhóm Python 3.10.6 / NumPy 2.2.6; không tuyên bố đã đạt môi trường đó.
- Chưa chạy lưới APS/RAPS bổ sung. Chạy sau commit để provenance có revision rõ, vào thư mục mới, đặt PYTHONHASHSEED=0 và gắn nhãn supplementary.
- Chưa commit/push/PR phần này; chưa có biên nhận gửi. Trí Tâm tự commit/push.
- PR ảnh hưởng simulation.py, run_v2.py, hai tệp test và hồ sơ DEV018 ngày29/09; Bá Thành rà manifest khi tích hợp, không tự sinh lại.
