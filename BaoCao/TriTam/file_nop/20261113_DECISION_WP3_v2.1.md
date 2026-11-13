# WP3 — Quyết định đề xuất v2.1 | 13/11/2026

Trí Tâm · BS5 · Chờ Bá Thành duyệt. Bản hiệu đính để đọc cùng [quyết định lịch sử](../../../docs/DECISION_WP3.md).

**Giữ HNCS như biến thể có điều kiện cho q_mismatch.** So với flat, bảng quyết định đã khóa có 2/12 ô beneficial (đều thuộc q_mismatch), 0 harmful, 10 neutral. Không chọn HNCS làm chính sách chung.

**Lời thay cho phần kết luận và bảng 5.5:** Ở q_mismatch, HNCS có tập nhỏ hơn, ít phức tạp, ít phần thừa và precision cao hơn so với flat và CRSVP-3. So với CRSVP-3, lợi ích đó đi cùng gần gấp đôi khối lượng chuyên gia bị bỏ sót (+97% / +93% trên cây 30 / 40 nhãn), vẫn trong ngưỡng δ=0,20 đã khóa xét theo giá trị trung bình. Hàng 4 bảng 5.5 chỉ xét bốn chỉ số hiệu quả. Hàm _beats_baseline cũng chỉ xét bốn chỉ số đó; kết quả yes không chứng minh ưu thế trên cả bảy chỉ số, kể cả ở overconfident_shift.

| Cây, q_mismatch | Thay đổi kích thước (%) | Missed mass: CRSVP-3 → HNCS | Chênh lệch missed mass (%) | Chênh lệch coverage (verdict) |
|---|---:|---:|---:|---:|
| unbalanced_30 | -32.3288 | 0.084034 → 0.165752 | +97.2445 | -0.004617 (negligible) |
| unbalanced_40 | -32.3016 | 0.084944 → 0.163698 | +92.7132 | -0.005433 (negligible) |

Ở high_ambiguity, HNCS xấu hơn CRSVP-3 trên cả hai cây. Trên cây 30 nhãn, độ phức tạp cây tăng 40,04% và khối lượng chuyên gia bị bỏ sót tăng 45,54%. Trên cây 40 nhãn, hai mức tăng lần lượt là 68,66% và 38,92%.

**Toàn bộ sáu dòng worse** (HNCS trừ CRSVP-3). MCSE là sai số Monte Carlo của chênh lệch ghép cặp.

| Cây | Kịch bản | Chỉ số | Chênh lệch | MCSE | Thay đổi (%) |
|---|---|---|---:|---:|---:|
| unbalanced_30 | high_ambiguity | average_tree_complexity | 1.118267 | 0.034695 | 40.038 |
| unbalanced_30 | high_ambiguity | missed_expert_mass | 0.052953 | 0.001676 | 45.5409 |
| unbalanced_30 | q_mismatch | missed_expert_mass | 0.081718 | 0.002187 | 97.2445 |
| unbalanced_40 | high_ambiguity | average_tree_complexity | 1.905033 | 0.047348 | 68.6569 |
| unbalanced_40 | high_ambiguity | missed_expert_mass | 0.049218 | 0.001729 | 38.9218 |
| unbalanced_40 | q_mismatch | missed_expert_mass | 0.078754 | 0.001985 | 92.7132 |

**Kết quả âm:** ở ood_cross_chapter, coverage của HNCS và CRSVP-3 chỉ quanh 0,52–0,53, dưới mục tiêu 0,90. Không có bảo đảm conformal dưới dịch chuyển phân phối trong thực nghiệm này.

Phạm vi: đã chạy 2 cây 30/40 nhãn × 6 kịch bản, 200 bộ dữ liệu ghép cặp/ô, α=0,10, δ=0,20. Lưới 12/30/40 nhãn × 9 kịch bản × nhiều α, δ chưa chạy xác nhận. Không chuyển kết quả này trực tiếp sang pilot 15 mã hoặc hiệu quả trên bệnh nhân.

**Đề xuất cho Bá Thành ghi:**
- DEV (chưa cấp số): Hiệu đính cách diễn giải cột hncs_vs_crsvp_r3: luật cũ chỉ xét bốn chỉ số hiệu quả; dùng bảng bảy chỉ số khi đối chiếu rủi ro. Giữ nguyên mã và kết quả đã khóa.
- CHANGELOG / Kết quả: Báo đủ đánh đổi HNCS–CRSVP-3, gồm sáu dòng worse và coverage OOD; giữ quyết định có điều kiện theo so sánh flat.

Dòng nộp: hiệu đính lời kết luận · đối chiếu [bảng đủ 168 dòng](../du_lieu/20261109_WP3_HNCS_7_CHI_SO_v1.0.csv) và [hồ sơ D06](20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md) · kiểm số PASS; duyệt nội dung PENDING.
