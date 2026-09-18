# WP3B — Báo cáo baseline v1.1

Ngày thực hiện: **16/09/2026**. Tên tệp 18/09 theo mốc giao việc, không phải ngày chạy.
Phạm vi: phân tích mô tả dữ liệu đã lưu và chẩn đoán A/B được giao; không thay kết quả of-record.

## 1. Đã làm

- Đọc trực tiếp 12 tệp raw của `results/confirmatory/` (33.600 dòng) và 12 tệp của `results/wp3b_confirmatory_20260911/` (45.600 dòng). Không dùng `all_runs.csv`.
- Lập 204 hàng ablation của phương pháp dual và 396 ô phương pháp–kịch bản. Mỗi ô có đủ seed 0–199.
- Chạy chẩn đoán riêng `unbalanced_30/id_moderate`: 200 dataset, hai phương pháp APS/RAPS randomized, hai cách lấy U, tổng 800 hàng. Calibration 150, test 300; alpha=0,1, delta=0,2; nguồn config/lock được hash trong metadata.
- Soạn [đề xuất DEV-012](20260918_WP3B_DEV012_QUYET_DINH_v0.1.md), [deviation U](20260918_WP3B_DE_XUAT_DEVIATION_U_v0.1.md) và [F-01 v1.1](20260918_F01_COMPARISON_PROTOCOL_v1.1.md). Không ghi quyết định thay Bá Thành.

### Risk ablation

Ở cả hai lưới, flat/HNCS/CRSVP đều có `t_final = t_mass` trên 200/200 seed của mỗi ô. Với các đối tác mass-only đã lưu, sáu metric khớp chính xác khi ngưỡng bằng nhau. Với CRSVP-r1, kết luận dựa vào ngưỡng, không giả rằng có raw mass-only riêng.
Đây là kết quả trong các cấu hình được kiểm; không chứng minh hai ràng buộc luôn tương đương hoặc ràng buộc intersection luôn thừa.

- [Ablation of-record](20260918_WP3B_RISK_ABLATION_of_record_v1.1.md).
- [Ablation lưới bổ sung](20260918_WP3B_RISK_ABLATION_supplementary_v1.1.md).

### Mục tiêu riêng, ID/OOD và suy biến

Cờ mô tả: mean rủi ro riêng > giới hạn riêng + 2 MCSE, với MCSE tính giữa 200 seed. Không phải kiểm định đã hiệu chỉnh đa so sánh, không phải verdict G2.
Dual kiểm cả intersection miss và missed mass; intersection/set-min kiểm intersection; mass/MC-CP kiểm mass.
Partial-max có target tất cả nhãn được hỗ trợ cùng được bao phủ: `acceptable_recall` trung bình không đủ để suy ra xác suất này. Trừ trường hợp mọi seed có recall đúng 1, bảng ghi **n/a**, không ghi đạt.

Mọi bảng comparator luôn in cả `intersection_coverage` và `missed_expert_mass`:

- [Of-record ID](20260918_WP3B_RISKS_of_record_ID_v1.1.md); [of-record OOD](20260918_WP3B_RISKS_of_record_OOD_v1.1.md).
- [Bổ sung ID](20260918_WP3B_RISKS_supplementary_ID_v1.1.md); [bổ sung OOD](20260918_WP3B_RISKS_supplementary_OOD_v1.1.md).

Trong lưới bổ sung, randomized APS/RAPS có cờ ID ở bốn ô: 30/40 nhãn × id_moderate/long_tail, tổng tám ô phương pháp. Đây là tín hiệu âm cần giải thích, không được che bằng kích thước tập nhỏ.
Suy biến được đếm theo seed có `whole_label_rate=1`, nghĩa là trả toàn bộ không gian nhãn trên mọi ca test của seed đó:

| q_mismatch | partial_max_cp | mc_cp_m10 | mc_cp_m1 | set_min_cp |
|---|---:|---:|---:|---:|
| 30 nhãn | 200/200 | 190/200 | 1/200 | 0/200 |
| 40 nhãn | 200/200 | 195/200 | 3/200 | 0/200 |

Không xếp hạng kích thước tập CP với HNCS; không đưa CP vào G2. Báo cáo không tạo cột verdict mới.

### Chẩn đoán U: ô 30/id_moderate

Hai nhánh dùng cùng dataset/calibration/test; chỉ đổi U từ `[method.seed,stream]` sang `[method.seed,dataset_seed,stream]`. APS và RAPS dùng U ghép cặp. Chênh lệch dưới đây = rút lại − cố định.

| Method | Metric | U cố định: mean ± MCSE | U rút lại: mean ± MCSE | Chênh ghép cặp ± MCSE |
|---|---|---:|---:|---:|
| aps_rand_dual | intersection_coverage | 0.886100 ± 0.001931 | 0.912167 ± 0.001856 | 0.026067 ± 0.002261 |
| aps_rand_dual | missed_expert_mass | 0.220093 ± 0.002581 | 0.181846 ± 0.002530 | -0.038247 ± 0.003019 |
| aps_rand_dual | average_set_size | 2.024250 ± 0.017541 | 2.355967 ± 0.026096 | 0.331717 ± 0.028332 |
| aps_rand_dual | average_tree_complexity | 1.984167 ± 0.017050 | 2.305317 ± 0.025316 | 0.321150 ± 0.027374 |
| raps_rand_dual | intersection_coverage | 0.887333 ± 0.001945 | 0.913383 ± 0.001815 | 0.026050 ± 0.002231 |
| raps_rand_dual | missed_expert_mass | 0.218538 ± 0.002565 | 0.180230 ± 0.002486 | -0.038308 ± 0.002950 |
| raps_rand_dual | average_set_size | 2.027283 ± 0.017021 | 2.341700 ± 0.024203 | 0.314417 ± 0.026357 |
| raps_rand_dual | average_tree_complexity | 1.987533 ± 0.016577 | 2.292417 ± 0.023540 | 0.304883 ± 0.025529 |

Nhánh cố định khớp sáu metric của lưới bổ sung cũ ở toàn bộ seed/phương pháp (0 sai khác). Có 1 vector U calibration riêng biệt ở nhánh cố định, 200 ở nhánh rút lại.
Kết quả cho thấy việc giữ một vector U ảnh hưởng ước lượng Monte Carlo tại ô được thử. Nhánh cố định lấy kỳ vọng có điều kiện theo U; nhánh rút lại thay đổi U giữa các dataset. Chẩn đoán một ô không chứng minh bảo đảm tổng quát và không thay lưới xác nhận.

## 2. Cách kiểm chứng

Chạy `20260918_WP3B_analyze_v1.1.py` trực tiếp trên raw; output thật lưu tại `../du_lieu/20260918_WP3B_ANALYSIS_OUTPUT_v1.1.txt`:

```text
ablations: 204
method_cells: 396
primary_dual_mass_all: true
```

Dữ liệu đầy đủ: [analysis JSON](../du_lieu/20260918_WP3B_ANALYSIS_v1.1.json), [raw A/B](../du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/raw.json), [summary A/B](../du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/summary.json), [metadata](../du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/metadata.json).
Chẩn đoán chạy thực ngày 16/09, 145,65 giây, Python 3.13.0, NumPy 2.5.3, PYTHONHASHSEED=0, commit `72e60986447b73f1b26dba230e4e4b32374c03ae`, git_dirty=true. Hash nguồn, config, lock và raw được lưu; không giả rằng commit sạch mô tả toàn bộ script chưa commit.
Kiểm cuối phiên: [receipt](../du_lieu/20260919_WEEK01_VERIFICATION_v0.1.json) xác nhận hash code/lock/governance và raw hai lưới không đổi.

## 3. Chưa làm được

- Chưa có phê duyệt lựa chọn DEV-012 hoặc deviation U; chưa sửa production hoặc chạy lại toàn lưới.
- Không khôi phục được target partial-max đầy đủ từ chỉ số aggregate đã lưu; cần prediction/loss từng ca nếu muốn kiểm trực tiếp.
- Chẩn đoán U mới có một ô; chưa thể ngoại suy toàn bộ bốn ô ID hay OOD.
- DEV-006 đã có metadata ở lượt bổ sung cũ, nhưng xử lý trạng thái governance theo đề xuất riêng; không tự sửa impact đã duyệt.

## 4. Giả định đã dùng

- Các seed dataset là đơn vị lặp cho mean/MCSE; hiệu ứng A/B tính ghép cặp trên cùng seed.
- Of-record và lưới bổ sung là hai nguồn riêng. Cùng seed số học không chứng minh cùng dataset lịch sử khi thiếu hash seed.
- Không diễn giải số đo OOD thành bảo đảm phân phối; mô phỏng không phải chứng cứ lâm sàng.

## 5. Kết quả âm / điều không như mong đợi

- Dual trùng mass-only trên các họ chính trong lưới này; chưa có chứng cứ hai ràng buộc cùng hoạt động ở đây.
- Randomized U cố định có cờ rủi ro ID; thay U trong chẩn đoán làm thay đổi cả rủi ro và kích thước tập.
- Partial-max/MC-CP-m10 suy biến mạnh ở q_mismatch; target khác nhau nên không biến thành kết luận hơn/kém HNCS.
- Aggregate partial-max thiếu chỉ số mục tiêu; n/a phải được giữ trung thực.

## 6. Đề xuất việc tiếp theo

Bá Thành chọn phương án DEV-012 A/B và quyết định deviation U bằng hồ sơ kèm theo. Nếu cho phép sửa, thực hiện đúng phạm vi duyệt, kiểm ghép cặp/seed, xuất thư mục mới và đánh giá lại; không sửa dữ liệu lịch sử. Giữ F-01 theo đồng thuận 15/09 đã đối chiếu với báo cáo Minh Hiền.
