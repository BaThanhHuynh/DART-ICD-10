# WP2 — Nhận xét đính chính của Trí Tâm

Ngày tiếp nhận: 2026-09-22; ngày đọc: 22/09/2026, được Trí Tâm xác nhận ngày 23/09.
Nguồn: tin nhắn đính chính của Trí Tâm, thay cho nhận xét 001–006 trước đó.
Các mã đúng: WP2-010, WP2-011, WP2-013, WP2-014, WP2-015, WP2-020.

Trí Tâm xác nhận các ghi chú include và lý do giữ khớp nội dung abstract,
không thấy sai lệch. Ghi nhận đồng ý giữ cả sáu ở mức sàng lọc abstract, có AI hỗ trợ
trước đó; không phải lượt đọc mù độc lập hay xác nhận consensus của hai người.
Phạm vi xác nhận là abstract, chưa xác nhận toàn văn hoặc phiên bản toàn văn.
read_date dùng ngày 22/09 do Trí Tâm xác nhận riêng, không suy từ ngày tiếp nhận.
AI chỉ ghi chép/diễn đạt lại ý người dùng trong tài liệu này, chưa đối chiếu độc lập bài gốc.
Lần ghi nhận ban đầu chưa đổi CSV; cập nhật 23/09 vào v0.8. Ma trận of-record không đổi.

## WP2-010 — Partial-Label Learning with Conformal Candidate Cleaning

Theo Trí Tâm: mỗi mẫu có tập nhãn ứng viên chứa một nhãn đúng chưa biết.
Phương pháp luân phiên train PLL classifier, gán nhãn dự đoán cho validation,
calibrate và tỉa nhãn ngoài conformal set; người dùng ghi có chứng minh validity
so với ground truth ẩn. Đây là làm sạch nhãn trong huấn luyện, khác xuất tập acceptable.
Lý do giữ: đối chiếu CP trong partial-label learning; cần trích điều kiện định lý từ toàn văn.

## WP2-011 — Conformal Credal Self-Supervised Learning

Theo Trí Tâm: gắn CP vào credal self-supervised learning, dùng pseudo-label là tập
phân phối thay vì một phân phối, bổ sung nền tảng validity; thực nghiệm calibration
tốt và cạnh tranh trên benchmark. Pseudo-label tự sinh khác q_sup do chuyên gia cung cấp.
Lý do giữ: đối chiếu credal set và CP trong học có pseudo-label.

## WP2-013 — Hierarchical Conformal Classification (HCC)

Theo Trí Tâm: đưa hierarchy vào cấu trúc/ngữ nghĩa prediction set, tối ưu có ràng buộc
trên node nhiều tầng, giữ coverage; khai thác tập con có cấu trúc để giảm độ phức tạp.
Có user study về ưu tiên hierarchical set so với flat set. Không có target bất đồng
chuyên gia hoặc kiểm soát intersection/mass đồng thời trong nhận xét đã cung cấp.
Lý do giữ: đối chiếu phân loại conformal phân cấp.

## WP2-014 — Conformal Risk Control for Non-Monotonic Losses

Theo Trí Tâm: mở rộng CRC sang loss không đơn điệu và tham số đa chiều; guarantee
phụ thuộc stability. Ví dụ selective classification, FDR/IoU tumor segmentation,
debiasing nhiều nhóm. Không coi stability ước lượng thực dụng là bảo đảm hữu hạn mẫu
vô điều kiện. Lý do giữ: đối chiếu mở rộng lý thuyết CRC và điều kiện bảo đảm.

## WP2-015 — Multi-Expert Conformal Risk Control for Pairwise LLM Judging

Theo Trí Tâm: CRC kiểm soát risk qua abstention, aggregation nhiều expert cải thiện
điểm đánh giá; gồm Score Averaging, Decision Voting và MC3 cho panel judge khác thang điểm.
Người dùng nêu benchmark Panel 1.800 cặp; cần đối chiếu nguồn khi đưa vào báo cáo.
Lý do giữ: đối chiếu multi-expert CRC, nhưng judge LLM không phải chuyên gia lâm sàng.

## WP2-020 — Uncertainty-aware abstention in medical diagnosis based on medical texts

Theo Trí Tâm: selective prediction/abstention trên văn bản y khoa, dùng các tập MIMIC,
ngoại trú riêng và mental health; đề xuất HUQ-2 và so sánh các phương pháp UQ.
Lý do giữ: đối chiếu bối cảnh y văn bản và abstention; không gán guarantee CP/dual-CRC
cho HUQ-2. Nhận định SOTA trong tin nhắn chưa được kiểm chứng độc lập tại đây.

## Phân nhóm do Trí Tâm đề xuất

- 010, 011: partial-label/self-supervised gắn CP.
- 013, 014: mở rộng lý thuyết CP/CRC (hierarchy, non-monotonic loss).
- 015, 020: ứng dụng LLM judging và y văn bản, đối chiếu bối cảnh.

Cập nhật 23/09: đã nhập sáu quyết định include cùng ngày đọc vào phiếu v0.8.
Trí Tâm đọc abstract và nhận xét; AI chuẩn bị ghi chú và tổng hợp hồ sơ.
Theo Trí Tâm báo lại, Hiền cho phép phạm vi abstract; không gọi đây là đọc toàn văn.
