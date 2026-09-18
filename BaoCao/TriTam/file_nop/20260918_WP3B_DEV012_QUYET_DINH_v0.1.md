# DEV-012 — Hai phương án trình Bá Thành

Soạn thực tế 16/09/2026; tên tệp theo mốc giao việc 18/09. Trí Tâm, AI hỗ trợ phân tích/soạn thảo. **Chưa có quyết định của Bá Thành trong hồ sơ này.** Không sửa mã, gamma hoặc governance.

## 1. Vấn đề và bằng chứng

NumPy seed không cố định thứ tự hash của chuỗi trong set/frozenset. `simulation.py` duyệt latent_supported để tiêu thụ RNG; thay hash seed có thể gán draw sang nhãn khác, kéo theo dữ liệu khác. Các tổng float duyệt tập ở core cũng có thể lệch bit cuối.

Nguồn: `20260912_WP3B_HASHSEED_PROBE_v1.0.json`; báo cáo Hiền `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` §3–4. Hiền xác nhận phân loại HNCS-vs-flat và HNCS-vs-CRSVP không đổi giữa hai lượt đã có. Điều đó không chứng minh dữ liệu giống nhau hoặc bảo đảm kết luận không đổi sau mọi sửa chữa.

## 2. So sánh phương án

| | A — Giữ of-record | B — Sửa generator và tái xác nhận |
|---|---|---|
| Hành động | Giữ artifact lịch sử; mô tả ngoại lệ tái lập; bắt buộc ghi hash seed và runtime cho mọi lượt sau | Sắp thứ tự duyệt có ảnh hưởng RNG/số học, kiểm hồi quy, chạy lại validation gamma, khóa gamma mới rồi xác nhận |
| Chi phí chạy | Không chạy lại toàn lưới vì DEV-012; cần audit/provenance và kiểm tái lập nhỏ | Một vòng validation đầy đủ và một vòng confirmatory đầy đủ; giữ lưu trữ cả phiên bản cũ/mới |
| Ưu điểm | Bảo toàn báo cáo và phê duyệt hiện có; có đối chiếu độ vững từ hai lượt | Định nghĩa dữ liệu ít phụ thuộc process/hash seed; dễ tái lập về sau |
| Giới hạn | Không khôi phục được hash seed lịch sử chưa ghi; pin hash seed không bảo đảm cross-version | Sửa RNG đổi dữ liệu calibration/test và validation, có thể đổi gamma và kết luận; không chọn chỉ ô thuận lợi |
| Khóa cần đổi | Không đổi gamma/target | Phải chốt protocol/phiên bản và khóa mới trước confirmatory |
| Nghiệm thu | Ghi rõ runtime/hash seed và ngoại lệ, giữ raw của hai lượt | Kiểm khác hash seed trên raw; validation/test tách luồng; báo đủ ô/kết quả âm |

## 3. Danh sách điểm cần audit nếu chọn B

Các vị trí theo checkout lúc soạn; đối chiếu theo tên hàm vì số dòng có thể dịch:

- `simulation.py::_simulate_annotators` quanh dòng 146: duyệt latent_supported trước rng.random(); đây là thay đổi phân bổ draw thực chất.
- `core.py::validate_supported_set_and_distribution` quanh 322: cộng q trên hiệu hai tập; mảng q cũng tạo từ leaf-label set trước phép tổng.
- `core.py` quanh 387: tính mass risk trên labels trừ prediction trong hiệu chỉnh.
- `core.py` quanh 469: tổng covered mass trong evaluate_predictions.
- Rà toàn bộ duyệt set khác, tie-breaking, cache keys và thứ tự tổng; không coi ba dòng nêu trên là danh sách đầy đủ.

Đề xuất kiểm trước/sau trên process hash seed 0/1/2 với cùng runtime. Nếu muốn bitwise qua runtime/NumPy thì cần đặc tả số học và version riêng; sorted đơn thuần không hứa điều đó.

## 4. Khuyến nghị trình duyệt

Theo bằng chứng hiện có và nhận xét Hiền, đề nghị **A cho bản of-record hiện hành**, giữ lưới mới làm đối chiếu độ vững có hạn chế. Nếu nhóm cần tái lập dữ liệu không phụ thuộc hash seed cho phiên bản kế tiếp, thực hiện B như một vòng xác nhận mới đầy đủ. Không đổi bảng cũ để khớp hash.

Quyết định Bá Thành: **chưa ghi nhận**. Phạm vi chạy lại, người thực hiện, thời gian và mã deviation: do nhóm chốt. Hồ sơ U riêng phải được phối hợp để tránh chạy lại hai lần nếu chọn B.
