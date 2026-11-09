# WP3B v1.6 — Ngẫu nhiên hóa APS/RAPS so với cùng họ không ngẫu nhiên

Bản hiệu đính hồ sơ ngày 09/11/2026 (7.1). Nội dung kế thừa bản ngày 19/10/2026. Việc 6.4b tuần 06: sửa diễn giải R4/R5 theo phiếu rà của Bá Thành ngày 15/10 và biên bản v1.7. Giữ nguyên v1.4 và toàn bộ bảng số từ IMPACT v1.0. AI hỗ trợ đối chiếu và soạn; Trí Tâm kiểm, Bá Thành rà. Kết quả supplementary, không thay of-record. So sánh ở đây đo ngẫu nhiên hóa mới so với không ngẫu nhiên, không tách riêng tác động của bản vá DEV-018 (U cũ so với U mới).

## 1. Đã làm

Ghép APS/RAPS randomized chạy ngày 29/09 với APS/RAPS không randomized ở lưới 11/09, theo dataset seed 0–199: 12 ô × 2 cặp × 200 seed = 4.800 so sánh ghép cặp. Không chạy lại mô phỏng, không đổi generator, gamma, raw hoặc tài liệu của người khác.

Ở APS, bốn ô ID dễ (id_moderate và long_tail trên hai cây): size thay đổi −63,782% đến −68,703%, precision +143,271% đến +173,936%. Riêng unbalanced_30/id_moderate: size −64,193%. Dưới overconfident_shift, size APS +45,630% đến +50,171%; RAPS +44,081% đến +46,437%. Đây là so APS randomized với APS không randomized, không phải so kích thước với HNCS.

Ở cả tám cặp họ × ô dễ (APS/RAPS × id_moderate/long_tail × hai cây), MM tăng từ +0.043153 đến +0.069842 trên thang 0–1 (tương đối +32.0% đến +58.6%), trong khi IC chỉ tăng +0.006033 đến +0.011417. MCSE của hiệu MM lớn nhất là 0.003108; hiệu MM ở cả tám cặp đều lớn hơn 13 MCSE. Tập nhỏ hơn và precision cao hơn đi kèm bỏ sót nhiều khối lượng chuyên gia hơn, nên không thể diễn giải là lợi ích thuần. Đây là mô tả hiệu ứng và MCSE, không phải kiểm định đã hiệu chỉnh đa so sánh.

Ở bốn ô high_ambiguity và q_mismatch trên hai cây, APS giảm size 21.1–24.3% và tăng precision 34.5–64.1%; RAPS giảm size 11.2–20.4% và tăng precision 31.3–36.0%. IC và MM từng ô vẫn được trình bày trong bảng dưới. Các khoảng là min–max qua các ô, không phải khoảng tin cậy.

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

Theo log thực chạy ngày 14/10/2026 của script verify_numpy v1.0, Python 3.12.14 / NumPy 2.3.5: 48 hash LF khớp; 576 giá trị mean/MCSE và 192 giá trị tương đối/MCSE đạt dung sai 1e-12, lệch lớn nhất 5.6843418860808015e-14. Không chạy lại mô phỏng. Biên nhận hiệu đính và SHA-256 LF của bản này: [V1_6_CHECK](../du_lieu/20261109_WP3B_V1_6_CHECK_v1.0.json).

Tôi kiểm lại 48 hash đầu vào chuẩn LF và 24 cặp phương pháp–ô, mỗi cặp đủ seed 0–199. Script NumPy riêng đọc raw từng ô, không import script impact, không dùng all_runs.csv. Kết quả: 576 giá trị mean/MCSE (hai khối và hiệu ghép cặp), thêm 192 giá trị phần trăm tương đối/MCSE khớp sai số 1e-12. Log thật: [NUMPY_CHECK v1.0](../du_lieu/20261014_WP3B_NUMPY_CHECK_v1.0.txt); mã kiểm: [verify_numpy v1.0](../du_lieu/20261014_WP3B_verify_numpy_v1.0.py).

Log ghi Python và NumPy thực tế của lần phân tích; đây không phải môi trường chạy lại mô phỏng. MCSE = SD mẫu với ddof=1 / sqrt(200). Hiệu ghép cặp dùng hiệu trong từng seed. Phần trăm = 100(mean mới/mean comparator − 1); MCSE phần trăm dùng delta method với covariance ghép cặp, đơn vị điểm phần trăm. Không lấy trung bình các phần trăm từng seed, không hiệu chỉnh đa so sánh.

Script impact_v1.0 ngày 06/10 **cần lịch sử Git** có các commit nguồn trong metadata để kiểm AST bằng git show. Không tuyên bố script này chạy trên archive không có Git. Script verify_numpy mới không gọi Git và chỉ cần cây tệp raw/metadata cùng IMPACT JSON: kiểm số và hash, không thay thế kiểm AST/nguồn sinh dữ liệu. Giữ script impact cũ nguyên trạng.

## 3. Chưa làm được

Biên bản Bá Thành ngày 12/10 v1.6 QĐ2–QĐ3 đã nghiệm thu bản áp và kết quả bổ sung; ARTIFACT_STATUS đã cập nhật. Bá Thành đã xác nhận nhận v1.4 tại biên bản 16/10 v1.7 QĐ2 và áp lời văn theo QĐ1. Theo phiếu tuần 07, Bá Thành đã kiểm số liệu v1.5; chưa nghiệm thu trọn. Chưa được phép tự sửa tài liệu của Thành. Raw lịch sử không có fingerprint dataset; không chứng nhận lại byte-identical dataset từ việc kiểm số. Không đóng DEV-012 hoặc nâng of-record.

## 4. Giả định đã dùng

Giữ cơ sở ghép cặp đã báo trong IMPACT v1.0: cấu hình dataset/runtime/dependency hash và AST tại commit được kiểm bởi script cũ. Hai metadata ghi git_dirty=true, baseline không ghi PYTHONHASHSEED, nên commit không chứng minh đầy đủ working tree lịch sử. Mọi so sánh là supplementary theo DEV-012 phương án A; APS/RAPS ngoài G2, không so kích thước hơn/kém HNCS. Gamma và raw không thay đổi.

## 5. Kết quả âm và giới hạn

Kiểm tra (d), “cùng input”: **PENDING**. Raw không có fingerprint dataset và cả hai khối đều ghi git_dirty = true; seed ghép cặp và số liệu khớp không chứng minh hai dataset giống từng byte.

Ở cả tám cặp họ × ô dễ (APS/RAPS × id_moderate/long_tail × hai cây), MM tăng từ +0.043153 đến +0.069842 trên thang 0–1 (tương đối +32.0% đến +58.6%), trong khi IC chỉ tăng +0.006033 đến +0.011417. MCSE của hiệu MM lớn nhất là 0.003108; hiệu MM ở cả tám cặp đều lớn hơn 13 MCSE. Tập nhỏ hơn và precision cao hơn đi kèm bỏ sót nhiều khối lượng chuyên gia hơn, nên không thể diễn giải là lợi ích thuần. Đây là mô tả hiệu ứng và MCSE, không phải kiểm định đã hiệu chỉnh đa so sánh.

OOD cross-chapter làm giảm precision, đồng thời IC giảm và MM tăng (xem đầy đủ bảng ở mục 1). Overconfident shift làm tăng kích thước tập. Không có bảo đảm OOD hay kết luận lâm sàng. Không kiểm định rằng ảnh hưởng randomization lớn hơn ảnh hưởng chọn họ tập. Số randomized cũ điều kiện trên một vectơ U dùng chung được giữ trong lịch sử; không dùng nó làm số randomized hiện hành.

## 6. Đề xuất cập nhật cho Bá Thành

Bá Thành đã áp lời văn vào tài liệu nhóm tại biên bản 16/10 v1.7 QĐ1. Bản này đáp ứng R4/R5 trong báo cáo của Trí Tâm; không đề nghị áp lại như thể tài liệu nhóm chưa sửa. Hai tiêu đề so sánh mức quan trọng vẫn thuộc quyền Bá Thành quyết; báo cáo này không kiểm định rằng randomization quan trọng hơn chọn họ tập.

Đoạn tổng hợp tiếng Việt để rà:

Ở cả tám cặp họ × ô dễ (APS/RAPS × id_moderate/long_tail × hai cây), MM tăng từ +0.043153 đến +0.069842 trên thang 0–1 (tương đối +32.0% đến +58.6%), trong khi IC chỉ tăng +0.006033 đến +0.011417. MCSE của hiệu MM lớn nhất là 0.003108; hiệu MM ở cả tám cặp đều lớn hơn 13 MCSE. Tập nhỏ hơn và precision cao hơn đi kèm bỏ sót nhiều khối lượng chuyên gia hơn, nên không thể diễn giải là lợi ích thuần. Đây là mô tả hiệu ứng và MCSE, không phải kiểm định đã hiệu chỉnh đa so sánh.

Ở bốn ô high_ambiguity và q_mismatch trên hai cây, APS giảm size 21.1–24.3% và tăng precision 34.5–64.1%; RAPS giảm size 11.2–20.4% và tăng precision 31.3–36.0%. IC và MM từng ô vẫn được trình bày trong bảng dưới. Các khoảng là min–max qua các ô, không phải khoảng tin cậy.

Dưới ood_cross_chapter, precision giảm 24,1–30,8% (APS) và 25,7–32,1% (RAPS), đồng thời IC giảm và MM tăng. Dưới overconfident_shift, size tăng 45,6–50,2% (APS) và 44,1–46,4% (RAPS). Các kết quả mô phỏng bổ sung không chứng minh bảo đảm OOD, không đưa comparator CP vào G2 và không so size hơn/kém HNCS.

English summary: Against the matching non-randomized family, APS reduces size by 63.8–68.7% and increases precision by 143.3–173.9% in the four id_moderate/long_tail cells. However, missed expert mass increases by 0.043–0.070 in all eight family × cell pairs, while intersection coverage increases by only 0.006–0.011. In high_ambiguity/q_mismatch, APS size falls by 21.1–24.3% and precision rises by 34.5–64.1%; RAPS size falls by 11.2–20.4% and precision rises by 31.3–36.0%. OOD precision falls by 24.1–30.8% (APS) and 25.7–32.1% (RAPS). Under overconfident_shift, size rises by 45.6–50.2% (APS) and 44.1–46.4% (RAPS). Ranges are min–max across cells, not confidence intervals. These supplementary comparisons do not replace of-record results or establish that randomization matters more than set-family choice.

Bảng hỗ trợ các câu đề xuất: hiệu tương đối ± MCSE (điểm phần trăm). Các khoảng trong đoạn văn là min–max qua các ô, không phải khoảng tin cậy.

| Ô | Họ | Chỉ số | Thay đổi % | MCSE (điểm %) |
|---|---|---|---:|---:|
| unbalanced_30__id_moderate | APS | average_set_size | -64.193494 | 0.455143 |
| unbalanced_30__id_moderate | APS | set_precision | +143.271358 | 1.992698 |
| unbalanced_30__id_moderate | RAPS | average_set_size | -56.846690 | 0.468676 |
| unbalanced_30__id_moderate | RAPS | set_precision | +123.558992 | 1.453993 |
| unbalanced_30__long_tail | APS | average_set_size | -66.967707 | 0.414081 |
| unbalanced_30__long_tail | APS | set_precision | +154.901645 | 2.022494 |
| unbalanced_30__long_tail | RAPS | average_set_size | -58.262978 | 0.414684 |
| unbalanced_30__long_tail | RAPS | set_precision | +127.542159 | 1.342021 |
| unbalanced_30__ood_cross_chapter | APS | set_precision | -30.750408 | 0.875997 |
| unbalanced_30__ood_cross_chapter | RAPS | set_precision | -32.097123 | 0.863605 |
| unbalanced_30__overconfident_shift | APS | average_set_size | +45.630206 | 1.669479 |
| unbalanced_30__overconfident_shift | RAPS | average_set_size | +44.081216 | 1.625018 |
| unbalanced_40__id_moderate | APS | average_set_size | -63.782043 | 0.464792 |
| unbalanced_40__id_moderate | APS | set_precision | +150.708375 | 2.127535 |
| unbalanced_40__id_moderate | RAPS | average_set_size | -54.957130 | 0.458374 |
| unbalanced_40__id_moderate | RAPS | set_precision | +125.365701 | 1.454908 |
| unbalanced_40__long_tail | APS | average_set_size | -68.702652 | 0.407364 |
| unbalanced_40__long_tail | APS | set_precision | +173.935560 | 2.626209 |
| unbalanced_40__long_tail | RAPS | average_set_size | -58.294095 | 0.424799 |
| unbalanced_40__long_tail | RAPS | set_precision | +136.135931 | 1.614284 |
| unbalanced_40__ood_cross_chapter | APS | set_precision | -24.053598 | 0.915248 |
| unbalanced_40__ood_cross_chapter | RAPS | set_precision | -25.699511 | 0.928431 |
| unbalanced_40__overconfident_shift | APS | average_set_size | +50.170965 | 1.691715 |
| unbalanced_40__overconfident_shift | RAPS | average_set_size | +46.437301 | 1.638974 |

AI hỗ trợ tính lại, tổng hợp và soạn bản này. Trí Tâm kiểm và gửi; Bá Thành quyết sửa tài liệu. Bản v1.4 đã được xác nhận nhận; v1.6 chưa có biên nhận hoặc phê duyệt mới.
