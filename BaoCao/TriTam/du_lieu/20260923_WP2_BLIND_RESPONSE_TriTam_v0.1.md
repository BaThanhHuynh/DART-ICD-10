# Phản hồi bộ 30 abstract — Trí Tâm

Tiếp nhận 23/09/2026; ngày đọc 23/09/2026 do Trí Tâm xác nhận. Người quyết định: Trí Tâm.
AI hỗ trợ chép và đối chiếu thứ tự, không quyết định thay người đọc.
Nguồn thứ tự: `20260917_WP2_BLIND_READING_30_v0.2.csv`; mapping nội bộ v0.2.
Bảng dưới giữ nguyên quyết định/lý do người dùng gửi, chưa phải nhận định AI đã kiểm chứng.

| STT | Tên rút gọn người dùng ghi | Quyết định nguyên văn | Lý do nguyên văn |
|---|---|---|---|
| 1 | Dragonnet/Stroke ITE | loại | Causal ITE, không liên quan hierarchy/ambiguous ground truth |
| 2 | CodeRescue | loại | CRC cho coding agent, miền khác, không nhãn mờ/cây |
| 3 | Rice varieties sensor | loại | Hóa phân tích, không CP |
| 4 | Ensemble Multi-label (RAKEL) | loại | Multi-label cổ điển, không CP/uncertainty |
| 5 | FavMac | giữ | Multi-label CP cân bằng value/cost, gần dual-constraint DART |
| 6 | CREDO | chưa chắc | Credal+conformal nhưng cho regression, không phải classification |
| 7 | Trustworthy Decisions Reliability Set | chưa chắc | CRC mở rộng tổng quát, chưa rõ liên quan hierarchy/expert disagreement |
| 8 | ConRAD | loại | CRC cho KG/database, miền IR |
| 9 | Ambiguous ground truth | trùng WP2-002 | Đã có mã, bỏ qua |
| 10 | Railway Signaling | loại | Domain application, không liên quan |
| 11 | Bacterial infection foci | chưa chắc | CP y khoa nhưng khác task, có thể làm đối chiếu domain |
| 12 | TRIAGE | giữ | Hierarchical + patient-grouped CRC + asymmetric cost, rất sát DART |
| 13 | Generalized HCP | chưa chắc | "Hierarchical" nghĩa khác (nested groups, không phải cây nhãn) — cần đọc kỹ tránh nhầm |
| 14 | Noise Robustness Online CP | chưa chắc | Label noise liên quan gián tiếp ambiguous ground truth, bối cảnh online khác |
| 15 | TeMLM | loại | Governance/documentation, không phải phương pháp CP |
| 16 | Taming Variability (LLM CRC) | chưa chắc | CRC mở rộng tính toán, miền LLM không phải target chính |
| 17 | CRC for CT semantic UQ | chưa chắc | CRC + y khoa nhưng không có ambiguous ground truth/hierarchy nhãn |
| 18 | Green tea origin | loại | Hóa phân tích |
| 19 | CRC Non-Monotone Losses | giữ | Gần WP2-014, cần đối chiếu tránh trùng đóng góp lý thuyết |
| 20 | SAFER | chưa chắc | Risk control 2-stage cho LLM QA, kỹ thuật hay nhưng miền khác |
| 21 | Tyrosinase QSAR | loại | Hóa dược, ngoài phạm vi |
| 22 | Multi-Scale CP | giữ | Giao nhiều conformal set theo scale, gần ý tưởng intersection của DART |
| 23 | Partial-Label Candidate Cleaning | trùng WP2-010 | Đã có mã, bỏ qua |
| 24 | RadFusion | loại | Threshold control theo ROC, không dùng CP |
| 25 | CMRM | chưa chắc | CP dùng để regularize training dưới noise, khác cơ chế suy luận set-valued |
| 26 | Conformal Rule-Based Multi-label | chưa chắc | CP+rule learning, có thể là baseline multi-label nhưng chưa rõ liên quan hierarchy |
| 27 | Uncertainty-aware abstention medical texts | trùng WP2-020 | Đã có mã, bỏ qua |
| 28 | Conformal Bayesian Computation | loại | Framework nền tảng, ngoài ma trận đối chiếu chính (giống cách xử lý WP2-018) |
| 29 | UQ and Data Efficiency (review) | loại | Bài review/survey tổng quan, không phải phương pháp cụ thể |
| 30 | C3R (multi-domain retrieval) | chưa chắc | Per-domain risk control, ý tưởng gần "budget theo từng nhánh cây" nhưng miền retrieval |

## Trạng thái xử lý

- 30/30 dòng có phản hồi: 4 giữ, 12 loại, 11 chưa chắc, 3 nhận ra bài đã xem.
- Dòng 9/23/27 là nhận diện bài có sẵn trong mẫu; không phải lỗi trùng ID trong registry,
  không ghi thành quyết định exclude và không tự thay bằng bài khác.
- Chưa tính 30 lượt đọc mù hợp lệ: ít nhất ba dòng có tiếp xúc trước được người đọc nêu rõ.
- Chưa tính tỷ lệ đồng thuận, chưa nhập đè phiếu chính; còn các dòng chưa chốt.
- Các lý do chỉ dựa vào khác miền cần đối chiếu phạm vi protocol trước chốt; không tự
  đổi quyết định của Trí Tâm. Tương đồng ý tưởng không tự chứng minh cùng target/guarantee.
- Bộ này riêng với audit 69; không tự dùng phản hồi để đánh dấu human_* của bộ audit.
