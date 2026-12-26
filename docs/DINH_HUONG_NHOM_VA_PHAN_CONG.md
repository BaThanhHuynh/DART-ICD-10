# DART-ICD-10 — Định hướng nhóm và phân công

- **Ngày viết:** 05/09/2026
- **Người phụ trách dự án:** Bá Thành
- **Thành viên:** Trí Tâm · Minh Hiền · Văn Hoàng
- **Đọc trước:** `README.md` (10 phút) → tài liệu này (30 phút) → phần WP của riêng mình
  trong `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx`

> **Phạm vi.** Đây là nghiên cứu phương pháp và xây benchmark. Hệ thống **không** chẩn
> đoán, **không** thay bác sĩ, **không** mã hoá hồ sơ bệnh án. Mọi kết quả hiện có trong
> repo đều là mô phỏng trên dữ liệu tổng hợp.

---

## Phần 1 — Hiểu dự án trong 5 phút

### 1.1. Một câu

MedicalGraph trả lời câu hỏi *«bệnh nào giống nhất?»*. DART-ICD-10 trả lời câu hỏi khác:
*«tập bệnh nào đủ nhỏ để hữu ích, mà vẫn đủ rộng để hiếm khi bỏ sót phương án bác sĩ chấp
nhận được — và sai sót đó có kiểm soát được bằng con số không?»*

Đó không phải phiên bản 2 của cùng một thứ. Đó là **đổi bài toán**, vì bài toán cũ đã
chạm trần đo được.

### 1.2. Vì sao phải đổi — bằng số, không bằng cảm tính

MedicalGraph là công trình hoàn chỉnh: đồ thị tri thức y khoa tiếng Việt neo ICD-10 với
9.951 thực thể và 18.190 bộ ba, backend FastAPI + Neo4j, truy xuất lai ba kênh, tái xếp
hạng nơ-ron. Nó **không hỏng**. Nhưng bốn con số của chính nó chỉ ra một cái trần:

| # | Quan sát | Con số | Ý nghĩa |
|---|---|---|---|
| 1 | Hiệu năng **cùng phân phối** (tập tổng hợp cùng nguồn) | Hit@1 = **87,67 %** | Đo tính tự nhất quán, không đo độ chính xác chẩn đoán |
| 2 | Hiệu năng trên **tập độc lập bác sĩ gán** (181 ca) | Hit@1 = **3,31 %** | Khoảng cách với (1) là toàn bộ vấn đề |
| 3 | Đồng thuận giữa **hai bác sĩ**, cấp mã 3 ký tự | κ = **0,47** (n = 189) · κ = **0,41** (n = 80) | Chính chuyên gia còn bất đồng — «một nhãn vàng» là giả định sai |
| 4 | Nhãn tự sinh trùng phần bác sĩ đồng thuận | ≈ **30 %** | Cảnh báo đánh giá vòng tròn (circular evaluation) |

Thêm hai kết quả âm đã ghi nhận: tăng cường paraphrase phía đồ thị **không** cải thiện, và
NER triệu chứng chỉ đạt F1 ≈ 0,4984.

**Đọc bảng này thế nào.** Dòng 1 và dòng 2 là *cùng một hệ thống*. 87,67 % là điểm khi đề
thi do chính hệ thống ra; 3,31 % là điểm khi đề thi do bác sĩ ra. Chênh lệch đó không sửa
được bằng cách tinh chỉnh mô hình thêm nữa — nó là hệ quả của **cách đo**.

**Về hai giá trị κ.** Cả hai đều đúng, trên hai mẫu khác nhau: 0,47 trên tập độc lập
(n = 189 ca cả hai bác sĩ cùng gán) và 0,41 trên lát cắt thẩm định (n = 80). Thấy 0,41
không có nghĩa là ai đó ghi sai — phải xem nó thuộc mẫu nào.

### 1.3. Bốn hạn chế cốt lõi, và DART-ICD-10 sửa từng cái ra sao

| Hạn chế của MedicalGraph | Vì sao đó là hạn chế | DART-ICD-10 làm gì |
|---|---|---|
| **H1. Ép về một nhãn vàng duy nhất** | κ = 0,47 nghĩa là hai bác sĩ thường không chọn cùng một mã. Ép về một nhãn là xoá mất thông tin thật, rồi chấm điểm hệ thống bằng thông tin đã bị xoá. | Giữ **bốn** đối tượng nhãn song song cho mỗi ca: `A_sup` (mã được dữ kiện hỗ trợ), `A_cond` (chỉ hợp lý nếu có thêm dữ kiện), `q_vote` (phân bố phiếu chọn), `q_sup` (phân bố plausibility trung bình). Bất đồng trở thành **dữ liệu**, không phải nhiễu. |
| **H2. Chỉ xuất Top-1 / Top-k, không có bảo đảm** | Top-5 không kèm lời hứa nào. Không ai nói được «hệ thống bỏ sót phương án đúng nhiều nhất bao nhiêu phần trăm». | Xuất **tập dự đoán có kiểm soát rủi ro** bằng Conformal Risk Control. Kiểm soát **đồng thời hai** rủi ro: xác suất trượt toàn bộ `A_sup` (≤ α) và kỳ vọng khối lượng plausibility bị bỏ sót (≤ δ). |
| **H3. Không dùng cấu trúc cây ICD-10** | ICD-10 là cây chương → khối → nhóm. Xếp hạng phẳng coi mọi mã cách nhau như nhau, nên tập kết quả rời rạc và khó đọc. | Họ tập lồng nhau **HNCS** (Hierarchy-Nested Closure Sequence) đóng theo cây, tối ưu bằng quy hoạch động. Tập trả về gọn hơn *về mặt cấu trúc*, đo bằng `representation_complexity`. |
| **H4. Đánh giá vòng tròn** | ≈ 30 % nhãn tự sinh trùng phần bác sĩ đồng thuận. Hệ thống được chấm bằng nhãn do chính họ hàng của nó sinh ra. | Benchmark mới do **bác sĩ gán mù**: không hiển thị nhãn cũ, không hiển thị MedicalGraph, không hiển thị nhãn của người khác. Có test–retest và panel mở rộng. |

**Vai trò mới của MedicalGraph.** Nó **không** bị vứt bỏ. Nó trở thành nguồn đặc trưng và
nguồn truy vết (provenance) cho cấu hình `Text + KG`. Có một luật cứng: **không dùng
MedicalGraph để loại cứng ứng viên trước bước conformal** — làm vậy là phá vỡ giả định
trao đổi được (exchangeability) và bảo đảm rủi ro mất hiệu lực.

### 1.4. Ba thuật ngữ phải hiểu trước khi làm

- **Prediction set** — thay vì trả một mã, trả một *tập* mã. Tập càng nhỏ càng hữu ích;
  tập càng lớn càng an toàn. Nghề của dự án là tìm điểm cân bằng có kiểm soát.
- **Conformal Risk Control (CRC)** — thủ tục thống kê chọn ngưỡng trên một tập
  *calibration* để rủi ro trên dữ liệu mới không vượt mức đặt trước. Đổi lại một giả định:
  dữ liệu mới phải cùng phân phối với calibration. **Lệch phân phối là bảo đảm mất hiệu
  lực** — và điều đó phải được nói ra, không được giấu.
- **`A_sup` với `A_cond`** — `A_sup` là các mã dữ kiện **hiện có** đã hỗ trợ. `A_cond` là
  mã chỉ hợp lý **nếu giả định thêm** dữ kiện chưa có. Chỉ `A_sup` vào bảo đảm chính.
  Lẫn hai cái này là lỗi gán nhãn nặng nhất trong dự án.

---

## Phần 2 — Hiện trạng: cái gì xong, cái gì chưa

Dự án chia thành 11 gói công việc (WP). **Ba gói xong, tám gói chưa.**

| WP | Nội dung | Trạng thái | Bằng chứng trong repo |
|---|---|---|---|
| **WP1** | Khoá phiên bản, quản trị tái lập | ✅ **Xong** | `governance/` — `MANIFEST.csv`, `ARTIFACT_STATUS.csv`, `DEVIATION_LOG.csv`, `LOCKED_PARAMETERS.json` |
| **WP2** | Rà soát tính mới, ma trận đối sánh | ❌ **Chưa bắt đầu** | — |
| **WP3** | Hoàn thiện baseline + Simulation v2 quy mô công bố | ✅ **Xong** | `dart_icd_v2/crsvp.py`, `results/confirmatory/`, `docs/DECISION_WP3.md` |
| **WP4** | Khoá sổ mã 12–15 nhóm ICD cho pilot | ❌ **Chưa bắt đầu** | — |
| **WP5** | 20 ca đào tạo, hiệu chỉnh guideline | ❌ **Chưa bắt đầu** | — |
| **WP6** | Dữ liệu, đạo đức, quản trị thông tin | ❌ **Chưa bắt đầu** | — |
| **WP7** | Pilot 100 ca với bác sĩ | ❌ **Chưa bắt đầu** | — |
| **WP8** | Phân tích pilot, quyết định go/no-go | ❌ **Chưa bắt đầu** | — |
| **WP9** | Mở rộng benchmark 1.500–1.800 ca | ❌ **Chưa bắt đầu** | — |
| **WP10** | Tích hợp mô hình thực, thí nghiệm cuối | ❌ **Chưa bắt đầu** | — |
| **WP11** | Viết và nộp bài | ❌ **Chưa bắt đầu** | — |

### 2.1. WP3 đã kết luận gì — đọc kỹ, đây là kết quả chính hiện có

Quyết định chính thức tại `docs/DECISION_WP3.md`: **giữ HNCS như biến thể có điều kiện,
không phải phương pháp chính vô điều kiện.**

Bằng chứng: 12 ô xác nhận (2 dạng cây × 6 kịch bản), 200 tập dữ liệu ghép cặp mỗi ô,
α = 0,10, δ = 0,20.

- **HNCS có lợi ở 2/12 ô, có hại ở 0/12 ô.** Cả hai ô có lợi đều là `q_mismatch` — điều
  kiện lệch mô hình–chuyên gia đã định trước.
- Ở `q_mismatch`, so với baseline phẳng: kích thước tập **−16,84 %**, độ phức tạp cây
  **−54,77 %**, gánh nặng dư thừa **−23,78 %**, độ chính xác tập **+29,75 %** (cây 30
  nhãn). **Bốn chỉ số cùng tốt lên** — đây là cải thiện đa mục tiêu thật, không phải đánh
  đổi.
- So với baseline công bố gần nhất (**CRSVP-3**, Mortier et al., AISTATS 2026): HNCS
  **không** trội Pareto: tập nhỏ hơn, đơn giản hơn, chính xác hơn, nhưng bỏ sót khối lượng chuyên gia gần
  gấp đôi ở hai ô `q_mismatch` (+97 % / +93 %, vẫn dưới δ = 0,20) và xấu hơn ở `high_ambiguity` (sửa 05/11 theo
  GVHD: `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261105_WP3_KIEM_TOAN_KET_LUAN_HNCS_v1.0.md`).
- **Ở 10/12 ô còn lại HNCS không phân biệt được với baseline phẳng.** Trong điều kiện dễ,
  `flat`, `hncs` (γ = 0) và `crsvp_r3` cho dự đoán **trùng khít từng bit**.

**Một bài học đắt giá đã ghi lại.** Báo cáo 31/07 từng kết luận HNCS **có hại** ở
`high_ambiguity` (+22,97 % kích thước tập). Kết luận đó **không tái lập được** — nó là
sản phẩm của việc chạy HNCS ở γ = 4,0 trong một kịch bản mà γ chưa từng được chọn trên dữ
liệu validation. Khi γ được chọn trên luồng seed tách rời, `high_ambiguity` chọn γ = 0,75
và tác hại biến mất.

> **Điều này không làm yếu đi luật báo cáo kết quả âm — nó làm luật đó mạnh lên.** Phát
> hiện chỉ lộ ra sau khi quy trình chọn tham số được làm cho không rò rỉ.

### 2.2. Ba điều repo này **cấm** tuyên bố

1. **Không tuyên bố tính mới.** WP2 chưa làm. Không được viết chữ *«first»*, *«novel»*,
   *«đầu tiên»* ở bất kỳ đâu.
2. **Không tuyên bố gì về lâm sàng.** Mọi bằng chứng hiện có là mô phỏng tổng hợp.
3. **Không tuyên bố bảo đảm dưới lệch phân phối (OOD).** Số đo thật: dưới
   `ood_cross_chapter`, coverage tụt về **0,53** so với mục tiêu 0,90. Mọi phương pháp đều
   hỏng, và phải báo cáo trung thực.

---

## Phần 3 — Phân công

### 3.1. Bốn mảng, bốn người

| Thành viên | Vai trò | Gói phụ trách |
|---|---|---|
| **Bá Thành** | Trưởng nhóm — quyết định, điều phối, tổng hợp | WP2 (định vị) · WP8 (quy tắc go/no-go) · WP11 (khung bài) · tổng hợp báo cáo |
| **Trí Tâm** | Literature + Algorithm | WP2 (ma trận tính mới) · WP3-bổ sung (3 nhóm baseline còn thiếu) |
| **Minh Hiền** | Statistics | WP8 (kế hoạch phân tích thống kê, script agreement/stability/power) |
| **Văn Hoàng** | Data + Annotation QC | WP4 (sổ mã) · WP5 (20 ca đào tạo) · WP6 (hồ sơ dữ liệu/đạo đức) · kỷ luật thư mục |

Bảng này ánh xạ 1-1 với bảng vai trò 14.1 của tài liệu hướng dẫn 31/07.

**Cập nhật 19/09/2026 — đầu mối điều phối.** Minh Hiền là đầu mối cho phần của Trí Tâm (WP2 và WP3-bổ sung). **Trí Tâm vẫn làm phần việc của mình**; Minh Hiền duyệt, đôn đốc và báo lại trưởng nhóm. Bá Thành làm việc trực tiếp với Minh Hiền và Văn Hoàng.

Một ngoại lệ có chủ ý: **vai rà độc lập cho WP3B không chuyển theo — Bá Thành giữ.** Lý do: người chịu trách nhiệm một phần việc không được đồng thời là người rà độc lập của chính phần việc đó. Chi tiết ở `governance/DEVIATION_LOG.csv`, dòng DEV-020.

**Bốn mảng đều nằm trên đường tới hạn.** Không có mảng nào là phần phụ: thiếu ma trận tính
mới thì không định vị được bài; thiếu sổ mã thì không có pilot; thiếu kế hoạch phân tích
khoá trước thì dữ liệu pilot mất giá trị chứng minh; thiếu quyết định thì ba mảng kia
không ghép lại thành bài báo được. Mỗi người lo trọn mảng của mình và tin phần còn lại.

### 3.2. Hai nút thắt phải chạy **song song**, không nối tiếp

Tài liệu hướng dẫn nói rõ: **không chờ nhánh này xong mới bắt đầu nhánh kia.**

- **Nhánh A — định vị phương pháp:** WP2 + baseline còn thiếu → **Trí Tâm** (Bá Thành chốt)
- **Nhánh B — chuẩn bị pilot:** WP4 + WP5 + WP6 → **Văn Hoàng** (Bá Thành duyệt)

Minh Hiền chạy nền cả hai nhánh: kế hoạch phân tích phải **khoá trước** khi nhìn thấy dữ
liệu pilot.

---

### 3.3. Bá Thành — Trưởng nhóm

Bốn nhiệm vụ, đều thuộc loại phải do người phụ trách dự án tự quyết.

**T1. Chốt gap statement và định vị bài báo** *(sau khi Trí Tâm nộp ma trận)*
- Đọc ma trận tính mới, viết **gap statement tối đa 4 câu**.
- Quyết định bài được định vị là **method–benchmark** hay **benchmark–empirical**.
- Lập **danh sách claim được phép / không được phép** — bảng hai cột, dán vào `docs/`.
- 🔴 Gap statement **không được chứa từ «first»** nếu chưa có bằng chứng hệ thống.
- Nộp: `BaoCao/BaThanh/file_nop/wp_ky_thuat/WP2_GAP_STATEMENT_v1.0.md`

**T2. Khoá quy tắc go/no-go trước khi có dữ liệu pilot**
- Viết ra **trước** khi pilot chạy: quan sát nào dẫn tới quyết định nào (bảng 10.2 của
  hướng dẫn có sẵn 6 dòng — chuyển thành ngưỡng số cụ thể cho dự án này).
- Ký ngày khoá. Sau ngày đó không sửa nếu không có biên bản deviation.
- Nộp: `BaoCao/BaThanh/file_nop/wp_ky_thuat/WP8_GO_NOGO_RULES_v1.0.md`

**T3. Dựng khung manuscript và bảng truy vết**
- Dựng 8 phần theo mục 13.1 của hướng dẫn, mỗi phần ghi **nguồn số liệu sẽ dùng**.
- Lập bảng: mỗi hình/bảng dự kiến → script sinh ra nó → tệp raw data → commit hash.
- Nộp: `BaoCao/BaThanh/file_nop/wp_ky_thuat/WP11_MANUSCRIPT_OUTLINE_v0.1.md`

**T4. Điều phối và tổng hợp** *(việc lặp mỗi tuần)*
- Duyệt báo cáo của ba thành viên, đối chiếu với `MANIFEST.csv`.
- Ghi mọi sai lệch protocol vào `governance/DEVIATION_LOG.csv`.
- Gộp thành báo cáo tuần gửi thầy.

**Ba việc nhỏ nên xử lý sớm** *(đã phát hiện khi rà repo 05/09)*
- `README.md` ghi «Tests: 30 passing», `CHANGELOG.md` ghi «7 to 45». Chạy thật hiện tại là
  **59 test passing**. Cập nhật cả hai chỗ.
- `MedicalGraph/README.md` ghi MRR = 0,064 và Hit@5 = 11,60 %, nhưng
  `MedicalGraph/docs/so_lieu_chot.json` ghi MRR = 0,0442 và Hit@5 = 6,63 %, kèm chú thích
  cảnh báo có **hai lượt chạy khác nhau cùng cho Hit@1 = 3,31 %**. Cần chốt lượt nào là
  of-record trước khi trích vào bài DART.
- `docs/document/` hiện **chưa được git theo dõi**. Quyết định: đưa vào git hay ghi vào
  `.gitignore` — đừng để lơ lửng.

---

### 3.4. Trí Tâm — Literature + Algorithm

Hai mảng, làm song song. Mảng A quyết định bài báo được định vị ở đâu; mảng B quyết định
kết luận WP3 có đứng vững trước phản biện không.

#### Mảng A — WP2: Ma trận tính mới

**A1. Xây chiến lược tìm kiếm**
- Cơ sở dữ liệu: Scopus · Web of Science · IEEE Xplore · ACM DL · PubMed · ACL Anthology ·
  arXiv. Ưu tiên 2021–2026.
- Nhóm từ khoá bắt buộc: `partial labels conformal` · `ambiguous ground truth conformal` ·
  `credal conformal` · `hierarchical conformal` · `representation complexity` ·
  `conformal risk control` · `diagnosis coding conformal` · `selective prediction medical
  text` · `expert disagreement label distribution`.
- Ghi lại **chuỗi truy vấn nguyên văn và ngày chạy** cho từng cơ sở dữ liệu — đây là điều
  kiện để rà soát gọi được là *systematic*.
- Nộp: `BaoCao/TriTam/file_nop/WP2_SEARCH_PROTOCOL_v1.0.md`

**A2. Sàng lọc hai người đọc**
- Hai người đọc tiêu đề/tóm tắt **độc lập**. Người thứ hai: Bá Thành hoặc Minh Hiền.
- Ghi số ca bất đồng và cách giải quyết. Vẽ flowchart PRISMA số bài qua từng bước.

**A3. Điền ma trận — 9 cột bắt buộc**

| Công trình | Target | Output | Guarantee | Hierarchy | Multiple risks | Medical context | Code/data | **Khác gì DART-ICD** |
|---|---|---|---|---|---|---|---|---|

- 🔴 Cột cuối là cột quan trọng nhất. **«Khác ngôn ngữ» hoặc «khác dataset» không tính là
  khác biệt thực chất.** Phải chỉ ra khác biệt ở target, guarantee hoặc cấu trúc.
- Nộp: `BaoCao/TriTam/du_lieu/WP2_NOVELTY_MATRIX_v1.0.csv` + `BaoCao/TriTam/file_nop/WP2_NOVELTY_MATRIX_v1.0.md`

**Điều kiện nghiệm thu A:** ≥ **20–30 công trình**; có **ít nhất một baseline từ mỗi
nhóm**: partial-label · ambiguous-ground-truth · hierarchical CP · CRC.

#### Mảng B — WP3 bổ sung: ba nhóm baseline còn thiếu

Bảng 5.2 của hướng dẫn liệt kê 5 nhóm baseline. Nhóm *Flat conformal* và nhóm *Hierarchy*
(CRSVP) **đã có** trong `dart_icd_v2/`. Ba nhóm sau **chưa có**:

| Nhóm | Baseline cần cài | Mục đích khoa học |
|---|---|---|
| Set-valued target | Minimum-score set-target CP · partial-label CP | Đo riêng đóng góp của `A_sup` |
| Ambiguous ground truth | Monte Carlo CP · credal-region baseline (nếu khả thi) | Đo riêng đóng góp của `q_sup` |
| Risk ablation | Intersection-only · mass-only · flat dual-risk | Tách đóng góp của dual-risk khỏi đóng góp của họ tập |

**B1.** Cài qua đúng giao diện `build_family_sequence` trong `dart_icd_v2/families.py`.
Lý do: cả CRSVP lẫn HNCS đều đi qua đó, nên mọi họ tập được hiệu chỉnh bằng **cùng một**
bộ CRC dual-risk, trên **cùng** dataset và **cùng** seed. Đây là điều làm cho so sánh là
so sánh **ghép cặp**. Cài đường riêng là hỏng tính ghép cặp.

**B2.** Mỗi baseline phải có test đối chiếu với liệt kê vét cạn trên cây nhỏ — đúng cách
`tests/test_crsvp.py` đã làm cho CRSVP.

**B3.** Chạy lại lưới xác nhận với baseline mới, **γ đọc từ `LOCKED_PARAMETERS.json`**,
tuyệt đối không chọn lại.

🔴 **Bốn luật không được phá:**
1. Chọn γ trên validation simulation riêng — **không bao giờ** từ test.
2. Mọi phương pháp chạy trên **cùng dataset và cùng seed**.
3. **Không tái hiệu chỉnh trên OOD** khi đang đánh giá lệch phân phối. Nếu có
   recalibration, báo cáo thành kịch bản riêng.
4. Lưu **raw run-level results**, không chỉ summary.

**Nộp:** mã trong `dart_icd_v2/` + test trong `tests/` + `results/<tên_khối>/` +
`BaoCao/TriTam/file_nop/WP3B_BASELINE_REPORT_v1.0.md`

---

### 3.5. Minh Hiền — Statistics

Mảng này quyết định dữ liệu pilot có giá trị chứng minh hay không. Kế hoạch phân tích sai
hoặc bị khoá muộn thì công sức của bác sĩ và của cả nhóm đổ đi.

**H1. Viết Statistical Analysis Plan và khoá trước khi có dữ liệu**

Đây là nhiệm vụ chính. Phải hoàn thành **trước** khi bác sĩ gán ca đầu tiên.

Nội dung bắt buộc:
- **Agreement:** raw agreement · Cohen κ (2 người) · Fleiss κ hoặc Krippendorff α (panel).
  Tính ở **cả ba mức**: chương (1 ký tự) · mã 3 ký tự · mã đầy đủ.
  → *Tham chiếu MedicalGraph để đặt kỳ vọng:* κ = 0,6498 (chương) · 0,4706 (3 ký tự) ·
  0,3402 (mã đầy đủ), trên n = 189.
- **Ambiguity:** tỷ lệ `|A_sup| > 1` · kích thước `A_sup` · entropy của `q_vote` và `q_sup`.
- **Stability:** test–retest mã chính · độ chồng lấp tập · **JS divergence** của phân bố
  plausibility.
- **Label quality:** tỷ lệ `A_cond` · `INSUFFICIENT_INFORMATION` · contradicted.

**H2. Tính cỡ mẫu và độ mạnh thống kê**
- 100 ca × 3 bác sĩ đủ để phát hiện mức bất đồng nào, với độ tin cậy bao nhiêu?
- Nếu không đủ, nói ra **trước** khi tiêu tiền và thời gian của bác sĩ.

**H3. Viết script phân tích chạy được trên dữ liệu giả trước**
- Sinh dữ liệu pilot **giả** đúng schema, chạy toàn bộ script từ đầu tới cuối.
- 🔴 Lý do: script phải hoạt động **trước** khi có dữ liệu thật. Sửa script sau khi nhìn
  thấy dữ liệu thật là một dạng rò rỉ — nó cho phép điều chỉnh phân tích theo kết quả.
- Nộp: `experiments/analyze_pilot.py` + `tests/test_analyze_pilot.py`

**H4. Rà soát thống kê cho WP3 bổ sung của Trí Tâm**
- Kiểm MCSE có được báo cáo cho mọi hiệu ứng không.
- Kiểm so sánh có thật sự ghép cặp không.
- 🔴 Kiểm **không có percentile nào tính từ quá ít seed**.

**Nộp:** `BaoCao/MinhHien/file_nop/WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md` + script + `BaoCao/MinhHien/file_nop/WP8_POWER_v1.0.md`

---

### 3.6. Văn Hoàng — Data + Annotation QC

Mảng này mở khoá toàn bộ nhánh dữ liệu: không có sổ mã thì không có pilot, không có pilot
thì không có benchmark, không có benchmark thì không có bài báo. Các bước làm **tuần tự**
và đều có mẫu sẵn trong tài liệu hướng dẫn 31/07 — bám đúng mẫu là đi được.

#### WP4 — Khoá sổ mã ICD *(việc đầu tiên, làm ngay)*

**V1. Đề xuất 20–25 mã ứng viên**
- Thuộc **2–3 chương** ICD-10, ưu tiên cụm có biểu hiện lâm sàng **giao nhau** — dễ nhầm
  mới tạo ra bất đồng thực chất để nghiên cứu.
- Tránh bệnh hiếm và bệnh cần xét nghiệm đặc thù không có trong mô tả triệu chứng.
- Mỗi mã phải dựng được đủ 4 loại ca: normal · hard · conditional · insufficient-information.

**V2. Audit độ phủ MedicalGraph cho từng mã ứng viên**
- Với mỗi mã: MedicalGraph có bao nhiêu bệnh, bao nhiêu triệu chứng, nguồn nào, thiếu gì.
- Nộp bảng audit — đây là đầu vào để hội đồng chọn 12–15 mã.

**V3. Viết sổ mã, 10 trường bắt buộc mỗi mã**

`current_code` · `current_name_vi` · `chapter/block` · `clinical_scope` ·
`inclusion_notes` · `conditional_notes` · `contradiction_notes` · `confusable_codes` ·
`MedicalGraph coverage` · `taxonomy mapping`

- `taxonomy mapping` ánh xạ về danh mục **4469/QĐ-BYT năm 2020** để đối chiếu MedicalGraph,
  kèm trạng thái split / merge / rename.
- 🔴 **Sau khi pilot bắt đầu, không thêm/bớt mã.** Mọi thay đổi phải ghi deviation.
- Nộp: `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.0.csv` + `BaoCao/VanHoang/file_nop/WP4_CODEBOOK_v1.0.md`

#### WP5 — 20 ca đào tạo

**V4. Xây ca theo đúng phân bổ** (bảng 7.1 của hướng dẫn)

| Loại ca | Số ca | Kiểm tra điều gì |
|---|:---:|---|
| Một mã supported rõ | 5 | Cách chọn mã chính và phân bổ 100 điểm |
| Hai mã supported | 5 | Bất đồng hợp lý và `q_sup` |
| Có mã conditional | 3–4 | Phân biệt supported ↔ conditional |
| Có mã contradicted | 2–3 | Ghi nhận bằng chứng mâu thuẫn |
| Insufficient information | 2–3 | Không ép gán mã |

Rải đều trong các nhóm trên: ca có **phủ định** và ca dùng **diễn đạt đời thường** — để
kiểm tra khả năng đọc hiểu narrative.

**V5. Tổ chức thử guideline với 3 bác sĩ**
- Ba bác sĩ gán **độc lập** 20 ca. Đo **thời gian mỗi ca**, ghi câu hỏi phát sinh.
- Họp debrief — 🔴 **nhưng không sửa nhãn gốc**. Nhãn gốc là bất biến.
- Phân loại nguyên nhân bất đồng thành ba nhóm: **lỗi guideline** · **lỗi taxonomy** ·
  **bất đồng lâm sàng thực chất**. Chỉ hai nhóm đầu mới sửa được bằng tài liệu.
- Phát hành `annotation_protocol_v1.2`, gán lại 5–10 ca khó để xác nhận lỗi đã giảm.
- Nộp: `BaoCao/VanHoang/file_nop/WP5_TRAINING_REPORT_v1.0.md`

#### WP6 — Hồ sơ dữ liệu và đạo đức

**V6. Chuẩn bị 6 hồ sơ**
1. Đề cương nghiên cứu và mục tiêu sử dụng dữ liệu
2. **Data flow diagram**: thu thập → khử định danh → gán nhãn → phân xử → phân tích → lưu trữ
3. Danh sách người được truy cập và nguyên tắc phân quyền
4. Cam kết bảo mật của người gán nhãn
5. Data retention và quy trình xoá dữ liệu
6. Kế hoạch công bố: trường nào chia sẻ được, trường nào chỉ chia sẻ thống kê

🔴 **CỔNG CHẶN.** Không nhập ca thật vào workbook và không gửi cho bác sĩ **trước khi**
trạng thái đạo đức, khử định danh và quyền truy cập được xác nhận **bằng văn bản**. Đây là
cổng cứng, không phải khuyến nghị.

#### Việc nền — kỷ luật thư mục và đặt tên

**V7.** Áp quy tắc `YYYYMMDD_<workpackage>_<artifact>_vX.Y.ext` cho mọi tệp mới của dự án.
- Không dùng tên «final» cho tới khi release được khoá.
- Raw annotation là **bất biến** — mọi bản sửa tạo tệp mới.
- Mọi kết quả phải kèm config, seed, commit hash và thời gian chạy.

---

## Phần 4 — Nộp báo cáo

### 4.1. Nguyên tắc

Mỗi người nộp **một tệp Markdown vào `BaoCao/<TenThanhVien>/file_nop/`**, kèm **dữ liệu
thật** tương ứng đặt ở `BaoCao/<TenThanhVien>/du_lieu/`. Báo cáo không có dữ liệu kèm theo
thì không được tính là hoàn thành. Quy ước thư mục: `BaoCao/README.md`.

| Người | Tệp báo cáo | Dữ liệu phải nộp kèm |
|---|---|---|
| Trí Tâm | `BaoCao/TriTam/file_nop/BAOCAO_TriTam_<YYYY-MM-DD>.md` | `WP2_NOVELTY_MATRIX_*.csv` · mã baseline · test · `results/<khối>/` |
| Minh Hiền | `BaoCao/MinhHien/file_nop/BAOCAO_MinhHien_<YYYY-MM-DD>.md` | `WP8_STATISTICAL_ANALYSIS_PLAN_*.md` · `experiments/analyze_pilot.py` · kết quả chạy trên dữ liệu giả |
| Văn Hoàng | `BaoCao/VanHoang/file_nop/BAOCAO_VanHoang_<YYYY-MM-DD>.md` | `WP4_CODEBOOK_*.csv` · 20 ca đào tạo · bảng audit MedicalGraph · hồ sơ WP6 |
| Bá Thành | `BaoCao/BaThanh/file_nop/gui_thay/BAOCAO_TONGHOP_<YYYY-MM-DD>.md` | gộp ba báo cáo trên + deviation log + quyết định |

### 4.2. Khung báo cáo cá nhân — dùng đúng sáu mục này

```markdown
# Báo cáo <Tên> — <YYYY-MM-DD>

## 1. Đã làm
<việc + tệp sản phẩm + đường dẫn trong repo>

## 2. Cách kiểm chứng
<chạy lệnh gì, so với cái gì, kết quả ra sao — dán output thật>

## 3. Chưa làm được
<việc + lý do + đang vướng ở đâu>

## 4. Giả định đã dùng
<chỗ nào tự quyết vì thiếu thông tin, và quyết theo hướng nào>

## 5. Kết quả âm / điều không như mong đợi
<bắt buộc có mục này — xem §4.3>

## 6. Đề xuất việc tiếp theo
<việc nên làm tiếp, và vì sao>
```

### 4.3. 🔴 Mục 5 là mục bắt buộc, không được để trống

Luật của dự án: **không được chọn lọc chỉ báo cáo kết quả thuận lợi.** Nếu tuần này không
có kết quả âm nào, ghi *«không có»* — nhưng phải ghi có suy nghĩ, không ghi cho xong.

Lý do không phải hình thức. Kết luận sai của báo cáo 31/07 về HNCS chỉ được phát hiện vì
nhóm giữ lại và soi kỹ kết quả âm. Xem lại §2.1.

---

## Phần 5 — Vòng lặp làm việc khi có nhận xét mới từ thầy

Đây là quy trình lặp mỗi tuần. **Bá Thành là người duy nhất chạy vòng này.**

```
Nhận xét của thầy
        │
        ▼
[1] Bá Thành phân tích
    · tách nhận xét thành từng mục đánh số
    · mỗi mục: thuộc WP nào · ai làm được · cần bao lâu · có chặn việc khác không
    · mục nào mâu thuẫn với protocol đã khoá → ghi DEVIATION_LOG trước, không sửa lặng lẽ
        │
        ▼
[2] Chia việc về đúng mảng phụ trách
    · Trí Tâm    — literature + algorithm
    · Minh Hiền  — statistics
    · Văn Hoàng  — data + annotation QC
    · Bá Thành   — quyết định + tổng hợp
        │
        ▼
[3] Ba thành viên làm, nộp báo cáo vào docs/ theo khung §4.2
        │
        ▼
[4] Bá Thành tổng hợp
    · đối chiếu từng mục nhận xét với bằng chứng đã nộp
    · mục nào chưa xong thì nói rõ là chưa xong, kèm lý do
    · cập nhật MANIFEST.csv và CHANGELOG.md
        │
        ▼
[5] Nộp thầy → nhận nhận xét mới → quay lại [1]
```

### 5.1. Ba quy tắc khi phân tích nhận xét của thầy

1. **Tách bạch «phải làm» và «nên cân nhắc».** Không phải mọi nhận xét đều là lệnh. Mục
   nào không rõ thì hỏi lại, đừng đoán.
2. **Nhận xét đụng tới protocol đã khoá thì ghi deviation trước.** Không sửa `α`, `δ`,
   `γ`, định nghĩa target hay sổ mã một cách lặng lẽ.
3. **Nhận xét đòi kết quả mà repo chưa có bằng chứng thì nói thẳng là chưa có.** Không
   dùng số mô phỏng để trả lời một câu hỏi lâm sàng.

---

## Phần 6 — Sáu nguyên tắc bắt buộc

Áp cho **tất cả** thành viên, mọi lúc. Trích từ mục 1.1 của tài liệu hướng dẫn 31/07.

1. **Không thay đổi** `A_sup`, `A_cond`, `q_vote`, `q_sup` trong quá trình pilot nếu chưa
   có biên bản sửa protocol.
2. **Không dùng cùng một tập dữ liệu** để chọn mô hình, chọn γ, hiệu chỉnh conformal và
   đánh giá cuối.
3. **Không tuyên bố guarantee trên OOD.** Chỉ báo cáo coverage thực nghiệm, hoặc kết quả
   sau tái hiệu chỉnh.
4. **Không gọi nhiệm vụ này là clinical coding hoặc chẩn đoán tự động.**
5. **Không chọn lọc chỉ các kịch bản HNCS có lợi.** Phải báo cáo cả kết quả âm.
6. **Mọi thay đổi** mã nguồn, guideline, sổ mã và dữ liệu phải có phiên bản, ngày khoá và
   log sai lệch.

### 6.1. Năm việc không được làm trong 30 ngày đầu

- Không gán chính thức 100 ca khi chưa thử 20 ca.
- Không mở rộng lên 30–40 mã trong dữ liệu người thật.
- Không thay đổi α/δ dựa trên kết quả test.
- Không viết claim «first», và không chọn tạp chí chỉ dựa vào điểm mô phỏng.
- Không dùng MedicalGraph để **loại cứng** ứng viên trong pipeline conformal chính.

---

## Phụ lục — Bắt đầu từ đâu

```bash
python -m venv .venv
```

```bash
.venv/Scripts/python.exe -m pip install -e .
```

```bash
.venv/Scripts/python.exe -m unittest discover -s tests -v
```

Chạy lại kết quả xác nhận — **thứ tự quan trọng**. γ được chọn trên luồng seed tách rời và
được khoá vào tệp **trước** khi bất kỳ lượt xác nhận nào đọc tới. Chạy sai thứ tự là để
việc chọn tham số rò rỉ vào phép so sánh:

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/validation_gamma.json --output results/validation_gamma
```

```bash
.venv/Scripts/python.exe experiments/select_gamma.py
```

```bash
sh experiments/run_confirmatory.sh
```

```bash
.venv/Scripts/python.exe experiments/decision_report.py
```

### Sổ tri thức cá nhân — làm ngay hôm đầu

Mỗi người tự giữ một sổ ghi tri thức làm việc của mình. Chép mẫu rồi điền:

```bash
cp AGENTS_example.md AGENTS.md
```

`AGENTS.md` **đã được `.gitignore`** nên nó ở lại máy bạn, không lên git — đó là chỗ ghi
được cả những quan sát còn dở dang. Mẫu có sẵn phần dùng chung (lệnh chạy, luật cứng, bốn
bẫy cả nhóm đã vấp) và phần để trống cho bạn: bẫy đã gặp · giả định đang dùng · câu hỏi
cần hỏi · kết quả âm · nhật ký.

Đến kỳ báo cáo, mục C4/C6/C7 của sổ chính là nguyên liệu sẵn có cho mục 4/5/1 của báo cáo.

### Bản đồ tài liệu

| Cần biết | Đọc |
|---|---|
| **Luật chung của cả nhóm (đọc trước)** | `rules/LUAT_CHUNG.md`, `rules/DUNG_AI.md` |
| Mẫu sổ tri thức cá nhân | `AGENTS_example.md` |
| Dự án là gì, chạy thế nào | `README.md` |
| Còn hạn chế gì | `docs/KNOWN_LIMITATIONS.md` |
| WP3 kết luận gì và vì sao | `docs/DECISION_WP3.md` |
| Protocol đã khoá | `docs/superpowers/specs/2026-09-01-wp1-wp3-design.md` |
| Toàn bộ WP1–WP11, chi tiết từng bước | `docs/document/DART_ICD_HuongDan_ChiTiet_CacViec_TiepTheo_31-07-2026.docx` |
| Bối cảnh nghiên cứu đầy đủ | `docs/document/DART_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx` |
| File nào là gì, ai phụ trách | `governance/MANIFEST.csv` |
| Artifact nào được dùng vào việc gì | `governance/ARTIFACT_STATUS.csv` |
