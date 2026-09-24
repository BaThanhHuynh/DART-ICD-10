# WP2 — Đề xuất sau phản hồi 30 abstract

> Cập nhật: Trí Tâm đã đồng ý đề xuất ngày 23/09/2026. Bản dưới giữ nguyên nội dung
> lúc đề xuất; trạng thái chốt xem `../du_lieu/20260923_WP2_BLIND_RESOLUTION_TriTam_v0.1.md`.
> Ba dòng đã xem trước được giao Hiền rà sau commit, không chặn chuẩn bị commit.

Ngày 23/09/2026. Người rà đề xuất: AI, theo yêu cầu Trí Tâm.
**Chưa phải quyết định mới của Trí Tâm hoặc consensus.** Giữ nguyên phản hồi gốc,
phiếu v0.8 và audit 69 đang được người dùng đọc.
Phạm vi: abstract lưu trong v0.7, đối chiếu trang nguồn khi truy cập được; không đọc toàn văn.

## 1. Quy tắc dùng để rà

Protocol v1.1 §2, được v1.2 kế thừa: (a) partial/set/distribution/credal conformal;
(b) hierarchical/structured set prediction, representation complexity;
(c) CRC/multi-risk/selective prediction; (d) bất đồng chuyên gia trong y văn bản/coding.
Bài phương pháp không bắt buộc thuộc y khoa. Không yêu cầu mỗi bài thỏa đồng thời mọi nhánh.
Survey dùng tìm nguồn, không làm baseline gốc. Mốc thời gian 09/09/2026 giữ nguyên.

“Giữ” dưới đây nghĩa là giữ ở vòng abstract để đối chiếu tiếp, không xác nhận mọi
guarantee tác giả nêu, không mặc định là baseline trực tiếp của DART.
“Loại khỏi ma trận chính, giữ nền” là đề xuất về phạm vi cần người dùng chốt,
không xóa bản ghi/nguồn hoặc gọi bài đó không có đóng góp.

## 2. Đề xuất cho 11 dòng chưa chắc

| Dòng / ID | Đề xuất AI | Căn cứ abstract và giới hạn | Nguồn |
|---|---|---|---|
| 6 / WP2-193 CREDO | Giữ — phương pháp liên quan (a) | Kết hợp credal envelope với split conformal. Regression khác classification nhưng không đủ lý do loại một phương pháp credal theo (a). Không coi khoảng hồi quy là tập nhãn acceptable. | [arXiv v1](https://arxiv.org/abs/2603.06826v1) |
| 7 / WP2-575 Reliability Set | Giữ — CRC (c) | Dùng surrogate loss bất đối xứng và CRC cho false inclusion. Không cần có cây nhãn để thuộc (c); reliability set không đồng nhất tập chẩn đoán. | [arXiv](https://arxiv.org/abs/2608.19815) |
| 11 / WP2-370 Infection foci | Giữ — ứng dụng CRC (c) | Abstract nêu CRC và calibration cho dự đoán vị trí nhiễm khuẩn. Dùng làm đối chiếu ứng dụng, chưa có chứng cứ expert disagreement hoặc dual-risk như DART. | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42712327/) — dùng abstract lưu cục bộ, công cụ web không trả nội dung |
| 13 / WP2-276 GHCP | Đề xuất loại khỏi ma trận chính, giữ nền | Hierarchy ở cấp nhóm quan sát và hierarchical exchangeability; abstract chưa có cây nhãn, credal/partial target hoặc CRC/multi-risk. Lý do là target/cấu trúc khác, không phải chỉ vì tên miền. Nếu nhóm chủ ý mở (b) sang grouped sampling thì cần ghi rõ phạm vi trước khi đổi. | [arXiv v1](https://arxiv.org/abs/2608.15500v1) |
| 14 / WP2-647 NR-OCP | Giữ — noisy-label CP, nhánh truy vấn Q15 | Có phương pháp sửa online CP dưới uniform label noise biết noise rate. Khác expert disagreement; không suy guarantee online thành guarantee hữu hạn mẫu của dual-CRC. | [arXiv v3](https://arxiv.org/abs/2501.18363v3) |
| 16 / WP2-536 Taming Variability | Giữ — CRC/selective (c) | Có ship/abstain/escalate và biến thể bootstrap/randomized CRC. Miền LLM không phải lý do loại phương pháp. Abstract chưa đủ để áp dụng điều kiện validity vào DART. | [arXiv v1](https://arxiv.org/abs/2509.23007v1) |
| 17 / WP2-165 CT semantic UQ | Giữ — CRC (c), ứng dụng y khoa | Có CRC đa chiều, thích ứng theo cơ quan. Output là bất định ảnh, không tập chẩn đoán; diễn đạt high-probability trong abstract phải kiểm điều kiện trước khi so với expected-risk CRC. | [arXiv v1](https://arxiv.org/abs/2503.00136v1) |
| 20 / WP2-483 SAFER | Giữ — hai giai đoạn risk/selective (c) | Kiểm risk lấy mẫu có abstention rồi conformalized filtering với risk riêng; có giá trị đối chiếu thiết kế nhiều ràng buộc. Không đồng nhất hai giai đoạn với intersection/mass đồng thời. | [arXiv v3](https://arxiv.org/abs/2510.10193v3) |
| 25 / WP2-639 CMRM | Giữ — noisy-label/conformal, Q15 | Quantile-calibrated regularization cho học nhãn nhiễu, không phải cùng cơ chế xuất tập của DART. Giữ để phân biệt đóng góp trong học với đóng góp ở suy luận, không gọi learning bound là dual-risk guarantee. | [arXiv v2](https://arxiv.org/abs/2604.06468v2) |
| 26 / WP2-642 Rule-based multilabel | Giữ — structured/multilabel (b), Q14 | Rule scores được calibrate bằng CP cho multilabel. Giữ ngoại lệ nền tảng năm 2020, ghi rõ lý do; không mặc định có hierarchy hoặc kiểm đồng thời hai risk. | [arXiv v1](https://arxiv.org/abs/2007.08145v1) |
| 30 / WP2-117 C3R | Giữ — nhiều budget và abstention (c) | Có per-domain risk, budget khác nhau và cơ chế abstain; liên quan phương pháp dù là retrieval. Domain không tự là nhánh cây; giới hạn có slack không tự là guarantee đúng mức cho mọi domain. | [arXiv v1](https://arxiv.org/abs/2607.14157v1) |

Tổng đề xuất cho nhóm chưa chắc: **10 giữ, 1 loại khỏi ma trận chính/giữ nền**.

## 3. Các quyết định loại cần xem lại lý do

| Dòng / ID | Đề xuất AI | Căn cứ |
|---|---|---|
| 2 / WP2-128 CodeRescue | Đổi sang giữ theo (c) | Abstract lưu cục bộ nêu CRC hiệu chỉnh cost penalty và expected-cost control. Coding agent không làm mất liên quan phương pháp; không phải clinical coding. [Nguồn](https://arxiv.org/abs/2607.19338v2) trả cache miss trong lượt này, chưa xác minh lại trang online. |
| 8 / WP2-177 ConRAD | Đổi sang giữ theo (c) | CRC hiệu chỉnh threshold theo risk budget qua nhiều operator, có scalarization. Có liên quan kiểm rủi ro dù là graph database; không gọi graph query là cây nhãn DART. [Nguồn](https://arxiv.org/abs/2605.03806v1). |
| 10 / WP2-137 Railway | Đổi sang giữ theo (c) | Abstract nêu phương pháp mới dựa trên CRC. Giữ đối chiếu phương pháp, ưu tiên thấp hơn bài target gần; domain đường sắt không đủ để loại. [Nguồn](https://arxiv.org/abs/2304.06052v2). |
| 28 / WP2-141 Bayesian Computation | Giữ đề xuất loại khỏi ma trận chính, sửa lý do | Nội dung chính là tính toán predictive intervals với calibration, mở rộng hierarchical models theo nhóm. Abstract chưa thể hiện partial/credal target, cây nhãn hoặc multi-risk/selective. “Bài nền tảng” tự nó không phải lý do loại. Giữ làm nguồn nền. [Nguồn](https://arxiv.org/abs/2106.06137v2). |

Đối chiếu thêm abstract đã lưu: dòng 1 là causal treatment-effect intervals, có ICD
để xác định outcome nhưng không vì thế trở thành clinical coding. Dòng 24 RadFusion
điều khiển ngưỡng ROC chưa thể hiện abstention/risk guarantee theo protocol; có thể giữ
quyết định loại theo target, không lấy riêng “không dùng CP” làm tiêu chí vì (c) còn selective prediction.
Dòng 29 survey giữ ở danh mục tìm nguồn, không dùng làm baseline gốc. Không sửa các quyết định này.

## 4. Làm rõ hai nhận xét giữ để tránh so sai target

Theo abstract lưu trong v0.7, dòng 12 TRIAGE có hierarchy/patient-grouped risk control
nhưng mục tiêu là nhận pseudo-label trong SSL OCT; không mặc định trùng output chẩn đoán của DART.
Dòng 22 Multi-Scale CP giao các prediction set giữa scale, khác sự kiện tập dự đoán
giao với tập acceptable của chuyên gia. Giữ bài không đồng nghĩa hai chữ intersection cùng target.
Đây là lưu ý diễn giải, không sửa quyết định giữ của người dùng.

## 5. Ba bài nhận ra và bước chốt

Dòng 9/23/27 tương ứng WP2-002/010/020, thực sự nằm trong mẫu đã lấy; không phải bản ghi
trùng cần xóa. Giữ phản hồi “đã xem trước”, không tự chuyển thành exclude hoặc dùng thay
lượt đọc mù hợp lệ. Cần Hiền xác định báo kết quả phần còn lại hay bổ sung lượt đọc khác.
Đã chuẩn bị câu hỏi riêng, chưa gửi ra ngoài hoặc tự lấy mẫu thay thế.

Trí Tâm có thể duyệt theo dòng hoặc điều chỉnh: 10 đề xuất giữ nhóm chưa chắc,
GHCP đưa nền, CodeRescue/ConRAD/Railway chuyển giữ, Bayesian giữ nền với lý do cụ thể.
Chỉ sau xác nhận mới nhập quyết định sửa; ngày đọc gốc 23/09 và ngày duyệt đề xuất AI
phải tách riêng. Chưa tính kappa hay hoàn tất hiệu chỉnh 17/20.
