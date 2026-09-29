# DEV-018 — Kiểm trên runtime nhóm

Ngày kiểm: 29/09/2026. Ghi chú kỹ thuật do AI soạn; không thay báo cáo tuần của Trí Tâm.

- Python 3.10.6, NumPy 2.2.6, PYTHONHASHSEED=0; môi trường riêng, không thay venv dự án.
- Commit test e870a5e: **242 test OK**, 3 expected failures chờ DEV-018, 1 skip fixture khác runtime.
- Commit bản vá 748ad23: **243 test OK**, 1 skip fixture khác runtime, không có expected failure.
- Hai lần chạy đều dùng git archive của commit tương ứng và Git riêng trong thư mục kiểm, không lấy tệp chưa commit. Test 5 trong cùng tiến trình chạy và đạt ở cả hai.
- Fixture lịch sử Python3.13/NumPy2.5.3 không đổi; skip chỉ áp phần fixture, không bỏ kiểm họ tất định.

[Biên nhận gồm revision và hash log](../du_lieu/20260929_DEV018_RUNTIME310_VERIFICATION_v0.1.json).
[Log commit test](../du_lieu/20260929_DEV018_TESTS_RUNTIME310_SUITE_v0.1.txt).
[Log commit bản vá](../du_lieu/20260929_DEV018_RUNTIME310_SUITE_v0.1.txt).

Bổ sung bằng chứng cho hai PR đã chuẩn bị; không sửa các báo cáo phiên bản cũ. Kết quả này giải quyết phần còn thiếu về runtime ở các gói trước. Chưa có bằng chứng người nhận đã nhận PR, chưa merge. Chưa chạy lưới APS/RAPS bổ sung; không coi suite đạt là nghiệm thu hiệu năng.
