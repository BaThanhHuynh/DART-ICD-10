# Trả lời VH-1…VH-4 cho Minh Hiền — bản nháp v0.1

- **Ngày:** 2026-09-10
- **Trả lời cho:** `BaoCao/MinhHien/du_lieu/20260909_WP8_PILOT_SCHEMA_v0.1.md` §8
- **Người soạn:** trợ lý AI, theo yêu cầu của người dùng phiên này. Văn Hoàng xác nhận
  hoặc sửa trước khi Minh Hiền dùng.

Quy tắc trả lời: câu nào **tài liệu gốc đã quyết** thì trích nguồn và coi là đã trả lời.
Câu nào tài liệu im lặng thì ghi **«đề xuất»** — đó là quyết định của Văn Hoàng và Bá Thành,
không phải của trợ lý.

| Mã | Câu hỏi | Trả lời | Loại |
|---|---|---|---|
| **VH-1** | Workbook thật có hình dạng nào? | **Chưa trả lời được.** `DART_ICD_Pilot_Workbook_v1.1.xlsx` và annotation protocol v1.1 được báo cáo 31/07 (§21, §21.1) mô tả là đã hoàn thành, và `governance/ARTIFACT_STATUS.csv` ghi `complete` — nhưng **không tìm thấy tệp nào** trong repo hay trên ổ `D:\` / thư mục người dùng (quét 2026-09-10). Mô tả còn lại trong báo cáo 31/07: «tối đa 700 bản ghi; dropdown; plausibility; `validation_status` tự động» và đầu ra «`A_sup`, `A_cond`, `q_vote`, `q_sup`, panel code, trạng thái sẵn sàng phân tích». **Đề xuất:** dùng schema 4 bảng của Minh Hiền làm data dictionary cho workbook v1.2, trừ khi tìm lại được v1.1 | cần tìm tệp |
| **VH-2** | Điểm plausibility có phân bổ cho `conditional`/`contradicted` không? | **Không.** 100 điểm chỉ chia giữa các mã SUPPORTED. Nguồn: hướng dẫn 31/07 §7.3 «Tổng plausibility bằng 100, không phân bổ cho mã conditional»; báo cáo 31/07 §6 «Phân bổ đúng 100 điểm plausibility giữa các mã SUPPORTED» và §21 «Phân bổ 100 điểm chỉ giữa các mã supported»; prototype có test `test_plausibility_outside_supported_rejected`. **Hệ quả cho schema §3:** thêm ràng buộc `class ∈ {conditional, contradicted} ⟹ points = 0`, và `q_sup` chuẩn hoá trên tập supported | đã quyết trong tài liệu gốc |
| **VH-3** | Debrief gán một hay nhiều nguyên nhân? | Tài liệu gốc **không nói**. **Đề xuất:** đúng **một** nguyên nhân chính thuộc ba nhóm của §3.5 V5 (lỗi guideline · lỗi taxonomy · bất đồng lâm sàng thực chất), thêm `cause_secondary` chỉ để mô tả; `M01` và `M09` chỉ đọc nguyên nhân chính. Khớp giả định hiện tại của SAP §5.2. Phải chốt trước buổi debrief đầu tiên | đề xuất |
| **VH-4** | Có bước phân xử không? | **Có.** Hướng dẫn 31/07 §9.2 bước 8 «Tổ chức adjudication; giữ nguyên toàn bộ nhãn cá nhân»; §14.1 giao annotation QC «đào tạo, kiểm tra workbook, adjudication». Bảng `adjudication` của schema giữ nguyên; giả định A1 của SAP đứng vững | đã quyết trong tài liệu gốc |

## Thông tin thêm cho Q1–Q5 của SAP (không phải câu hỏi cho Văn Hoàng, nhưng tài liệu gốc có nói)

- **Q1 — panel cố định?** Hướng dẫn §9.1: «Bác sĩ toàn tập: 3 người gán độc lập» cho 100 ca,
  cộng «Panel mở rộng 5–7 người cho 30–40 ca mơ hồ». Nghĩa là panel lõi **cố định 3 người**
  cho toàn tập; panel mở rộng là tầng thứ hai. Còn phải quyết: `M02` tính trên 3 người lõi
  hay gộp cả panel mở rộng.
- **Q2/Q4 — test–retest.** Hướng dẫn §9.1: «20–30 ca sau tối thiểu **2 tuần**»; §9.2: gửi lại
  «theo thứ tự ngẫu nhiên». Không nói ai gán lại.

## 🔴 Phát hiện: khoảng cách test–retest lệch giữa hai tài liệu

| Tài liệu | Khoảng cách |
|---|---|
| Hướng dẫn 31/07 §9.1 | **≥ 2 tuần** |
| `WP8_GO_NOGO_RULES_v1.0.md` (khoá 05/09), dòng *test–retest* | **≥ 7 ngày** |
| Schema Minh Hiền §2 (ràng buộc của `M13`) | ≥ 7 ngày (theo go/no-go) |

Go/no-go đã khoá lệch hướng dẫn mà chưa có dòng deviation. Chưa có dữ liệu pilot nên sửa
lúc này **không** gây rò rỉ. Bá Thành chọn: (a) ghi deviation giữ 7 ngày kèm lý do, hoặc
(b) sửa về 14 ngày qua deviation. Minh Hiền cập nhật ràng buộc `M13` theo kết quả.

## VH-5 (câu hỏi mới, lộ ra khi soạn 20 ca đào tạo)

**Ca mà chẩn đoán khả dĩ nằm ngoài sổ mã thì gán gì?** Ví dụ TR17 (đau lưng cơ học, tiểu
bình thường). Protocol chỉ có SUPPORTED · CONDITIONAL · CONTRADICTED ·
INSUFFICIENT_INFORMATION. Nếu bác sĩ dồn loại ca này vào INSUFFICIENT thì tỷ lệ insufficient
bị thổi phồng và **G6 (> 10 %) có thể bị kích hoạt vì lý do sai** — do phạm vi sổ mã, không
phải do thiếu thông tin. Đề xuất: thêm cờ riêng `OUT_OF_CODEBOOK` (không tính vào `M03`),
hoặc ghi rõ trong protocol rằng loại ca này bị loại ở bước chọn ca. Cần chốt trước WP5.
