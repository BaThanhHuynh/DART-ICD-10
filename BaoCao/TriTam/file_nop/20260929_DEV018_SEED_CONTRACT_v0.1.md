# DEV-018 — Bổ sung theo biên bản v1.5 QĐ1–2

Ngày 29/09/2026. Ghi chú kỹ thuật AI; không phải báo cáo tuần do Trí Tâm viết.

## Căn cứ

`BaoCao/BaThanh/file_nop/20260929_BIEN_BAN_QUYET_DINH_v1.5.md` yêu cầu dataset_seed bắt buộc ở cả build_case_sequences, run_method_on_cases và calibrate_case_sequences. Runtime chuẩn là Python 3.13 / NumPy 2.5.3 / PYTHONHASHSEED=0. Kết quả Python3.10/NumPy2.2.6 ở gói trước là kiểm tương thích, không phải chuẩn bit-identical.

## Thay đổi

Nhánh tritam/week03-dev018-seed-contract nối từ 1473381. Bản vá trước đã xử lý build_case_sequences; lần này bỏ mặc định ở hai hàm còn lại. Các test cũ truyền seed=0 tường minh để giữ đúng giá trị trước đây, không đổi các giá trị mong đợi. Thêm test thiếu seed ở cả hai tầng trên phải báo TypeError. Hai runner sản xuất đã truyền seed tường minh, không đổi thuật toán sinh dữ liệu hoặc tham số.

## Kiểm chứng

Toàn suite trên Python3.13.0/NumPy2.5.3/hashseed0: **244 tests, OK**, không skip hoặc expected failure. [Log](../du_lieu/20260929_DEV018_SEED_CONTRACT_SUITE_v0.1.txt). git diff --check đạt. Sau kiểm chỉ chỉnh khoảng trắng ở hai lời gọi test.

## Bàn giao

Chưa commit/push hoặc merge. PR này phụ thuộc nhánh validation trước đó; gửi Thành rà. Không sửa governance/MANIFEST và không thay tệp báo cáo có phiên bản cũ. Chưa chạy lưới bổ sung: cần commit bản sửa này trước để metadata trỏ đúng revision được chạy. Lưới dự kiến chỉ APS/RAPS randomized từ 12 config wp3b, seed0–199, cal150/test300, hashseed0, thư mục supplementary mới; không đụng raw cũ.
