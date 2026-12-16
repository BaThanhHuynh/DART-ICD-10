# WP8 — Quy tắc go/no-go (bản v1.1, sửa từ bản khoá v1.0)

> **v1.1 — 2026-11-16, trước khi có dữ liệu pilot (DEV-055).** Không đổi ngưỡng nào; bảng ở
> §2 giống hệt v1.0 và `governance/WP8_THRESHOLDS.json`. Ba thay đổi: (1) G1b đọc trên
> khoảng tin cậy bootstrap theo ca (§1); (2) thuật toán đọc bảng viết tường minh (§2);
> (3) chốt bốn ca biên Q-A..Q-D của Minh Hiền (§2). Căn cứ:
> `BaoCao/MinhHien/file_nop/20261112_WP8_LOGIC_TEST_REPORT_v1.0.md` và hướng dẫn của thầy
> (WP8, điểm 1–6). Bản v1.0 giữ nguyên làm bản khoá gốc.

- **Ngày khoá:** 2026-09-05
- **Người khoá:** Bá Thành (trưởng nhóm)
- **Trạng thái dữ liệu tại thời điểm khoá:** chưa có bất kỳ ca pilot nào. Sổ mã WP4 chưa
  viết, 20 ca đào tạo WP5 chưa dựng, chưa bác sĩ nào gán nhãn. Đây là điều kiện để tài
  liệu này có giá trị: nó được viết **trước** khi nhìn thấy dữ liệu.
- **Nguồn:** bảng 10.2 của
  `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx`, chuyển từ mô
  tả định tính sang ngưỡng số cụ thể cho dự án này.
- **Nhiệm vụ:** T2 trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.3.
- **Sửa đổi:** 2026-09-11, trước khi có dữ liệu pilot — DEV-010 (vế phân vị 90 của G1) và
  DEV-011 (khoảng cách và cách chọn ca test–retest). Biên bản:
  `20260911_WP8_BIEN_BAN_QUYET_DINH_v1.0.md`.
- **Sửa đổi:** 2026-09-16, trước khi có dữ liệu pilot — DEV-014 (quy tắc đọc khoảng tin
  cậy cho bốn vế không phải tỷ lệ, §1.1 dưới đây) và DEV-015 (`governance/WP8_THRESHOLDS.json`
  thành nguồn duy nhất của mọi ngưỡng). Biên bản:
  `20260916_WP8_BIEN_BAN_QUYET_DINH_v1.1.md`.

> 🔴 **Luật sửa đổi.** Sau ngày khoá, mọi thay đổi ngưỡng trong tài liệu này phải có một
> dòng trong `governance/DEVIATION_LOG.csv` ghi rõ ngưỡng cũ, ngưỡng mới, lý do và ngày —
> **trước** khi bản sửa được dùng để ra quyết định. Sửa ngưỡng sau khi đã nhìn thấy dữ
> liệu pilot mà không ghi deviation là làm hỏng giá trị chứng minh của toàn bộ pilot.

---

## 1. Phạm vi và cách đọc số

Bộ quy tắc áp cho **pilot 100 ca × 3 bác sĩ**, chạy sau vòng đào tạo 20 ca (WP5). Mọi
ngưỡng tỷ lệ đọc trên n = 100 ca.

**Quy tắc đọc số — áp cho mọi dòng có ngưỡng tỷ lệ:**

- Báo cáo **điểm ước lượng kèm khoảng tin cậy Wilson 95%**. Với n = 100, tỷ lệ quanh 0,20
  có CI rộng khoảng ±8 điểm phần trăm. Bộ quy tắc được thiết kế với độ rộng đó trong đầu,
  không giả vờ chính xác hơn.
- Ngưỡng coi là **đạt** khi điểm ước lượng vượt ngưỡng **và** cận dưới CI 95% không thấp
  hơn ngưỡng quá 8 điểm phần trăm.
- Ngưỡng coi là **không đạt rõ ràng** khi cận trên CI 95% nằm dưới ngưỡng.
- Nằm giữa hai trường hợp = **vùng xám**, xử theo §4.
- **Ngoại lệ G1b *(DEV-055, 2026-11-16)*:** khoảng tin cậy của agreement nhãn lớp là
  **bootstrap theo ca 95%** (percentile, lấy lại cả ca), không phải Wilson trên tổng số mã.
  Lý do: các mã trong một ca không độc lập. Ví dụ của Minh Hiền: 15 ca đồng ý cả 5 mã, 3 ca
  không mã nào → 75/90; Wilson cho cận dưới 0,743 (khớp), bootstrap theo ca cho 0,667 (vùng
  xám). Ngưỡng 0,80 và biên 8 điểm giữ nguyên. Wilson vẫn in để đối chiếu.
- Công thức tính từng chỉ số do WP8 SAP (Minh Hiền) định nghĩa. Tài liệu này khoá **ngưỡng
  và hệ quả quyết định**, không khoá công thức.

### 1.1. Bốn vế không phải tỷ lệ — quy tắc riêng *(DEV-014, 2026-09-16)*

Quy tắc ở §1 viết cho **tỷ lệ đọc trên n = 100**, và biên 8 điểm của nó được hiệu chỉnh
cho đúng độ rộng đó. Bốn vế dưới đây không thuộc dạng ấy, nên §1 không áp thẳng được:

| Vế | Đại lượng | Vì sao §1 không áp thẳng |
|---|---|---|
| **G3b** | κ mức mã 3 ký tự < 0,35 | κ không phải tỷ lệ |
| **G5b** | Spearman của `q_sup` < 0,50 | không phải tỷ lệ |
| **G5a** | JSD trung vị > 0,25 | là tỷ lệ, nhưng đọc trên N_tr = 20 chứ không phải n = 100 |
| **G1c** | JSD trung vị ≤ 0,10 | như trên, và điều kiện theo chiều «dưới ngưỡng» |

**Quy tắc áp cho đúng bốn vế này — phương án (B), chỉ theo khoảng tin cậy:**

- **Khớp** khi **cả** khoảng tin cậy 95% nằm phía khớp.
- **Không khớp rõ ràng** khi **cả** khoảng tin cậy 95% nằm phía không khớp.
- Còn lại = **vùng xám**, xử theo §4.
- **Không** áp biên 8 điểm của §1 cho bốn vế này.

**Vì sao.** Đọc theo điểm ước lượng là giấu mất độ bất định. Trên dữ liệu giả, khoảng tin
cậy của κ là [0,310 ; 0,468] và của Spearman là [0,242 ; 0,908] — cả hai đều **chứa** ngưỡng
của chính mình. Đọc theo điểm ở đó là ra kết luận cứng trên dữ liệu gần như không có thông
tin. Hệ quả chấp nhận được: nhiều vế sẽ rơi vào vùng xám hơn, và vùng xám xử bằng cách thu
thêm ca hoặc quyết theo hướng thận trọng hơn — **không bao giờ** bằng cách nới ngưỡng.

✅ **Đã xong 20/09** (commit `28a583a`, Minh Hiền): `experiments/analyze_pilot.py` đọc bốn
vế này theo khoảng tin cậy (`CI_ONLY_CLAUSES`), không còn đọc theo điểm ước lượng. Tài liệu
này và mã đã khớp. *(Câu trạng thái sửa 29/09 theo biên bản v1.5; không đổi quy tắc nào.)*

**Định nghĩa dùng chung**

| Ký hiệu | Nghĩa |
|---|---|
| `A_sup` | tập mã được ủng hộ (supported) sau phân xử |
| `A_cond` | tập mã có điều kiện (conditional) |
| `q_sup` | phân bố plausibility trên `A_sup` |
| *bất đồng thực chất* | ca có \|`A_sup`\| > 1 **và** debrief xếp nguyên nhân vào nhóm «bất đồng lâm sàng thực chất», không phải lỗi guideline hay lỗi taxonomy |
| *test–retest* | 20 ca gán lại sau ≥ **14 ngày** bởi cùng bác sĩ, không xem nhãn lượt 1 của mình; **quy tắc** chọn 20 ca (seed 20260909, 20 ca hợp lệ đầu tiên — SAP v1.0 `M13`) khoá **trước** khi pilot chạy, **danh sách** sinh ra sau vòng 1 *(DEV-011)* |

---

## 2. Bảng quyết định — sáu dòng bắt buộc

Đọc bảng **theo thứ tự từ trên xuống**. Thứ tự này là một phần của quy tắc, không phải cách
trình bày: G3 và G4 mô tả hỏng hóc ở tầng dữ liệu, phải chặn trước khi đọc tới kết luận
thuận lợi ở G1.

**Thuật toán đọc *(v1.1, DEV-055)*.** Thay câu «dòng đầu tiên khớp là dòng quyết định» của
v1.0. Quyết định không đổi so với mã đang chạy: Minh Hiền vét cạn 486 tổ hợp, 0 lệch (báo
cáo logic 12/11, T0).

1. Mỗi dòng có một trạng thái: **khớp**, **không khớp**, hoặc **chưa xác định** (vùng xám,
   hoặc mẫu số rỗng).
2. G2 chỉ xét khi đã biết G1: G1 không khớp → G2 không khớp; G1 chưa xác định → G2 chưa
   xác định.
3. Đọc theo thứ tự G3 → G6 → G4 → G5 → G2 → G1.
4. G6 và G5 là dòng **cộng dồn**: khớp thì ghi thêm quyết định của dòng đó rồi đọc tiếp;
   chưa xác định thì ghi nhận rồi đọc tiếp.
5. G3, G4, G2, G1 khớp → đó là **quyết định chính**; dừng đọc.
6. G3, G4, G2, G1 chưa xác định → dừng; trưởng nhóm quyết theo §4, không nới ngưỡng.
7. Đọc hết mà không dòng nào quyết → «không dòng nào khớp»; trưởng nhóm quyết theo §4.
8. Chỉ quyết định cộng dồn ghi nhận **trước** điểm dừng mới có hiệu lực. Báo cáo vẫn in đủ
   sáu dòng.

> **Hiệu đính 2026-11-25 (Bá Thành, theo D09 của Minh Hiền; giữ nguyên câu gốc ở bước 2 và 6).**
> Từ DEV-056 (d), `experiments/analyze_pilot.py` (`decision_path`) làm khác lời văn ở một chỗ: G2 chưa xác định **chỉ vì**
> G1 chưa xác định thì **không** dừng ở G2; đọc tiếp tới G1 và dừng ở G1, dòng gây ra. G2 chưa xác định vì lý do riêng
> của nó thì vẫn dừng ở G2. G1 là dòng duy nhất sau G2, nên quyết định và hành động theo §4 không đổi; chỉ nhãn
> «dòng dừng» trong báo cáo khác. Không đổi ngưỡng, không cần dòng sai lệch mới (D01 v1.2, QĐ18).

**Bốn ca biên đã chốt *(2026-11-16, trả lời Q-A..Q-D)*:**

- **Q-A — G3 và G6 cùng khớp:** chỉ SỬA PROTOCOL. Dòng G6 vẫn in, đọc lại sau pilot bổ sung
  với protocol mới. Lý do: khi protocol hỏng, tỷ lệ INSUFFICIENT đo bằng protocol đó chưa
  đáng tin.
- **Q-B — G4 và G5 cùng khớp:** THU HẸP là quyết định chính. Dòng G5 vẫn in; xét lại `q_sup`
  trên phạm vi đã thu hẹp. Lý do: hạ `q_sup` của một target sắp thay là quyết định thừa.
- **Q-C — điều kiện cộng thêm của G6:** theo tiêu chí riêng của G6, không đợi G1 khớp. Lý do:
  v1.0 đã ghi «không chặn G1 — hai quyết định cộng dồn được»; tầng defer cần cả khi không GO.
- **Q-D — mẫu số M09:** giữ DEV-013 (`N_ca` trừ ca ngoài sổ mã). Báo cáo pilot in **cả hai**
  mẫu số (`N_ca` = 100 và mẫu số sau DEV-013) để đối chiếu với hướng dẫn của thầy. Phần in
  hai mẫu số chưa có trong mã — DEV-056, Minh Hiền làm.

| # | Quan sát (ngưỡng số) | Quyết định |
|---|---|---|
| **G3** | ≥ **50%** số ca bất đồng được debrief xếp vào «lỗi guideline» hoặc «lỗi taxonomy» (hai nhóm cộng lại), **hoặc** κ mức mã 3 ký tự < **0,35** | **SỬA PROTOCOL.** Phát hành `annotation_protocol_v1.3`, gán lại 20 ca, chạy pilot bổ sung 20–30 ca. Không mở rộng benchmark trước khi tỷ lệ này xuống dưới 50% **và** κ ≥ 0,35. |
| **G6** | Tỷ lệ ca `INSUFFICIENT_INFORMATION` > **10%** (cận dưới CI 95% > 0,05) | **THÊM TẦNG defer.** Bổ sung bài toán con «đủ / không đủ thông tin» đứng trước bài toán tập, báo cáo hai tầng riêng. Không ép gán mã cho nhóm này. Không chặn G1 — hai quyết định cộng dồn được. |
| **G4** | Tỷ lệ ca có \|`A_sup`\| > 1 < **10%** (cận trên CI 95% < 0,20) | **THU HẸP.** Chuyển trọng tâm sang hard cases, hoặc đổi trọng tâm bài sang tầng khác. Ở tỷ lệ này target đa chuyên gia không đủ tín hiệu để nghiên cứu. |
| **G5** | JS divergence test–retest của `q_sup`: trung vị > **0,25**, **hoặc** tương quan Spearman của `q_sup` giữa hai lượt < **0,50** | **HẠ `q_sup`.** Giữ `A_sup` làm target tập; `q_sup` xuống phân tích phụ, không dùng làm supervision chính và không vào endpoint chính. `A_sup` vẫn dùng bình thường nếu G1 đạt. |
| **G2** | Dữ liệu đạt G1 nhưng HNCS **không** có lợi trong simulation: có lợi ở < **2/12** ô, **hoặc** không có lợi ở bất kỳ ô mismatch nào đã định trước | **GO với Flat dual-risk** làm phương pháp chính; HNCS thành ablation và báo cáo như kết quả âm. |
| **G1** | Bất đồng thực chất ≥ **20%** số ca · phân loại supported/conditional ổn định (test–retest agreement trên nhãn lớp ≥ **0,80**) · plausibility test–retest chấp nhận được (JS divergence trung vị ≤ **0,10**; phân vị 90 chỉ báo cáo mô tả, không còn là điều kiện — *DEV-010*) | **GO.** Mở rộng benchmark theo WP9, giữ target đa chuyên gia. |

**Đọc thêm về κ.** Kỳ vọng đặt theo MedicalGraph, cùng mức mã 3 ký tự: κ = 0,4706 trên
n = 189 (`D:\codevstdio\repo\MedicalGraph\docs\so_lieu_chot.json`). Vùng chấp nhận cho
DART-ICD là **κ ∈ [0,35 ; 0,75]** ở mức 3 ký tự. Dưới 0,35 kích hoạt G3. Trên 0,75 nghĩa
là ca quá dễ — kiểm G4, vì khi đó bất đồng thực chất gần như chắc chắn cũng không đạt.

---

## 3. Trạng thái hiện tại của G2 — dòng duy nhất đã có bằng chứng

G2 là dòng duy nhất đọc được **ngay hôm nay**, vì nó chỉ phụ thuộc simulation, không phụ
thuộc pilot.

- Bằng chứng: `docs/DECISION_WP3.md` — 12 ô xác nhận, 200 dataset ghép cặp mỗi ô.
- Quan sát: HNCS có lợi ở **2/12** ô, hại ở **0/12**. Cả hai ô đều là `q_mismatch`, đúng
  nhóm mismatch đã định trước.
- Đối chiếu ngưỡng: **không** rơi vào G2. Kết luận WP3 «HNCS là biến thể có điều kiện»
  đứng vững trước bộ quy tắc này.
- 🔴 Ranh giới sát: 2/12 đúng bằng ngưỡng. Nếu WP3-bổ sung (Trí Tâm) thêm baseline và một
  trong hai ô mất lợi thế, G2 kích hoạt và phương pháp chính chuyển sang Flat dual-risk.
  Ngưỡng này được ghi ra **trước** khi baseline mới chạy — đúng để tránh việc đọc kết quả
  rồi mới chọn luật.

---

## 4. Vùng xám và ai quyết

Khi một dòng rơi vào vùng xám theo quy tắc CI ở §1:

1. Ghi rõ dòng nào, chỉ số nào, điểm ước lượng và CI.
2. **Không** tự nới ngưỡng. Hai lựa chọn hợp lệ: (a) thu thêm ca cho tới khi CI đủ hẹp để
   kết luận, hoặc (b) quyết theo hướng **thận trọng hơn** — hướng đưa ra tuyên bố yếu hơn.
3. Quyết định do trưởng nhóm ký, ghi ngày, dán vào báo cáo pilot (mục 10.3 của tài liệu
   hướng dẫn 31/07).

---

## 5. Chữ ký khoá

| Vai trò | Người | Ngày | Ghi chú |
|---|---|---|---|
| Trưởng nhóm | Bá Thành | 2026-09-05 | Khoá bản v1.0 khi chưa có dữ liệu pilot. **2026-09-11:** sửa G1 và định nghĩa test–retest qua DEV-010, DEV-011 — xử lý việc Minh Hiền nêu ở dòng dưới. **2026-09-16:** thêm §1.1 (quy tắc đọc CI cho bốn vế không phải tỷ lệ) qua DEV-014, và chuyển mọi ngưỡng sang `governance/WP8_THRESHOLDS.json` qua DEV-015 — xử lý việc 3 và việc 4 Minh Hiền nêu trong `20260911_WP8_PHAN_HOI_BA_THANH_v0.1.md`. **2026-09-29:** sửa câu trạng thái cuối §1.1 thành «đã xong» — mã đọc theo CI từ `28a583a`; không đổi quy tắc nên không cần dòng sai lệch (biên bản v1.5 QĐ3). Vẫn chưa có dữ liệu pilot nào |
| Statistics | Minh Hiền | **2026-09-10** | Ký sau khi `M11` được chốt theo **Phương án A** (hạ phân vị 90 của JSD xuống chỉ số mô tả) và Q1–Q5 có trả lời. Căn cứ: `BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` · `20260909_WP8_POWER_v0.1.md`. 🔴 **Còn một việc chưa xong, không thuộc phần tôi:** dòng **G1** ở §2 vẫn còn câu «phân vị 90 ≤ 0,25» như một vế của điều kiện GO. Cần cập nhật câu chữ **và** ghi `governance/DEVIATION_LOG.csv` theo luật sửa đổi ở đầu tài liệu. Tới lúc đó, SAP v1.0 và tài liệu này **lệch nhau ở đúng vế đó**. **2026-09-11 — xác nhận lại:** DEV-010 và DEV-011 đã xử lý việc trên. Tôi đã đọc lại dòng G1 và định nghĩa test–retest: SAP v1.0 và tài liệu này **đã khớp** ở cả hai chỗ. |
| Trưởng nhóm | Bá Thành | 2026-11-16 | Ra v1.1 qua DEV-055: G1b bootstrap theo ca, thuật toán §2, Q-A..Q-D. Không đổi ngưỡng. |
| Statistics | Minh Hiền | 2026-11-25 | Đồng ý v1.1. DEV-056 xong ở `fa52794`; logic test v1.1: 29 test, 0 FAIL, 2 skip. Lời văn §2 bước 2 và 6 (G1 chưa xác định → dừng ở G2) lệch mã sau DEV-056 (d) (dừng ở G1); quyết định không đổi. |
| Data + Annotation QC | Văn Hoàng | 2026-12-10 | Xác nhận mọi chỉ số đều đo được từ workbook |

Hai chữ ký chờ **không** chặn hiệu lực của bản khoá. Nếu Minh Hiền hoặc Văn Hoàng cần sửa
ngưỡng, đường duy nhất là ghi deviation theo luật ở đầu tài liệu.
