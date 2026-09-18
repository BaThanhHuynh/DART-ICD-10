# WP2 — Đề xuất AI để Trí Tâm duyệt — 20 bài cũ

Ngày soạn: 16/09/2026. Trạng thái: dự thảo, chưa có xác nhận của Trí Tâm.

Theo yêu cầu mới, trợ lý soạn trước quyết định và lý do để người dùng xem, sửa hoặc bác bỏ. Đây là gợi ý AI (ai_assist=suggestion), không phải quyết định do con người tự đọc độc lập. Bản này dựa trên ghi chú toàn văn đã lưu ngày 12/09, không ghi nhận một lượt đọc mới. Không sửa phiếu hoặc consensus lịch sử.

Các trường decision, human_reason, reviewed_by và reviewed_on trong JSON kèm theo để trống. Chỉ cập nhật sau phản hồi duyệt rõ ràng; ngày soạn không phải ngày người dùng đọc.

## Ba bài cần ưu tiên xác nhận consensus

| Mã | Gợi ý AI | Điểm cần bạn kiểm |
|---|---|---|
| WP2-015 | include | Giữ làm đối chiếu phương pháp nhiều LLM judges; không phải nhiều bác sĩ. Điều kiện bảo đảm còn cần rà. |
| WP2-018 | exclude khỏi ma trận chính | Giữ làm tài liệu nền về exchangeability và dịch phân phối; kiểm xem bạn có muốn mở rộng phạm vi protocol không. |
| WP2-019 | exclude khỏi ma trận chính | Giữ làm nền về disagreement; không có conformal/risk-control hoặc bối cảnh y khoa theo phạm vi hiện tại. |

## Đề xuất từng bài

### WP2-001 — Conformal Prediction with Partially Labeled Data

**Đề xuất AI:** include. Giữ (a): partial-label CP. Nhãn sai trong S không đồng nghĩa nhãn acceptable. Partial-max trong repo là bản thích nghi trên lưới, không tái lập toàn bộ pipeline bài.

**Cần lưu ý:** Max-score: coverage nhãn ẩn dưới exchangeability. All-score và mean-score cần thêm điều kiện; min-score không có cùng bảo đảm. [Đọc toàn văn](https://proceedings.mlr.press/v204/javanmardi23a/javanmardi23a.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-002 — Conformal prediction under ambiguous ground truth

**Đề xuất AI:** include. Giữ (a): ambiguous ground truth. Bảo đảm theo phân phối tổng hợp, không tự suy ra phân phối đúng hay đồng thời intersection/mass.

**Cần lưu ý:** Algorithm 1: marginal 1-alpha với m=1; 1-2alpha với m>=2, exchangeable (X,B). Các mẫu cùng X phụ thuộc; Algorithm 2 ECDF là biến thể khác. [Đọc toàn văn](https://arxiv.org/pdf/2307.09302v2).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-003 — Conformalized Credal Regions for Classification with Ambiguous Ground Truth

**Đề xuất AI:** include. Giữ (a): credal target. Đầu ra chính là vùng phân phối; chưa có baseline credal trong repo. Năm xuất bản cần rà thư mục: preprint 2024, không mặc nhiên giữ năm 2025 của phiếu cũ.

**Cần lưu ý:** Exchangeable (X,Lambda): vùng chứa Lambda với xác suất >=1-alpha. Bài phát biểu IHDS label coverage >=(1-alpha)(1-delta); chưa kiểm độc lập toàn bộ chứng minh. [Đọc toàn văn](https://arxiv.org/pdf/2411.04852v2).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-004 — Conformal Prediction in Hierarchical Classification with Constrained Representation Complexity

**Đề xuất AI:** include. Giữ (b): complexity trên cây. CRSVP trong repo dùng dual CRC và tối ưu tương đương mục tiêu, không dùng nguyên calibrator ngẫu nhiên của bài.

**Cần lưu ý:** Họ tập lồng nhau, có endpoint đầy đủ, exchangeable (X,Y,U): marginal coverage 1-alpha với calibrator CP gốc. [Đọc toàn văn](https://arxiv.org/pdf/2501.19038v3).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-005 — Conformal Risk Control

**Đề xuất AI:** include. Giữ (b): nền tảng CRC. Kết hợp nhiều loss đã có trong tài liệu; không coi riêng dual-risk là đóng góp mới.

**Cần lưu ý:** Exchangeability, loss không tăng/right-continuous, endpoint hợp lệ: kiểm soát kỳ vọng loss qua (n Rhat+B)/(n+1). Không phải bảo đảm xác suất cao trên calibration. [Đọc toàn văn](https://arxiv.org/pdf/2208.02814v4).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-006 — Distribution-Free, Risk-Controlling Prediction Sets

**Đề xuất AI:** include. Giữ (b): RCPS. Xác suất cao theo calibration khác kiểm soát kỳ vọng của CRC; không tráo alpha/delta giữa hai khung.

**Cần lưu ý:** Dữ liệu calibration i.i.d., họ lồng nhau/loss đơn điệu, UCB hợp lệ và điều kiện liên tục: Pcal(R<=alpha)>=1-delta. Biến thể CLT là tiệm cận. [Đọc toàn văn](https://arxiv.org/pdf/2101.02703v3).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-007 — Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control

**Đề xuất AI:** include. Giữ (b): multi-risk đã có. DART cần phân biệt target chuyên gia/cây, không tuyên bố mới từ việc kiểm nhiều rủi ro.

**Cần lưu ý:** P-values hợp lệ và FWER <=delta cho H: R>alpha: kiểm soát đồng thời các tham số được nhận. Không cần loss đơn điệu. [Đọc toàn văn](https://arxiv.org/pdf/2110.01052v5).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-008 — Classification with Valid and Adaptive Coverage

**Đề xuất AI:** include. Giữ ngoại lệ nền tảng: APS. APS family trong repo khác flat_mass; không dùng tên hai phương pháp thay nhau.

**Cần lưu ý:** Split CP: exchangeability, thuật toán học bất biến hoán vị và U độc lập cho marginal >=1-alpha. Conditional adaptivity không phải bảo đảm conditional tổng quát. [Đọc toàn văn](https://proceedings.neurips.cc/paper/2020/file/244edd7e85dc81602b7615cd705545f5-Paper.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-009 — Uncertainty Sets for Image Classifiers using Conformal Prediction

**Đề xuất AI:** include. Giữ ngoại lệ nền tảng: RAPS. Regularization khác tree complexity và không kiểm khối lượng ý kiến chuyên gia.

**Cần lưu ý:** i.i.d. (X,Y,U): marginal >=1-alpha; điều kiện bổ sung cho upper bound. Tham số regularization chọn bằng tập tuning riêng. [Đọc toàn văn](https://arxiv.org/pdf/2009.14193v5).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-010 — Partial-Label Learning with Conformal Candidate Cleaning

**Đề xuất AI:** include. Giữ (a): candidate cleaning. Bước huấn luyện/làm sạch khác mục tiêu xuất tập acceptable DART.

**Cần lưu ý:** Bound điều chỉnh cần giả định Bernstein, consistency/ERM và điều kiện về mô hình. Alpha thực dụng dùng xấp xỉ các hằng số chưa biết; không có bảo đảm 1-alpha tùy ý cho mọi PLL. [Đọc toàn văn](https://raw.githubusercontent.com/mlresearch/v286/main/assets/fuchs25a/fuchs25a.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-011 — Conformal Credal Self-Supervised Learning

**Đề xuất AI:** include. Giữ (a): đối chiếu credal uncertainty. Pseudo-label để học khác q_sup do chuyên gia cung cấp.

**Cần lưu ý:** Conformal possibility validity có điều kiện calibration hợp lệ; Theorem 1 về KL projection. Không suy ra bảo đảm hai rủi ro cho toàn bộ vòng lặp học. [Đọc toàn văn](https://proceedings.mlr.press/v204/lienen23a/lienen23a.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-012 — Conformal Prediction for Partial Label Learning

**Đề xuất AI:** include. Giữ (a), kèm cờ rà lý thuyết. Không đồng nhất CP-PLL với partial-max đã cài.

**Cần lưu ý:** Bài phát biểu bound dưới uniform flipping và điều kiện giữ thứ hạng. Chứng minh dùng bước conditional-on-X cần rà thêm; không coi là bảo đảm marginal phổ quát cho mọi nhiễu. [Đọc toàn văn](https://ojs.aaai.org/index.php/AAAI/article/download/33853/36008).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-013 — Hierarchical Conformal Classification

**Đề xuất AI:** include. Giữ (b): hierarchical CP. Không có target bất đồng chuyên gia hay đồng thời intersection/mass.

**Cần lưu ý:** Calibration cho từng cover và Bonferroni alpha/m khi lựa chọn giữa m cover. Ground-truth leaf phải thuộc hậu duệ nút được chọn. [Đọc toàn văn](https://arxiv.org/pdf/2508.13288v1).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-014 — Conformal Risk Control for Non-Monotonic Losses

**Đề xuất AI:** include. Giữ (b): mở rộng CRC. Không dùng ước lượng stability thực dụng như guarantee hữu hạn mẫu vô điều kiện.

**Cần lưu ý:** Thuật toán đối xứng, exchangeability và beta-stability so với A*: reference loss <=alpha-beta cho kỳ vọng test loss <=alpha. Bootstrap beta cần điều kiện riêng. [Đọc toàn văn](https://arxiv.org/pdf/2602.20151v1).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-015 — Multi-Expert Conformal Risk Control for Pairwise LLM Judging in Open-Ended Dialogue

**Đề xuất AI:** include. Giữ (c) làm đối chiếu phương pháp nhiều judge, kèm cờ rà lý thuyết. Không gọi LLM judges là chuyên gia lâm sàng.

**Cần lưu ý:** Bài dùng CRC sau bước học ratios. Việc dùng cùng calibration để học ratios và lập luận exchangeability có điều kiện cần rà độc lập trước khi chấp nhận guarantee tổng quát. [Đọc toàn văn](https://arxiv.org/pdf/2608.26529v1).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-016 — Predictive Inference with Weak Supervision

**Đề xuất AI:** include. Giữ (a): weak coverage gần intersection DART. Chưa có q_sup mass và hai ràng buộc đồng thời.

**Cần lưu ý:** i.i.d. (X,Y,phi), score độc lập calibration, min-score trên W: P(C giao W khác rỗng)>=1-alpha. Không phải strong coverage nhãn ẩn. [Đọc toàn văn](https://www.jmlr.org/papers/volume25/23-0253/23-0253.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-017 — Efficient Conformal Prediction via Cascaded Inference with Expanded Admission

**Đề xuất AI:** include. Giữ (a): expanded admission. Có weak intersection, chưa có expert mass hoặc đóng cây ICD.

**Cần lưu ý:** g xác định, không lỗi, Y thuộc A_g thuộc tập acceptable; exchangeability cho P(C giao A_g khác rỗng)>=1-epsilon. Cascade có correction nhiều scorer. [Đọc toàn văn](https://arxiv.org/pdf/2007.03114).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-018 — Conformal prediction beyond exchangeability

**Đề xuất AI:** exclude. giữ làm nền tảng nonexchangeability, ngoài ma trận đối chiếu target/hierarchy/medical hiện tại. Không dùng để tuyên bố guarantee OOD tùy ý.

**Cần lưu ý:** Loại khỏi ma trận chính không đồng nghĩa không có giá trị làm tài liệu nền. [Đọc toàn văn](https://arxiv.org/pdf/2202.13415v5).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-019 — Beyond Black & White: Leveraging Annotator Disagreement via Soft-Label Multi-Task Learning

**Đề xuất AI:** exclude. bất đồng người gán nhãn trong NLP là nền tảng; không phải conformal/medical trong phạm vi ma trận chính.

**Cần lưu ý:** Loại khỏi ma trận chính không đồng nghĩa không có giá trị làm tài liệu nền. [Đọc toàn văn](https://aclanthology.org/2021.naacl-main.204.pdf).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

### WP2-020 — Uncertainty-aware abstention in medical diagnosis based on medical texts

**Đề xuất AI:** include. Giữ (c): selective medical text. So bối cảnh và phép từ chối, không gán guarantee CP/dual CRC cho HUQ-2.

**Cần lưu ý:** Đánh giá ranking uncertainty và selective prediction thực nghiệm; không thấy định lý finite-sample conformal cho HUQ-2 trong phương pháp. [Đọc toàn văn](https://arxiv.org/pdf/2502.18050v1).

**Trí Tâm duyệt/sửa:** chưa có phản hồi.

