# WP2 — Đối chiếu toàn văn v0.3 — Trí Tâm — 2026-09-12

AI-assisted theo ủy quyền Trí Tâm; không phải hai lượt đọc độc lập của con người.

Đối chiếu toàn văn: target, thuật toán, phát biểu điều kiện bảo đảm, thực nghiệm và giới hạn. Không kiểm chứng độc lập mọi chứng minh và không chạy mã nguồn của các bài.

Tệp retrieval ghi trạng thái tại lúc tải, không phải trạng thái rà hiện hành. Kết quả rà nằm trong tài liệu này và fulltext_notes v0.3. Nguồn PDF được nhận diện bằng URL và SHA-256; cache PDF cục bộ không đưa lên Git.

## WP2-001 — include

[Toàn văn](https://proceedings.mlr.press/v204/javanmardi23a/javanmardi23a.pdf) · SHA-256 `2eb208f1c91266f58aef18a1fef120c6330a4416b0678e577f5637f0b0e2ff2f`

Phần đối chiếu: §3, Theorems 1–3; §4 thực nghiệm.

**Target:** Một nhãn đúng ẩn trong tập ứng viên S

**Output:** Tập nhãn phẳng

**Guarantee:** Max-score: coverage nhãn ẩn dưới exchangeability. All-score và mean-score cần thêm điều kiện; min-score không có cùng bảo đảm.

**Hierarchy:** Không dùng cây nhãn

**Multiple risks:** Không kiểm đồng thời intersection và mass

**Medical context:** MNIST và các bộ partial-label; không xác nhận lâm sàng

**Code/data:** https://github.com/pwhofman/conformal-partial-labels ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (a): partial-label CP. Nhãn sai trong S không đồng nghĩa nhãn acceptable. Partial-max trong repo là bản thích nghi trên lưới, không tái lập toàn bộ pipeline bài.

## WP2-002 — include

[Toàn văn](https://arxiv.org/pdf/2307.09302v2) · SHA-256 `a4aaa65a194a2cb0a03602a2010334517ef3051f561235e588f1a23d78b802e8`

Phần đối chiếu: §2–3.4; §4.1.

**Target:** Phân phối plausibility tổng hợp từ người gán nhãn

**Output:** Tập nhãn phẳng

**Guarantee:** Algorithm 1: marginal 1-alpha với m=1; 1-2alpha với m>=2, exchangeable (X,B). Các mẫu cùng X phụ thuộc; Algorithm 2 ECDF là biến thể khác.

**Hierarchy:** Không dùng cây

**Multiple risks:** Không đồng thời hai rủi ro DART

**Medical context:** Dermatology và CIFAR-10H

**Code/data:** Thuật toán/toàn văn công khai; chưa chạy code tác giả

**Khác gì DART-ICD:** Giữ (a): ambiguous ground truth. Bảo đảm theo phân phối tổng hợp, không tự suy ra phân phối đúng hay đồng thời intersection/mass.

## WP2-003 — include

[Toàn văn](https://arxiv.org/pdf/2411.04852v2) · SHA-256 `6568bd946c7e2f55536d6bcf96ae3f4020ba5b8ea654e2f699b1b897239860be`

Phần đối chiếu: §2–5; Propositions 4 và 7.

**Target:** Vector plausibility Lambda

**Output:** Vùng credal lồi; tập IHDS

**Guarantee:** Exchangeable (X,Lambda): vùng chứa Lambda với xác suất >=1-alpha. Bài phát biểu IHDS label coverage >=(1-alpha)(1-delta); chưa kiểm độc lập toàn bộ chứng minh.

**Hierarchy:** Không dùng cây

**Multiple risks:** Hai mức alpha/delta không phải hai loss DART

**Medical context:** Dermatology ba lớp và CIFAR-10H

**Code/data:** Toàn văn công khai; code chưa xác minh. Thuật toán tập con có chi phí tổ hợp.

**Khác gì DART-ICD:** Giữ (a): credal target. Đầu ra chính là vùng phân phối; chưa có baseline credal trong repo. Năm xuất bản cần rà thư mục: preprint 2024, không mặc nhiên giữ năm 2025 của phiếu cũ.

## WP2-004 — include

[Toàn văn](https://arxiv.org/pdf/2501.19038v3) · SHA-256 `c9b093a61cbe6ca1cfd5e30b96389abce2489d29a425537b1e1fcb4f459fbcf2`

Phần đối chiếu: §2.3 Theorem 2.1; §3–5.

**Target:** Một nhãn lá đúng

**Output:** Hợp các nút cây với representation complexity <=r

**Guarantee:** Họ tập lồng nhau, có endpoint đầy đủ, exchangeable (X,Y,U): marginal coverage 1-alpha với calibrator CP gốc.

**Hierarchy:** Có cây nhãn

**Multiple risks:** Một coverage risk

**Medical context:** CIFAR, Caltech, PlantCLEF, AMB và DBpedia; chưa chứng minh lâm sàng

**Code/data:** Thuật toán công khai; repo dùng tree knapsack đã kiểm exhaustive

**Khác gì DART-ICD:** Giữ (b): complexity trên cây. CRSVP trong repo dùng dual CRC và tối ưu tương đương mục tiêu, không dùng nguyên calibrator ngẫu nhiên của bài.

## WP2-005 — include

[Toàn văn](https://arxiv.org/pdf/2208.02814v4) · SHA-256 `32c3b9689cb69dbec96ce87ba8b0fe98293bb1c9a59247480b16dbae6aa37df2`

Phần đối chiếu: §2 Theorem 1; §4.3 Proposition 5.

**Target:** Loss bị chặn, đơn điệu theo mức tập

**Output:** Họ dự đoán được hiệu chỉnh rủi ro

**Guarantee:** Exchangeability, loss không tăng/right-continuous, endpoint hợp lệ: kiểm soát kỳ vọng loss qua (n Rhat+B)/(n+1). Không phải bảo đảm xác suất cao trên calibration.

**Hierarchy:** Có ví dụ graph distance

**Multiple risks:** Có: §4.3 kết hợp nhiều loss bằng ngưỡng lớn nhất

**Medical context:** Ví dụ polyp segmentation và nhiều miền

**Code/data:** https://github.com/aangelopoulos/conformal-risk ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (b): nền tảng CRC. Kết hợp nhiều loss đã có trong tài liệu; không coi riêng dual-risk là đóng góp mới.

## WP2-006 — include

[Toàn văn](https://arxiv.org/pdf/2101.02703v3) · SHA-256 `082cb7f952b4a4f91ad184a394ebe3766e66a1ccc4c7bbb295b2f7b7994a7983`

Phần đối chiếu: §2 Theorem 1; §3; §5.3–5.4.

**Target:** Rủi ro dự đoán chọn trước

**Output:** Risk-controlling prediction sets

**Guarantee:** Dữ liệu calibration i.i.d., họ lồng nhau/loss đơn điệu, UCB hợp lệ và điều kiện liên tục: Pcal(R<=alpha)>=1-delta. Biến thể CLT là tiệm cận.

**Hierarchy:** Có WordNet/ImageNet

**Multiple risks:** Không tự suy ra đồng thời hai loss của DART

**Medical context:** Polyp segmentation; protein và thị giác

**Code/data:** Thuật toán công khai; chưa chạy code tác giả

**Khác gì DART-ICD:** Giữ (b): RCPS. Xác suất cao theo calibration khác kiểm soát kỳ vọng của CRC; không tráo alpha/delta giữa hai khung.

## WP2-007 — include

[Toàn văn](https://arxiv.org/pdf/2110.01052v5) · SHA-256 `a43d0f089add075ecb4c74f71c9eb6a648e020edc70139b19360d6e717ddc0e2`

Phần đối chiếu: §2.1 Theorem 1; §2.4 Proposition 6; ví dụ segmentation.

**Target:** Một hoặc nhiều rủi ro trên lưới tham số

**Output:** Tập tham số vượt kiểm định rủi ro

**Guarantee:** P-values hợp lệ và FWER <=delta cho H: R>alpha: kiểm soát đồng thời các tham số được nhận. Không cần loss đơn điệu.

**Hierarchy:** Không phải cơ chế đóng cây DART

**Multiple risks:** Có: max p-value cho các rủi ro thành phần

**Medical context:** Ví dụ instance segmentation; không dùng làm bằng chứng ICD

**Code/data:** https://github.com/aangelopoulos/ltt ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (b): multi-risk đã có. DART cần phân biệt target chuyên gia/cây, không tuyên bố mới từ việc kiểm nhiều rủi ro.

## WP2-008 — include

[Toàn văn](https://proceedings.neurips.cc/paper/2020/file/244edd7e85dc81602b7615cd705545f5-Paper.pdf) · SHA-256 `8aba157b6e4a6b3ff539053014c4d9e8aee832856bf74e9c3166303ed899f25f`

Phần đối chiếu: §2.2–2.3 Algorithm 1, Theorems 1–2; §4.

**Target:** Một nhãn phân lớp

**Output:** Tập APS theo tổng xác suất có ngẫu nhiên

**Guarantee:** Split CP: exchangeability, thuật toán học bất biến hoán vị và U độc lập cho marginal >=1-alpha. Conditional adaptivity không phải bảo đảm conditional tổng quát.

**Hierarchy:** Phẳng

**Multiple risks:** Một coverage risk

**Medical context:** Mice protein và MNIST; không xác nhận lâm sàng

**Code/data:** https://github.com/msesia/arc ; chưa chạy lại

**Khác gì DART-ICD:** Giữ ngoại lệ nền tảng: APS. APS family trong repo khác flat_mass; không dùng tên hai phương pháp thay nhau.

## WP2-009 — include

[Toàn văn](https://arxiv.org/pdf/2009.14193v5) · SHA-256 `ca78c0ab20b95151db93e75f0fed5ef88faf180023b80d36c9e671034bc43f85`

Phần đối chiếu: §2.2 Proposition 1, Algorithm 3; §3–5.

**Target:** Một nhãn phân lớp

**Output:** Tập RAPS có regularization sau k_reg

**Guarantee:** i.i.d. (X,Y,U): marginal >=1-alpha; điều kiện bổ sung cho upper bound. Tham số regularization chọn bằng tập tuning riêng.

**Hierarchy:** Phẳng

**Multiple risks:** Một coverage risk

**Medical context:** ImageNet/ImageNetV2; không dữ liệu lâm sàng

**Code/data:** Bài và thuật toán công khai; chưa chạy code tác giả

**Khác gì DART-ICD:** Giữ ngoại lệ nền tảng: RAPS. Regularization khác tree complexity và không kiểm khối lượng ý kiến chuyên gia.

## WP2-010 — include

[Toàn văn](https://raw.githubusercontent.com/mlresearch/v286/main/assets/fuchs25a/fuchs25a.pdf) · SHA-256 `ed14a25d67b984de272cf022bed0ebe5b1bc0f7cfc8efd7a5db05ec043b01ad4`

Phần đối chiếu: §4.1–4.3 Theorems 4.1, 4.4; §5.

**Target:** Tập ứng viên chứa một nhãn đúng ẩn

**Output:** Làm sạch S bằng giao với tập conformal

**Guarantee:** Bound điều chỉnh cần giả định Bernstein, consistency/ERM và điều kiện về mô hình. Alpha thực dụng dùng xấp xỉ các hằng số chưa biết; không có bảo đảm 1-alpha tùy ý cho mọi PLL.

**Hierarchy:** Không dùng cây

**Multiple risks:** Không dual-risk

**Medical context:** MNIST, CIFAR, SVHN và các bộ PLL

**Code/data:** https://github.com/mathefuchs/pll-with-conformal-candidate-cleaning ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (a): candidate cleaning. Bước huấn luyện/làm sạch khác mục tiêu xuất tập acceptable DART.

## WP2-011 — include

[Toàn văn](https://proceedings.mlr.press/v204/lienen23a/lienen23a.pdf) · SHA-256 `8dfb1ca5d4fc35a0f2df2c4f1d62a3b320f510541ebdbf7bbe77a45b2198be0e`

Phần đối chiếu: §3.2–4.2 Theorem 1; §5.

**Target:** Nhãn chính xác ít và dữ liệu chưa gán nhãn

**Output:** Credal pseudo-labels cho self-training

**Guarantee:** Conformal possibility validity có điều kiện calibration hợp lệ; Theorem 1 về KL projection. Không suy ra bảo đảm hai rủi ro cho toàn bộ vòng lặp học.

**Hierarchy:** Không dùng cây

**Multiple risks:** Không dual-risk

**Medical context:** CIFAR/SVHN/STL; không dữ liệu y khoa

**Code/data:** https://github.com/julilien/C2S2L ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (a): đối chiếu credal uncertainty. Pseudo-label để học khác q_sup do chuyên gia cung cấp.

## WP2-012 — include

[Toàn văn](https://ojs.aaai.org/index.php/AAAI/article/download/33853/36008) · SHA-256 `e70620b2fe02b35d129661483cf9f69744b59a51610f7c830789bb8b8df18d80`

Phần đối chiếu: Algorithm 1; Theorem 0.1 và chứng minh; phần thực nghiệm.

**Target:** Tập partial labels với nhãn giả argmax

**Output:** Tập CP-PLL theo cumulative scores

**Guarantee:** Bài phát biểu bound dưới uniform flipping và điều kiện giữ thứ hạng. Chứng minh dùng bước conditional-on-X cần rà thêm; không coi là bảo đảm marginal phổ quát cho mọi nhiễu.

**Hierarchy:** Không dùng cây

**Multiple risks:** Không dual-risk

**Medical context:** CIFAR-10/100 và long-tail

**Code/data:** https://github.com/kalpiree/CP-PLL ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (a), kèm cờ rà lý thuyết. Không đồng nhất CP-PLL với partial-max đã cài.

## WP2-013 — include

[Toàn văn](https://arxiv.org/pdf/2508.13288v1) · SHA-256 `1383d72ffcc1be7bc5bca71cf24a51fcb480c89617c9ecf798b89bc63f25b7cf`

Phần đối chiếu: Theorem 1; thuật toán pruning; phần thực nghiệm.

**Target:** Một nhãn lá trong phân cấp

**Output:** No-overlapping-leaf cover gồm nút phân cấp

**Guarantee:** Calibration cho từng cover và Bonferroni alpha/m khi lựa chọn giữa m cover. Ground-truth leaf phải thuộc hậu duệ nút được chọn.

**Hierarchy:** Có phân cấp và pruning

**Multiple risks:** Hiệu chỉnh nhiều lựa chọn khác nhiều loss

**Medical context:** DBpedia14, ImageNet1K, GTZAN

**Code/data:** Thuật toán công khai; code chưa xác minh

**Khác gì DART-ICD:** Giữ (b): hierarchical CP. Không có target bất đồng chuyên gia hay đồng thời intersection/mass.

## WP2-014 — include

[Toàn văn](https://arxiv.org/pdf/2602.20151v1) · SHA-256 `099ff363853ea8150dfafb2b23e17a5137c4b5dbdb911db9b1e193b9de4d42dd`

Phần đối chiếu: Theorem 1; §2.4 bootstrap; §3.

**Target:** Bounded loss có thể không đơn điệu

**Output:** Tham số/họ dự đoán có điều chỉnh stability

**Guarantee:** Thuật toán đối xứng, exchangeability và beta-stability so với A*: reference loss <=alpha-beta cho kỳ vọng test loss <=alpha. Bootstrap beta cần điều kiện riêng.

**Hierarchy:** Không cơ chế đóng cây DART

**Multiple risks:** Nhiều tham số không tự đồng nghĩa nhiều rủi ro

**Medical context:** Tumor segmentation và ImageNet; ví dụ multigroup

**Code/data:** https://github.com/aangelopoulos/nonmonotonic-crc ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (b): mở rộng CRC. Không dùng ước lượng stability thực dụng như guarantee hữu hạn mẫu vô điều kiện.

## WP2-015 — include

[Toàn văn](https://arxiv.org/pdf/2608.26529v1) · SHA-256 `578593e3d76ef97ca96fc137f7a63d652c0b95ca0085a5970e2d8b1473621662`

Phần đối chiếu: §3–5 Algorithm 1; Appendix C.5 Theorem 2.

**Target:** Điểm từ nhiều LLM judges; preference A/B của người

**Output:** A/B hoặc abstain bằng MC3

**Guarantee:** Bài dùng CRC sau bước học ratios. Việc dùng cùng calibration để học ratios và lập luận exchangeability có điều kiện cần rà độc lập trước khi chấp nhận guarantee tổng quát.

**Hierarchy:** Không cây

**Multiple risks:** Nhiều tiêu chí đánh giá không tự bảo đảm đồng thời nhiều loss

**Medical context:** PANEL: đối thoại và preference; không bác sĩ/y khoa

**Code/data:** https://huggingface.co/datasets/EstellaCheng42/panel ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (c) làm đối chiếu phương pháp nhiều judge, kèm cờ rà lý thuyết. Không gọi LLM judges là chuyên gia lâm sàng.

## WP2-016 — include

[Toàn văn](https://www.jmlr.org/papers/volume25/23-0253/23-0253.pdf) · SHA-256 `f0fbdf4bff0c55738d71ce72bb1946cb7ab02ae21668730de408530b4290048c`

Phần đối chiếu: §2.2 Algorithm 1, Theorem 9; §5.

**Target:** Weak set W tương thích phép quan sát yếu

**Output:** Tập dự đoán giao với W

**Guarantee:** i.i.d. (X,Y,phi), score độc lập calibration, min-score trên W: P(C giao W khác rỗng)>=1-alpha. Không phải strong coverage nhãn ẩn.

**Hierarchy:** Structured outputs, không đóng cây DART

**Multiple risks:** Một weak coverage risk

**Medical context:** Ranking, matching, regression; chưa xác nhận ICD

**Code/data:** Toàn văn JMLR công khai; code chưa xác minh

**Khác gì DART-ICD:** Giữ (a): weak coverage gần intersection DART. Chưa có q_sup mass và hai ràng buộc đồng thời.

## WP2-017 — include

[Toàn văn](https://arxiv.org/pdf/2007.03114) · SHA-256 `5d88a7e84fcb0d43ed7ecdef9e80b7b279caef0dad2d836180fb9e5ce3664326`

Phần đối chiếu: §4 Assumption 4.1, Theorem 4.3; §5–7.

**Target:** Tập nhãn acceptable qua admission function g

**Output:** Tập dự đoán, cascade để giảm tính toán

**Guarantee:** g xác định, không lỗi, Y thuộc A_g thuộc tập acceptable; exchangeability cho P(C giao A_g khác rỗng)>=1-epsilon. Cascade có correction nhiều scorer.

**Hierarchy:** Cascade scorer không phải taxonomy

**Multiple risks:** FWER qua scorer khác dual target risk

**Medical context:** QA, FEVER và ChEMBL drug screening

**Code/data:** https://github.com/ajfisch/conformal-cascades ; chưa chạy lại

**Khác gì DART-ICD:** Giữ (a): expanded admission. Có weak intersection, chưa có expert mass hoặc đóng cây ICD.

## WP2-020 — include

[Toàn văn](https://arxiv.org/pdf/2502.18050v1) · SHA-256 `adcc63ef446dd94538d15d9b1f4a8be0d006f921900fce19a15bbca82be12e73`

Phần đối chiếu: §3; §4.2–4.3; §5–6.

**Target:** Nhãn medical text; epistemic/aleatoric uncertainty

**Output:** Classifier kèm từ chối theo HUQ/HUQ-2

**Guarantee:** Đánh giá ranking uncertainty và selective prediction thực nghiệm; không thấy định lý finite-sample conformal cho HUQ-2 trong phương pháp.

**Hierarchy:** Nhãn ICD không tự nghĩa là đóng cây

**Multiple risks:** Kết hợp uncertainty khác kiểm đồng thời hai loss

**Medical context:** MIMIC-III/IV và dữ liệu outpatient riêng

**Code/data:** MIMIC cần quyền truy cập; outpatient không công khai; chưa chạy code tác giả

**Khác gì DART-ICD:** Giữ (c): selective medical text. So bối cảnh và phép từ chối, không gán guarantee CP/dual CRC cho HUQ-2.

## Hai bài chuyển sang tài liệu nền

- **WP2-018 — exclude:** Đồng ý consensus: giữ làm nền tảng nonexchangeability, ngoài ma trận đối chiếu target/hierarchy/medical hiện tại. Không dùng để tuyên bố guarantee OOD tùy ý. [Toàn văn](https://arxiv.org/pdf/2202.13415v5)

- **WP2-019 — exclude:** Đồng ý consensus: bất đồng người gán nhãn trong NLP là nền tảng; không phải conformal/medical trong phạm vi ma trận chính. [Toàn văn](https://aclanthology.org/2021.naacl-main.204.pdf)

