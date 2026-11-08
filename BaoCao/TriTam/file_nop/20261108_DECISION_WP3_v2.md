# WP3 — Hiệu đính kết luận HNCS và bảng 5.5 (v2, 08/11/2026)

Bản đề xuất của Trí Tâm để Bá Thành kiểm toán kết luận và Minh Hiền rà công thức/MCSE. **PENDING nghiệm thu.** Số dưới đây được đối chiếu từ bảng xác nhận đã lưu; chưa phải lần tái lập trên môi trường sạch. Không thay bảng quyết định đã khóa.

## Kết luận đề nghị dùng trong DECISION_WP3, bảng 5.5 và dàn ý bài

Giữ HNCS như biến thể có điều kiện khi có sai khác mô hình–chuyên gia (q_mismatch). So với flat: 2/12 ô beneficial, đều ở q_mismatch; 10 neutral, 0 harmful. Quyết định theo ô này không chứng minh HNCS trội trên từng chỉ số so với CRSVP-3.

Ở cả hai cây q_mismatch, so với CRSVP-3, HNCS giảm kích thước, độ phức tạp cây và phần thừa của tập dự đoán, đồng thời tăng precision. Đổi lại, missed_expert_mass tăng 0.081718 (+97.2445%) trên cây 30 nhãn và 0.078754 (+92.7132%) trên cây 40 nhãn. Intersection coverage giảm nhẹ (verdict negligible). Rút câu Pareto-dominates cho cả hai ô này và không dùng câu khẳng định chung cho overconfident_shift. Dưới đây là mọi dòng worse trong 84 so sánh HNCS–CRSVP-3.

| Cây | Kịch bản | Chỉ số | HNCS − CRSVP-3 | MCSE | Thay đổi (%) |
|---|---|---|---:|---:|---:|
| unbalanced_30 | high_ambiguity | average_tree_complexity | 1.118267 | 0.034695 | 40.038 |
| unbalanced_30 | high_ambiguity | missed_expert_mass | 0.052953 | 0.001676 | 45.5409 |
| unbalanced_30 | q_mismatch | missed_expert_mass | 0.081718 | 0.002187 | 97.2445 |
| unbalanced_40 | high_ambiguity | average_tree_complexity | 1.905033 | 0.047348 | 68.6569 |
| unbalanced_40 | high_ambiguity | missed_expert_mass | 0.049218 | 0.001729 | 38.9218 |
| unbalanced_40 | q_mismatch | missed_expert_mass | 0.078754 | 0.001985 | 92.7132 |

## OOD và phạm vi bằng chứng

Ở ood_cross_chapter, intersection coverage của HNCS theo hai cây như dưới đây (mean baseline + chênh lệch đã làm tròn trong CSV), thấp hơn mục tiêu 0.90. Dưới dịch chuyển phân phối không thể viện dẫn exchangeability để bảo đảm coverage.

| Cây | Coverage HNCS |
|---|---:|
| unbalanced_30 | 0.5307 |
| unbalanced_40 | 0.5192 |

Phạm vi xác nhận: 2 cây 30/40 nhãn × 6 kịch bản, 200 bộ dữ liệu ghép cặp/ô, alpha=0.10, delta=0.20. Lưới rộng có cây 12 nhãn, 9 kịch bản và nhiều ngưỡng chưa được xác nhận. Không ngoại suy sang pilot sổ 15 mã, hiệu quả lâm sàng hoặc tính mới.

## Bảng đối chiếu đầy đủ

Trong mỗi ô: **chênh lệch HNCS trừ đối chứng ; MCSE ghép cặp ; thay đổi tương đối (%) ; verdict gốc**. MCSE không phải khoảng tin cậy. Cột chiều tốt ghi theo nguồn, không tự phân loại lại verdict.

| Cây | Kịch bản | Chỉ số | Chiều tốt | So với flat | So với CRSVP-3 |
|---|---|---|---|---|---|
| unbalanced_30 | high_ambiguity | average_set_size | lower | 0.014533 ; 0.005151 ; 0.3593 ; negligible | -4.509067 ; 0.109925 ; -52.6231 ; better |
| unbalanced_30 | high_ambiguity | average_tree_complexity | lower | -0.04225 ; 0.004974 ; -1.0687 ; negligible | 1.118267 ; 0.034695 ; 40.038 ; worse |
| unbalanced_30 | high_ambiguity | extraneous_burden | lower | 0.013767 ; 0.004595 ; 0.556 ; negligible | -4.3482 ; 0.105704 ; -63.5885 ; better |
| unbalanced_30 | high_ambiguity | intersection_coverage | higher | -0.00015 ; 0.00015 ; -0.0153 ; indistinguishable | -0.004983 ; 0.000377 ; -0.5065 ; negligible |
| unbalanced_30 | high_ambiguity | missed_expert_mass | lower | -0.000165 ; 0.00023 ; -0.0976 ; indistinguishable | 0.052953 ; 0.001676 ; 45.5409 ; worse |
| unbalanced_30 | high_ambiguity | set_precision | higher | -0.00111 ; 0.000459 ; -0.2833 ; negligible | 0.126007 ; 0.003311 ; 47.5846 ; better |
| unbalanced_30 | high_ambiguity | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.063467 ; 0.001789 ; -100.0 ; better |
| unbalanced_30 | id_moderate | average_set_size | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | average_tree_complexity | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | extraneous_burden | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | intersection_coverage | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | missed_expert_mass | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | set_precision | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | id_moderate | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | 0.0 ; 0.0 ;  ; indistinguishable |
| unbalanced_30 | long_tail | average_set_size | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | average_tree_complexity | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | extraneous_burden | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | intersection_coverage | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | missed_expert_mass | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | set_precision | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_30 | long_tail | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | 0.0 ; 0.0 ;  ; indistinguishable |
| unbalanced_30 | ood_cross_chapter | average_set_size | lower | 0.034483 ; 0.009252 ; 1.6618 ; negligible | 0.034483 ; 0.009252 ; 1.6618 ; negligible |
| unbalanced_30 | ood_cross_chapter | average_tree_complexity | lower | -0.042083 ; 0.008595 ; -2.0348 ; negligible | -0.042083 ; 0.008595 ; -2.0348 ; negligible |
| unbalanced_30 | ood_cross_chapter | extraneous_burden | lower | 0.036183 ; 0.007754 ; 2.3569 ; negligible | 0.036183 ; 0.007754 ; 2.3569 ; negligible |
| unbalanced_30 | ood_cross_chapter | intersection_coverage | higher | -0.001733 ; 0.001171 ; -0.3255 ; indistinguishable | -0.001733 ; 0.001171 ; -0.3255 ; indistinguishable |
| unbalanced_30 | ood_cross_chapter | missed_expert_mass | lower | 0.001228 ; 0.000977 ; 0.1855 ; indistinguishable | 0.001228 ; 0.000977 ; 0.1855 ; indistinguishable |
| unbalanced_30 | ood_cross_chapter | set_precision | higher | -0.001035 ; 0.000309 ; -0.3965 ; negligible | -0.001035 ; 0.000309 ; -0.3965 ; negligible |
| unbalanced_30 | ood_cross_chapter | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | 0.0 ; 0.0 ;  ; indistinguishable |
| unbalanced_30 | overconfident_shift | average_set_size | lower | 0.003467 ; 0.000315 ; 0.1306 ; negligible | -0.0249 ; 0.028252 ; -0.9279 ; indistinguishable |
| unbalanced_30 | overconfident_shift | average_tree_complexity | lower | -0.006933 ; 0.00063 ; -0.2655 ; negligible | -0.000917 ; 0.005813 ; -0.0352 ; indistinguishable |
| unbalanced_30 | overconfident_shift | extraneous_burden | lower | 0.003117 ; 0.000295 ; 0.2138 ; negligible | -0.024467 ; 0.027466 ; -1.6473 ; indistinguishable |
| unbalanced_30 | overconfident_shift | intersection_coverage | higher | 1.7e-05 ; 1.7e-05 ; 0.0017 ; indistinguishable | -0.0 ; 2.4e-05 ; -0.0 ; indistinguishable |
| unbalanced_30 | overconfident_shift | missed_expert_mass | lower | -0.000131 ; 3.4e-05 ; -0.0781 ; negligible | 0.000138 ; 0.000272 ; 0.0823 ; indistinguishable |
| unbalanced_30 | overconfident_shift | set_precision | higher | -0.000476 ; 4.7e-05 ; -0.1028 ; negligible | 0.000198 ; 0.000663 ; 0.0428 ; indistinguishable |
| unbalanced_30 | overconfident_shift | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.00045 ; 0.00045 ; -100.0 ; indistinguishable |
| unbalanced_30 | q_mismatch | average_set_size | lower | -0.987933 ; 0.063681 ; -16.8446 ; better | -2.329933 ; 0.062133 ; -32.3288 ; better |
| unbalanced_30 | q_mismatch | average_tree_complexity | lower | -3.034233 ; 0.054659 ; -54.7664 ; better | -0.1974 ; 0.024041 ; -7.3017 ; better |
| unbalanced_30 | q_mismatch | extraneous_burden | lower | -1.0167 ; 0.060061 ; -23.7774 ; better | -2.160183 ; 0.057911 ; -39.8602 ; better |
| unbalanced_30 | q_mismatch | intersection_coverage | higher | -0.00365 ; 0.000318 ; -0.3664 ; negligible | -0.004617 ; 0.000311 ; -0.463 ; negligible |
| unbalanced_30 | q_mismatch | missed_expert_mass | lower | -0.014035 ; 0.002095 ; -7.8062 ; better | 0.081718 ; 0.002187 ; 97.2445 ; worse |
| unbalanced_30 | q_mismatch | set_precision | higher | 0.082343 ; 0.002888 ; 29.7497 ; better | 0.068643 ; 0.003065 ; 23.6305 ; better |
| unbalanced_30 | q_mismatch | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.029333 ; 0.000696 ; -100.0 ; better |
| unbalanced_40 | high_ambiguity | average_set_size | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | -6.716317 ; 0.072874 ; -58.5488 ; better |
| unbalanced_40 | high_ambiguity | average_tree_complexity | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 1.905033 ; 0.047348 ; 68.6569 ; worse |
| unbalanced_40 | high_ambiguity | extraneous_burden | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | -6.56285 ; 0.069571 ; -67.2469 ; better |
| unbalanced_40 | high_ambiguity | intersection_coverage | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | -0.0019 ; 0.000593 ; -0.1942 ; negligible |
| unbalanced_40 | high_ambiguity | missed_expert_mass | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.049218 ; 0.001729 ; 38.9218 ; worse |
| unbalanced_40 | high_ambiguity | set_precision | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.135546 ; 0.002589 ; 68.7058 ; better |
| unbalanced_40 | high_ambiguity | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.061217 ; 0.001075 ; -100.0 ; better |
| unbalanced_40 | id_moderate | average_set_size | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | average_tree_complexity | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | extraneous_burden | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | intersection_coverage | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | missed_expert_mass | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | set_precision | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.0 ; 0.0 ; 0.0 ; indistinguishable |
| unbalanced_40 | id_moderate | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | 0.0 ; 0.0 ;  ; indistinguishable |
| unbalanced_40 | long_tail | average_set_size | lower | 0.03545 ; 0.000742 ; 1.7681 ; negligible | 0.03545 ; 0.000742 ; 1.7681 ; negligible |
| unbalanced_40 | long_tail | average_tree_complexity | lower | -0.035417 ; 0.000731 ; -1.8129 ; negligible | -0.035417 ; 0.000731 ; -1.8129 ; negligible |
| unbalanced_40 | long_tail | extraneous_burden | lower | 0.029433 ; 0.000679 ; 3.7428 ; negligible | 0.029433 ; 0.000679 ; 3.7428 ; negligible |
| unbalanced_40 | long_tail | intersection_coverage | higher | 3.3e-05 ; 2.4e-05 ; 0.0034 ; indistinguishable | 3.3e-05 ; 2.4e-05 ; 0.0034 ; indistinguishable |
| unbalanced_40 | long_tail | missed_expert_mass | lower | -0.001767 ; 0.000102 ; -1.1824 ; negligible | -0.001767 ; 0.000102 ; -1.1824 ; negligible |
| unbalanced_40 | long_tail | set_precision | higher | -0.007675 ; 0.000188 ; -1.2619 ; negligible | -0.007675 ; 0.000188 ; -1.2619 ; negligible |
| unbalanced_40 | long_tail | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | 0.0 ; 0.0 ;  ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | average_set_size | lower | 0.00015 ; 5.4e-05 ; 0.0065 ; negligible | -0.04385 ; 0.044001 ; -1.8747 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | average_tree_complexity | lower | -0.0003 ; 0.000109 ; -0.0131 ; negligible | 0.0056 ; 0.005903 ; 0.2453 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | extraneous_burden | lower | 0.00015 ; 5.4e-05 ; 0.0085 ; negligible | -0.042533 ; 0.042684 ; -2.3606 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | intersection_coverage | higher | 0.0 ; 0.0 ; 0.0 ; indistinguishable | -0.000367 ; 0.000367 ; -0.0706 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | missed_expert_mass | lower | 0.0 ; 0.0 ; 0.0 ; indistinguishable | 0.000623 ; 0.000623 ; 0.0935 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | set_precision | higher | -7e-06 ; 4e-06 ; -0.0029 ; indistinguishable | 0.000476 ; 0.000483 ; 0.2022 ; indistinguishable |
| unbalanced_40 | ood_cross_chapter | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.00035 ; 0.00035 ; -100.0 ; indistinguishable |
| unbalanced_40 | overconfident_shift | average_set_size | lower | 0.025817 ; 0.005141 ; 0.8478 ; negligible | -1.071633 ; 0.193295 ; -25.8696 ; better |
| unbalanced_40 | overconfident_shift | average_tree_complexity | lower | -0.03595 ; 0.005033 ; -1.1941 ; negligible | 0.13365 ; 0.028984 ; 4.7043 ; negligible |
| unbalanced_40 | overconfident_shift | extraneous_burden | lower | 0.023 ; 0.004562 ; 1.2415 ; negligible | -1.053367 ; 0.189499 ; -35.9636 ; better |
| unbalanced_40 | overconfident_shift | intersection_coverage | higher | -8.3e-05 ; 8.3e-05 ; -0.0087 ; indistinguishable | -0.0012 ; 0.000252 ; -0.1257 ; negligible |
| unbalanced_40 | overconfident_shift | missed_expert_mass | lower | -0.000757 ; 0.000258 ; -0.4408 ; negligible | 0.006763 ; 0.001399 ; 4.117 ; negligible |
| unbalanced_40 | overconfident_shift | set_precision | higher | -0.002718 ; 0.000365 ; -0.6793 ; negligible | 0.018841 ; 0.003868 ; 4.9766 ; negligible |
| unbalanced_40 | overconfident_shift | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.009283 ; 0.001667 ; -100.0 ; better |
| unbalanced_40 | q_mismatch | average_set_size | lower | -0.74145 ; 0.093971 ; -11.0664 ; better | -2.843067 ; 0.07726 ; -32.3016 ; better |
| unbalanced_40 | q_mismatch | average_tree_complexity | lower | -4.02235 ; 0.07678 ; -62.5514 ; better | -0.27725 ; 0.020544 ; -10.3245 ; better |
| unbalanced_40 | q_mismatch | extraneous_burden | lower | -0.792367 ; 0.090052 ; -15.4707 ; better | -2.6816 ; 0.073464 ; -38.2487 ; better |
| unbalanced_40 | q_mismatch | intersection_coverage | higher | -0.004567 ; 0.00041 ; -0.4587 ; negligible | -0.005433 ; 0.000375 ; -0.5453 ; negligible |
| unbalanced_40 | q_mismatch | missed_expert_mass | lower | -0.023661 ; 0.002264 ; -12.6287 ; better | 0.078754 ; 0.001985 ; 92.7132 ; worse |
| unbalanced_40 | q_mismatch | set_precision | higher | 0.081745 ; 0.003205 ; 33.8021 ; better | 0.073623 ; 0.00282 ; 29.4546 ; better |
| unbalanced_40 | q_mismatch | whole_label_rate | lower | 0.0 ; 0.0 ;  ; indistinguishable | -0.021333 ; 0.000635 ; -100.0 ; better |

## Kiểm chứng và phần cần bàn giao

Đã kiểm đủ 12 ô × 7 chỉ số cho mỗi đối chứng, 168 dòng không trùng khóa, mỗi dòng n_paired=200. Nguồn:
- [decision_table.csv](../../../results/confirmatory/decision_table.csv), SHA-256: `24045beffa167ba2c9f2ace3816e2432a8a22a9f31ec515ba2a0e524f20e8d14`.
- [paired_comparisons.csv](../../../results/confirmatory/paired_comparisons.csv), SHA-256: `a4d04706a44a430c6916bdbcda899a290fa9154dd2983b44c6623cf63f2c94e4`.

Để nghiệm thu: Thành rà và đưa câu hiệu đính vào tài liệu chính/dàn ý; Hiền kiểm công thức và độ bất định. Đối chiếu APS/RAPS với seed, input và bản sửa vector U; log 768 giá trị của v1.5 chỉ là kiểm tra nội bộ. Gói tái lập độc lập còn cần xác nhận commit 6a230b7, tag phiên bản, môi trường Python/NumPy, lệnh, seed, hash và kết quả chạy sạch so với tolerance đã công bố. Báo cáo này không ghi nhận đã tạo tag, chạy sạch hay nghiệm thu v1.5.
