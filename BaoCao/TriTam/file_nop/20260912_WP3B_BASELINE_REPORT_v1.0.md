# Báo cáo WP3 bổ sung — Trí Tâm — 2026-09-12 — v1.0

## 1. Đã làm

Chạy đủ **12 ô × 200 seed × 19 phương pháp = 45.600 dòng**, vào thư mục mới `results/wp3b_confirmatory_20260911/`. Dùng seed 0–199, calibration 150, test 300, alpha 0,1, delta 0,2, gamma từ tệp đã khóa. Không chọn lại gamma, không ghi đè kết quả cũ và không đọc `all_runs.csv`.

Kết quả cấu trúc đạt: metadata đủ trường, mọi phương pháp trong mỗi ô đủ seed, MCSE ghép cặp kiểm lại độc lập, nhãn `exploratory` **tự tắt**. Tuy nhiên, khối mới **không tái lập nguyên số liệu run-level của khối cũ**. Probe đã xác nhận một nguyên nhân có thể gây sai khác: bộ sinh annotator phụ thuộc thứ tự duyệt `frozenset`, mà thứ tự này phụ thuộc Python hash seed. Cần rà trước khi thay thế kết quả of-record; chi tiết ở mục 5. Báo cáo này không đánh đồng hoàn thành chạy với nghiệm thu khoa học.

Đã lập [bảng số đo đặt cạnh nhau](20260912_WP3B_SIDE_BY_SIDE_v1.0.md) cho đủ 228 dòng phương pháp/ô, luôn hiển thị **intersection_coverage và missed_expert_mass**, cùng kích thước tập và độ phức tạp cây. Mean và MCSE tính trên 200 giá trị theo seed, không coi 60.000 ca test là 60.000 lần chạy độc lập.

DEV-006 đủ điều kiện đóng **phần bổ sung metadata cho lượt chạy mới**. Dữ liệu cũ thiếu metadata vẫn giữ nguyên; đóng DEV-006 không đồng nghĩa đóng lỗi tái lập mới hay duyệt kết luận khoa học.

## 2. Cách kiểm chứng

Lệnh đã thực thi từ gốc repo:

```powershell
.venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260911_WP3B_run_v1.0.py
.venv/Scripts/python.exe experiments/decision_report.py --runs results/wp3b_confirmatory_20260911 --output-dir results/wp3b_confirmatory_20260911/primary_decision
.venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260912_WP3B_verify_report_v1.0.py
.venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260912_WP3B_hashseed_probe_v1.0.py
```

Lệnh chạy toàn lưới chỉ dùng cho thư mục chưa tồn tại; không chạy lại nguyên lệnh để nối tiếp hay ghi đè. Output thật, hash và số đo chi tiết: `../du_lieu/20260912_WP3B_VERIFICATION_v1.0.json`. Log từng ô nằm ngay trong thư mục lưới. Kiểm thử trước chạy: `../du_lieu/20260911_WP3B_TESTS_v1.0.txt` ghi 130 tests, OK.

| Ô F4 | Kiểm trên lưới mới | Kết quả |
|---|---|---|
| 1 | Mean và MCSE cho mọi hiệu ghép cặp | 1.512 dòng; tự tính SD hiệu theo seed / sqrt(200) và so lại đều đạt |
| 2 | Seed và tính ghép cặp | Mỗi method/cell đủ 0–199, không trùng; dữ liệu sinh một lần mỗi split trước vòng phương pháp. Probe cùng process giữ nguyên 14 phương pháp khi thêm phương pháp mới |
| 3 | Họ tập qua build_family_sequence | Mã tính toán không đổi; source hash khớp giữa cả 12 ô. CP thay calibrator, không tạo họ tập riêng |
| 4 | Gamma khóa | Từng dòng HNCS khớp selected_gamma; hash LOCKED_PARAMETERS và configs giữ nguyên |
| 5 | Đủ seed, tự tắt exploratory | 1.512 dòng n_paired=200, status=supplementary_estimates_pending_scientific_review |
| 6 | Không thêm hàm verdict | Bảng bổ sung không có verdict. Bảng primary dùng nguyên decision_report, kế thừa sửa DEV-005 |
| 7 | Raw và provenance | 12 raw blocks + metadata + SHA-256; không dùng file gộp |
| 8 | Ngưỡng resolvability | Chỉ primary dùng ngưỡng sẵn có 2 MCSE và relevance 5%; không đổi, không áp verdict cho CP |

Metadata từng ô có git_commit, git_dirty, UTC start/end, elapsed_seconds, source/config hash, config snapshot, phiên bản Python/NumPy và thiết lập chạy. Git HEAD chuyển từ `1bd2026` sang `d222013` khi người dùng pull giữa lượt; diff không đổi mã tính toán, cấu hình hoặc gamma. Tất cả source hashes giữa 12 ô khớp nhau và khớp checkout đã kiểm. `git_dirty=true` được giữ trung thực.

Lượt chạy bắt đầu 11/09 và kết thúc 12/09. Riêng ô 40/ood có thời gian lịch kéo dài qua lúc phiên bị gián đoạn; elapsed_seconds không phải benchmark CPU thuần và không dùng để xếp hạng tốc độ baseline.

**Cách đọc đã áp dụng theo điều kiện DEV-008:**

- `lac_dual` và các họ dual CRC: cùng hai ràng buộc, có thể đọc hiệu ghép cặp như tác động của họ tập trong lưới hiện tại. Kích thước `lac_dual - flat_dual` âm ở 10 ô và dương ở cả hai ô q_mismatch; không có lợi thế đồng nhất. Đọc kèm rủi ro, precision và burden trong dữ liệu đầy đủ, không chọn riêng kết quả thuận lợi.
- CP đặt cạnh dual CRC: bảng phụ lục in cả hai thành phần rủi ro trên từng dòng. Không xếp hạng CP so với HNCS bằng kích thước tập. File long-format `analysis/baseline_paired_comparisons.csv` là output máy của helper cũ; không dùng các hiệu CP–dual ở đó làm kết luận tác động họ tập. Bảng đặt cạnh nhau là cách trình bày khoa học của báo cáo.
- `set_min_cp` nhắm giao khác rỗng; `partial_max_cp` nhắm chứa toàn bộ supported; MC-CP nhắm khối lượng plausibility kỳ vọng. Các mục tiêu này khác nhau. Grid tạo ties và có thể làm CP bảo thủ; đây là adaptation, không phải tái lập nguyên pipeline tác giả.
- CP bị loại khỏi vai trò primary/G2 bởi `_method_role`; probe kiểm các dòng CP đều trả None. Không đổi PAIRINGS hoặc `_cell_decision`.

Bảng primary mới giữ nguyên phân loại chính HNCS-vs-flat và HNCS-vs-CRSVP của 12 ô: HNCS-vs-flat beneficial ở hai q_mismatch, neutral ở 10 ô. Có **5 ô giá trị verdict theo metric** khác bảng cũ tại hai cell; không tuyên bố byte hoặc mọi giá trị quyết định đều tái lập. Không dùng lưới bổ sung này tự thay bảng of-record hay chốt lại G2.

## 3. Chưa làm được

Chưa xác định đầy đủ môi trường/hash seed của lượt xác nhận lịch sử; metadata cũ không đủ thông tin. Chưa chứng minh hash seed là nguyên nhân duy nhất của mọi khác biệt. Chưa sửa thứ tự duyệt bộ sinh hoặc chạy lại validation/confirmatory theo một quy tắc mới, vì việc đó cần được thống nhất cùng gamma đã khóa. Lưới hiện tại dùng PYTHONHASHSEED=0 qua runner và có thể rà tiếp trong môi trường đã ghi nhận.

F-01 chưa có xác nhận quy tắc chung từ Minh Hiền. [Đề xuất phép so F-01](20260911_F01_COMPARISON_PROTOCOL_v1.0.md) tách raw bytes, LF-only bytes và keyed CSV. Không gửi tin thay người dùng và không tự ghi là hai bên đã thống nhất. Credal baseline chưa được cài; các baseline hiện có không thay thế nó.

Cổng manifest cuối phiên chưa đạt: có tệp mới và hash chưa khớp, gồm cả artifact lịch sử không sửa trong phiên. Log thật: `../du_lieu/20260912_MANIFEST_CHECK_v1.0.txt`. Không tự tái sinh MANIFEST để làm mất dấu sai lệch; cần người phụ trách governance rà nguồn/hash trước khi phát hành.

## 4. Giả định đã dùng

Điều kiện duyệt DEV-008 do Bá Thành xác nhận, cấu hình 200/150/300 và gamma không đổi. Trường pending trong comment cấu hình là dấu lịch sử, không chỉnh nó để đổi hash giữa lượt. Approval/preflight và DEV-008 lưu điều kiện thực tế.

PYTHONHASHSEED=0 được đặt ở wrapper trước khi khởi động từng process. Điều này cố định thứ tự hash trong runtime hiện tại, không bảo đảm cùng thứ tự qua mọi phiên bản Python. Tính ghép cặp trong một dataset được giữ, nhưng seed NumPy giống nhau chưa đủ để kết luận dataset lịch sử giống nhau.

Tất cả dữ liệu là mô phỏng. OOD chỉ báo số đo thực nghiệm, không bảo đảm. MCSE là độ biến thiên Monte Carlo giữa seed, không phải mức bảo đảm conformal hay điều chỉnh đa kiểm định.

## 5. Kết quả âm / điều không như mong đợi

Đối chiếu 33.600 dòng phương pháp có trong khối cũ phát hiện 320.314 giá trị trường chung khác nhau. Đây không chỉ là lỗi xuống dòng hoặc làm tròn F-01. Ví dụ flat_dual, cây 30, high_ambiguity, seed 0: intersection_coverage cũ 0,9666667, mới 0,9633333. Kích thước giống nhau không chứng minh dữ liệu giống nhau.

`simulation._simulate_annotators` dùng `rng.random()` trong vòng duyệt `latent_supported` là frozenset chưa sắp thứ tự. Probe tách process giữ NumPy seed 0, đổi PYTHONHASHSEED 0 sang 1: fingerprint dữ liệu thay đổi. Hai process hash 0 lặp lại khớp, số đo flat hash 0 khớp lưới mới; thêm 5 phương pháp vẫn giữ nguyên phương pháp cũ trong cùng process. Bằng chứng: `../du_lieu/20260912_WP3B_HASHSEED_PROBE_v1.0.json`. Ghi nợ tái lập riêng; không sửa số liệu hoặc manifest để che sai khác.

LAC dual không cho kích thước giảm ở q_mismatch. OOD vẫn có vấn đề coverage; xem đầy đủ các ô trong phụ lục. Giữ các kết quả này trong báo cáo.

F-01 là vấn đề khác: Python 3.10 của log Hiền và Python 3.13 của Tâm có khác biệt cách cộng float, có thể tái hiện chữ số làm tròn baseline_mean. Đề xuất so chung vẫn chờ hai bên xác nhận; không gộp lỗi sinh dữ liệu mới vào F-01.

## 6. Đề xuất việc tiếp theo

Bá Thành và Minh Hiền rà lỗi phụ thuộc hash seed trước khi chấp nhận kết quả mới thay of-record. Chốt cách cố định thứ tự sinh dữ liệu và phạm vi tái chạy; nếu sửa generator thì phải đánh giá tác động lên validation/gamma, không chỉ chạy lại ô có kết quả bất lợi. Giữ nguyên mọi artifact lịch sử.

Trí Tâm gửi protocol F-01 cùng JSON kiểm chứng để Minh Hiền chạy cùng môi trường/inputs và xác nhận phép so. DEV-006 đóng phần metadata mới, nhưng DEV-008 vẫn chờ rà kết quả bổ sung và vấn đề tái lập mới chưa đóng.
