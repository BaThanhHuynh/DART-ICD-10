# DEV-018 — Gói chuẩn bị rà độc lập, 22/09/2026

Trạng thái: bản sửa ứng viên trong thư mục thử riêng; chưa áp dụng U vào production,
chưa có chữ ký Bá Thành, chưa chạy lưới bổ sung. Không thay kết quả of-record.

## Nội dung để rà

- Patch: `../du_lieu/20260922_DEV018_CANDIDATE_v0.1.patch`.
- Hash hai tệp trước/sau: `../du_lieu/20260922_DEV018_CANDIDATE_v0.1.json`.
- Năm kiểm thử: `../../../tests/test_randomized_u.py`.
- Mốc tất định trước sửa: `../../../tests/fixtures/dev018_deterministic_baseline.json`.
- Script dựng ứng viên: `../du_lieu/20260922_DEV018_prepare_candidate_v0.1.py`.

RNG ứng viên dùng `[method.seed, dataset_seed, stream]`, calibration=1, test=2;
hai runner truyền dataset seed, APS/RAPS giữ chung U khi cùng method seed.
Không sửa generator hoặc tham số đã khóa. Cache grid nằm trong một task/dataset.

## Bằng chứng thực chạy

Môi trường kiểm mốc tất định: PYTHONHASHSEED=0; xem fixture để biết runtime.

| Lượt | Kết quả | Log trong `../du_lieu/` |
|---|---|---|
| Năm kiểm trên mã U cũ | Kiểm 1–3 đỏ; 4–5 xanh | `20260922_DEV018_TESTS_BEFORE_v0.1.txt` |
| Năm kiểm trên ứng viên | 5/5 xanh | `20260922_DEV018_TESTS_CANDIDATE_v0.1.txt` |
| Toàn bộ suite, lần đầu | 4 lỗi do bản sao thiếu tệp tham chiếu | `20260922_DEV018_FULL_SUITE_CANDIDATE_v0.1.txt` |
| Toàn bộ suite, bổ sung tệp tham chiếu | 212 kiểm, OK | `20260922_DEV018_FULL_SUITE_CANDIDATE_v0.2.txt` |

Script chuẩn bị đã thêm ba tệp tham chiếu còn thiếu; giữ log lỗi lần đầu.
Các kiểm thử mới trong working tree vẫn phát hiện lỗi U cũ: không gọi suite production
là đã xanh. Đây là gói test-first chờ rà, chưa phải bản vá sẵn nghiệm thu.

## Bước tiếp theo

Bá Thành rà độc lập năm kiểm và patch, ghi quyết định thực tế. Sau khi đủ điều kiện
mới áp dụng patch và chạy riêng các biến thể randomized vào thư mục bổ sung mới.
Chưa gửi gói này ra ngoài; chưa ghi ngày nhận hoặc chữ ký thay người rà.
