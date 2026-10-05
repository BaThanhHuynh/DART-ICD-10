# Phản hồi ba bài WP2 — Trí Tâm

Ngày điền: 05/10/2026. Người tự ghi: Trí Tâm.

Nguồn: nội dung người dùng gửi trong chat và xác nhận tự điền ngày 05/10/2026. Theo yêu cầu của Trí Tâm, AI bỏ nhãn “nháp”, điền tên và ngày điền; giữ nguyên nội dung nhận xét. Ngày đọc thực tế chưa được xác nhận riêng, không lấy ngày điền thay ngày đọc. Phản hồi này không phải nghiệm thu của Hiền/Thành hoặc xác nhận đọc toàn văn.

## WP2-334 — Maggot species identification (DART-HRMS)

Quyết định: Giữ / reinstate

Lý do: Đây không phải trùng từ khóa — bài dùng thật một "aggregated hierarchical conformal predictor" chạy trên một hierarchical classification tree, cho ra label-specific region với confidence limit 80–99% để định danh đa loài giòi trong mẫu hỗn hợp. Cơ chế hierarchical CP ở đây gần sát tiêu chí (b), dù domain là côn trùng pháp y chứ không phải y khoa.

Câu trích nguyên văn:

> An aggregated hierarchical conformal predictor applied to a hierarchical classification tree

Tiêu chí và liên hệ (bắt buộc (b)): Tiêu chí (b) — hierarchical conformal prediction trên cây phân loại. Bài này là một trong số ít ví dụ thực tế (ngoài WP2-004/WP2-013) áp dụng conformal predictor trực tiếp lên cấu trúc cây, cho ra prediction set gắn với từng node/label kèm confidence limit — gần với cách DART-ICD gắn hierarchical CP lên cây ICD. Khác biệt cần nêu rõ khi trích dẫn: đây là multi-label mixture identification (nhiều loài cùng lúc trong 1 mẫu) bằng mass spectrometry, không có yếu tố ambiguous/expert ground truth hay dual-constraint — nên chỉ dùng làm đối chiếu phương pháp hierarchical CP (tiêu chí b), không gộp chung với nhóm ambiguous ground truth (a).

Ngày điền: 05/10/2026

Người tự ghi: Trí Tâm

## WP2-290 — HiDVFS

Quyết định: Loại (giữ loại, nhưng sửa lý do cho đúng)

Lý do: Cũng không phải trùng từ khóa thuần túy — bài dùng thật "split-conformal shield" để chặn predicted response time của mỗi hành động scheduler (một dạng conformal regression interval cho an toàn hệ thống real-time). Tuy nhiên đây là conformal prediction cho bài toán regression/control trên embedded system, không liên quan cây nhãn, không có ambiguous/expert ground truth. Từ "hierarchical" ở đây chỉ cấu trúc đa-agent (profiler/thermal/priority), không phải cây phân loại.

Câu trích nguyên văn:

> a calibrated split-conformal shield bounds each action's predicted response time

Tiêu chí và liên hệ: Không khớp (a)–(d) — là ứng dụng split-conformal cho regression/safety bound trong scheduling nhúng, khác hẳn mục tiêu classification/hierarchy nhãn của DART. Có thể ghi chú riêng (ngoài ma trận chính) làm ví dụ "split-conformal dùng ngoài classification" nếu cần, nhưng không nên xếp vào (a)–(d).

Ngày điền: 05/10/2026

Người tự ghi: Trí Tâm

## WP2-552 — The Maunder Model (Kepler stellar rotation)

Quyết định: Loại

Lý do: Dùng thật "conformalized quantile regression" để tạo predictive interval cho chu kỳ tự quay của sao (biến liên tục) — cũng là conformal thật, không phải trùng từ khóa. Nhưng đây là conformal regression (CQR) cho thiên văn, không phải classification trên cây nhãn. "Hierarchical triple candidates" là thuật ngữ thiên văn (hệ sao ba), không phải cây phân loại.

Câu trích nguyên văn:

> leverages conformalized quantile regression to output calibrated predictive intervals

Tiêu chí và liên hệ: Không khớp (a)–(d) — CQR cho regression liên tục, miền thiên văn, không có hierarchy nhãn hay ambiguous ground truth kiểu DART. Giữ loại.

Ngày điền: 05/10/2026

Người tự ghi: Trí Tâm

## Ghi chú đối chiếu của AI — tách khỏi lời người đọc

Ba câu trích khớp abstract trong phiếu nguồn `outputs/week04-20261005/WP2_TAM_TU_GHI_3_BAI.md`. Với WP2-334, abstract nói “label specific regions”; diễn giải về từng node và mức độ gần với DART-ICD chưa được xác minh bằng toàn văn. Giữ nguyên nhận xét của Trí Tâm để người rà xem xét, không chuyển diễn giải này thành kết luận đã kiểm chứng.

Chưa cập nhật screening v0.14, audit v0.8, PRISMA v0.12 hoặc protocol v1.4 trong bước tiếp nhận này.
