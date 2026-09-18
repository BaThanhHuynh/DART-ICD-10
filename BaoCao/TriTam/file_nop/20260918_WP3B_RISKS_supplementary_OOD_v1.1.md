# WP3B v1.1 — Vi phạm và suy biến — supplementary — OOD

Hai cột rủi ro là mean ± MCSE. Cờ chỉ theo mục tiêu riêng; n/a là thiếu chỉ số đủ để kiểm, không phải đạt. OOD là số đo thực nghiệm. Suy biến = tỷ lệ seed trả toàn bộ nhãn trên mọi ca test. Không dùng bảng này làm G2 hoặc xếp hạng CP với dual CRC.

| Cell | Method | intersection_coverage | missed_expert_mass | Cờ mục tiêu riêng | % seed suy biến |
|---|---|---:|---:|---|---:|
| unbalanced_30/ood_cross_chapter | aps_dual | 0.380017 ± 0.004951 | 0.725530 ± 0.003847 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | aps_rand_dual | 0.128733 ± 0.001800 | 0.918098 ± 0.001208 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r1_dual | 0.888667 ± 0.001291 | 0.130583 ± 0.001348 | intersection_miss: flag, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_dual | 0.533050 ± 0.003361 | 0.662051 ± 0.002736 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_intersection | 0.184483 ± 0.015223 | 0.886062 ± 0.009684 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | crsvp_r3_mass | 0.533050 ± 0.003361 | 0.662051 ± 0.002736 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_dual | 0.533050 ± 0.003361 | 0.662051 ± 0.002736 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_intersection | 0.184483 ± 0.015223 | 0.886062 ± 0.009684 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | flat_mass | 0.533050 ± 0.003361 | 0.662051 ± 0.002736 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_dual | 0.532050 ± 0.003294 | 0.662691 ± 0.002722 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_intersection | 0.184483 ± 0.015223 | 0.886044 ± 0.009686 | intersection_miss: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | hncs_g3.0_mass | 0.532050 ± 0.003294 | 0.662691 ± 0.002722 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | lac_dual | 0.236600 ± 0.002829 | 0.856028 ± 0.001785 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | mc_cp_m1 | 0.235133 ± 0.003320 | 0.856489 ± 0.002184 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | mc_cp_m10 | 0.427217 ± 0.004116 | 0.722831 ± 0.003062 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | partial_max_cp | 0.697517 ± 0.004311 | 0.488457 ± 0.004212 | all_supported_miss: n/a | 0.0 |
| unbalanced_30/ood_cross_chapter | raps_dual | 0.377917 ± 0.004896 | 0.730477 ± 0.003675 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | raps_rand_dual | 0.131117 ± 0.001876 | 0.916398 ± 0.001263 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/ood_cross_chapter | set_min_cp | 0.157833 ± 0.002253 | 0.906056 ± 0.001366 | intersection_miss: flag | 0.0 |
| unbalanced_30/overconfident_shift | aps_dual | 0.254533 ± 0.002885 | 0.831818 ± 0.002131 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | aps_rand_dual | 0.533017 ± 0.003237 | 0.601967 ± 0.002624 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r1_dual | 0.988150 ± 0.000441 | 0.024869 ± 0.000523 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_dual | 0.958533 ± 0.001276 | 0.167387 ± 0.002247 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_intersection | 0.938850 ± 0.001201 | 0.206957 ± 0.001681 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | crsvp_r3_mass | 0.958533 ± 0.001276 | 0.167387 ± 0.002247 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_dual | 0.958483 ± 0.001270 | 0.167648 ± 0.002205 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_intersection | 0.938850 ± 0.001201 | 0.206957 ± 0.001681 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | flat_mass | 0.958483 ± 0.001270 | 0.167648 ± 0.002205 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_dual | 0.958500 ± 0.001271 | 0.167506 ± 0.002210 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_intersection | 0.938850 ± 0.001201 | 0.206952 ± 0.001683 | intersection_miss: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | hncs_g0.75_mass | 0.958500 ± 0.001271 | 0.167506 ± 0.002210 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | lac_dual | 0.953883 ± 0.000894 | 0.203199 ± 0.001313 | intersection_miss: không cờ, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | mc_cp_m1 | 0.953350 ± 0.000925 | 0.203767 ± 0.001441 | missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | mc_cp_m10 | 0.975083 ± 0.000679 | 0.159761 ± 0.001181 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_30/overconfident_shift | partial_max_cp | 0.989667 ± 0.000460 | 0.111329 ± 0.001169 | all_supported_miss: n/a | 0.0 |
| unbalanced_30/overconfident_shift | raps_dual | 0.259467 ± 0.002922 | 0.827971 ± 0.002179 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | raps_rand_dual | 0.538800 ± 0.003339 | 0.597088 ± 0.002706 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_30/overconfident_shift | set_min_cp | 0.942467 ± 0.000957 | 0.221610 ± 0.001377 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/ood_cross_chapter | aps_dual | 0.378833 ± 0.004419 | 0.728740 ± 0.003445 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | aps_rand_dual | 0.139850 ± 0.001866 | 0.910023 ± 0.001314 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r1_dual | 0.880050 ± 0.001302 | 0.138379 ± 0.001321 | intersection_miss: flag, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_dual | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_intersection | 0.264717 ± 0.015437 | 0.834849 ± 0.009812 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | crsvp_r3_mass | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_dual | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_intersection | 0.264717 ± 0.015437 | 0.834849 ± 0.009812 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | flat_mass | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_dual | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_intersection | 0.264717 ± 0.015437 | 0.834849 ± 0.009812 | intersection_miss: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | hncs_g0.75_mass | 0.521817 ± 0.004590 | 0.665236 ± 0.003809 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | lac_dual | 0.268950 ± 0.003194 | 0.834411 ± 0.002173 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | mc_cp_m1 | 0.265333 ± 0.003923 | 0.836118 ± 0.002639 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | mc_cp_m10 | 0.466933 ± 0.003840 | 0.691795 ± 0.003025 | missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | partial_max_cp | 0.731550 ± 0.005558 | 0.453833 ± 0.005946 | all_supported_miss: n/a | 0.0 |
| unbalanced_40/ood_cross_chapter | raps_dual | 0.376950 ± 0.004256 | 0.733552 ± 0.003247 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | raps_rand_dual | 0.144933 ± 0.002036 | 0.906516 ± 0.001427 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/ood_cross_chapter | set_min_cp | 0.189683 ± 0.002504 | 0.885889 ± 0.001606 | intersection_miss: flag | 0.0 |
| unbalanced_40/overconfident_shift | aps_dual | 0.227483 ± 0.002531 | 0.849399 ± 0.001862 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | aps_rand_dual | 0.488150 ± 0.003278 | 0.634281 ± 0.002666 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r1_dual | 0.984850 ± 0.000511 | 0.027870 ± 0.000596 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_dual | 0.956050 ± 0.001336 | 0.161492 ± 0.002921 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_intersection | 0.928350 ± 0.001495 | 0.214793 ± 0.002311 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | crsvp_r3_mass | 0.956050 ± 0.001336 | 0.161492 ± 0.002921 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_dual | 0.954867 ± 0.001243 | 0.169166 ± 0.001969 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_intersection | 0.928350 ± 0.001495 | 0.214793 ± 0.002311 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | flat_mass | 0.954867 ± 0.001243 | 0.169166 ± 0.001969 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_dual | 0.954467 ± 0.001268 | 0.168801 ± 0.002016 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_intersection | 0.928350 ± 0.001495 | 0.214056 ± 0.002321 | intersection_miss: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | hncs_g1.5_mass | 0.954467 ± 0.001268 | 0.168801 ± 0.002016 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | lac_dual | 0.953233 ± 0.000926 | 0.197244 ± 0.001429 | intersection_miss: không cờ, missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | mc_cp_m1 | 0.953250 ± 0.000941 | 0.197254 ± 0.001460 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | mc_cp_m10 | 0.975617 ± 0.000699 | 0.152547 ± 0.001274 | missed_expert_mass: không cờ | 0.0 |
| unbalanced_40/overconfident_shift | partial_max_cp | 0.989783 ± 0.000482 | 0.104307 ± 0.001413 | all_supported_miss: n/a | 0.0 |
| unbalanced_40/overconfident_shift | raps_dual | 0.236550 ± 0.002666 | 0.842615 ± 0.001983 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | raps_rand_dual | 0.496700 ± 0.003449 | 0.627326 ± 0.002812 | intersection_miss: flag, missed_expert_mass: flag | 0.0 |
| unbalanced_40/overconfident_shift | set_min_cp | 0.942617 ± 0.001003 | 0.214357 ± 0.001466 | intersection_miss: không cờ | 0.0 |
