# WP2 — Gap statement và danh sách claim (v0.1, bản nháp có điều kiện)

- **Ngày:** 2026-09-05
- **Người viết:** Bá Thành (trưởng nhóm)
- **Nhiệm vụ:** T1 trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.3
- **Vì sao là v0.1 chứ không phải v1.0:** T1 nói rõ gap statement viết **sau khi Trí Tâm
  nộp ma trận tính mới**. Ma trận chưa có (`governance/ARTIFACT_STATUS.csv`: *Novelty
  matrix (WP2) — not_started*). Bản này khoá phần **không** phụ thuộc rà soát tài liệu —
  bảng claim ở §3, vốn chỉ phụ thuộc bằng chứng đã có trong repo — và để ngỏ phần định vị
  ở §2. Bản v1.0 phát hành khi có `BaoCao/TriTam/du_lieu/WP2_NOVELTY_MATRIX_v1.0.csv`.

---

## 1. Gap statement (nháp, tối đa 4 câu)

> Đánh giá chẩn đoán phân biệt hiện được đo bằng một nhãn vàng duy nhất, trong khi chính
> hai bác sĩ chỉ đồng thuận ở mức κ = 0,47 tại cấp mã ICD-10 ba ký tự (n = 189), nên phần
> lớn «sai» đo được là bất đồng chuyên gia chứ không phải lỗi hệ thống. Hướng dự đoán tập
> có kiểm soát rủi ro giải quyết được phần bất định, nhưng các công thức thông dụng vẫn
> giả định một nhãn đúng và bỏ qua cấu trúc phân cấp của không gian mã. DART-ICD đặt bài
> toán ở dạng khác: target là **tập** mã được chuyên gia ủng hộ kèm phân bố plausibility,
> chỉ số là rủi ro kép (bỏ sót giao và khối lượng chuyên gia bị bỏ lỡ), và không gian mã
> là cây ICD-10. Đóng góp được tuyên bố trong phạm vi bằng chứng hiện có: một benchmark
> đa chuyên gia cùng phân tích thực nghiệm; biến thể tree-aware (HNCS) chỉ được tuyên bố
> ở điều kiện đã định trước, nơi nó thực sự có lợi.

🔴 **Kiểm tra bắt buộc:** đoạn trên không chứa từ «first», «novel», «đầu tiên». Ràng buộc
này giữ nguyên cho tới khi ma trận tính mới tồn tại.

---

## 2. Định vị bài — hai nhánh, chưa chốt

Chốt nhánh nào là quyết định của trưởng nhóm, nhưng T1 buộc quyết định đó đọc ma trận
trước. Điều kiện kích hoạt được ghi ra ở đây, **trước** khi nhìn thấy ma trận:

| Nhánh | Chọn khi | Hệ quả cho manuscript |
|---|---|---|
| **Benchmark–empirical** | Ma trận cho thấy có công trình đã bao phủ ít nhất một trong: partial-label CP, hierarchical CP với target tập, CRC nhiều rủi ro — ở mức trùng với công thức của DART | Đóng góp chính = benchmark đa chuyên gia + phân tích thực nghiệm. HNCS xuống mục ablation/biến thể có điều kiện. |
| **Method–benchmark** | Ma trận cho thấy **không** công trình nào ghép đủ ba yếu tố: target tập từ bất đồng chuyên gia · rủi ro kép · cấu trúc cây; **và** WP3-bổ sung giữ được lợi thế của HNCS sau khi thêm 3 nhóm baseline | Đóng góp chính = HNCS + hiệu chỉnh dual-risk. Benchmark là phần hỗ trợ. |

**Nghiêng về đâu, tính đến hôm nay.** Bằng chứng hiện có nghiêng về **benchmark–empirical**:
HNCS chỉ có lợi ở 2/12 ô xác nhận, cả hai đều là `q_mismatch`; ở 10 ô còn lại nó không
phân biệt được với flat, và ở `id_moderate` cùng `long_tail` thì `flat`, `hncs` (γ = 0) và
`crsvp_r3` cho dự đoán **trùng khít từng bit** (`docs/DECISION_WP3.md`). Đó chưa đủ để
bán một đóng góp thuật toán. Ghi nhận nghiêng này là để nhóm biết đường chuẩn bị, **không**
phải quyết định đã chốt — chốt sau ma trận.

---

## 3. Danh sách claim được phép / không được phép

Bảng này **khoá từ hôm nay** và không phụ thuộc WP2. Nguồn: mục 13.3 của tài liệu hướng
dẫn 31/07, cộng ràng buộc bằng chứng thực tế của repo
(`governance/ARTIFACT_STATUS.csv`, `docs/DECISION_WP3.md`).

| ✅ Được phép tuyên bố | ❌ Không được phép tuyên bố |
|---|---|
| Dự đoán tập dưới bất đồng chuyên gia | Chẩn đoán tự động, hỗ trợ quyết định lâm sàng |
| Kiểm soát rủi ro dưới giả định exchangeability | Tin cậy dưới lệch phân phối (OOD) |
| Dùng taxonomy ICD-10 làm không gian chuẩn hoá | Mã hoá ICD-10 chính thức, thay thế coder |
| Đóng góp benchmark và thực nghiệm | «First» / «novel» khi chưa có ma trận tính mới |
| Có báo cáo kết quả âm | Chỉ chọn scenario thuận lợi để báo cáo |
| HNCS có lợi **trong điều kiện mismatch đã định trước**, trên cây tổng hợp 30 và 40 nhãn, ở cùng mức rủi ro: tập nhỏ hơn, đơn giản hơn về cấu trúc, chính xác hơn so với cả flat và CRSVP-3, kèm MCSE ghép cặp | HNCS là lợi thế thuật toán tổng quát — sai: 10/12 ô không phân biệt được với flat |
| CRSVP r = 1 trả toàn bộ không gian nhãn 37–85% số ca trên các cây này, đúng như bài gốc mô tả | Dùng CRSVP-1 làm baseline chính, hay coi coverage 0,888 của nó là đạt mục tiêu |
| DEV-018 supplementary: APS randomized so với APS không randomized giảm size 63,8–68,7% và tăng precision 143,3–173,9% ở `id_moderate`/`long_tail`, **nhưng** MM (khối lượng chuyên gia bị bỏ lỡ) tăng +0,043 … +0,070 ở cả tám cặp ô dễ (APS/RAPS × bốn ô) trong khi IC chỉ tăng +0,006 … +0,011; ở `high_ambiguity`/`q_mismatch` size giảm 11–24% và precision tăng 31–64%; **và** làm hại ở `ood_cross_chapter` (precision giảm 24,1–30,8% với APS, 25,7–32,1% với RAPS) cùng `overconfident_shift` (size tăng 45,6–50,2% với APS, 44,1–46,4% với RAPS). Các khoảng là min–max qua các ô, không phải khoảng tin cậy; MCSE từng ô nằm trong báo cáo WP3B v1.4. Không suy randomization luôn có lợi; xem IC/MM và hạn chế OOD. Không thay of-record. Số cũ là của một lần rút U dùng chung cho mọi ô (biên bản v1.6 QĐ3), đã thay bằng số bổ sung | Randomization luôn có lợi |
| Mọi phương pháp đều hỏng dưới OOD cross-chapter (coverage 0,53 so với mục tiêu 0,90) | Có bảo đảm nào sống sót qua lệch phân phối mà không hiệu chỉnh lại |
| Kết quả là mô phỏng thống kê trên dữ liệu tổng hợp | Bất kỳ tuyên bố nào về hiệu quả lâm sàng, độ an toàn, hay dùng được trên bệnh nhân |
| κ = 0,47 (3 ký tự, n = 189) và κ = 0,41 (3 ký tự, n = 80) là **hai mẫu khác nhau** của MedicalGraph, trích từ `so_lieu_chot.json` | Trích Hit@5 = 11,60% / MRR = 0,064 từ `MedicalGraph/README.md` — xem §4 |

---

## 4. Quyết định về số liệu MedicalGraph được trích vào bài

Đây là một trong ba việc nhỏ mà `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.3 giao. Đã đối
chiếu hai nguồn ngày 2026-09-05:

| Nguồn | Hit@1 | Hit@3 | Hit@5 | MRR |
|---|---|---|---|---|
| `MedicalGraph/docs/so_lieu_chot.json`, khối `MedKG-HRR (of-record)` | 3,31% | — | **6,63%** | **0,0442** |
| `MedicalGraph/README.md` §3, dòng MedKG-HRR (ghi «1.109 bệnh, tập đóng») | 3,31% | 7,73% | **11,60%** | **0,064** |

**Quyết định.** Bài DART-ICD trích **`so_lieu_chot.json`**, không trích README. Lý do: tệp
JSON ghi rõ tệp nguồn per-query, bám SHA-256 16 ký tự đầu, và ngày truy nguyên
(2026-08-24); README không ghi nguồn cho hàng đó. Chính tệp JSON cũng cảnh báo có **hai
lượt chạy khác nhau cùng cho Hit@1 = 3,31%** — đúng loại bẫy mà con số của README rơi vào.

**Việc còn treo, không thuộc repo này:** cặp 11,60% / 0,064 của README không khớp bất kỳ
khối nào trong `so_lieu_chot.json`, kể cả bẫy fallback đã ghi ở đó (7,18% / 0,0469). Phải
truy trong repo MedicalGraph xem nó là lượt chạy nào, rồi hoặc sửa README hoặc bổ sung
khối tương ứng vào `so_lieu_chot.json`. Phiên này **không** sửa repo MedicalGraph.

Trong phạm vi DART-ICD, chỉ trích ba con số: κ = 0,4706 (3 ký tự, n = 189) ·
Hit@1 = 3,31% (tập độc lập) · Hit@1 = 87,67% (cùng phân phối), cả ba từ nguồn có bám.
