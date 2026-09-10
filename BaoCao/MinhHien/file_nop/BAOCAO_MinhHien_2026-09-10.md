# Báo cáo Minh Hiền — 2026-09-10

- **Mảng:** Statistics — WP8 (SAP · power · script phân tích pilot) + rà soát thống kê WP3-bổ sung
- **Nhánh git:** `MinhHien`
- **Khung báo cáo:** `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §4.2 (sáu mục cố định)
- **Kỳ báo cáo:** 09/09 – 10/09/2026

## Tiến độ năm nhiệm vụ

| Mã | Nhiệm vụ | Trạng thái |
|---|---|---|
| **H1** | Statistical Analysis Plan | 🔄 v0.1 xong — 13 công thức đủ, **chưa khoá được** |
| **H2** | Cỡ mẫu và độ mạnh | ✅ bản nháp xong, 8 kết luận |
| **H3** | Script phân tích chạy trên dữ liệu giả | ✅ xong |
| **H4** | Rà soát thống kê WP3-bổ sung | 🔄 8/8 ô đạt trên khối đối chiếu; khối mới **chưa tồn tại** |
| **H5** | Ký xác nhận ngưỡng go/no-go | ⛔ **cố ý chưa ký** — xem mục 3 |

---

## 1. Đã làm

### H1 — Statistical Analysis Plan v0.1

**Sản phẩm:** `BaoCao/MinhHien/file_nop/20260909_WP8_STATISTICAL_ANALYSIS_PLAN_v0.1.md`

Định nghĩa đủ **13 đại lượng** `M01`–`M13` mà sáu dòng G1–G6 của
`BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` tham chiếu tới, cộng `M08` chỉ trỏ tới
mã đã có (`decision_report.py::_cell_decision`) chứ không định nghĩa lại.

Ba điểm SAP làm mà bảng go/no-go không nói:

- **Ba mẫu số khác nhau** trong cùng một bảng sáu dòng: `N_ca` = 100 (G1, G4, G6) ·
  `N_bd` ≈ 20 (G3) · `N_tr` = 20 (G1, G5). `N_bd` là **biến ngẫu nhiên**, do chính đại lượng
  G1 đo quyết định.
- **Tách chỉ số dẫn tới quyết định khỏi chỉ số mô tả.** Trong 15 chỉ số của bốn khối, chỉ
  **6** dẫn tới quyết định. Công thức của 6 chỉ số đó là **cam kết**; đổi sau khi thấy dữ
  liệu phải qua `governance/DEVIATION_LOG.csv`.
- **Đa so sánh:** G1–G6 là cây quyết định **tuần tự**, không phải họ giả thuyết song song →
  **không** hiệu chỉnh Bonferroni. Nhưng cây không thuần tuý tuần tự — go/no-go ghi rõ G6
  không chặn G1 («hai quyết định cộng dồn được»), nên SAP vẽ rõ nhánh nào dừng, nhánh nào
  cộng dồn.

Tiền đề: `BaoCao/MinhHien/du_lieu/20260909_WP8_SAP_MAPPING_v0.1.md` — bản đồ «ngưỡng đã
khoá → đại lượng cần công thức».

### H2 — Cỡ mẫu và độ mạnh

**Sản phẩm:** `BaoCao/MinhHien/file_nop/20260909_WP8_POWER_v0.1.md`
· script `BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py`
· output `BaoCao/MinhHien/du_lieu/20260909_WP8_POWER_OUTPUT_v0.1.txt`

Tám kết luận KQ-1…KQ-8. Bốn cái quan trọng nhất nằm ở mục 5 (kết quả âm).

Phương pháp: quy tắc §1 của go/no-go **không phải phép kiểm giả thuyết** mà là hàm ba nhánh
(*đạt* · *không đạt rõ* · *vùng xám*), nên không có «power» theo nghĩa sách giáo khoa. Cái
tính được là **xác suất mỗi nhánh xảy ra** với mỗi giá trị thật, bằng **liệt kê vét cạn**
phân phối nhị thức. Không Monte Carlo, không seed → tái lập tuyệt đối.

### H3 — Script phân tích, chạy được trước khi có dữ liệu thật

**Sản phẩm:** `experiments/analyze_pilot.py` · `experiments/make_fake_pilot.py` ·
`tests/test_analyze_pilot.py` · `configs/pilot_analysis.json`
· dữ liệu giả `BaoCao/MinhHien/du_lieu/pilot_gia_v0.1/` (4 CSV)

Script tính đủ 4 khối chỉ số và in đối chiếu cả sáu dòng G1–G6, **kể cả dòng không dẫn tới
quyết định** — nguyên tắc 5 cấm chọn lọc chỉ báo cáo kết quả thuận lợi.

Quyết định thiết kế đáng nêu: `M02`, `M06`, `M07` phụ thuộc Q1–Q5 chưa có trả lời, nên
chúng nằm trong `configs/pilot_analysis.json` chứ **không hardcode**. Có trả lời thì đổi cấu
hình, không sửa mã — sửa mã sau khi đã thấy dữ liệu là đúng dạng rò rỉ mà H3 sinh ra để
tránh.

### H4 — Rà soát thống kê

**Sản phẩm:** `BaoCao/MinhHien/file_nop/20260909_WP8_H4_CHECKLIST_v0.1.md`
· nhật ký `BaoCao/MinhHien/du_lieu/20260909_WP8_VERIFICATION_v0.1.txt`

⚠️ **Chạy trên khối of-record, không phải khối mới của Trí Tâm** — khối mới chưa tồn tại
(`BaoCao/TriTam/` mới có `20260909_WP3B_BASELINE_AUDIT_v0.1.md`, mức audit, chưa có mã
baseline). Chạy trên khối cũ để xác lập **bản đối chiếu**: biết nó đạt cả 8 ô thì khi khối
mới về, mọi sai lệch quy được về phần mới.

**8/8 ô đạt.** Kèm 5 phát hiện F-01…F-05 (mục 5 và mục 6).

---

## 2. Cách kiểm chứng

### Test suite

```bash
.venv/Scripts/python.exe -m unittest discover -s tests
```

```
Ran 95 tests in 3.769s

OK
```

59 test có sẵn + **36 test mới** của `test_analyze_pilot.py`. Không hồi quy.

### Script phân tích chạy end-to-end trên dữ liệu giả

```bash
.venv/Scripts/python.exe experiments/make_fake_pilot.py --output BaoCao/MinhHien/du_lieu/pilot_gia_v0.1
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.1
```

```
  M02 kappa chapter                 0.4061     (mo ta)
  M02 kappa three_char              0.3909  <- G3
  M02 kappa full                    0.3728     (mo ta)
```

🔴 **Ba con số này không mang ý nghĩa thực nghiệm nào và không được trích dẫn.** Dữ liệu là
tổng hợp, nhãn là `FAKE_CODES` dạng `YY1.1`/`ZZ4.2`. Cái chúng chứng minh là **hình dạng
đúng**: κ giảm dần theo độ mịn của mã (chương > 3 ký tự > mã đầy đủ), đúng như phải thế —
mức thô hơn thì đồng thuận cao hơn.

### Tái lập kết luận WP3 mà không ghi đè bản of-record

```bash
.venv/Scripts/python.exe experiments/decision_report.py --output-dir <scratchpad>/repro
```

- `decision_table.csv`: **khớp tuyệt đối** cả bản of-record lẫn `governance/MANIFEST.csv`
  (`24045bef…`), sau khi chuẩn hoá kết thúc dòng về LF.
- `paired_comparisons.csv`: khớp **334/336 dòng**; 2 dòng lệch → F-01, mục 5.
- Tóm tắt in ra khớp `docs/DECISION_WP3.md`: HNCS có lợi **2/12**, hại **0/12**, cả hai ô là
  `q_mismatch`.

### Mọi con số power tái lập được

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_unit_choice_v0.1.py
```

Cả hai là **liệt kê vét cạn**, không Monte Carlo, không seed. Chạy lần 2 cho output **trùng
khít** lần 1.

### Không đụng vùng của người khác

```bash
git status --porcelain | grep -E "BaoCao/(TriTam|VanHoang|BaThanh)|governance/|results/|docs/|dart_icd_v2/"
```

```
0 thay doi
```

Hash `results/confirmatory/decision_table.csv` sau toàn bộ công việc: `24045bef…` — **không
đổi**. Tệp tracked duy nhất tôi sửa là `.gitignore` (thêm dòng bỏ qua sổ cá nhân).

---

## 3. Chưa làm được

| Việc | Vì sao | Chờ ai |
|---|---|---|
| **Khoá SAP thành v1.0** | Chứa một tiêu chí **đã biết là không đo được** (`M11`). Khoá một SAP như thế là khoá một lời hứa không giữ được | Bá Thành quyết `M11` · Q1–Q5 |
| **Ký dòng «Statistics» của go/no-go (H5)** | Nội dung xác nhận là **«ngưỡng khớp WP8 SAP và phần power»**. Hiện **không đúng** — KQ-1 cho thấy một ngưỡng G1 không đo được ở cỡ mẫu đã định. Ký là chứng nhận một điều đã biết là sai | Bá Thành quyết `M11`. Sẽ ký ngay, không đợi Q1–Q5 |
| **Chạy checklist H4 trên khối WP3-bổ sung** | Khối chưa tồn tại | Trí Tâm nộp mã baseline + khối kết quả |
| **Ghi `governance/DEVIATION_LOG.csv` cho F-01…F-05** | `governance/` không phải vùng của tôi | Bá Thành |
| **Chốt định nghĩa cuối `M01`, `M09`** | Phụ thuộc phân loại debrief của WP5. Ba nhóm nguyên nhân lấy **nguyên văn** từ §3.5 V5, không tự đặt | Văn Hoàng |
| **Xác nhận schema workbook** | Đã **đề xuất** ở `20260909_WP8_PILOT_SCHEMA_v0.1.md`, ghi rõ **«workbook thắng»** nếu WP5 đã có hình dạng khác | Văn Hoàng, 4 câu VH-1…VH-4 |

🔴 **Điều KHÔNG phải lý do:** không phải vì phân tích chưa xong. Mười ba công thức đã viết
đủ. Cái thiếu là **quyết định của người khác**. SAP §8 liệt kê đúng **8 điều** cần để lên
v1.0; không cần thêm phân tích nào từ phía tôi.

### Năm câu hỏi đang chặn

| Mã | Câu hỏi | Hỏi ai | Chặn gì |
|---|---|---|---|
| **Q1** | Panel 3 bác sĩ **cố định** hay xoay vòng? | Bá Thành · Văn Hoàng | `M02` (Fleiss vs Krippendorff) · `M05` · giả định A1 |
| **Q2** | 20 ca test–retest **trong** hay ngoài 100 ca? | Bá Thành | `M13` · cỡ mẫu hiệu dụng của G1 |
| **Q3** | `INSUFFICIENT_INFORMATION` vào mẫu số κ không? | Bá Thành · Văn Hoàng | `M02` — bản nào dẫn tới quyết định |
| **Q4** | Test–retest: **một** bác sĩ hay **cả ba** gán lại? | Bá Thành · Văn Hoàng | `M06` · mọi con số power |
| **Q5** | Spearman gộp trộn biến thiên trong ca và giữa ca — chấp nhận, hay đổi chỉ số? | Bá Thành | `M07` |

Thêm **VH-1…VH-4** cho Văn Hoàng: hình dạng workbook thật · điểm plausibility có phân bổ
cho `conditional`/`contradicted` không · debrief gán một hay nhiều nguyên nhân · có bước
phân xử không.

🔴 **Cả năm đều là quyết định khoa học, không phải chi tiết cài đặt.** Tôi không tự chọn.

---

## 4. Giả định đã dùng

Bảy giả định, mỗi cái kèm **điều kiện làm nó sai**.

| Mã | Giả định | Vì sao phải giả định | Sai khi nào |
|---|---|---|---|
| **A1** | Mọi tỷ lệ tính trên 100 ca, mỗi ca **một** giá trị **sau phân xử** | Go/no-go §1 nói «mọi ngưỡng tỷ lệ đọc trên n = 100 ca», không nói đơn vị | `A_sup` lấy là **hợp** của 3 bác sĩ không qua phân xử → đơn vị đổi (**Q1**) |
| **A2** | 100 ca **độc lập** với nhau | Không có mô tả cách lấy mẫu ca | Ca lấy theo cụm → CI thật **rộng hơn**. 🔴 **Không có kịch bản nào A2 sai mà tình hình tốt lên** — mọi kết luận «không đo được» chỉ mạnh thêm |
| **A3** | Test–retest 20 ca, mỗi ca **một** cặp giá trị → `N_tr` = 20 | Go/no-go §2 chỉ nói «20 ca, cùng bác sĩ» | Cả 3 bác sĩ cùng gán lại → 60 quan sát **lồng trong** 20 ca (**Q4**) |
| **A4** | Wilson 95 %, không hiệu chỉnh liên tục, z = 1,95996 | §1 nói «Wilson 95 %», không nói biến thể | Chọn Clopper–Pearson → CI rộng hơn; kết luận **không đổi chiều** |
| **A5** | Mẫu số G3 là **số ca bất đồng**, không phải 100 | Câu chữ G3: «≥ 50 % **số ca bất đồng**» | Nếu ý định là 50 % của 100 ca thì KQ-5 biến mất — nhưng khi đó ngưỡng 50 % không tương thích với ngưỡng 20 % của G1 |
| **A6** | 20 ca test–retest nằm **trong** 100 ca pilot | Không có mô tả (**Q2**) | Nằm ngoài → tổng công bác sĩ là 120 ca |
| **A7** | Sổ mã pilot có **12–15 mã** | WP4 chưa chốt, nhưng `M10` cần cỡ sổ mã | Cỡ đổi → bảng SAP §5.10 tính lại. Kết luận «đơn vị phải là hợp hai lượt» **không đổi chiều**, chỉ đổi mức nghiêm trọng |

---

## 5. Kết quả âm / điều không như mong đợi

**Sáu kết quả âm.** Bốn cái đầu là phát hiện chính của kỳ này.

### KQ-1 🔴 — một ngưỡng của G1 **không thể xác nhận được**, không phải «yếu»

Tiêu chí «phân vị 90 của JS divergence ≤ 0,25» ở `N_tr` = 20. CI 95 % phi tham số dựng từ
thống kê thứ tự (`K ~ Bin(n; 0,9)`, khoảng `(X₍ᵣ₎, X₍ₛ₎]` phủ khi `r ≤ K < s`):

| `N_tr` | Khoảng 95 % hẹp nhất |
|---:|---|
| **20** | **`(X₍₁₆₎, +∞]`** |
| 50 | `(X₍₄₀₎, X₍₄₉₎]` |
| 100 | `(X₍₈₄₎, X₍₉₆₎]` |

Ở n = 20 **cận trên là vô cực**: độ phủ lớn nhất với cận trên hữu hạn là
`1 − 0,9²⁰ = 87,8 % < 95 %`. Tiêu chí này **không bao giờ xác nhận được**, bất kể dữ liệu —
chỉ có thể bị **bác bỏ**. Đây là mệnh đề về **cấu trúc bài toán**, không phải về cỡ mẫu.
Cần **n ≥ 85**.

### KQ-2 — trung vị cũng không cứu được

Hy vọng trung vị dễ đo hơn phân vị 90. **Sai** — cũng cần **n ≥ 85**. Ở n = 20, quan sát
10/20 cho CI `[0,299 ; 0,701]` → **vùng xám ngay tại ngưỡng**. Trung vị là phân vị được ước
lượng **tốt nhất**, và ngay cả nó cũng không đủ. Đừng hy vọng «đổi sang phân vị khác» là xong.

### KQ-3 — không ngưỡng nào tự xác nhận được chính nó

Khi tỷ lệ bất đồng thật **đúng bằng** ngưỡng 20 % của G1, xác suất kết luận «đạt» chỉ
**54,0 %**; vùng xám 43,5 %. Cần tỷ lệ thật ≥ **23,1 %** mới đạt độ mạnh 80 %.

Tổng quát hơn dự đoán ban đầu: **mọi** quy tắc dạng «điểm ước lượng ≥ ngưỡng» đều cho ~50 %
khi sự thật nằm đúng tại ngưỡng. Đó là tính chất của ước lượng không chệch, **không phải
lỗi thiết kế**. Phát biểu đúng cho báo cáo pilot: G1 xác nhận được tỷ lệ **từ 23 % trở lên**.

G4 và G6 cùng dạng: tại chính ngưỡng, **vùng xám là kết cục có khả năng nhất** (50,9 % và
55,9 %).

### KQ-8 — `N_tr` thực tế nhỏ hơn 20, và chỉ **chạy** mới thấy

Ca `INSUFFICIENT_INFORMATION` và ca `A_sup = ∅` **không đóng góp gì** cho mẫu JS divergence
— không có phân bố để so. Trên dữ liệu giả, `N_tr` hiệu dụng tụt xuống **18**.

Tôi tính power suốt và không thấy điều này; nó chỉ lộ ra ở lần chạy `analyze_pilot.py` đầu
tiên. Ngưỡng **G6 đặt ở 10 %** — thiết kế **kỳ vọng** có ca `INSUFFICIENT`, nên `N_tr` thực
tế nằm quanh **17–18**. Ở n = 18, `0,9¹⁸ = 0,150`: hơn 15 % số lần thì ngay cả giá trị lớn
nhất quan sát được vẫn dưới phân vị 90 thật.

🔴 **Mâu thuẫn thiết kế đi kèm:** chữa bằng cách loại ca `INSUFFICIENT` khỏi 20 ca thì phải
xem dữ liệu lượt 1, trong khi go/no-go §2 đòi khoá danh sách **trước** pilot. Hai yêu cầu
không đồng thời thoả được.

### Ba giả định của chính tôi bị bác bỏ

| Đã thử | Kết quả |
|---|---|
| «Đơn vị đo `M10` là chi tiết cài đặt» | **Bác bỏ mạnh.** Với sổ 15 mã, một ca mà bác sĩ **đổi sang mã khác hẳn** vẫn đạt **0,867 ≥ ngưỡng 0,80** nếu đơn vị là cả sổ mã — điểm cao hoàn toàn do các mã **không ai dùng** «đồng ý» về trạng thái `absent`. Chọn sai đơn vị làm ngưỡng G1 **mất tác dụng mà không ai thấy** |
| «Spearman (`M07`) chỉ cần chọn đúng đơn vị» | **Cả hai đơn vị đều hỏng.** Toàn bộ sổ mã → 73–93 % toạ độ trùng hạng ở 0. Hợp hai lượt → vector dài 2–6, có ca dài **1** thì Spearman không xác định. Không phải bài toán chọn đơn vị → đẩy thành **Q5** |
| «Biên 8 pp của §1 luôn siết thêm» | **Bác bỏ.** Ở G1 (n=100, θ=0,20) biên **trơ hoàn toàn**. Ở G3 (n=20, θ=0,50) nó siết mạnh: phải ≥ **13/20** chứ không phải ≥ 10/20, đẩy ngưỡng hiệu dụng từ 50 % lên 65 %. Cùng câu chữ, hai hành vi ngược nhau, chỉ do cỡ mẫu |

### Hai kết quả âm về tái lập

- **F-01** — `paired_comparisons.csv` **không tái lập được tới byte**: 2/336 dòng lệch ở chữ
  số thập phân thứ 6 của `baseline_mean`. Giá trị thật là `0,4633625` — nằm **đúng trên ranh
  làm tròn**; thứ tự cộng dấu phẩy động đẩy nó sang hai phía. ❌ **Không ảnh hưởng kết luận
  khoa học nào** — verdict, MCSE, `mean_difference` không đổi; `decision_table.csv` tái lập
  tuyệt đối.
- **Giả thuyết «bản of-record sinh từ `all_runs.csv`» bị bác bỏ** — nhưng lộ ra **F-02**,
  đáng giá hơn: `--runs results/combined/all_runs.csv` sinh bảng quyết định có ô chỉ **10**
  seed ghép cặp, **không cảnh báo gì**.

### Một điều bất ngờ về bẫy B3 của dự án

Sổ tay mô tả DEV-005 là lỗi «lật một ô». Thực tế **109/336 dòng — 32,4 %** có
`mean_difference = 0.0` chính xác. Nếu bản vá chưa có, lỗi chạm **gần một phần ba** toàn bộ
bảng so sánh. Đã kiểm: 109/109 hiện xếp `indistinguishable` — **bản vá đang giữ**.

---

## 6. Đề xuất việc tiếp theo

### Cần Bá Thành quyết — chặn H1 và H5

**1. `M11` (KQ-1/KQ-2).** Bốn lựa chọn, tôi **không tự chọn** vì cả bốn đều đụng tài liệu đã
khoá và cần deviation:

| | Lựa chọn | Giá phải trả |
|---|---|---|
| (a) | Tăng test–retest lên **≥ 85 ca** | thêm ~65 ca gán lại |
| (b) | Giữ 20 ca, **hạ phân vị 90 xuống chỉ số mô tả** | tiêu chí G1 yếu đi một vế |
| (c) | Đổi sang tiêu chí đọc được ở n = 20 | phải định nghĩa lại, đụng §1 và §2 |
| (d) | Chọn 20 ca **sau lượt 1** theo quy tắc **viết ra và khoá trước** | giải được KQ-8, nhưng cần biên bản |

🔴 **Phải quyết trước khi pilot chạy.** Quyết sau khi thấy dữ liệu là đúng loại rò rỉ mà
nguyên tắc 5 cấm.

**2. Trả lời Q1–Q5** (mục 3). Có Q1–Q5 + quyết định `M11` → SAP lên v1.0, khoá seed, tôi ký
dòng Statistics ngay.

**3. Ba việc thuộc `governance/`** — tôi báo, không sửa:

- **F-03** — `MANIFEST.csv` **đã lệch sẵn** ở 3 tệp **trước khi tôi bắt đầu** (một trong đó
  là `20260905_WP1_verification_log_v1.0.txt` của chính anh), và liệt kê `AGENTS.md` là tệp
  không tồn tại.
- **F-04** — `pip install -e .` sinh lại `*.egg-info/` và làm lệch MANIFEST. Ai cài repo lần
  đầu cũng gặp. Cùng họ F-01: MANIFEST đang băm những thứ **không tái lập ổn định**, nên chưa
  dùng làm cổng kiểm tra tự động được.
- **F-05** — `analyze_pilot.py` phải **chép cứng 12 ngưỡng** vì `WP8_GO_NOGO_RULES_v1.0.md`
  là văn xuôi. Đó là **hai nguồn sự thật**: anh sửa ngưỡng qua deviation thì script lạc hậu
  mà không báo. Cách sửa là tạo bản ngưỡng máy đọc được — **dẫn xuất một artifact được quản
  trị từ tài liệu của anh**, nên là quyết định của anh. Đã ghi cảnh báo trong mã.

### Cần thống nhất với Trí Tâm

- **Không dùng `all_runs.csv`** làm đầu vào cho `decision_report.py` (F-02). Dùng đường mặc
  định (thư mục theo khối). Nếu khối mới bị gộp vào `all_runs.csv` rồi đọc từ đó, bảng quyết
  định sẽ trộn các ô 10 và 50 seed mà không ai thấy.
- Khi khối mới về: chạy lại **cả 8 ô** F4, **không chỉ** ô 3 và 4. **Ô 6 đặc biệt quan
  trọng** — ba nhóm baseline sắp cài nhiều khả năng cũng sinh tỷ lệ lớn chênh lệch bằng 0.
- 🔴 **G2 đang sát ranh:** HNCS có lợi ở đúng **2/12** ô, ngưỡng G2 cũng đúng **2/12**. Mất
  một ô là phương pháp chính của cả bài chuyển sang Flat dual-risk.

### Cần Văn Hoàng

Bốn câu VH-1…VH-4 (mục 3) chặn phần cuối của H3. Không có chúng thì script viết ra sẽ phải
sửa khi có dữ liệu thật — đúng điều H3 sinh ra để tránh.

### Việc tôi làm ngay khi được gỡ chặn

1. Có `M11` → ký H5.
2. Có Q1–Q5 → SAP v1.0, khoá seed bootstrap và seed chọn 20 ca.
3. Có Q4 = «cả ba bác sĩ» → tính lại §4.6 của báo cáo power bằng **mô hình lồng**. Lưu ý
   trước: cụm **không tạo thêm đuôi độc lập**, nên nhiều khả năng cứu được KQ-2 mà **không**
   cứu được KQ-1.

---

## Phụ lục — dữ liệu nộp kèm

Theo §4.1: *báo cáo không có dữ liệu kèm theo thì không tính là hoàn thành.*

| Tệp | Loại |
|---|---|
| `file_nop/20260909_WP8_STATISTICAL_ANALYSIS_PLAN_v0.1.md` | H1 |
| `file_nop/20260909_WP8_POWER_v0.1.md` | H2 |
| `file_nop/20260909_WP8_H4_CHECKLIST_v0.1.md` | H4 |
| `du_lieu/20260909_WP8_SAP_MAPPING_v0.1.md` | tiền đề H1 |
| `du_lieu/20260909_WP8_PILOT_SCHEMA_v0.1.md` | đề xuất gửi Văn Hoàng |
| `du_lieu/20260909_WP8_power_v0.1.py` + `_POWER_OUTPUT_v0.1.txt` | script + output H2 |
| `du_lieu/20260909_WP8_unit_choice_v0.1.py` + `_UNIT_CHOICE_OUTPUT_v0.1.txt` | chứng minh đơn vị `M10`/`M07` |
| `du_lieu/20260909_WP8_VERIFICATION_v0.1.txt` | nhật ký kiểm chứng, F-01 + F-02 |
| `du_lieu/pilot_gia_v0.1/` (4 CSV) | **kết quả chạy trên dữ liệu giả** |
| `experiments/analyze_pilot.py` · `make_fake_pilot.py` · `tests/test_analyze_pilot.py` · `configs/pilot_analysis.json` | H3 |

**Hai tệp thêm vào thư mục dùng chung mà §3.5 không nêu tên** — nêu ra để anh quyết, không
tự cho là đương nhiên: `experiments/make_fake_pilot.py` (không có bộ sinh thì H3 không tái
lập được) và `configs/pilot_analysis.json` (không có nó thì Q1–Q5 phải hardcode). Muốn dời
vào `BaoCao/MinhHien/du_lieu/` thì tôi dời.
