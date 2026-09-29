# DEV-018 — Kết quả chạy bổ sung ngày 29/09/2026

Ghi chú kỹ thuật do AI soạn; không thay báo cáo tuần của Trí Tâm.

12 ô × 200 seed × 2 phương pháp = 4.800 dòng. Hiệu chỉnh150/kiểm300, seed0–199. Chỉ APS/RAPS randomized, chế độ dual CRC. Không đổi raw of-record.

Runtime chuẩn Python3.13.0/NumPy2.5.3, PYTHONHASHSEED=0. Commit: e08bdbe06c5ed491e66f5a14e2f8cc615412444b.
Đây là kết quả supplementary; kiểm cỡ mẫu xác nhận đạt, không phải khối exploratory nhỏ. Metadata gốc giữ nguyên, gồm git_dirty phản ánh các tệp mới chưa commit.

| Ô | Phương pháp | Intersection coverage | Missed expert mass |
|---|---|---:|---:|
| unbalanced_30__high_ambiguity | aps_rand_dual | 0.967367 | 0.190222 |
| unbalanced_30__high_ambiguity | raps_rand_dual | 0.968050 | 0.189496 |
| unbalanced_30__id_moderate | aps_rand_dual | 0.912167 | 0.181846 |
| unbalanced_30__id_moderate | raps_rand_dual | 0.913383 | 0.180230 |
| unbalanced_30__long_tail | aps_rand_dual | 0.915433 | 0.187287 |
| unbalanced_30__long_tail | raps_rand_dual | 0.917250 | 0.185519 |
| unbalanced_30__ood_cross_chapter | aps_rand_dual | 0.150100 | 0.903955 |
| unbalanced_30__ood_cross_chapter | raps_rand_dual | 0.152983 | 0.902059 |
| unbalanced_30__overconfident_shift | aps_rand_dual | 0.575150 | 0.565300 |
| unbalanced_30__overconfident_shift | raps_rand_dual | 0.579700 | 0.561531 |
| unbalanced_30__q_mismatch | aps_rand_dual | 0.988400 | 0.188132 |
| unbalanced_30__q_mismatch | raps_rand_dual | 0.991867 | 0.186908 |
| unbalanced_40__high_ambiguity | aps_rand_dual | 0.969517 | 0.188896 |
| unbalanced_40__high_ambiguity | raps_rand_dual | 0.970550 | 0.188066 |
| unbalanced_40__id_moderate | aps_rand_dual | 0.913183 | 0.180150 |
| unbalanced_40__id_moderate | raps_rand_dual | 0.915333 | 0.178004 |
| unbalanced_40__long_tail | aps_rand_dual | 0.911667 | 0.189105 |
| unbalanced_40__long_tail | raps_rand_dual | 0.914467 | 0.186199 |
| unbalanced_40__ood_cross_chapter | aps_rand_dual | 0.162217 | 0.894877 |
| unbalanced_40__ood_cross_chapter | raps_rand_dual | 0.168217 | 0.891128 |
| unbalanced_40__overconfident_shift | aps_rand_dual | 0.536983 | 0.594521 |
| unbalanced_40__overconfident_shift | raps_rand_dual | 0.546000 | 0.587424 |
| unbalanced_40__q_mismatch | aps_rand_dual | 0.987733 | 0.195699 |
| unbalanced_40__q_mismatch | raps_rand_dual | 0.992117 | 0.194657 |

Nguồn: results/wp3b_dev018_supplementary_20260929/SUPPLEMENTARY_RUN.json; mỗi ô có raw, config, metadata và log riêng. JSON summary cùng ngày lưu mean/MCSE.

Giới hạn: chưa so ghép cặp với khối cũ; DEV-012 có thể làm dữ liệu khác giữa runtime. Không kết luận hơn/kém HNCS hoặc bảo đảm OOD. Không đưa CP comparator vào G2. Chưa coi là nghiệm thu khoa học hoặc đã gửi cho Bá Thành.
