# DEV-018 — Gói sửa test tuần 03

Chuẩn bị 29/09/2026 trên nhánh `tritam/week03-dev018-tests`. Đây là ghi chú kỹ thuật do AI soạn, không phải báo cáo tuần của Trí Tâm. Chưa commit, chưa gửi PR, chưa có xác nhận nhận của Bá Thành.

## Thay đổi

- Test 1–3 đánh dấu expectedFailure trong lúc chờ DEV-018. Khi áp bản vá được ký, phải bỏ các decorator này cùng lúc; unexpected success không được coi là suite đạt.
- Test 5 kiểm flat/HNCS/CRSVP trong cùng tiến trình: hai split và hai dataset seed, đối chiếu trực tiếp họ tập với build_family_sequence(u=0), đồng thời so kết quả qua runner.
- Kiểm fixture tách thành test 6, chỉ chạy khi Python, NumPy và PYTHONHASHSEED khớp runtime ghi trong fixture; khác thì skip với lý do rõ. Test 5 vẫn chạy.
- Script sinh fixture: `../du_lieu/20260929_DEV018_generate_fixture_v0.1.py`, yêu cầu hashseed 0 và từ chối ghi đè. Fixture lịch sử không thay đổi.

## Kiểm thực tế

- Python 3.13.0, NumPy 2.5.3, PYTHONHASHSEED=0: toàn suite 242 tests, OK (expected failures=3). Log: [suite](../du_lieu/20260929_DEV018_SUITE_v0.1.txt).
- Hashseed 1: riêng 6 test DEV-018 đạt, 3 expected failures và 1 skip đúng ở fixture; kiểm cùng tiến trình vẫn đạt.
- Snapshot từ script sinh mới khớp snapshot fixture lịch sử.
- git diff --check không báo lỗi.

## Giới hạn và bàn giao

- Đây là kiểm trên checkout hiện tại, chưa phải export sạch và chưa kiểm runtime nhóm Python 3.10.6/NumPy 2.2.6. Máy chỉ tìm thấy Python 3.13.0.
- Chưa thay production U, chưa chạy lưới bổ sung, chưa nghiệm thu mục 3.1.
- Đề nghị Bá Thành chốt runtime cho so bit-identical và rà PR tests riêng.
- Phạm vi PR: tests/test_randomized_u.py và các hồ sơ 20260929_DEV018 liên quan. Không sửa MANIFEST/governance; người phụ trách quyết định các mục bổ sung khi tích hợp.
