# WP3B v1.1 — Vi phạm và suy biến — of_record — OOD

Hai cột rủi ro là mean ± MCSE. Cờ chỉ theo mục tiêu riêng; n/a là thiếu chỉ số đủ để kiểm, không phải đạt. OOD là số đo thực nghiệm. Suy biến = tỷ lệ seed trả toàn bộ nhãn trên mọi ca test. Không dùng bảng này làm G2 hoặc xếp hạng CP với dual CRC.

| Cell | Method | intersection_coverage | missed_expert_mass | Cờ mục tiêu riêng | % seed suy biến |
|---|---|---:|---:|---|---:|
| unbalanced_30/ood_cross_chapter | aps_dual | 0.381733 ± 0.005050 | 0.724190 ± 0.003916 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | aps_rand_dual | 0.130083 ± 0.001797 | 0.917457 ± 0.001234 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r1_dual | 0.888433 ± 0.001291 | 0.131058 ± 0.001341 | intersection_miss: flag, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_dual | 0.532450 ± 0.003368 | 0.662191 ± 0.002695 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_intersection | 0.180717 ± 0.015107 | 0.887907 ± 0.009650 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_mass | 0.532450 ± 0.003368 | 0.662191 ± 0.002695 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_dual | 0.532450 ± 0.003368 | 0.662191 ± 0.002695 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_intersection | 0.180717 ± 0.015107 | 0.887907 ± 0.009650 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_mass | 0.532450 ± 0.003368 | 0.662191 ± 0.002695 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_dual | 0.530717 ± 0.003214 | 0.663420 ± 0.002611 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_intersection | 0.180733 ± 0.015109 | 0.887889 ± 0.009652 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_mass | 0.530717 ± 0.003214 | 0.663420 ± 0.002611 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | raps_dual | 0.379917 ± 0.004950 | 0.728674 ± 0.003716 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | raps_rand_dual | 0.132900 ± 0.001865 | 0.915585 ± 0.001289 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | aps_dual | 0.254033 ± 0.002905 | 0.831855 ± 0.002164 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | aps_rand_dual | 0.534750 ± 0.003300 | 0.600038 ± 0.002713 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r1_dual | 0.987867 ± 0.000446 | 0.025195 ± 0.000525 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_dual | 0.958533 ± 0.001263 | 0.168039 ± 0.002270 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_intersection | 0.938800 ± 0.001172 | 0.207338 ± 0.001592 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_mass | 0.958533 ± 0.001263 | 0.168039 ± 0.002270 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_dual | 0.958517 ± 0.001261 | 0.168309 ± 0.002215 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_intersection | 0.938800 ± 0.001172 | 0.207338 ± 0.001592 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_mass | 0.958517 ± 0.001261 | 0.168309 ± 0.002215 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_dual | 0.958533 ± 0.001261 | 0.168177 ± 0.002221 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_intersection | 0.938817 ± 0.001174 | 0.207318 ± 0.001596 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_mass | 0.958533 ± 0.001261 | 0.168177 ± 0.002221 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | raps_dual | 0.258950 ± 0.002931 | 0.828069 ± 0.002196 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | raps_rand_dual | 0.539783 ± 0.003363 | 0.595800 ± 0.002768 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | aps_dual | 0.382233 ± 0.004491 | 0.725232 ± 0.003524 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | aps_rand_dual | 0.138500 ± 0.001999 | 0.910743 ± 0.001428 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r1_dual | 0.881300 ± 0.001216 | 0.137410 ± 0.001261 | intersection_miss: flag, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_dual | 0.519567 ± 0.004594 | 0.666591 ± 0.003941 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_intersection | 0.261050 ± 0.015459 | 0.837252 ± 0.009821 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_mass | 0.519567 ± 0.004594 | 0.666591 ± 0.003941 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_dual | 0.519200 ± 0.004518 | 0.667214 ± 0.003771 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_intersection | 0.261050 ± 0.015459 | 0.837252 ± 0.009821 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_mass | 0.519200 ± 0.004518 | 0.667214 ± 0.003771 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_dual | 0.519200 ± 0.004518 | 0.667214 ± 0.003771 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_intersection | 0.261050 ± 0.015459 | 0.837252 ± 0.009821 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_mass | 0.519200 ± 0.004518 | 0.667214 ± 0.003771 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | raps_dual | 0.379767 ± 0.004314 | 0.731100 ± 0.003278 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | raps_rand_dual | 0.143433 ± 0.002169 | 0.907297 ± 0.001555 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | aps_dual | 0.227700 ± 0.002634 | 0.849369 ± 0.001938 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | aps_rand_dual | 0.487033 ± 0.003206 | 0.635482 ± 0.002591 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r1_dual | 0.984517 ± 0.000508 | 0.028134 ± 0.000598 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_dual | 0.954850 ± 0.001338 | 0.164265 ± 0.003015 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_intersection | 0.927667 ± 0.001443 | 0.216330 ± 0.002340 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_mass | 0.954850 ± 0.001338 | 0.164265 ± 0.003015 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_dual | 0.953733 ± 0.001247 | 0.171785 ± 0.002064 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_intersection | 0.927667 ± 0.001443 | 0.216330 ± 0.002340 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_mass | 0.953733 ± 0.001247 | 0.171785 ± 0.002064 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_dual | 0.953650 ± 0.001243 | 0.171028 ± 0.002061 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_intersection | 0.927667 ± 0.001443 | 0.215581 ± 0.002345 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_mass | 0.953650 ± 0.001243 | 0.171028 ± 0.002061 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | raps_dual | 0.236517 ± 0.002718 | 0.842747 ± 0.002011 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | raps_rand_dual | 0.496000 ± 0.003416 | 0.628349 ± 0.002765 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
