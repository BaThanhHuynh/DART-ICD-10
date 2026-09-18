# Đề xuất deviation randomized-U

Soạn thực tế 16/09/2026; tên tệp theo mốc 18/09. Người đề xuất: Trí Tâm, AI hỗ trợ. **Chưa vá production code, chưa cập nhật DEVIATION_LOG.**

## Vấn đề

`build_case_sequences` dùng `default_rng([method.seed, stream])`; calibration/test tách stream nhưng vector U được lặp lại ở mọi dataset seed. Phân tích archived raw gắn cờ rủi ro ở các ô ID cho APS/RAPS randomized. Bộ Monte Carlo hiện tại đo biến thiên dataset có điều kiện trên vector U cố định, không trung bình hóa theo U mới mỗi lặp.

Không kết luận mọi phép CP có U cố định đều vô hiệu; vấn đề đang xét là thiết kế Monte Carlo và cách diễn giải các biến thể randomized cụ thể trong repo. A/B là chẩn đoán tại một ô, không phải chứng minh guarantee chung.

## Thay đổi đề xuất sau duyệt

Truyền dataset_seed vào nơi dựng họ tập và rút U bằng:
`default_rng([method.seed, dataset_seed, stream])`, stream calibration=1, test=2.

Giữ method.seed đã định; cùng dataset_seed/stream cho APS và RAPS để giữ common random numbers. Không dùng RNG sinh dữ liệu để rút U, tránh làm đổi calibration/test khi thêm phương pháp. Không đổi alpha, delta, grid, k_reg, lambda hoặc gamma.

## Kiểm chứng đã làm trong script chẩn đoán riêng

`du_lieu/20260918_WP3B_randomized_u_ab_v0.1.py` tạo một dataset calibration/test cho mỗi seed rồi dùng lại cho cả hai nhánh. Nhánh cố định gọi hàm hiện hành; nhánh rút lại dùng constructor chung với U được tạo riêng trong script. Hai phương pháp APS/RAPS, 200 dataset, ô unbalanced_30/id_moderate.

Raw, fingerprint dataset/U, paired MCSE và metadata: `du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/`. Nhánh fixed khớp metric đã lưu. Báo cáo v1.1 trình bày cả thay đổi rủi ro và kích thước; không chọn U theo kết quả để tối ưu.

## Phạm vi chạy lại đề nghị

Nếu giữ phương án A của DEV-012: sau duyệt và test, chỉ chạy các biến thể randomized trên tất cả ô cần báo cáo, vào thư mục mới; ghi rõ hash seed/runtime để nối dataset trong cùng thiết lập. Không thay thế raw cũ. Phải kiểm case fingerprints/seed pairing trước khi gộp so sánh với nhánh deterministic.

Nếu chọn phương án B của DEV-012: tích hợp thay đổi U trước vòng validation/confirmatory mới đã duyệt, không chạy vá chồng lên bộ dữ liệu vừa thay.

Test cần có: cùng method/dataset/stream lặp đúng U; khác dataset thay U; calibration/test khác stream; thêm/đổi thứ tự methods không đổi dataset; deterministic methods giữ nguyên. Chưa thực hiện production test/vá trong tuần này.

## Dòng deviation đề xuất cho người phụ trách

- ID: **DEV-xxx — lấy mã trống kế tiếp tại lúc dán**, không giữ chỗ DEV-013.
- Category: simulation randomization / Monte Carlo design.
- Description: resample randomized score-family U by dataset_seed while preserving split streams.
- Reason: repeated U vectors condition all Monte Carlo repetitions on one fixed draw.
- Impact: randomized metrics may change; deterministic data generation and locked parameters must remain invariant under option A. Old results retained and labeled.
- Approved_by: **chưa duyệt**; applied_on: **chưa áp dụng**.

Biến thể CP target-specific không vì thay đổi U này mà được đưa vào G2. Bất kỳ verdict bổ sung nào vẫn phải dùng decision_report._verdict sau khi nhóm chốt phạm vi.
