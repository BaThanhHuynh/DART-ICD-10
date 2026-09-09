# WP3 bổ sung — Rà soát trước khi triển khai baseline

Ngày: 09/09/2026. Người phụ trách: Trí Tâm. Trạng thái: ghi chú kỹ thuật v0.1; chưa triển khai baseline mới, chưa thay protocol và chưa chạy xác nhận.

## 1. Những gì đã có trong mã

| Thành phần | Bằng chứng | Việc cần làm tiếp |
|---|---|---|
| Flat/HNCS/CRSVP/APS/RAPS | `dart_icd_v2/families.py::build_family_sequence` | Giữ điểm tích hợp chung; không cài bản trùng tên. |
| Intersection-only, mass-only, dual-risk | `configs/validation.json`; `dart_icd_v2/simulation.py`; `experiments/run_v2.py` | Đã có chế độ hiệu chỉnh. Rà test và phạm vi chạy xác nhận bổ sung thay vì ghi là chưa lập trình. |
| CRSVP đối chiếu vét cạn | `tests/test_crsvp.py` | Dùng làm mẫu kiểm chứng thuật toán mới. |
| Gamma đã khóa | `governance/LOCKED_PARAMETERS.json` | Đọc lại giá trị khi tạo config mới, không chọn lại trên kết quả xác nhận. |
| Metadata chưa đủ | `experiments/run_v2.py`, đoạn tạo `metadata` cuối runner | DEV-006: thêm commit hash và thời gian khi sửa runner. |

Đây là rà soát tĩnh từ nội dung mã. Phiên này chưa chạy tests, chưa đánh dấu các chế độ risk đã được xác nhận cho lưới mới.

## 2. Ba vấn đề cần đặc tả trước khi cài

**Target partial-label:** cần đối chiếu định nghĩa nhãn ẩn trong tập ứng viên với tập supported của DART. CP-PLL nói rõ một nhãn đúng, nên không dùng tên baseline đó cho một thủ tục chỉ đổi target mà chưa kiểm định lý. [Gong et al., AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33853).

**Monte Carlo CP:** Algorithm 1 phân biệt bảo đảm `1-alpha` khi `m=1` và `1-2alpha` khi `m>=2`. Không gộp các pseudo-label thành dữ liệu độc lập rồi dùng correction của `mn` ca. Đọc thêm các biến thể §3.3–3.5 trước khi chọn. [Stutz et al., §3.2](https://arxiv.org/html/2307.09302v2).

**Credal baseline:** đầu ra vùng plausibility và phép chuyển IHDS cần được đặc tả, không phải thay tên một chuỗi top-k. Cần kiểm sự lồng nhau và ngưỡng khi đưa vào giao diện DART. [Caprio et al., §3](https://arxiv.org/html/2411.04852v2).

Suy luận toán học cần kiểm bằng đặc tả: nếu nhãn được lấy từ đúng `q_sup` của mỗi ca, thì xác suất nhãn rơi ngoài prediction set, sau lấy kỳ vọng, bằng kỳ vọng khối lượng `q_sup` bị bỏ sót. Vì vậy, đối sánh Monte Carlo CP phải nêu rõ risk đang ghép với `delta`, không tự mặc định ghép với `alpha` của intersection. Đây chưa phải chứng minh tương đương hai thuật toán hiệu chỉnh.

## 3. Phân biệt hai câu hỏi thực nghiệm

1. **So sánh họ tập tại cùng dual-risk:** đi qua `build_family_sequence`, cùng calibration, dữ liệu và seed. Nếu đổi calibrator gốc thành CRC của DART phải ghi rõ adaptation, như repo đã làm với CRSVP.
2. **Tái tạo phương pháp công bố:** phải giữ target, calibrator, điều kiện và correction của nguồn. Không được gọi adaptation ở câu hỏi 1 là tái tạo đầy đủ phương pháp gốc.

Đối với risk ablation, dùng cùng bộ máy tính loss nhưng chọn ngưỡng intersection/mass/dual tương ứng; không hiệu chỉnh tất cả bằng dual rồi gọi là ablation đơn-risk. Baseline target/calibrator có thể không khác ở bước xây họ tập; khi đó cần giải thích đóng góp đúng chỗ.

Nhóm cần rà soát phạm vi so sánh và ghi protocol bổ sung với Bá Thành/Minh Hiền trước lượt xác nhận có calibrator mới. Quy tắc này không ngăn việc đọc nguồn, viết đặc tả hoặc kiểm toán mã hiện hành.

## 4. Thứ tự triển khai đề xuất

| Bước | Sản phẩm kiểm chứng | Điều kiện chuyển bước |
|---|---|---|
| Đọc công thức nguồn | Đặc tả score, target, threshold, tie, randomization và guarantee | Ghi rõ phần nguyên bản/phần adaptation. |
| Rà risk ablation hiện có | Danh sách test và cấu hình còn thiếu | Không viết lại chức năng đã có. |
| Cài baseline được đặc tả | Mã cùng giao diện và bộ dữ liệu ghép cặp | Không đọc target test trong set constructor. |
| Kiểm thử | Vét cạn cây nhỏ; nestedness; rỗng/toàn bộ/tie; đối chiếu công thức threshold | Kiểm thử ý nghĩa, không chỉ tự so với chính implementation. |
| DEV-006 | Metadata có commit, trạng thái working tree và thời điểm chạy được định nghĩa rõ | Test trên đầu ra nhỏ tách biệt; không viết lại metadata lịch sử. |
| Xác nhận | Raw run-level, paired differences, MCSE, toàn bộ scenario đã định | Gamma giữ nguyên; khối kết quả mới; không ghi đè lịch sử. |

## 5. Giới hạn hiện tại

Chưa có baseline mới hoặc kết quả mới. Chưa kiểm hết toàn văn/giả định các bài trong ma trận WP2. Cổng manifest đầu phiên không đạt và được ghi vào báo cáo; không tái sinh manifest để làm mất dấu thay đổi có sẵn. Các việc cần quyết định của trưởng nhóm được bàn giao bằng tài liệu, chưa gửi tin nhắn cho ai.
