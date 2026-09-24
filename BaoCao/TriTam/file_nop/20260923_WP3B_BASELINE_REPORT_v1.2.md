# WP3B — Báo cáo baseline v1.2

Ngày cập nhật thực tế: 23/09/2026. Bản này cập nhật trạng thái/quy tắc và tổng hợp
bằng chứng v1.1 đã kiểm hash; không tạo lưới mô phỏng mới hoặc thay of-record.

## 1. Đã làm

DEV-008 đã nghiệm thu theo quyết định 3 ngày 16/09; DEV-012 giữ of-record và generator.
DEV-018 đã có bản vá ứng viên, năm kiểm bắt buộc xanh, toàn suite ứng viên 212 kiểm OK.
Chưa có chữ ký Bá Thành, nên production U và lưới randomized bổ sung chưa triển khai.
Gói rà: [DEV-018](20260922_DEV018_GOI_RA_SOAT_v0.1.md).

`decision_report.py` in Python/NumPy runtime. Replay trước/sau trong cùng runtime
cho hai CSV byte-identical; kết quả lịch sử không bị ghi đè.

### Provenance lưới bổ sung cũ

Đọc 12 metadata: git_dirty=true 12/12, thiếu PYTHONHASHSEED 12/12.
Commit trong metadata: `1bd202606ff4aa16e7fdc2d5a7fb5bace25c51e7` (2 khối), `d22201304e61e55ad0663cb1248b048b0ca586e1` (10 khối).
Commit khi dirty không mô tả trọn mã chạy; dùng source hashes đi kèm để truy vết.
Không suy cùng seed số học thành cùng dataset giữa các lần chạy lịch sử.

### Số ô có cờ theo ID/OOD

Cờ: mean risk riêng > giới hạn riêng + 2 MCSE, mô tả theo 200 seed, không phải G2
hoặc kiểm định đã hiệu chỉnh đa so sánh. Đếm theo ô phương pháp, có thể đồng thời có
rủi ro khác không đánh giá được. Partial-max giữ n/a khi thiếu target đầy đủ.

| Lưới | Phân phối | Ô phương pháp | Có ít nhất một cờ | Có target n/a |
|---|---|---:|---:|---:|
| of_record | ID | 112 | 8 | 0 |
| of_record | OOD | 56 | 36 | 0 |
| supplementary | ID | 152 | 8 | 6 |
| supplementary | OOD | 76 | 46 | 4 |

Chi tiết số đo giữ tại các bảng v1.1 (mỗi comparator in cả intersection_coverage và missed_expert_mass):

- [Of-record ID](20260918_WP3B_RISKS_of_record_ID_v1.1.md), [OOD](20260918_WP3B_RISKS_of_record_OOD_v1.1.md).
- [Bổ sung ID](20260918_WP3B_RISKS_supplementary_ID_v1.1.md), [OOD](20260918_WP3B_RISKS_supplementary_OOD_v1.1.md).
- [Ablation of-record](20260918_WP3B_RISK_ABLATION_of_record_v1.1.md), [bổ sung](20260918_WP3B_RISK_ABLATION_supplementary_v1.1.md).

CP chỉ so cạnh nhau; không so hơn/kém HNCS về size, không đưa CP vào G2.
Không tạo verdict riêng. Các số A/B một ô và suy biến trong v1.1 vẫn là chẩn đoán có giới hạn.

## 2. Cách kiểm chứng

Kiểm hash LF toàn bộ raw được tham chiếu bởi analysis v1.1 trước khi tổng hợp số ô;
không đọc all_runs.csv. Receipt: `../du_lieu/20260923_WP3B_REPORT_EVIDENCE_v1.2.json`.
Replay: `../du_lieu/20260923_WEEK02_VERIFICATION_v0.1.json`.
Log toàn suite ứng viên: `../du_lieu/20260922_DEV018_FULL_SUITE_CANDIDATE_v0.2.txt`.
Suite trên production U cũ còn đỏ ở ba kiểm mới theo thiết kế test-first.

## 3. Chưa làm được

Chưa chạy randomized trên mọi ô sau sửa U vì chưa có chữ ký rà độc lập.
Không khôi phục hash seed lịch sử; không suy target partial-max từ aggregate recall.
Chưa gửi gói rà hoặc ghi ngày/chữ ký thay người phụ trách.

## 4. Giả định đã dùng

MCSE tính giữa dataset seed, giữ phân biệt lưới of-record và supplementary.
Nguyên nhân U cố định: `dart_icd_v2/simulation.py::build_case_sequences` tại nguồn
29cfb28, dòng 317 dùng `[method.seed, stream]`; dataset_seed chưa đi vào RNG đó.
Ứng viên thêm dataset_seed, stream calibration=1/test=2, APS/RAPS chung U.

## 5. Kết quả âm / điều không như mong đợi

Randomized U cũ có cờ rủi ro ID; A/B một ô không chứng minh mọi ô sẽ đạt sau vá.
Dual trùng mass-only trong các cấu hình đã kiểm; không chứng minh hai ràng buộc luôn tương đương.
CP có suy biến; OOD không có tuyên bố bảo đảm; mô phỏng không là bằng chứng lâm sàng.
Lần toàn suite ứng viên đầu lỗi thiếu tệp tham chiếu; log lỗi được giữ cùng log kiểm lại.

## 6. Đề xuất việc tiếp theo

Bá Thành rà độc lập gói DEV-018. Khi đủ điều kiện, áp dụng patch và chạy chỉ randomized
vào thư mục bổ sung mới, ghi PYTHONHASHSEED/runtime và đủ metadata; giữ nguyên khóa gamma.
Minh Hiền điều phối tiến độ; vai nghiệm thu WP3B vẫn thuộc Bá Thành.
