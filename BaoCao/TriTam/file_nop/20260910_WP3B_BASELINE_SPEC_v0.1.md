# WP3 bổ sung — Đặc tả triển khai v0.1

Ngày: 10/09/2026. Phụ trách: Trí Tâm; mã và kiểm chứng được trợ lý hỗ trợ chuẩn bị.
Trạng thái: bản triển khai để rà soát, không sửa protocol xác nhận đã khóa. Chưa phê duyệt lưới xác nhận bổ sung.

## Phạm vi và điểm khác protocol hiện hành

Mọi phương pháp dùng `build_family_sequence`, cùng calibration/test cases và dataset seed. Họ `lac` mới dùng ngưỡng tuyệt đối của score `1-p(y|x)`; không đọc nhãn supported hoặc q của ca test. Grid mặc định 101 điểm, rỗng ở chỉ số 0, toàn bộ nhãn ở chỉ số cuối. Score hiệu chỉnh là chỉ số đầu tiên nhãn vào tập. Đây là **bản thích nghi trên grid**, không phải tái hiện nguyên xi score liên tục hay pipeline huấn luyện của bài gốc.

Các phương pháp cũ vẫn dùng CRC hiện hành. `lac_dual` dùng đúng CRC đó và là đối chứng cùng calibrator. Ba chế độ CP mới là các comparator riêng, được ghi rõ `calibration_rule` và `calibration_target` ở từng dòng kết quả. Chúng không có bảo đảm dual-risk và không được đổi tên thành dual-risk. Việc thêm chúng là mở rộng so sánh ngoài câu hỏi chỉ thay họ tập tại cùng CRC trong phân công B1; cần Bá Thành/Minh Hiền rà trước xác nhận. Không thay A_sup, A_cond, q_sup, alpha, delta hoặc gamma của phương pháp chính.

## Nhóm set-valued target

- `set_min_cp`: mỗi ca lấy min chỉ số vào tập trên A_sup, rồi lấy order statistic hạng `ceil((n+1)*(1-alpha))`. Nếu hạng vượt n, trả toàn bộ nhãn. Mục tiêu là giao khác rỗng với supported set. Đây là weak/set-target coverage; không bảo đảm nhãn đúng duy nhất. Cách dùng họ lồng nhau và score đầu vào phù hợp với [Cauchois et al., Algorithm 1, §3.2](https://arxiv.org/html/2201.08315).
- `partial_max_cp`: mỗi ca lấy max chỉ số trên tập ứng viên, dùng cùng hạng trên. Áp dụng quy tắc pessimistic của [Javanmardi et al., Eq.10–11](https://proceedings.mlr.press/v204/javanmardi23a/javanmardi23a.pdf) vào score grid. Trong DART, tập ứng viên được ánh xạ thành A_sup; mục tiêu đo là chứa toàn bộ A_sup. Không tuyên bố đã huấn luyện PRODEN, tái hiện CP-PLL, hoặc bảo đảm chẩn đoán thật.

Kiểm chứng: vét cạn mọi tập supported không rỗng trên cây ba lá và mọi bộ ba ca; đối chiếu trực tiếp số ca giao/bao chứa tại từng ngưỡng. `set_min_cp` có thể trùng `lac_intersection`: với score chỉ số và correction nhị phân khả thi, đó là quan hệ toán học, không phải hai thuật toán tạo hiệu quả độc lập.

## Nhóm ambiguous ground truth

`mc_cp` lấy m nhãn từ q_sup của mỗi ca **calibration**. Dùng RNG riêng từ `[method_seed, dataset_seed, 3]`, không tiêu thụ RNG sinh dữ liệu hoặc luồng randomization APS. Cal/test của mô hình luôn giữ nguyên, kể cả OOD.

Theo [Stutz et al., Algorithm 1 và Eq.12–13](https://arxiv.org/html/2307.09302v2), hạng score không phù hợp sau đổi chiều là `n*m - floor(eta*m*(n+1)) + m`. Giữ correction `+m`; không coi nm pseudo-label là nm ca độc lập. Với m=1 dùng eta=delta; m>1 dùng eta=delta/2 để ghép cận 2*eta với missed expert mass delta. Hai cấu hình định trước: m=1 và m=10; không chọn m theo test.

Đích là phân phối tổng hợp chuyên gia q_sup, không xác suất bệnh thật. Grid thay score gốc, còn công thức correction của Algorithm 1 được giữ. Không cài biến thể ECDF có chia calibration bổ sung (Algorithm 2). Kiểm chứng bằng vét cạn score có ties và đối chiếu trực tiếp công thức p-value phụ thuộc.

Credal-region/IHDS **chưa cài**: ngoài phạm vi comparator tối thiểu của nhóm này. Một vùng trên simplex cần đặc tả phép chuyển thành tập nhãn và ngân sách rủi ro riêng; không dùng top-k hay q_sup của ca test để giả lập vùng credal.

## Risk ablation và chạy thử

Intersection-only, mass-only và dual-risk đã tồn tại trong mã và lưới xác nhận. Bổ sung test chứng minh mỗi mode chọn đúng ngưỡng, dual lấy max; không tạo bản trùng. Giữ đầy đủ phương pháp cũ trong config bổ sung; gamma sao từ `LOCKED_PARAMETERS.json`, không chọn lại.

Chạy thử kỹ thuật: đủ 12 ô cây/kịch bản, 2 seed/ô bắt đầu 800000, n_cal=30, n_test=30, alpha=0.1, delta=0.2. Đây là kiểm tra tích hợp, **không dùng để kết luận khoa học**, không nhập vào `results/confirmatory` hay `all_runs.csv`. Config chạy xác nhận bổ sung giữ 200 seed, n_cal=150, n_test=300 để nhóm rà; phiên này không tự nâng smoke thành xác nhận.

## DEV-006 và F-02

Metadata mới ghi HEAD, dirty state trước chạy, UTC bắt đầu/kết thúc, thời lượng monotonic, hash nguồn/config, snapshot config và method specs. Thời lượng từ đọc config đến hết ghi CSV/tổng hợp/vẽ hình, không gồm ghi chính metadata. Nếu không có Git, giá trị null kèm lỗi; không dựng commit giả và không bổ sung hồi tố vào dữ liệu cũ.

Decision report từ chối `all_runs.csv`, partial checkpoint, dòng trùng, khác cấu hình giữa seed, trộn risk/sample size, thiếu phương pháp so sánh hoặc thiếu seed. Mặc định bắt buộc seed 0–199 cho mọi method/cell. Override phục vụ kiểm thử được gắn exploratory và không được ghi trong thư mục kết quả xác nhận gốc. Bảng quyết định chính vẫn chỉ xét các pairing đã có; baseline CP cần bảng so sánh bổ sung, không âm thầm thay quy tắc giữ/bỏ HNCS.
