# WP2 — Gói đề xuất để Trí Tâm duyệt

Hoàn thiện ngày **17/09/2026**, sau yêu cầu làm hết phần còn lại rồi người dùng kiểm tra. Trạng thái: **bản nháp chờ duyệt**, không ghi thêm phê duyệt thay người dùng.

## 1. Phạm vi đã chuẩn bị

- Đã xuất đủ 15 truy vấn PubMed và 15 arXiv theo protocol v1.1; registry có 668 mã.
- 28 quyết định đã được Trí Tâm duyệt trước đó được giữ: 26 include, 2 exclude. Đây là chấp thuận gợi ý AI, không chứng minh đọc độc lập.
- Toàn bộ 640 mã còn lại có đề xuất: **152 include, 472 exclude, 16 uncertain**. Cột decision/reason và approved_by/on của các mã này còn trống.
- Căn cứ lượt sàng lọc chính: 269 title/abstract, 371 title_only. Phần lớn tiêu đề ngoài miền là vật lý, vật liệu, cấu dạng phân tử hoặc Conformer. Không nói đã đọc abstract/toàn văn cho dòng chỉ rà tiêu đề.
- Mẫu 48/472 đề xuất loại đã được AI rà lại abstract riêng; người kiểm tay vẫn phải ghi kết quả thật. Hai lượt của AI không phải hai người đọc độc lập.

## 2. Tệp để kiểm tra

| Tệp | Mục đích |
|---|---|
| [Phiếu Trí Tâm v0.6](../du_lieu/20260919_WP2_SCREENING_TriTam_v0.6.csv) | 668 dòng; quyết định đã duyệt và đề xuất chờ duyệt ở các cột khác nhau |
| [Phiếu Bá Thành v0.5](../du_lieu/20260919_WP2_SCREENING_BaThanh_v0.5.csv) | Giữ nguyên 630 dòng cũ, thêm 38 dòng trống decision |
| [Mẫu kiểm loại dự kiến](../du_lieu/20260917_WP2_EXCLUSION_AUDIT_DRAFT_v0.2.csv) | 48 dòng, có lý do AI và cột kiểm tay trống; không phải phiếu mù |
| [Hướng dẫn đọc mù v0.2](20260917_WP2_BAN_GIAO_DOC_MU_v0.2.md) | Gói 30 title/abstract riêng, chưa gửi |
| [Biên nhận kiểm tra](../du_lieu/20260917_WEEK01_VERIFICATION_v0.2.json) | Kiểm mã, phê duyệt, nguồn, mẫu và hash |

Danh sách đề xuất dễ đọc, mỗi phần dưới 200 dòng:

- [Phần 1: WP2-021–WP2-123 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan01_v0.1.md)
- [Phần 2: WP2-124–WP2-224 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan02_v0.1.md)
- [Phần 3: WP2-225–WP2-324 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan03_v0.1.md)
- [Phần 4: WP2-325–WP2-425 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan04_v0.1.md)
- [Phần 5: WP2-426–WP2-526 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan05_v0.1.md)
- [Phần 6: WP2-527–WP2-628 (100 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan06_v0.1.md)
- [Phần 7: WP2-629–WP2-668 (40 đề xuất)](20260917_WP2_DE_XUAT_SANG_LOC_phan07_v0.1.md)

## 3. Cách duyệt

Đọc title/abstract, lý do và nguồn ở từng dòng cần xét. Ghi các mã không đồng ý và quyết định thay thế, hoặc nêu rõ tập đề xuất được chấp thuận. Chấp thuận đề xuất là một sự kiện riêng; chỉ ghi read_date khi đã có lượt đọc thật. Không tự điền tên/ngày cho Bá Thành.

152 include chỉ chuyển sang đọc toàn văn tiếp theo, chưa đưa vào số bài cuối của review hoặc tuyên bố baseline/novelty. Các mục survey, thesis, toolkit và bài ứng dụng đã được gắn giới hạn; giữ để truy nguồn không có nghĩa coi chúng là comparator chính. Các cặp có thể cùng công trình như WP2-034/050, WP2-634/656 và luận án WP2-637 cần đối chiếu phiên bản trước đếm công trình cuối.

Nếu tập loại được chốt khác 472 mã, lấy lại mẫu ceil(10%) trên tập loại mới theo seed 20260919; không giữ mẫu cũ để tuyên bố đã đủ 10%. Nếu giữ nguyên tập này, người đọc vẫn phải kiểm 48 dòng và ghi kết quả thật. Xem [hướng dẫn audit](20260917_WP2_KIEM_LOAI_DU_KIEN_v0.1.md).

## 4. Mười sáu trường hợp cần làm rõ phạm vi

| Mã | Điểm cần quyết định |
|---|---|
| WP2-226 | Hierarchical Polya-tree là mô hình mật độ; abstract chưa rõ đóng góp về structured output/set target theo (a)–(d). Cần người dùng xét phạm vi. Chủ đề: Distribution-Free Bayesian multivariate predictive inference |
| WP2-278 | PathGen có conformal coverage cho grading/survival nhưng abstract chưa rõ structured set/target risk; giữ chờ xét phạm vi thay vì loại chỉ do từ vựng. Chủ đề: Generating crossmodal gene expression from cancer histopathology improves multimodal AI predictions |
| WP2-321 | Phân loại ASD với transductive CP và clustering ensemble; chưa rõ bài giải quyết tập nhãn có cấu trúc hay chỉ phân loại nhị phân với confidence. Chủ đề: High-precision machine learning identifies a reproducible functional connectivity signature of autism spectrum diagnosis in a subset of individuals. |
| WP2-358 | Hierarchical mixed-integer optimization dùng CP cho hiệu năng ngoài mẫu; chưa rõ có đối sánh về tập dự đoán hoặc target risk của review. Chủ đề: Learning-Based Hierarchical Approach for Fast Mixed-Integer Optimization |
| WP2-365 | Mondrian CP hỗ trợ phát hiện bất thường bằng copula; hierarchy ở cấu trúc mô hình, chưa rõ structured prediction set hay risk control liên quan. Chủ đề: Localized Anomaly Detection via Differentiable D-vine Copulas |
| WP2-388 | Conformal clustering nhiều mức, không phải phân loại tập nhãn; cần quyết định có giữ làm nền theo (b) hay ngoài phạm vi. Chủ đề: Multi-level conformal clustering: A distribution-free technique for clustering and anomaly detection |
| WP2-402 | Hợp nhất nhiều cảm biến không có ground truth huấn luyện và MC conformal; cần phân biệt latent regression với phân phối nhãn/bất đồng chuyên gia. Chủ đề: Neural Conjugate Aggregation: Identifiable Unsupervised Multi-Sensor Regression under Heterogeneous Sensor Bias |
| WP2-403 | Conformally calibrated prediction intervals cho neutrino; hierarchy ở transformer, cần xét có đóng góp set/risk phù hợp hay CP ứng dụng thuần túy. Chủ đề: Neutrino Oscillation Parameter Estimation Using Structured Hierarchical Transformers |
| WP2-464 | Tiers độ tin cậy dữ liệu và CP genotoxicity có thể hữu ích cho nhãn không chắc chắn; chưa rõ cơ chế hiệu chỉnh cho noise hoặc ambiguous target. Chủ đề: Reliability-Aware Deep Learning Framework for Chemical Genotoxicity Prediction with Uncertainty Quantification. |
| WP2-478 | Conformal outlier detection kiểm false alarm; cần xét có thuộc risk control của (c), tránh đồng nhất mọi pipeline hierarchical với tập nhãn phân cấp. Chủ đề: Robust Indoor Localization via Conformal Methods and Variational Bayesian Adaptive Filtering |
| WP2-510 | CP đặt sau Bayesian pooling giữa doanh nghiệp; hierarchy là mô hình, abstract chưa cho thấy structured set output phù hợp (b). Chủ đề: SmallML: Bayesian Transfer Learning for Small-Data Predictive Analytics |
| WP2-571 | Clinical NLP provenance và ICD labels, không nêu bất đồng chuyên gia; giữ để người dùng xét có cần nguồn nền (d), không tự xem là novelty comparator. Chủ đề: Transparency-First Medical Language Models: Datasheets, Model Cards, and End-to-End Data Provenance for Clinical NLP |
| WP2-649 | CP flood mapping báo undercoverage và gợi ý label noise; chưa rõ đóng góp phương pháp theo (a)–(c), giữ chờ xét thay vì loại do kết quả âm. Chủ đề: Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification |
| WP2-653 | JUCAL hiệu chỉnh aleatoric/epistemic bằng NLL; CP được nêu làm comparator. Cần xét có đóng góp phù hợp credal/set target, không tự gọi là CRC. Chủ đề: JUCAL: Jointly Calibrating Aleatoric and Epistemic Uncertainty in Classification Tasks |
| WP2-658 | Threshold-controlled radiology reports có multi-label và sensitivity/specificity, nhưng không CP/CRC hay expert disagreement trong abstract; cần xét tiêu chí (d). Chủ đề: RadFusion: Towards Threshold-Controllable Radiology Report Generation |
| WP2-664 | EC multi-label threshold diagnostic đề nghị CP safeguard; abstract chưa rõ CP được thực hiện/đánh giá hay chỉ đề xuất tương lai. Chủ đề: The Accuracy Paradox: Empirical Diagnostic of Default Decision Thresholds in Multi-Label Enzyme Commission Prediction [With Code] |

## 5. Bảo toàn lịch sử và giới hạn

Nguồn đã hoàn tất có 375 lượt xuất hiện, 347 mã sau nối giữa nguồn; registry 668 còn giữ các bản ghi legacy không tìm lại. Không tính mọi mã registry là hit của đợt mới. Scopus/WoS/IEEE/ACM và ACL v1.1 chưa có export, số lượng vẫn null; PRISMA tổng kết chưa hoàn thành.

Metadata WP2-014/153/579 được bổ sung từ arXiv, giữ bản PubMed trong provenance; quyết định/lý do/người/ngày duyệt không đổi. Hai lý do WP2-071/099 được sửa đúng chủ đề sau rà abstract; không đổi đề xuất exclude. Phiếu v0.5 và gợi ý v0.1 giữ nguyên để truy vết.
