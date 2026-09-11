# WP8 — Statistical Analysis Plan (bản khoá v1.0)

- **Ngày khoá:** 2026-09-10
- **Người khoá:** Minh Hiền (Statistics)
- **Căn cứ gỡ chặn:** phản hồi của Bá Thành ngày 2026-09-10 — chốt `M11` theo **Phương án A**
  và trả lời **Q1–Q5**
- **Thay thế:** `20260909_WP8_STATISTICAL_ANALYSIS_PLAN_v0.1.md` (giữ nguyên, không ghi đè)
- **Cấu hình chính thức:** `configs/pilot_analysis.json` (`_status: OFFICIAL`)
- **Đối tượng phục vụ:** `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md`

> 🔴 **Luật sửa đổi.** Từ ngày khoá, mọi thay đổi công thức trong tài liệu này phải có một
> dòng `governance/DEVIATION_LOG.csv` ghi rõ công thức cũ, công thức mới, lý do và ngày —
> **trước** khi bản sửa được dùng để phân tích. Sửa công thức sau khi đã nhìn thấy dữ liệu
> pilot là làm hỏng giá trị chứng minh của toàn bộ pilot.
>
> **Trạng thái dữ liệu tại thời điểm khoá:** chưa có bất kỳ ca pilot nào. Sổ mã WP4 chưa
> viết, 20 ca đào tạo WP5 chưa dựng, chưa bác sĩ nào gán nhãn. Đây là điều kiện để tài liệu
> này có giá trị.

---

## 0. Có gì đổi so với v0.1

| # | Điều | v0.1 | v1.0 |
|---|---|---|---|
| 1 | **`M11` — phân vị 90 của JSD** | 🔴 chặn khoá: không đo được ở n = 20 | **Chỉ số mô tả phụ.** Không còn là một vế của điều kiện GO ở G1 |
| 2 | **`M02` — hệ số κ** | ⏳ Fleiss hay Krippendorff | **Fleiss κ** — panel 3 bác sĩ cố định |
| 3 | **`M02` — ca `INSUFFICIENT`** | ⏳ đề xuất bản chính | **Bản chính:** hạng mục riêng. **Bản nhạy cảm:** loại bỏ |
| 4 | **`M13` — nguồn 20 ca test–retest** | ⏳ trong hay ngoài 100 ca | **Trong 100 ca**, chọn theo quy tắc khoá trước, sinh danh sách sau vòng 1 |
| 5 | **`M06` — đơn vị** | ⏳ ca hay ca × bác sĩ | **Ca.** Một bác sĩ chính gán lại → `N_tr` = 20, không cần mô hình lồng |
| 6 | **`M07` — Spearman** | ⏳ giữ hay đổi chỉ số | **Giữ gộp**, kèm **JSD trung bình** làm chỉ số mô tả |
| 7 | **Seed** | chưa khoá | **Khoá:** bootstrap `20260909`, chọn 20 ca `20260909` |

Mục 4 giải quyết luôn **KQ-8** — xem §5.13.

**Điều KHÔNG đổi:** toàn bộ 13 công thức `M01`–`M13` của v0.1 giữ nguyên định nghĩa. Chỉ
các nhánh ⏳ được chốt và `M11` đổi vai trò.

---

## 1. Phạm vi — SAP định nghĩa gì và **không** định nghĩa gì

| SAP **có** quyền định nghĩa | SAP **không** có quyền đụng |
|---|---|
| Công thức tính từng đại lượng | Ngưỡng số của G1–G6 |
| Đơn vị phân tích và mẫu số | Hệ quả quyết định của mỗi dòng |
| Cách xử lý ca khuyết, ca biên | Thứ tự đọc sáu dòng |
| Loại CI cho đại lượng **không phải tỷ lệ** | Quy tắc CI cho tỷ lệ (Wilson 95 %) |
| Chỉ số mô tả kèm theo | Biên vùng xám 8 điểm phần trăm |

🔴 **Đã kiểm:** tài liệu này **không chứa ngưỡng số mới nào**. Mọi con số hoặc trích từ
go/no-go, hoặc là tham số kỹ thuật của một công thức, hoặc là kết quả tính từ báo cáo power.

### 1.1. Chỉ số dẫn tới quyết định vs chỉ số mô tả

| Khối | Chỉ số | Dòng G |
|---|---|---|
| **Agreement** | κ mức **mã 3 ký tự** (Fleiss) | ✅ G3 |
| | raw agreement · κ mức chương · κ mức mã đầy đủ · κ bản nhạy cảm | mô tả |
| **Ambiguity** | tỷ lệ \|`A_sup`\| > 1 | ✅ G4 |
| | kích thước `A_sup` · entropy `q_vote` · entropy `q_sup` | mô tả |
| **Stability** | test–retest **nhãn lớp** | ✅ G1 |
| | JSD `q_sup` — **trung vị** | ✅ G1 + G5 |
| | JSD `q_sup` — **phân vị 90** | 🔽 **mô tả** *(hạ 2026-09-10)* |
| | JSD `q_sup` — **trung bình** | 🆕 mô tả |
| | Spearman `q_sup` | ✅ G5 |
| | test–retest mã chính · độ chồng lấp tập | mô tả |
| **Label quality** | tỷ lệ `INSUFFICIENT_INFORMATION` | ✅ G6 |
| | tỷ lệ `A_cond` · tỷ lệ contradicted | mô tả |

---

## 2. Đơn vị phân tích — ba mẫu số khác nhau

| Mẫu số | Ký hiệu | Cỡ | Dòng dùng |
|---|---|---:|---|
| Toàn bộ ca pilot | `N_ca` | 100 | G1 (bất đồng) · G4 · G6 |
| Ca **bất đồng** | `N_bd` | **biến ngẫu nhiên** | **G3** |
| Ca **test–retest** | `N_tr` | 20 | G1 (ổn định) · G5 |

🔴 **`N_bd` không phải hằng số** — nó là kết quả của chính đại lượng G1 đo. Vòng phụ thuộc
(KQ-6): G3 đọc **trước** G1, nhưng mẫu số của G3 do G1 quyết định. Bất đồng càng ít → G3
càng không đọc được, mà bất đồng ít cũng chính là điều kiện kích hoạt G4.

**Quy định:** mọi báo cáo của G3 **bắt buộc** in kèm `N_bd` thực tế và CI. Không in tỷ lệ
trần. `N_bd` < 30 thì mang nhãn `DO_TIN_CAY_THAP` — quy ước trình bày, không phải ngưỡng mới.

🟢 **`N_tr` giờ thật sự là 20**, nhờ quy tắc chọn ca ở §5.13. Ở v0.1 nó tụt xuống ~18 vì ca
`INSUFFICIENT` và ca `A_sup = ∅` không đóng góp gì cho mẫu JSD (KQ-8).

---

## 3. Giả định còn lại

Bốn giả định của v0.1 **đã được chốt** thành quyết định (A1 phần panel, A3, A6, và `M11`).
Ba giả định còn hiệu lực:

| Mã | Giả định | Sai khi nào |
|---|---|---|
| **A2** | 100 ca **độc lập** với nhau | Ca lấy theo cụm → CI thật **rộng hơn**. 🔴 **Không có kịch bản nào A2 sai mà tình hình tốt lên** |
| **A4** | Wilson 95 %, không hiệu chỉnh liên tục, z = 1,959963984540054 | Chọn Clopper–Pearson → CI rộng hơn; kết luận không đổi chiều |
| **A5** | Mẫu số G3 là **số ca bất đồng**, không phải 100 | Nếu ý định là 50 % của 100 ca thì §2 viết lại |
| **A7** | Sổ mã pilot 12–15 mã | ⏳ WP4 chưa chốt. Chỉ dùng để đối chiếu, **không vào công thức nào** |
| **A8** 🆕 | Quy trình pilot **có bước phân xử** | ⏳ **VH-4 chưa trả lời.** Nhánh «không phân xử» đã cài sẵn và đã có test — câu trả lời nào cũng **không phải sửa mã**, chỉ đổi `adjudication_present` trong cấu hình. Xem §5.5 |

---

## 4. Ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| `i` · `r` · `t` | chỉ số ca · bác sĩ (`R` = 3) · lượt (`t ∈ {1,2}`) |
| `A_sup(i)` · `A_cond(i)` | tập mã supported / conditional của ca `i` sau phân xử |
| `q_sup(i,r,t)` | phân bố plausibility, chuẩn hoá trên mã `supported`, tổng = 1 |
| `y(i,r)` | mã chính bác sĩ `r` chọn cho ca `i` |
| `τ_L(c)` | cắt mã `c` về mức `L ∈ {chương, 3 ký tự, đầy đủ}` |
| `D` · `N_bd` | tập ca bất đồng · `|D|` |
| `T` · `N_tr` | tập 20 ca test–retest · `|T|` |

---

## 5. Mười ba đại lượng

### 5.1. `M04` — Khoảng tin cậy Wilson 95 % *(dùng chung)*

```
        p̂ + z²/(2n)          z          ⎧      p̂(1−p̂)     z²   ⎫
CI  =  ─────────────  ±  ─────────── ·  ⎨ sqrt ───────  + ──── ⎬
        1 + z²/n          1 + z²/n      ⎩         n       4n²   ⎭
```

`z = 1,959963984540054`, không hiệu chỉnh liên tục. Dùng cho **mọi** tỷ lệ: `M01`, `M03`,
`M05`, `M09`, `M10`, và — nhờ §5.6 — cả tiêu chí phân vị của `M06`, `M11`.

Cài đặt: `experiments/analyze_pilot.py::wilson`.

### 5.2. `M01` — Tỷ lệ ca bất đồng do lỗi guideline hoặc taxonomy *(G3)*

```
D    = { i : tồn tại r ≠ r' sao cho τ_3(y(i,r)) ≠ τ_3(y(i,r')) }     (chỉ vòng 1)
M01  = |{ i ∈ D : cause(i) ∈ {guideline_error, taxonomy_error} }| / |D|
```

- **Chỉ vòng 1.** Lượt 2 là cùng một bác sĩ đổi ý, không phải ý kiến thứ hai.
- ⏳ **VH-3:** nếu debrief cho phép gán **nhiều** nguyên nhân, quy tắc dự phòng — một ca vào
  tử số nếu **bất kỳ** nguyên nhân nào thuộc hai nhóm đầu.
- Báo cáo kèm `N_bd` và CI. `N_bd` = 0 → trả về «không xác định», **không** phải 0 %.

### 5.3. `M02` — κ ở ba mức mã *(G3 đọc mức 3 ký tự)*

**Hệ số: Fleiss κ** — chốt Q1, panel **3 bác sĩ cố định**, mọi ca đủ 3 phiếu.

```
P_i  = ( Σ_j n_ij² − R ) / ( R(R−1) )
P̄    = (1/N) Σ_i P_i
p_j  = (1/(N·R)) Σ_i n_ij
P̄_e  = Σ_j p_j²
κ    = (P̄ − P̄_e) / (1 − P̄_e)
```

`n_ij` = số bác sĩ xếp ca `i` vào hạng mục `j`. Đơn vị: `τ_L(y(i,r))` — **mã chính**, không
phải tập. κ là hệ số cho nhãn danh định đơn trị; đưa tập vào κ là dùng sai công cụ.

**Ba mức `L`:** chương (1 ký tự) · **3 ký tự** *(dẫn tới quyết định)* · mã đầy đủ.

**Ca `INSUFFICIENT_INFORMATION`** — chốt Q3, chạy **cả hai**:

| Bản | Xử lý | Vai trò |
|---|---|---|
| **Chính** | `INSUFFICIENT` là **một hạng mục riêng** | ✅ **dẫn tới G3** |
| Nhạy cảm | loại ca `INSUFFICIENT` khỏi mẫu số | mô tả |

Lý do bản chính: hai bác sĩ cùng nói «không đủ thông tin» là một **đồng thuận thật**, không
phải dữ liệu khuyết.

**Nhánh Krippendorff α** vẫn cài sẵn trong `analyze_pilot.py` nhưng **không dùng** — nó chỉ
cần thiết cho panel xoay vòng, mà Q1 đã loại phương án đó. Giữ lại vì xoá đi rồi cần lại là
phải viết lại.

**CI cho κ:** κ không phải tỷ lệ. **Bootstrap phi tham số lấy mẫu lại theo CA**, 10 000 lần,
CI phân vị 2,5 %–97,5 %. **Seed `20260909`, khoá trong `configs/pilot_analysis.json`.**

### 5.4. `M03` — Tỷ lệ ca `INSUFFICIENT_INFORMATION` *(G6)*

```
M03 = |{ i : ca i được PHÂN XỬ là INSUFFICIENT_INFORMATION }| / N_ca
```

Lấy trạng thái **sau phân xử** — không phải «một bác sĩ ghi thế» cũng không phải «đa số ghi
thế». G6 quyết định có thêm một **tầng bài toán con** vào thiết kế hệ thống; quyết định đó
phải dựa trên phán quyết cuối cùng.

⏳ **Nhánh không phân xử (A8):** nếu VH-4 trả lời «không có bước phân xử», dùng **đa số**
trong 3 phiếu vòng 1. Nhánh này đã cài và đã có test.

Mô tả kèm: tỷ lệ theo **từng** bác sĩ trước phân xử — để thấy `INSUFFICIENT` có tập trung ở
một người không.

### 5.5. `M05` — Tỷ lệ ca có `|A_sup| > 1` *(G4)*

```
M05 = |{ i : |A_sup(i)| > 1 }| / N_ca
```

`A_sup(i)` **sau phân xử**. ⏳ Nhánh A8: hợp các mã `supported` của 3 bác sĩ ở vòng 1 —
nhánh này cho `M05` **cao hơn có hệ thống**, nên nếu VH-4 trả lời «không phân xử» thì phải
ghi rõ trong báo cáo pilot rằng ngưỡng G4 đang đọc trên một đại lượng khác.

Mô tả kèm: phân bố đầy đủ của `|A_sup(i)|`, không chỉ tỷ lệ > 1.

### 5.6. `M06` — JS divergence của `q_sup` *(G1 và G5)*

Với `P = q_sup(i,r*,1)`, `Q = q_sup(i,r*,2)`, `r*` là **bác sĩ chính**, support là **hợp**
các mã xuất hiện ở một trong hai lượt, toạ độ thiếu đệm 0, `M = (P+Q)/2`:

```
JSD(P,Q) = ½ Σ_c P(c) log₂( P(c)/M(c) )  +  ½ Σ_c Q(c) log₂( Q(c)/M(c) )
```

Quy ước `0·log 0 = 0`. **Cơ số log₂** ⇒ `JSD ∈ [0, 1]`, cùng thang với ngưỡng 0,10 và 0,25.

🔴 **Cơ số phải khoá, không để mặc định thư viện quyết.** Log tự nhiên cho thang
`[0; ln 2 ≈ 0,693]` — **mọi ngưỡng sai thang** mà không ai thấy, vì cả hai thang đều cho số
nhỏ hơn 1. Đã cố định bằng test: `test_the_scale_is_log2_not_natural_log`.

**Đơn vị: ca.** Chốt Q4 — **một** bác sĩ chính gán lại 20 ca. `N_tr` = 20, không cần mô hình
lồng.

**Khoảng tin cậy — không đưa vào loại CI mới.** Dùng đẳng thức:

> «trung vị ≤ 0,10» ⟺ «tỷ lệ ca có `JSD > 0,10` ≤ 50 %»

Vế phải là **tỷ lệ** → áp thẳng Wilson (`M04`), đúng công cụ §1 của go/no-go đã khoá, và
**phi tham số**: không giả định gì về phân bố của JSD.

**Chỉ số mô tả kèm** *(chốt Q5)*: **JSD trung bình**, báo cáo cạnh trung vị.

### 5.7. `M07` — Tương quan Spearman của `q_sup` *(G5)*

**Chốt Q5: giữ hệ số gộp.** Tính **một** hệ số Spearman trên tập tất cả bộ ba
`(ca, bác sĩ chính, mã ∈ hợp hai lượt)` của toàn bộ ca test–retest, hạng trung bình cho ties.

🔴 **Tuyệt đối không** tính hệ số riêng từng ca rồi lấy trung bình — vector từng ca dài 2–6,
có ca dài 1; trung bình của các đại lượng vô nghĩa không tạo ra đại lượng có nghĩa.

**Hạn chế đã biết và đã chấp nhận** (đo trong `20260909_WP8_UNIT_CHOICE_OUTPUT_v0.1.txt`):

- Gộp **trộn biến thiên trong ca với giữa ca**. Hệ số cao có thể chỉ phản ánh việc mọi ca
  đều dồn điểm cho mã chính.
- Nếu đọc trên toàn bộ sổ mã thay vì hợp hai lượt: 73–93 % toạ độ **trùng hạng ở 0**.

Trả về «không xác định» khi < 3 cặp hoặc một biến hằng số. **Không** trả về 0.

**CI:** bootstrap lấy mẫu lại **theo ca**, 10 000 lần, seed `20260909`.

### 5.8. `M08` — Số ô HNCS «có lợi» *(G2)*

**SAP không định nghĩa lại.** Đã cài và đã chạy trong `experiments/decision_report.py`:
`_cell_decision` · `_paired_difference` · `SIGNIFICANCE_MCSE_MULTIPLE` · `RELATIVE_THRESHOLD`.

🔴 Định nghĩa lại là tạo **hai nguồn sự thật**. SAP chỉ **trỏ tới**.

### 5.9. `M09` — Tỷ lệ bất đồng thực chất *(G1)*

```
M09 = |{ i : |A_sup(i)| > 1  AND  cause(i) = genuine_clinical }| / N_ca
```

🔴 **`M09` chia cho `N_ca` = 100, trong khi `M01` chia cho `N_bd`.** Hai đại lượng dùng chung
nguồn phân loại debrief nhưng **khác mẫu số** — chỗ dễ nhầm nhất của cả bộ.

### 5.10. `M10` — Test–retest agreement trên nhãn lớp *(G1)*

Nhãn lớp: `supported` · `conditional` · `absent`.

**Đơn vị: hợp các mã xuất hiện ở ít nhất một trong hai lượt.**

```
U(i) = { c : nhãn lớp của c khác 'absent' ở lượt 1 HOẶC lượt 2 }
M10  = ( Σ_{i∈T} |{ c ∈ U(i) : lớp(c,1) = lớp(c,2) }| ) / ( Σ_{i∈T} |U(i)| )
```

🔴 **Đây là quyết định quan trọng nhất của cả SAP, và nó đã được đo.** Kịch bản bác sĩ **đổi
ý hoàn toàn** ở lượt 2:

| Cỡ sổ mã | `k` mỗi lượt | Đơn vị = **cả sổ mã** | Đơn vị = **hợp hai lượt** |
|---:|---:|---:|---:|
| 15 | 1 | **0,867** → ĐẠT ngưỡng 0,80 🔴 | 0,000 |
| 15 | 2 | 0,733 | 0,000 |
| 12 | 1 | **0,833** → ĐẠT 🔴 | 0,000 |

Điểm cao đó hoàn toàn do các mã **không ai dùng** «đồng ý» về trạng thái `absent`. Chọn sai
đơn vị làm **ngưỡng G1 mất tác dụng mà không ai thấy**.

Mã chỉ xuất hiện ở **một** lượt được **giữ lại** và tính là **không khớp** — đó chính là dạng
bất ổn định G1 muốn bắt.

**Raw agreement, không phải κ** — ngưỡng G1 viết là «agreement ≥ 0,80». κ báo cáo kèm làm
chỉ số mô tả.

**CI:** Wilson trên `Σ|U(i)|`. ⚠️ Các mã trong cùng một ca **không độc lập** — CI này hẹp hơn
thực tế. Ghi rõ khi báo cáo; bootstrap theo ca là bản kiểm chứng chéo.

### 5.11. `M11` — Phân vị 90 của JSD — 🔽 **CHỈ SỐ MÔ TẢ PHỤ**

**Chốt 2026-09-10, Phương án A:** giữ `N_tr` = 20, **hạ phân vị 90 xuống chỉ số mô tả**.
**Không** dùng làm điều kiện No-Go.

**Ước lượng điểm:** phân vị 90 thực nghiệm của `{JSD(i) : i ∈ T}`, nội suy tuyến tính giữa
hai thống kê thứ tự lân cận. Báo cáo kèm tỷ lệ đuôi `|{i : JSD(i) > 0,25}| / N_tr` và CI
Wilson của nó.

**Vì sao hạ — bằng chứng, không phải ý kiến.** Số quan sát dưới phân vị 90 thật là
`K ~ Bin(N_tr; 0,9)`; khoảng `(X₍ᵣ₎, X₍ₛ₎]` phủ phân vị 90 khi `r ≤ K < s`:

| `N_tr` | Khoảng 95 % hẹp nhất |
|---:|---|
| **20** | **`(X₍₁₆₎, +∞]`** |
| 50 | `(X₍₄₀₎, X₍₄₉₎]` |
| 100 | `(X₍₈₄₎, X₍₉₆₎]` |

Ở `N_tr` = 20 **cận trên là vô cực**: độ phủ lớn nhất với cận trên hữu hạn là
`1 − 0,9²⁰ = 87,8 % < 95 %`. Tiêu chí «phân vị 90 ≤ 0,25» **không bao giờ xác nhận được**,
bất kể dữ liệu — chỉ có thể bị **bác bỏ**.

Thêm: ở `N_tr` = 20, **12,16 %** số lần thì ngay cả giá trị **lớn nhất** quan sát được vẫn
nằm dưới phân vị 90 thật → ước lượng **lệch xuống có hệ thống**.

🔴 **Hệ quả phải ghi vào báo cáo pilot:** dòng **G1** giờ có **ba** vế, không phải bốn. Vế
phân vị 90 vẫn được **tính và in ra** — nguyên tắc 5 cấm giấu số — nhưng **không dẫn tới
quyết định nào**.

### 5.12. `M12` — Quy tắc đọc số

```
(lo, hi) = wilson(k, n)
n = 0                              →  "khong_xac_dinh"
k/n ≥ θ  VÀ  lo ≥ θ − 0,08         →  "đạt"
hi < θ                             →  "không đạt rõ ràng"
ngược lại                          →  "vùng xám"
```

G4 và G6 mang quy tắc CI **riêng**, đè quy tắc chung:

```
G4:  k/n < 0,10  VÀ  hi < 0,20   →  kích hoạt THU HẸP
G6:  k/n > 0,10  VÀ  lo > 0,05   →  kích hoạt THÊM TẦNG defer
```

🟡 **Hai cảnh báo phải in kèm mọi báo cáo dùng `M12`** — đã kiểm bằng cách liệt kê `k`:

1. **Biên 8 pp hành xử ngược nhau theo cỡ mẫu.** Ở G1 (n = 100, θ = 0,20) **không có `k` nào**
   thoả vế đầu mà trượt vế sau — biên **trơ hoàn toàn**. Ở G3 (n = 20, θ = 0,50) biên **siết
   mạnh**: `k = 10, 11, 12` trượt, nên thực tế phải ≥ **13/20**, đẩy ngưỡng hiệu dụng từ 50 %
   lên 65 %.
2. **Không ngưỡng nào tự xác nhận được chính nó.** Khi giá trị thật nằm **đúng tại** ngưỡng,
   `P(đạt) ≈ 50 %`. Phát biểu đúng: G1 xác nhận được tỷ lệ bất đồng **từ 23,1 % trở lên**.

### 5.13. `M13` — Test–retest và quy tắc chọn 20 ca 🆕

**Chốt Q2.** 20 ca lấy **trong** 100 ca pilot. Quy tắc:

```
1. Xáo trộn danh sách 100 case_id bằng seed 20260909      [khoá TRƯỚC pilot]
2. Chạy vòng 1                                             [thu dữ liệu]
3. Lấy 20 case_id HỢP LỆ đầu tiên theo thứ tự đã xáo      [sinh danh sách SAU vòng 1]
4. Bác sĩ chính gán lại 20 ca đó sau ≥ 14 ngày             [DEV-011, 2026-09-11; bản khoá ghi ≥ 7 ngày]
```

**«Hợp lệ»** = ở vòng 1, bác sĩ chính **không** ghi `INSUFFICIENT_INFORMATION` **và** có ít
nhất một mã `supported`.

🟢 **Đây là cách giải KQ-8.** Hai loại ca trên không có phân bố `q_sup` nên không đóng góp gì
cho mẫu JSD; ở v0.1 chúng làm `N_tr` tụt xuống 18. Chọn sau vòng 1 khiến `N_tr` **thật sự
bằng 20**.

🔴 **Quy tắc khoá trước, danh sách sinh ra sau — không chọn tay.** Đó là toàn bộ khác biệt
giữa việc này và việc chọn ca thuận lợi. Cài đặt và test:
`analyze_pilot.py::select_retest_cases` · `tests/test_analyze_pilot.py::RetestSelectionTests`
(5 test, gồm ca «ít hơn 20 ca hợp lệ» → trả về những gì có, **không crash**).

**Hai điều kiện bổ sung SAP quy định:**

1. **Bác sĩ không được thấy nhãn lượt 1 của chính mình** khi gán lượt 2. Không có điều kiện
   này thì test–retest đo **trí nhớ**, không đo độ ổn định.
2. Nếu số ca hợp lệ **< 20**, đó là một **phát hiện phải báo cáo**, không phải lỗi kỹ thuật —
   nó nghĩa là tỷ lệ ca không dùng được cao bất thường, liên quan trực tiếp G6.

---

## 6. Đa so sánh — vì sao **không** hiệu chỉnh Bonferroni

G1–G6 đọc **theo thứ tự từ trên xuống, dòng đầu tiên khớp là dòng quyết định**. Đây là **cây
quyết định tuần tự**, không phải họ giả thuyết song song. Bonferroni kiểm soát sai lầm loại I
**theo họ** cho các phép kiểm chạy **song song**; ở đây mỗi dòng chỉ được đọc khi các dòng
trên nó không khớp.

**Cây không thuần tuý tuần tự** — G6 **không** chặn G1 («hai quyết định cộng dồn được»):

```
G3 khớp  →  SỬA PROTOCOL, dừng
G3 không khớp
   ├─ G6 khớp  →  THÊM TẦNG defer   (ghi nhận, KHÔNG dừng)
   └─ tiếp tục
        G4 khớp  →  THU HẸP, dừng
        G4 không khớp
             G5 khớp  →  HẠ q_sup
                  G2 khớp  →  GO với Flat dual-risk
                  G1 khớp  →  GO
```

**Quy định:** báo cáo pilot in **mọi** dòng G1–G6 kèm điểm ước lượng và CI, **kể cả** dòng
nằm sau dòng đã khớp. Dòng không dẫn tới quyết định thì ghi rõ «đã đọc, không dẫn tới quyết
định vì dòng X khớp trước» — không bỏ trống. Nguyên tắc 5 cấm chọn lọc chỉ báo cáo kết quả
thuận lợi.

---

## 7. Chỉ số mô tả

| Khối | Chỉ số |
|---|---|
| Agreement | raw agreement mã chính (ba mức) · κ mức chương và mã đầy đủ · **κ bản nhạy cảm** |
| Ambiguity | phân bố đầy đủ `\|A_sup(i)\|` · entropy Shannon của `q_vote`, `q_sup` (cơ số 2) |
| Stability | test–retest **mã chính** · Jaccard `\|A₁∩A₂\|/\|A₁∪A₂\|` · **JSD trung bình** · **JSD phân vị 90** |
| Label quality | tỷ lệ ca có `A_cond ≠ ∅` · tỷ lệ ca có mã contradicted |

---

## 8. Điều còn mở

| # | Điều | Chờ ai | Có chặn không |
|---|---|---|---|
| 1 | `adjudication_present` (A8) | Văn Hoàng, **VH-4** | ❌ **Không.** Cả hai nhánh đã cài, đã test. Đổi cấu hình, không sửa mã |
| 2 | Cỡ sổ mã (A7) | Văn Hoàng, WP4 | ❌ Không vào công thức nào |
| 3 | Debrief một hay nhiều nguyên nhân | Văn Hoàng, **VH-3** | ❌ Quy tắc dự phòng đã ghi ở §5.2 |
| 4 | Hình dạng workbook thật | Văn Hoàng, **VH-1/VH-2** | ⚠️ Schema đề xuất ở `20260909_WP8_PILOT_SCHEMA_v0.1.md`. **Workbook thắng** nếu khác |

🔴 **Không điều nào trong bốn điều trên chặn việc khoá SAP.** Mỗi cái hoặc đã có cả hai nhánh
cài sẵn, hoặc không vào công thức dẫn tới quyết định nào. Đó là lý do v1.0 khoá được hôm nay.

### 8.1. Một việc còn lại thuộc Bá Thành

Phương án A gỡ vế «phân vị 90 ≤ 0,25» khỏi điều kiện GO của **G1**. Nhưng dòng G1 trong
`BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` §2 **vẫn còn nguyên câu chữ cũ**.

Theo luật sửa đổi ở đầu chính tài liệu đó, thay đổi này cần **một dòng
`governance/DEVIATION_LOG.csv` trước khi bản sửa được dùng để ra quyết định**. `governance/`
không phải vùng của tôi, nên tôi **không ghi** — đã soạn sẵn nội dung để Bá Thành dán.

Cho tới khi hai việc đó xong, SAP v1.0 và go/no-go **lệch nhau ở đúng một vế của G1**. Chữ ký
của tôi ở §5 của tài liệu đó ghi rõ điều này.

> **Đã xử lý 2026-09-11 (Bá Thành).** Dòng G1 đã sửa, ghi DEV-010. Cùng ngày, khoảng cách
> test–retest đổi sang ≥ 14 ngày theo hướng dẫn 31/07 dòng 345 (DEV-011), sửa bước 4 của
> `M13` ở §5.13. Chưa có dữ liệu pilot khi sửa.

---

## 9. Chữ ký

| Vai trò | Người | Ngày |
|---|---|---|
| Statistics | **Minh Hiền** | **2026-09-10** |
| Statistics — xác nhận sửa đổi DEV-010, DEV-011 | **Minh Hiền** | **2026-09-11** |

Xác nhận: mười ba công thức `M01`–`M13` đã định nghĩa đủ, khoá **trước** khi có bất kỳ dữ
liệu pilot nào, và mọi đại lượng mà sáu dòng G1–G6 tham chiếu tới đều đo được ở cỡ mẫu đã
định — **sau khi** `M11` được hạ xuống chỉ số mô tả theo Phương án A.

Xác nhận ngày 2026-09-11: tôi đã đọc lại hai chỗ Bá Thành sửa trong tệp này — bước 4 của
`M13` (§5.13) và ghi chú dưới §8.1. Cả hai đúng với DEV-010 và DEV-011 trong
`governance/DEVIATION_LOG.csv`, và không đổi công thức nào khác. Soát toàn văn: không còn chỗ
nào ghi «≥ 7 ngày». Từ ngày này `experiments/analyze_pilot.py` **dừng** nếu một cặp vòng 1 –
vòng 2 cách nhau dưới `retest_min_days` = 14 (`configs/pilot_analysis.json`).

---

## Phụ lục — tái lập

```bash
.venv/Scripts/python.exe -m unittest discover -s tests
```

```bash
.venv/Scripts/python.exe experiments/make_fake_pilot.py --output BaoCao/MinhHien/du_lieu/pilot_gia_v0.1
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.1
```

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_unit_choice_v0.1.py
```

Hai script cuối là liệt kê vét cạn nhị thức — không Monte Carlo, không seed, tái lập tuyệt đối.
