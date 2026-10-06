# WP3B baseline v1.3 và tác động DEV018

Ngày 06/10/2026. Ghi chú và tổng hợp số do AI hỗ trợ; Bá Thành rà và quyết định cập nhật tài liệu. Kết quả supplementary theo DEV-012 phương án A, không thay of-record.

## 1. Đã làm

Ghép APS/RAPS randomized chạy ngày 29/09 với APS/RAPS không randomized ở lưới 11/09, theo dataset seed 0–199: 12 ô × 2 cặp × 200 seed = 4.800 so sánh ghép cặp. Không chạy lại mô phỏng, không đổi generator, gamma, raw hoặc tài liệu của người khác.

Ở APS, bốn ô ID dễ (id_moderate và long_tail trên hai cây): size thay đổi −63,782% đến −68,703%, precision +143,271% đến +173,936%. Riêng unbalanced_30/id_moderate: size −64,193%. Dưới overconfident_shift, size +45,630% đến +50,171%. Đây là so APS randomized với APS không randomized, không phải so kích thước với HNCS.

Bảng dưới ghi mean ± MCSE giữa 200 seed. Size là số nhãn; precision, IC (intersection_coverage), MM (missed_expert_mass) ở thang 0–1. “Gốc” là comparator không randomized của lưới 11/09, không có nghĩa kết quả mới thay thế of-record.

| Ô | Họ | Khối | Size | Precision | IC | MM |
|---|---|---|---:|---:|---:|---:|
| unbalanced_30__high_ambiguity | APS | Gốc | 5.132500 ± 0.039871 | 0.361982 ± 0.001874 | 0.926983 ± 0.001409 | 0.188115 ± 0.002198 |
| unbalanced_30__high_ambiguity | APS | DEV018 | 3.927783 ± 0.030142 | 0.494609 ± 0.002418 | 0.967367 ± 0.000821 | 0.190222 ± 0.001829 |
| unbalanced_30__high_ambiguity | RAPS | Gốc | 4.866833 ± 0.034078 | 0.364319 ± 0.001828 | 0.931767 ± 0.001410 | 0.188072 ± 0.002202 |
| unbalanced_30__high_ambiguity | RAPS | DEV018 | 3.873500 ± 0.028578 | 0.489545 ± 0.002541 | 0.968050 ± 0.000835 | 0.189496 ± 0.001832 |
| unbalanced_30__id_moderate | APS | Gốc | 6.579717 ± 0.073336 | 0.253200 ± 0.002044 | 0.905417 ± 0.002319 | 0.121425 ± 0.002708 |
| unbalanced_30__id_moderate | APS | DEV018 | 2.355967 ± 0.026096 | 0.615962 ± 0.002520 | 0.912167 ± 0.001856 | 0.181846 ± 0.002530 |
| unbalanced_30__id_moderate | RAPS | Gốc | 5.426467 ± 0.044307 | 0.275098 ± 0.001642 | 0.907350 ± 0.002306 | 0.126745 ± 0.002599 |
| unbalanced_30__id_moderate | RAPS | DEV018 | 2.341700 ± 0.024203 | 0.615005 ± 0.002537 | 0.913383 ± 0.001815 | 0.180230 ± 0.002486 |
| unbalanced_30__long_tail | APS | Gốc | 7.176967 ± 0.075587 | 0.253578 ± 0.001974 | 0.904017 ± 0.002062 | 0.119056 ± 0.002411 |
| unbalanced_30__long_tail | APS | DEV018 | 2.370717 ± 0.022080 | 0.646376 ± 0.002059 | 0.915433 ± 0.001588 | 0.187287 ± 0.002323 |
| unbalanced_30__long_tail | RAPS | Gốc | 5.622267 ± 0.041837 | 0.283786 ± 0.001572 | 0.906600 ± 0.002092 | 0.124759 ± 0.002366 |
| unbalanced_30__long_tail | RAPS | DEV018 | 2.346567 ± 0.019978 | 0.645732 ± 0.002017 | 0.917250 ± 0.001543 | 0.185519 ± 0.002239 |
| unbalanced_30__ood_cross_chapter | APS | Gốc | 2.659667 ± 0.042817 | 0.112578 ± 0.000982 | 0.380017 ± 0.004951 | 0.725530 ± 0.003847 |
| unbalanced_30__ood_cross_chapter | APS | DEV018 | 1.165833 ± 0.009046 | 0.077960 ± 0.000972 | 0.150100 ± 0.002104 | 0.903955 ± 0.001404 |
| unbalanced_30__ood_cross_chapter | RAPS | Gốc | 2.445950 ± 0.034425 | 0.116141 ± 0.001070 | 0.377917 ± 0.004896 | 0.730477 ± 0.003675 |
| unbalanced_30__ood_cross_chapter | RAPS | DEV018 | 1.177450 ± 0.009225 | 0.078863 ± 0.001003 | 0.152983 ± 0.002198 | 0.902059 ± 0.001475 |
| unbalanced_30__overconfident_shift | APS | Gốc | 0.544267 ± 0.006897 | 0.201339 ± 0.002048 | 0.254533 ± 0.002885 | 0.831818 ± 0.002131 |
| unbalanced_30__overconfident_shift | APS | DEV018 | 0.792617 ± 0.004801 | 0.543720 ± 0.002672 | 0.575150 ± 0.003102 | 0.565300 ± 0.002476 |
| unbalanced_30__overconfident_shift | RAPS | Gốc | 0.555717 ± 0.007000 | 0.204596 ± 0.002056 | 0.259467 ± 0.002922 | 0.827971 ± 0.002179 |
| unbalanced_30__overconfident_shift | RAPS | DEV018 | 0.800683 ± 0.004925 | 0.547239 ± 0.002668 | 0.579700 ± 0.003113 | 0.561531 ± 0.002495 |
| unbalanced_30__q_mismatch | APS | Gốc | 9.334200 ± 0.082263 | 0.230391 ± 0.001873 | 0.942200 ± 0.001396 | 0.185086 ± 0.002151 |
| unbalanced_30__q_mismatch | APS | DEV018 | 7.176250 ± 0.089871 | 0.354961 ± 0.004024 | 0.988400 ± 0.000538 | 0.188132 ± 0.002045 |
| unbalanced_30__q_mismatch | RAPS | Gốc | 7.028933 ± 0.048264 | 0.256406 ± 0.001803 | 0.964867 ± 0.001361 | 0.185739 ± 0.002065 |
| unbalanced_30__q_mismatch | RAPS | DEV018 | 6.241817 ± 0.069312 | 0.336625 ± 0.004556 | 0.991867 ± 0.000463 | 0.186908 ± 0.002021 |
| unbalanced_40__high_ambiguity | APS | Gốc | 5.980817 ± 0.050453 | 0.316570 ± 0.001872 | 0.934600 ± 0.001273 | 0.188101 ± 0.002098 |
| unbalanced_40__high_ambiguity | APS | DEV018 | 4.717767 ± 0.041425 | 0.425874 ± 0.002661 | 0.969517 ± 0.000853 | 0.188896 ± 0.001958 |
| unbalanced_40__high_ambiguity | RAPS | Gốc | 5.601750 ± 0.039679 | 0.317502 ± 0.001754 | 0.941583 ± 0.001334 | 0.186377 ± 0.002052 |
| unbalanced_40__high_ambiguity | RAPS | DEV018 | 4.608500 ± 0.037436 | 0.417630 ± 0.002734 | 0.970550 ± 0.000820 | 0.188066 ± 0.001916 |
| unbalanced_40__id_moderate | APS | Gốc | 7.370883 ± 0.089370 | 0.228001 ± 0.001981 | 0.902767 ± 0.002240 | 0.128240 ± 0.002658 |
| unbalanced_40__id_moderate | APS | DEV018 | 2.669583 ± 0.026387 | 0.571618 ± 0.002250 | 0.913183 ± 0.001807 | 0.180150 ± 0.002443 |
| unbalanced_40__id_moderate | RAPS | Gốc | 5.854867 ± 0.049967 | 0.253115 ± 0.001624 | 0.905417 ± 0.002186 | 0.134851 ± 0.002535 |
| unbalanced_40__id_moderate | RAPS | DEV018 | 2.637200 ± 0.024549 | 0.570434 ± 0.002248 | 0.915333 ± 0.001832 | 0.178004 ± 0.002467 |
| unbalanced_40__long_tail | APS | Gốc | 8.441450 ± 0.101574 | 0.221095 ± 0.002136 | 0.904367 ± 0.002151 | 0.119263 ± 0.002605 |
| unbalanced_40__long_tail | APS | DEV018 | 2.641950 ± 0.025191 | 0.605658 ± 0.002142 | 0.911667 ± 0.001605 | 0.189105 ± 0.002286 |
| unbalanced_40__long_tail | RAPS | Gốc | 6.236767 ± 0.050233 | 0.255970 ± 0.001687 | 0.906900 ± 0.002111 | 0.127433 ± 0.002473 |
| unbalanced_40__long_tail | RAPS | DEV018 | 2.601100 ± 0.023055 | 0.604436 ± 0.002197 | 0.914467 ± 0.001594 | 0.186199 ± 0.002274 |
| unbalanced_40__ood_cross_chapter | APS | Gốc | 3.008633 ± 0.048207 | 0.102906 ± 0.000780 | 0.378833 ± 0.004419 | 0.728740 ± 0.003445 |
| unbalanced_40__ood_cross_chapter | APS | DEV018 | 1.276133 ± 0.010549 | 0.078153 ± 0.000944 | 0.162217 ± 0.002097 | 0.894877 ± 0.001451 |
| unbalanced_40__ood_cross_chapter | RAPS | Gốc | 2.705600 ± 0.037397 | 0.107587 ± 0.000834 | 0.376950 ± 0.004256 | 0.733552 ± 0.003247 |
| unbalanced_40__ood_cross_chapter | RAPS | DEV018 | 1.300300 ± 0.011271 | 0.079938 ± 0.000975 | 0.168217 ± 0.002249 | 0.891128 ± 0.001560 |
| unbalanced_40__overconfident_shift | APS | Gốc | 0.521550 ± 0.006406 | 0.179945 ± 0.001809 | 0.227483 ± 0.002531 | 0.849399 ± 0.001862 |
| unbalanced_40__overconfident_shift | APS | DEV018 | 0.783217 ± 0.004701 | 0.505384 ± 0.002516 | 0.536983 ± 0.002884 | 0.594521 ± 0.002379 |
| unbalanced_40__overconfident_shift | RAPS | Gốc | 0.545467 ± 0.006630 | 0.185167 ± 0.001864 | 0.236550 ± 0.002666 | 0.842615 ± 0.001983 |
| unbalanced_40__overconfident_shift | RAPS | DEV018 | 0.798767 ± 0.005094 | 0.512242 ± 0.002634 | 0.546000 ± 0.003054 | 0.587424 ± 0.002529 |
| unbalanced_40__q_mismatch | APS | Gốc | 11.119483 ± 0.112899 | 0.201136 ± 0.001845 | 0.936983 ± 0.001593 | 0.194453 ± 0.002447 |
| unbalanced_40__q_mismatch | APS | DEV018 | 8.417450 ± 0.120508 | 0.329975 ± 0.004222 | 0.987733 ± 0.000554 | 0.195699 ± 0.002259 |
| unbalanced_40__q_mismatch | RAPS | Gốc | 8.015067 ± 0.062707 | 0.224576 ± 0.001829 | 0.963917 ± 0.001603 | 0.194375 ± 0.002365 |
| unbalanced_40__q_mismatch | RAPS | DEV018 | 7.067150 ± 0.081476 | 0.305516 ± 0.004412 | 0.992117 ± 0.000458 | 0.194657 ± 0.002210 |

Chênh lệch ghép cặp dưới đây là DEV018 trừ comparator; mean ± MCSE. Giá trị IC/MM là chênh lệch tuyệt đối trên thang 0–1. Không tạo verdict hoặc đưa comparator CP vào G2.

| Ô | Họ | Δ Size | Δ Precision | Δ IC | Δ MM |
|---|---|---:|---:|---:|---:|
| unbalanced_30__high_ambiguity | APS | -1.204717 ± 0.029572 | 0.132627 ± 0.001960 | 0.040383 ± 0.001162 | 0.002107 ± 0.001665 |
| unbalanced_30__high_ambiguity | RAPS | -0.993333 ± 0.025701 | 0.125225 ± 0.002040 | 0.036283 ± 0.001144 | 0.001424 ± 0.001602 |
| unbalanced_30__id_moderate | APS | -4.223750 ± 0.068820 | 0.362763 ± 0.002866 | 0.006750 ± 0.002482 | 0.060421 ± 0.003108 |
| unbalanced_30__id_moderate | RAPS | -3.084767 ± 0.042932 | 0.339908 ± 0.002717 | 0.006033 ± 0.002433 | 0.053486 ± 0.003005 |
| unbalanced_30__long_tail | APS | -4.806250 ± 0.074239 | 0.392797 ± 0.002619 | 0.011417 ± 0.002320 | 0.068231 ± 0.003065 |
| unbalanced_30__long_tail | RAPS | -3.275700 ± 0.042012 | 0.361946 ± 0.002346 | 0.010650 ± 0.002322 | 0.060760 ± 0.002980 |
| unbalanced_30__ood_cross_chapter | APS | -1.493833 ± 0.041554 | -0.034618 ± 0.001132 | -0.229917 ± 0.004821 | 0.178425 ± 0.003771 |
| unbalanced_30__ood_cross_chapter | RAPS | -1.268500 ± 0.033274 | -0.037278 ± 0.001172 | -0.224933 ± 0.004708 | 0.171581 ± 0.003567 |
| unbalanced_30__overconfident_shift | APS | 0.248350 ± 0.006497 | 0.342380 ± 0.002678 | 0.320617 ± 0.003322 | -0.266518 ± 0.002710 |
| unbalanced_30__overconfident_shift | RAPS | 0.244967 ± 0.006513 | 0.342643 ± 0.002655 | 0.320233 ± 0.003296 | -0.266440 ± 0.002691 |
| unbalanced_30__q_mismatch | APS | -2.157950 ± 0.063625 | 0.124570 ± 0.003016 | 0.046200 ± 0.001299 | 0.003046 ± 0.001712 |
| unbalanced_30__q_mismatch | RAPS | -0.787117 ± 0.039114 | 0.080220 ± 0.003331 | 0.027000 ± 0.001242 | 0.001169 ± 0.001255 |
| unbalanced_40__high_ambiguity | APS | -1.263050 ± 0.035674 | 0.109304 ± 0.001928 | 0.034917 ± 0.001044 | 0.000795 ± 0.001647 |
| unbalanced_40__high_ambiguity | RAPS | -0.993250 ± 0.026661 | 0.100127 ± 0.001972 | 0.028967 ± 0.001038 | 0.001688 ± 0.001493 |
| unbalanced_40__id_moderate | APS | -4.701300 ± 0.084313 | 0.343617 ± 0.002553 | 0.010417 ± 0.002417 | 0.051910 ± 0.002964 |
| unbalanced_40__id_moderate | RAPS | -3.217667 ± 0.047284 | 0.317319 ± 0.002350 | 0.009917 ± 0.002384 | 0.043153 ± 0.002860 |
| unbalanced_40__long_tail | APS | -5.799500 ± 0.097332 | 0.384563 ± 0.002698 | 0.007300 ± 0.002239 | 0.069842 ± 0.002872 |
| unbalanced_40__long_tail | RAPS | -3.635667 ± 0.049102 | 0.348467 ± 0.002478 | 0.007567 ± 0.002195 | 0.058766 ± 0.002806 |
| unbalanced_40__ood_cross_chapter | APS | -1.732500 ± 0.045800 | -0.024753 ± 0.001016 | -0.216617 ± 0.004379 | 0.166137 ± 0.003456 |
| unbalanced_40__ood_cross_chapter | RAPS | -1.405300 ± 0.035493 | -0.027649 ± 0.001092 | -0.208733 ± 0.004326 | 0.157576 ± 0.003318 |
| unbalanced_40__overconfident_shift | APS | 0.261667 ± 0.006216 | 0.325439 ± 0.002531 | 0.309500 ± 0.003091 | -0.254879 ± 0.002491 |
| unbalanced_40__overconfident_shift | RAPS | 0.253300 ± 0.006511 | 0.327075 ± 0.002637 | 0.309450 ± 0.003261 | -0.255190 ± 0.002669 |
| unbalanced_40__q_mismatch | APS | -2.702033 ± 0.077066 | 0.128840 ± 0.003126 | 0.050750 ± 0.001410 | 0.001246 ± 0.001565 |
| unbalanced_40__q_mismatch | RAPS | -0.947917 ± 0.040528 | 0.080941 ± 0.003076 | 0.028200 ± 0.001366 | 0.000282 ± 0.001102 |

## 2. Cách kiểm chứng

Đầu vào chỉ là simulation_v2_runs.csv và run_metadata.json riêng từng ô của results/wp3b_confirmatory_20260911 và results/wp3b_dev018_supplementary_20260929. Không đọc all_runs.csv. Script từ chối thiếu/trùng seed, sai cấu hình, sai runtime, sai phương pháp hoặc hash raw bổ sung.

Cùng cỡ mẫu 150/300, alpha=0.1, delta=0.2; seed 0–199. Kiểm cấu hình dataset, hash core/hierarchy/scenarios và AST của tám hàm sinh dữ liệu cùng hai lớp dữ liệu ở commit ghi trong metadata. Các kiểm này đạt. Không suy cùng số seed là đủ bằng chứng cùng dataset; đối sánh theo chỉ đạo việc 4.6 và các kiểm nguồn này.

MCSE của mean là SD mẫu (ddof=1)/sqrt(200). MCSE chênh lệch dùng từng hiệu trên cùng seed. Phần trăm tương đối = 100 × (mean mới / mean gốc − 1), không phải trung bình phần trăm từng seed; JSON có MCSE delta-method dùng covariance ghép cặp. Không hiệu chỉnh đa so sánh.

Kiểm độc lập bằng NumPy đọc lại raw: 576 giá trị mean/MCSE của hai khối và hiệu ghép cặp khớp trong 1e-12.

Dữ liệu đủ độ chính xác, hash LF-only và provenance: [IMPACT v1.0](../du_lieu/20261006_WP3B_DEV018_IMPACT_v1.0.json). Script tái lập: [impact_v1.0.py](../du_lieu/20261006_WP3B_DEV018_impact_v1.0.py), chạy với --output đường_dẫn_mới.json. Không ghi đè tệp đã có.

## 3. Chưa làm được

Chưa có Bá Thành nghiệm thu hoặc sửa ba tài liệu bị ảnh hưởng. Không ghi đã gửi/đã nhận khi chưa có biên nhận. Các raw lịch sử không chứa fingerprint từng dataset; không chạy lại để chứng nhận byte-identical dataset. Không đóng DEV-012 hoặc nâng of-record.

## 4. Giả định đã dùng

Ghép cặp dataset theo phiếu 04/10 và kiểm cấu hình/nguồn/runtime, không dựa vào seed đơn lẻ. Cả hai nhóm metadata ghi git_dirty=true; commit không mô tả đầy đủ working tree lúc chạy. PYTHONHASHSEED mới=0, baseline lịch sử không ghi. Giữ hạn chế này dù AST tại commit và hash dependency đã khớp.

## 5. Kết quả âm và giới hạn

Không có lợi ích đồng nhất: dưới overconfident_shift size tăng; ở ood_cross_chapter precision giảm. Các bảng luôn in IC/MM cùng size/precision để tránh kết luận chỉ từ size. Không suy guarantee dưới OOD, hiệu quả lâm sàng, hoặc hơn/kém HNCS từ so sánh này. Chênh lệch là hiệu ứng tổng của hai cấu hình so sánh, không là kiểm định nhân quả mọi thay đổi mã.

## 6. Đề xuất câu sửa cho Bá Thành

Ba vị trí dưới đây được đọc ở main 8df0e62; chưa sửa tệp nào. Số cũ thuộc U cố định, cần giữ nguồn lịch sử và thêm kết quả supplementary thay vì âm thầm ghi đè như of-record mới.

### docs/DECISION_WP3.md dòng 96–100

Đề xuất: “In the DEV-018 supplementary comparison, randomized APS versus non-randomized APS changes mean set size by −63.8% to −68.7% and precision by +143.3% to +173.9% across id_moderate and long_tail on both trees. Under overconfident_shift, mean set size increases by +45.6% to +50.2%. These supplementary, seed-paired results do not replace the of-record grid; intersection coverage and missed expert mass are reported alongside size and precision.”

### docs/knowledge/tri_thuc_bay.md dòng 46–47

Đề xuất: “Đối chiếu bổ sung DEV-018, ghép theo dataset seed, cho thấy APS randomized so với APS không randomized thay đổi size −63,8% đến −68,7% và precision +143,3% đến +173,9% ở id_moderate/long_tail trên hai cây. Đây là kết quả supplementary, không thay of-record; cần xem đồng thời IC/MM và kết quả OOD.”

### BaoCao/BaThanh/file_nop/WP2_GAP_STATEMENT_v0.1.md dòng 66

Đề xuất thay nội dung ô số liệu: “DEV-018 supplementary: APS randomized so với APS không randomized giảm size 63,8–68,7% và tăng precision 143,3–173,9% ở id_moderate/long_tail; size tăng 45,6–50,2% dưới overconfident_shift. Không suy randomization luôn có lợi; xem IC/MM và hạn chế OOD. Không thay of-record.”

Các câu đề xuất không giữ kết luận “lớn hơn mọi hiệu ứng cấu trúc cây”, vì gói này không tái kiểm phép so đó. Bá Thành quyết định phạm vi sửa sau review.
