# WP8 — Statistical Analysis Plan (bản nháp v0.1)

- **Ngày:** 2026-09-09
- **Người viết:** Minh Hiền (Statistics)
- **Nhiệm vụ:** H1 trong `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.5
- **Đối tượng phục vụ:** `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` (khoá 2026-09-05)
- **Tiền đề:** `BaoCao/MinhHien/du_lieu/20260909_WP8_SAP_MAPPING_v0.1.md` (bản đồ `M01`–`M13`)
  · `BaoCao/MinhHien/file_nop/20260909_WP8_POWER_v0.1.md` (kết quả power)

> ## ⚠️ Trạng thái: **CHƯA KHOÁ ĐƯỢC**
>
> Bản này **không phải v1.0**, và **không được dùng** làm căn cứ cho ca pilot đầu tiên cho
> tới khi các điều kiện ở §9 được đáp ứng. Ba lý do, xếp theo mức nghiêm trọng:
>
> 1. 🔴 **Một tiêu chí của G1 không đo được.** «Phân vị 90 của JS divergence ≤ 0,25» không
>    thể xác nhận ở 20 ca test–retest — không phải yếu, mà là **không tồn tại cận trên hữu
>    hạn** ở mức 95 %. Khoá một SAP chứa tiêu chí không đo được là khoá một lời hứa không
>    giữ được. Chi tiết: KQ-1 của báo cáo power.
> 2. 🟡 **Năm câu hỏi thiết kế chưa có trả lời** (Q1–Q5, §9). Các mục phụ thuộc chúng được
>    đánh dấu ⏳ ngay tại chỗ.
> 3. 🟡 **Chưa có schema workbook** từ Văn Hoàng. Đề xuất ở
>    `BaoCao/MinhHien/du_lieu/20260909_WP8_PILOT_SCHEMA_v0.1.md`, chờ xác nhận.
>
> **Điều KHÔNG phải lý do:** không phải vì phân tích chưa xong. Mười ba định nghĩa `M01`–`M13`
> đã viết đủ ở §5. Cái thiếu là **quyết định của người khác**, không phải công của tôi.

---

## 1. Phạm vi — SAP này định nghĩa gì và **không** định nghĩa gì

### 1.1. Ranh giới

`WP8_GO_NOGO_RULES_v1.0.md` §1 viết:

> *Công thức tính từng chỉ số do WP8 SAP (Minh Hiền) định nghĩa. Tài liệu này khoá ngưỡng
> và hệ quả quyết định, không khoá công thức.*

Từ đó ra hai danh sách đóng:

| SAP **có** quyền định nghĩa | SAP **không** có quyền đụng |
|---|---|
| Công thức tính từng đại lượng | Ngưỡng số của G1–G6 |
| Đơn vị phân tích và mẫu số | Hệ quả quyết định của mỗi dòng |
| Cách xử lý ca khuyết, ca biên | Thứ tự đọc sáu dòng |
| Loại khoảng tin cậy cho đại lượng **không phải tỷ lệ** | Quy tắc CI cho tỷ lệ (§1 đã khoá là Wilson 95 %) |
| Chỉ số mô tả kèm theo | Biên vùng xám 8 điểm phần trăm |

🔴 **Kiểm chứng đã chạy:** tài liệu này **không chứa một ngưỡng số mới nào**. Mọi con số
xuất hiện dưới đây hoặc là (a) trích từ go/no-go, hoặc (b) tham số kỹ thuật của một công
thức (ví dụ z = 1,95996), hoặc (c) kết quả tính từ báo cáo power.

### 1.2. Cái gì dẫn tới quyết định, cái gì chỉ để mô tả

Trong 15 chỉ số của bốn khối, chỉ **6** dẫn tới quyết định. Phân biệt hai loại là điều kiện
để không lặng lẽ chỉnh công thức của loại thứ nhất sau khi thấy dữ liệu.

| Khối | Chỉ số | Dòng G |
|---|---|---|
| **Agreement** | κ mức **mã 3 ký tự** | ✅ G3 |
| | raw agreement · κ mức chương · κ mức mã đầy đủ | mô tả |
| **Ambiguity** | tỷ lệ \|`A_sup`\| > 1 | ✅ G4 |
| | kích thước `A_sup` · entropy `q_vote` · entropy `q_sup` | mô tả |
| **Stability** | test–retest **nhãn lớp** | ✅ G1 |
| | JS divergence `q_sup` (trung vị) | ✅ G1 + G5 |
| | JS divergence `q_sup` (phân vị 90) | ✅ G1 — 🔴 **không đo được**, xem §8 |
| | Spearman `q_sup` | ✅ G5 |
| | test–retest mã chính · độ chồng lấp tập | mô tả |
| **Label quality** | tỷ lệ `INSUFFICIENT_INFORMATION` | ✅ G6 |
| | tỷ lệ `A_cond` · tỷ lệ contradicted | mô tả |

Chỉ số **dẫn tới quyết định**: công thức là một **cam kết**, đổi sau khi thấy dữ liệu phải
qua `governance/DEVIATION_LOG.csv`. Chỉ số **mô tả**: không.

---

## 2. Đơn vị phân tích — ba mẫu số khác nhau trong cùng một bảng

Đây là điều dễ nhầm nhất, và nhầm là tính sai toàn bộ. Sáu dòng G **không** đọc trên cùng
một mẫu số.

| Mẫu số | Ký hiệu | Cỡ | Dòng dùng |
|---|---|---:|---|
| Toàn bộ ca pilot | `N_ca` | 100 | G1 (bất đồng) · G4 · G6 |
| Ca **bất đồng** | `N_bd` | ~20 nếu G1 vừa đạt ngưỡng | **G3** |
| Ca **test–retest** | `N_tr` | 20 | G1 (ổn định) · G5 |

🔴 **`N_bd` là biến ngẫu nhiên, không phải hằng số.** Nó là kết quả của chính đại lượng mà
G1 đo. Hệ quả — một vòng phụ thuộc đã ghi ở KQ-6 của báo cáo power:

```
Thứ tự đọc:   G3  →  G6  →  G4  →  G5  →  G2  →  G1
               ↑                                  │
               └──── mẫu số N_bd do G1 quyết định ┘
```

Bất đồng càng ít → `N_bd` càng nhỏ → G3 càng không đọc được. Mà bất đồng ít **cũng chính
là** điều kiện kích hoạt G4. **Đúng lúc G4 sắp kích hoạt thì G3 mất khả năng đọc.**

**Cách SAP xử lý:** mọi báo cáo của G3 **bắt buộc** in kèm `N_bd` thực tế và độ rộng CI của
nó. Không được in tỷ lệ trần. Nếu `N_bd` < 30 thì bảng kết quả phải mang nhãn
`DO_TIN_CAY_THAP` — đây là **quy ước trình bày**, không phải ngưỡng quyết định mới.

---

## 3. Giả định

Sáu giả định đã dùng trong báo cáo power, giữ nguyên ở đây, cộng một giả định mới.

| Mã | Giả định | Sai khi nào |
|---|---|---|
| **A1** | Mọi tỷ lệ tính trên 100 ca, mỗi ca **một** giá trị **sau phân xử** | `A_sup` lấy là hợp của 3 bác sĩ không qua phân xử (**Q1**) |
| **A2** | 100 ca độc lập | Ca lấy theo cụm → CI thật **rộng hơn**. 🔴 Không có kịch bản nào A2 sai mà tình hình tốt lên |
| **A3** | Test–retest 20 ca, mỗi ca **một** cặp giá trị → `N_tr` = 20 | Cả 3 bác sĩ cùng gán lại → 60 quan sát lồng trong 20 ca (**Q4**) |
| **A4** | Wilson 95 %, không hiệu chỉnh liên tục, z = 1,959963984540054 | Nhóm chọn Clopper–Pearson → CI rộng hơn, kết luận không đổi chiều |
| **A5** | Mẫu số G3 là **số ca bất đồng** | Nếu ý định là 50 % của 100 ca thì §2 phải viết lại |
| **A6** | 20 ca test–retest nằm **trong** 100 ca pilot | Nằm ngoài → tổng công bác sĩ là 120 ca (**Q2**) |
| **A7** 🆕 | Sổ mã pilot có **12–15 mã** (theo WP4) | Cỡ sổ mã đổi → §5.10 (`M10`) phải tính lại; xem §5.10 |

---

## 4. Ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| `i` | chỉ số ca, `i = 1…N_ca` |
| `r` | chỉ số bác sĩ, `r = 1…R` (R = 3 theo phân công) |
| `t` | chỉ số lượt, `t ∈ {1, 2}` (chỉ với ca test–retest) |
| `C` | sổ mã pilot, `|C|` = 12–15 (A7) |
| `A_sup(i)` | tập mã supported của ca `i` **sau phân xử** |
| `A_cond(i)` | tập mã conditional của ca `i` sau phân xử |
| `q_sup(i,r,t)` | phân bố plausibility bác sĩ `r` gán cho ca `i` ở lượt `t`, tổng = 1 |
| `y(i,r)` | **mã chính** bác sĩ `r` chọn cho ca `i` |
| `τ_L(c)` | cắt mã `c` về mức `L ∈ {chương, 3 ký tự, đầy đủ}` |

---

## 5. Định nghĩa mười ba đại lượng

### 5.1. `M04` — Khoảng tin cậy Wilson 95 % *(dùng chung)*

Với `k` thành công trên `n` phép thử, `p̂ = k/n`, `z = 1,959963984540054`:

```
        p̂ + z²/(2n)          z          ⎧      p̂(1−p̂)     z²   ⎫
CI  =  ─────────────  ±  ─────────── ·  ⎨ sqrt ───────  + ──── ⎬
        1 + z²/n          1 + z²/n      ⎩         n       4n²   ⎭
```

Không hiệu chỉnh liên tục (A4). Dùng cho **mọi** đại lượng là tỷ lệ: `M01`, `M03`, `M05`,
`M09`, và — nhờ §5.6 — cả `M06` và `M11`.

Cài đặt tham chiếu đã có và đã chạy: `BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py::wilson`.

### 5.2. `M01` — Tỷ lệ ca bất đồng do lỗi guideline hoặc lỗi taxonomy *(G3)*

**Mẫu số** — tập ca bất đồng, xác định **trước phân xử**:

```
D = { i : tồn tại r ≠ r' sao cho τ_3(y(i,r)) ≠ τ_3(y(i,r')) }
N_bd = |D|
```

**Tử số** — debrief WP5 gán cho mỗi ca `i ∈ D` **đúng một** nguyên nhân
`cause(i) ∈ {guideline_error, taxonomy_error, genuine_clinical}`:

```
M01 = |{ i ∈ D : cause(i) ∈ {guideline_error, taxonomy_error} }| / N_bd
```

- ⏳ **Phụ thuộc WP5.** Nếu debrief cho phép gán **nhiều** nguyên nhân cho một ca thì công
  thức trên không dùng được. Quy tắc dự phòng, cần Văn Hoàng xác nhận: một ca tính vào tử
  số nếu **bất kỳ** nguyên nhân nào của nó thuộc hai nhóm đầu.
- Báo cáo kèm: `N_bd`, CI Wilson trên `N_bd`, và nhãn `DO_TIN_CAY_THAP` nếu `N_bd` < 30 (§2).

### 5.3. `M02` — κ ở mức mã 3 ký tự *(G3)*

**Đơn vị:** một ca × một bác sĩ → một hạng mục, là `τ_L(y(i,r))`.

**Chọn hệ số** — ⏳ phụ thuộc **Q1**:

| Thiết kế panel | Hệ số |
|---|---|
| 3 bác sĩ **cố định**, mọi ca đủ 3 phiếu | **Fleiss κ** |
| Panel **xoay vòng**, có ca thiếu phiếu | **Krippendorff α** (hàm khác biệt danh định) |

**Fleiss κ.** Với `n_ij` = số bác sĩ xếp ca `i` vào hạng mục `j`, `R` bác sĩ mỗi ca:

```
P_i  = ( Σ_j n_ij² − R ) / ( R(R−1) )
P̄    = (1/N) Σ_i P_i
p_j  = (1/(N·R)) Σ_i n_ij
P̄_e  = Σ_j p_j²
κ    = (P̄ − P̄_e) / (1 − P̄_e)
```

**Krippendorff α.** `α = 1 − D_o/D_e`, `D_o` và `D_e` tính từ ma trận trùng hợp với hàm
khác biệt danh định `δ(j,j') = 1[j ≠ j']`. Chấp nhận ca thiếu phiếu mà không phải loại bỏ.

**Ba mức bắt buộc:** `L ∈ {chương (1 ký tự), 3 ký tự, mã đầy đủ}`. **Chỉ mức 3 ký tự dẫn
tới quyết định** (G3); hai mức kia là mô tả.

**Ca `INSUFFICIENT_INFORMATION`** — ⏳ phụ thuộc **Q3**. SAP quy định **hai** phép tính,
báo cáo **cả hai**:

- **Chính (primary):** `INSUFFICIENT` là **một hạng mục riêng**. Lý do: đây là một phán
  đoán lâm sàng thật, hai bác sĩ cùng nói «không đủ thông tin» là một sự **đồng thuận**,
  không phải dữ liệu khuyết.
- **Nhạy cảm (sensitivity):** loại ca `INSUFFICIENT` khỏi mẫu số.
- 🔴 Dòng G3 đọc trên bản **chính**. Bản nhạy cảm chỉ để báo cáo. Chốt điều này **trước**
  pilot chính là mục đích của SAP; chọn bản có lợi hơn sau khi thấy số là hành vi bị §5
  nguyên tắc chung cấm.

**Ca có `|A_sup| > 1`:** κ tính trên **mã chính** `y(i,r)`, không phải trên tập. Lý do: κ là
hệ số cho nhãn danh định đơn trị; đưa tập vào κ là dùng sai công cụ. Sự đa trị của `A_sup`
được đo riêng bởi `M05` và khối Ambiguity.

**Khoảng tin cậy cho κ:** go/no-go §1 chỉ khoá CI cho **tỷ lệ**; κ không phải tỷ lệ. SAP
quy định **bootstrap phi tham số lấy mẫu lại theo CA**, 10 000 lần, CI phân vị 2,5 % –
97,5 %. 🔴 **Seed phải khoá trong tệp cấu hình trước khi chạy**, cùng lý do đã khoá γ trong
`governance/LOCKED_PARAMETERS.json`: seed chọn sau khi thấy kết quả là rò rỉ.

### 5.4. `M03` — Tỷ lệ ca `INSUFFICIENT_INFORMATION` *(G6)*

```
M03 = |{ i : ca i được PHÂN XỬ là INSUFFICIENT_INFORMATION }| / N_ca
```

**Chốt:** lấy trạng thái **sau phân xử**, không phải «một bác sĩ ghi thế» cũng không phải
«đa số ghi thế». Lý do: G6 quyết định có thêm một **tầng bài toán con** vào thiết kế hệ
thống — quyết định đó phải dựa trên phán quyết cuối cùng của quy trình, không dựa trên ý
kiến lẻ. Nhất quán với A1.

Báo cáo mô tả kèm: tỷ lệ theo **từng** bác sĩ trước phân xử, để thấy `INSUFFICIENT` có tập
trung ở một người không.

CI: Wilson (`M04`) trên `N_ca` = 100.

### 5.5. `M05` — Tỷ lệ ca có `|A_sup| > 1` *(G4)*

```
M05 = |{ i : |A_sup(i)| > 1 }| / N_ca
```

`A_sup(i)` là tập **sau phân xử** (A1) — ⏳ phụ thuộc **Q1**. Nếu nhóm chọn «hợp của 3 bác
sĩ không phân xử» thì `M05` sẽ **cao hơn có hệ thống**, và ngưỡng G4 đang khoá không còn đo
cùng một thứ.

CI: Wilson trên `N_ca` = 100.

Mô tả kèm: phân bố đầy đủ của `|A_sup(i)|`, không chỉ tỷ lệ > 1.

### 5.6. `M06` — JS divergence của `q_sup`, trung vị *(G1 và G5)*

**Với một ca test–retest.** Gọi `P = q_sup(i,r,1)`, `Q = q_sup(i,r,2)`, support là **hợp**
các mã xuất hiện ở một trong hai lượt, các toạ độ thiếu đệm 0. Với `M = (P+Q)/2`:

```
JSD(P,Q) = ½ Σ_c P(c) log₂( P(c)/M(c) )  +  ½ Σ_c Q(c) log₂( Q(c)/M(c) )
```

Quy ước `0·log 0 = 0`. **Cơ số log₂** ⇒ `JSD ∈ [0, 1]`, cùng thang với ngưỡng 0,10 và 0,25
đã khoá. (Dùng log tự nhiên sẽ cho thang [0, ln 2] và **mọi ngưỡng sai thang** — đây là lý
do cơ số phải được khoá, không để mặc định thư viện quyết.)

**Đơn vị lấy trung vị** — ⏳ phụ thuộc **Q4**:

- A3 (một bác sĩ gán lại): đơn vị là **ca**, `N_tr` = 20.
- Nếu cả ba gán lại: đơn vị là **(ca × bác sĩ)**, 60 quan sát **lồng trong** 20 ca. Khi đó
  trung vị vẫn tính được nhưng **CI phải dùng bootstrap theo cụm ca**, không phải Wilson
  trên 60 — 60 quan sát lồng không phải 60 quan sát độc lập.

**Khoảng tin cậy — cách làm thống nhất với §1 đã khoá.** Không đưa vào một loại CI mới.
Dùng đẳng thức:

> «trung vị ≤ 0,10»  ⟺  «tỷ lệ ca có `JSD > 0,10`  ≤  50 %»

Vế phải là một **tỷ lệ**, nên áp thẳng Wilson (`M04`) — đúng công cụ §1 đã khoá, và **phi
tham số**: không giả định gì về phân bố của JSD.

### 5.7. `M07` — Tương quan Spearman của `q_sup` giữa hai lượt *(G5)*

🔴 **Đây là đại lượng có vấn đề, và vấn đề đã được đo chứ không phải phỏng đoán.** Nguồn:
`BaoCao/MinhHien/du_lieu/20260909_WP8_UNIT_CHOICE_OUTPUT_v0.1.txt`.

| Đơn vị | Vấn đề đo được |
|---|---|
| Toàn bộ sổ mã | Với sổ 15 mã và 1–4 mã khác 0, tỷ lệ toạ độ **trùng hạng ở 0** là **73,3 % – 93,3 %**. Hệ số bị ties chi phối, gần như không phản ánh `q_sup` |
| Hợp hai lượt | Vector dài **2–6**. Với `k = 1` và chồng lấp 1 thì độ dài **1** — Spearman không xác định |

**Quy định của SAP:** tính **một** hệ số Spearman **gộp** trên tập tất cả bộ ba
`(ca, mã ∈ hợp hai lượt)` của toàn bộ ca test–retest, dùng hạng trung bình cho ties.
**Tuyệt đối không** tính hệ số riêng từng ca rồi lấy trung bình — với vector dài 2–6 thì
mỗi hệ số riêng gần như vô nghĩa, và trung bình của các đại lượng vô nghĩa không tạo ra
đại lượng có nghĩa.

- ⏳ **Q5 (mới):** cách gộp này trộn biến thiên **trong ca** với biến thiên **giữa ca**.
  Hệ số cao có thể chỉ phản ánh việc mọi ca đều gán điểm cao cho mã chính. Cần Bá Thành
  quyết có chấp nhận hạn chế này hay đổi sang chỉ số khác.
- CI: bootstrap lấy mẫu lại **theo ca**, 10 000 lần, CI phân vị. Seed khoá trước.

### 5.8. `M08` — Số ô HNCS «có lợi» trong 12 ô mô phỏng *(G2)*

**SAP không định nghĩa lại đại lượng này.** Nó đã được cài và đã chạy:

- `experiments/decision_report.py::_cell_decision` — quy tắc xếp một ô là
  `beneficial` / `neutral` / `complexity_only` / `harmful`.
- `experiments/decision_report.py::_paired_difference` — chênh lệch ghép cặp và MCSE.
- `SIGNIFICANCE_MCSE_MULTIPLE` và `RELATIVE_THRESHOLD` — hai rào «phân giải được» và
  «không tầm thường».

🔴 Định nghĩa lại là tạo ra **hai nguồn sự thật** cho cùng một con số. SAP chỉ **trỏ tới**.
Nghĩa vụ của tôi với G2 là rà soát (H4), không phải định nghĩa.

### 5.9. `M09` — Tỷ lệ bất đồng thực chất *(G1)*

Điều kiện **kép**:

```
M09 = |{ i : |A_sup(i)| > 1  AND  cause(i) = genuine_clinical }| / N_ca
```

- Vế thứ nhất dùng chung định nghĩa với `M05`.
- Vế thứ hai dùng chung phân loại debrief với `M01` — nên `M09` cũng ⏳ phụ thuộc WP5.
- 🔴 **Lưu ý mẫu số:** `M09` chia cho `N_ca` = 100 (là tỷ lệ **số ca**, đúng câu chữ G1
  «≥ 20 % **số ca**»), trong khi `M01` chia cho `N_bd`. Hai đại lượng dùng chung nguồn phân
  loại nhưng **khác mẫu số** — đây đúng là chỗ dễ nhầm nhất của cả bộ.

CI: Wilson trên 100.

### 5.10. `M10` — Test–retest agreement trên nhãn lớp *(G1)*

**Nhãn lớp** của một mã trong một lượt: `supported` · `conditional` · `absent`.

**Đơn vị — quyết định này là quyết định quan trọng nhất của cả SAP.** Đã đo, không phỏng đoán
(nguồn: `20260909_WP8_UNIT_CHOICE_OUTPUT_v0.1.txt`). Kịch bản: bác sĩ **đổi ý hoàn toàn** ở
lượt 2, dùng `k` mã khác hẳn lượt 1:

| Cỡ sổ mã | `k` mỗi lượt | Đơn vị = **cả sổ mã** | Đơn vị = **hợp hai lượt** |
|---:|---:|---:|---:|
| 12 | 1 | **0,833** 🔴 | 0,000 |
| 12 | 2 | 0,667 | 0,000 |
| 15 | 1 | **0,867** 🔴 | 0,000 |
| 15 | 2 | 0,733 | 0,000 |
| 15 | 3 | 0,600 | 0,000 |

🔴 **Với sổ 15 mã, một ca mà bác sĩ đổi sang một mã khác hẳn vẫn đạt 0,867 ≥ ngưỡng 0,80**
nếu đơn vị là cả sổ mã. Điểm cao đó hoàn toàn do các mã **không ai dùng** «đồng ý» với nhau
về trạng thái `absent`.

**Quy định của SAP:** đơn vị là **hợp các mã xuất hiện ở ít nhất một trong hai lượt**.

```
U(i,r) = { c : nhãn lớp của c khác 'absent' ở lượt 1 HOẶC lượt 2 }
M10    = ( Σ_{i,r} |{ c ∈ U(i,r) : lớp(c,1) = lớp(c,2) }| ) / ( Σ_{i,r} |U(i,r)| )
```

Mã chỉ xuất hiện ở **một** lượt được **giữ lại** và tính là **không khớp** — đó chính là
dạng bất ổn định mà G1 muốn bắt; loại nó ra là giấu mất tín hiệu.

**Raw agreement, không phải κ.** Lý do: ngưỡng G1 viết là «agreement ≥ 0,80», và κ trên ba
hạng mục lệch nặng sẽ cho con số không so được với 0,80. Báo cáo κ **kèm theo** như chỉ số
mô tả.

⏳ **Phụ thuộc A7.** Bảng trên tính với sổ 12–15 mã theo WP4. Nếu WP4 chốt cỡ khác, chạy lại
`20260909_WP8_unit_choice_v0.1.py` — nhưng kết luận «đơn vị phải là hợp hai lượt» **không
đổi chiều** theo cỡ sổ mã, chỉ đổi mức nghiêm trọng.

CI: Wilson trên `Σ|U(i,r)|`. ⚠️ Các mã trong cùng một ca **không độc lập** — CI này hẹp hơn
thực tế. Ghi rõ hạn chế đó khi báo cáo; bootstrap theo ca là bản kiểm chứng chéo.

### 5.11. `M11` — Phân vị 90 của JS divergence *(G1)* — 🔴 KHÔNG ĐO ĐƯỢC

**Ước lượng điểm:** phân vị 90 thực nghiệm của `{JSD(i)}`, nội suy tuyến tính giữa hai
thống kê thứ tự lân cận.

**Khoảng tin cậy: không tồn tại ở `N_tr` = 20.** Số quan sát nằm dưới phân vị 90 thật là
`K ~ Bin(N_tr, 0,9)`; khoảng `(X₍ᵣ₎, X₍ₛ₎]` phủ phân vị 90 khi `r ≤ K < s`.

| `N_tr` | Khoảng 95 % hẹp nhất |
|---:|---|
| **20** | **`(X₍₁₆₎, +∞]`** |
| 50 | `(X₍₄₀₎, X₍₄₉₎]` |
| 100 | `(X₍₈₄₎, X₍₉₆₎]` |

Ở `N_tr` = 20 **cận trên là vô cực**: độ phủ lớn nhất đạt được với cận trên hữu hạn là
`1 − 0,9²⁰ = 87,8 % < 95 %`. Do đó tiêu chí «phân vị 90 ≤ 0,25» **không bao giờ xác nhận
được**, bất kể dữ liệu. Nó chỉ có thể bị **bác bỏ**.

Cần `N_tr ≥ 85` để đạt độ mạnh 80 %. Ba lựa chọn xử lý: §6 của báo cáo power. **SAP không tự
chọn.**

### 5.12. `M12` — Quy tắc đọc số *(§1 go/no-go, hình thức hoá)*

Hàm `verdict(k, n, θ) → {đạt, không_đạt_rõ, vùng_xám}` với `θ` là ngưỡng đã khoá:

```
(lo, hi) = wilson(k, n)
nếu  k/n ≥ θ  VÀ  lo ≥ θ − 0,08   →  "đạt"
nếu  hi < θ                        →  "không đạt rõ ràng"
ngược lại                          →  "vùng xám"
```

Hai dòng **G4** và **G6** mang quy tắc CI **riêng** viết trong chính dòng đó; quy tắc riêng
**đè** quy tắc chung:

```
G4:  k/n < 0,10  VÀ  hi < 0,20   →  kích hoạt THU HẸP
G6:  k/n > 0,10  VÀ  lo > 0,05   →  kích hoạt THÊM TẦNG defer
```

🟡 **Hai cảnh báo phải in kèm mọi báo cáo dùng `M12`** — cả hai đã được kiểm bằng cách liệt
kê `k`, không suy luận:

1. **Biên 8 pp hành xử ngược nhau theo cỡ mẫu.** Ở G1 (n = 100, θ = 0,20) **không có `k`
   nào** thoả điều kiện thứ nhất mà trượt điều kiện thứ hai — biên **trơ hoàn toàn**, quy
   tắc rút gọn còn «điểm ước lượng ≥ ngưỡng». Ở G3 (n = 20, θ = 0,50) biên **siết mạnh**:
   `k = 10, 11, 12` thoả vế đầu nhưng trượt vế sau, nên thực tế phải quan sát ≥ 13/20 —
   ngưỡng hiệu dụng bị đẩy từ 50 % lên 65 %.
2. **Không ngưỡng nào tự xác nhận được chính nó.** Khi giá trị thật nằm **đúng tại** ngưỡng,
   `P(đạt) ≈ 50 %` — tính chất của ước lượng không chệch, không phải lỗi thiết kế. Phát biểu
   đúng cho báo cáo pilot: G1 xác nhận được tỷ lệ bất đồng **từ 23,1 % trở lên**, không phải
   «từ 20 % trở lên».

### 5.13. `M13` — Định nghĩa test–retest

Từ go/no-go §2, giữ nguyên: **20 ca**, gán lại sau **≥ 7 ngày**, bởi **cùng bác sĩ**, danh
sách 20 ca chọn ngẫu nhiên và **khoá trước khi pilot chạy**.

SAP bổ sung ba điểm mà go/no-go không nói:

1. **Seed chọn 20 ca phải ghi vào tệp cấu hình cùng lúc khoá danh sách.** Không có seed thì
   «chọn ngẫu nhiên» không kiểm chứng được.
2. **Bác sĩ không được thấy nhãn lượt 1 của chính mình** khi gán lượt 2. Không có điều kiện
   này thì test–retest đo trí nhớ, không đo độ ổn định.
3. ⏳ **Q2** — 20 ca lấy trong hay ngoài 100 ca pilot. Lấy **trong** thì hai lượt gán của
   cùng một ca không độc lập với mẫu G1, và cỡ mẫu hiệu dụng của G1 không còn đúng 100.

---

## 6. Đa so sánh — vì sao **không** hiệu chỉnh Bonferroni

Sáu dòng G1–G6 **không phải sáu phép kiểm độc lập**. Go/no-go §2 quy định đọc **theo thứ tự
từ trên xuống, dòng đầu tiên khớp là dòng quyết định**, và ghi rõ thứ tự đó là một phần của
quy tắc: G3 và G4 mô tả hỏng hóc ở tầng dữ liệu nên phải chặn **trước** khi đọc tới kết luận
thuận lợi ở G1.

Đây là một **cây quyết định tuần tự**, không phải một họ giả thuyết. Hiệu chỉnh Bonferroni
cho sáu dòng là sai chỗ: nó kiểm soát sai lầm loại I **theo họ** cho các phép kiểm chạy
**song song**, còn ở đây mỗi dòng chỉ được đọc khi các dòng trên nó không khớp.

**Nhưng cây không thuần tuý tuần tự.** Go/no-go ghi rõ **G6 không chặn G1** — «hai quyết
định cộng dồn được». Cấu trúc thật:

```
G3 khớp  →  SỬA PROTOCOL, dừng, không đọc tiếp
G3 không khớp
   ├─ G6 khớp  →  THÊM TẦNG defer   (ghi nhận, KHÔNG dừng)
   └─ tiếp tục
        G4 khớp  →  THU HẸP, dừng
        G4 không khớp
             G5 khớp  →  HẠ q_sup   (A_sup vẫn dùng nếu G1 đạt)
             ...
                  G2 khớp  →  GO với Flat dual-risk
                  G1 khớp  →  GO
```

**Quy định của SAP:** báo cáo pilot phải in **mọi** dòng G1–G6 kèm điểm ước lượng và CI,
kể cả các dòng nằm sau dòng đã khớp và do đó không dẫn tới quyết định. Lý do: nguyên tắc 5
cấm chọn lọc chỉ báo cáo kết quả thuận lợi. Dòng nào không dẫn tới quyết định thì ghi rõ
«đã đọc, không dẫn tới quyết định vì dòng X khớp trước» — chứ không bỏ trống.

---

## 7. Chỉ số mô tả

Báo cáo đầy đủ, không dẫn tới quyết định nào.

| Khối | Chỉ số | Ghi chú |
|---|---|---|
| Agreement | raw agreement mã chính | ba mức `L` |
| | κ mức **chương** và mức **mã đầy đủ** | cùng công thức `M02`, khác `τ_L` |
| Ambiguity | phân bố đầy đủ của `\|A_sup(i)\|` | không chỉ tỷ lệ > 1 |
| | entropy Shannon của `q_vote(i)` và `q_sup(i)`, cơ số 2 | cùng cơ số với JSD để so được |
| Stability | test–retest **mã chính** (raw agreement) | khác `M10` — đơn vị là ca, không phải mã |
| | độ chồng lấp tập: Jaccard `\|A₁ ∩ A₂\| / \|A₁ ∪ A₂\|` | |
| Label quality | tỷ lệ ca có `A_cond ≠ ∅` | |
| | tỷ lệ ca có mã contradicted | |

---

## 8. Điều SAP này **không** khoá được, và vì sao

| # | Điều | Vì sao chưa khoá |
|---|---|---|
| 1 | 🔴 Tiêu chí phân vị 90 của G1 | `M11` **không đo được** ở `N_tr` = 20. Cần quyết định của Bá Thành theo §6 báo cáo power. Khoá SAP chứa tiêu chí không đo được là khoá một lời hứa không giữ được |
| 2 | Chọn Fleiss κ hay Krippendorff α (`M02`) | ⏳ Q1 |
| 3 | Nguồn 20 ca test–retest (`M13`) | ⏳ Q2 |
| 4 | Bản chính hay bản nhạy cảm của `M02` là bản dẫn tới quyết định | ⏳ Q3 — SAP đã **đề xuất** bản chính, chờ xác nhận |
| 5 | Đơn vị của `M06` (ca hay ca × bác sĩ) | ⏳ Q4 |
| 6 | Cách gộp Spearman (`M07`) | ⏳ Q5 |
| 7 | Seed bootstrap và seed chọn 20 ca | Phải khoá vào tệp cấu hình cùng lúc với SAP v1.0 |
| 8 | Schema workbook | Chờ Văn Hoàng xác nhận đề xuất |

**Điều kiện để nâng lên v1.0:** mục 1–6 có trả lời · mục 7 có tệp cấu hình · mục 8 có xác
nhận. Không cần thêm phân tích nào từ phía tôi.

### 8.1. Vì sao tôi **chưa** ký dòng «Statistics» của go/no-go

Bảng chữ ký §5 của `WP8_GO_NOGO_RULES_v1.0.md` có dòng *Statistics — Minh Hiền — (chờ)*, nội
dung xác nhận là **«ngưỡng khớp WP8 SAP và phần power»**.

🔴 **Tôi không ký được, vì lời xác nhận đó hiện không đúng.** `M11` cho thấy một ngưỡng của
G1 không đo được ở cỡ mẫu đã định. Ký là chứng nhận một điều đã biết là sai.

Đây **không** phải phản đối bộ quy tắc. Năm trong sáu dòng đọc được tốt khi giá trị thật
cách ngưỡng một khoảng, và tài liệu go/no-go đã làm đúng việc quan trọng nhất: khoá trước
khi có dữ liệu. Vấn đề nằm ở đúng **một vế của một dòng**, và nó có ba đường xử lý.

Tôi sẽ ký ngay khi mục 1 của §8 có quyết định.

---

## 9. Năm câu hỏi mở

| Mã | Câu hỏi | Hỏi ai | Chặn gì |
|---|---|---|---|
| **Q1** | Panel 3 bác sĩ **cố định** hay xoay vòng? | Bá Thành · Văn Hoàng | `M02` (Fleiss vs Krippendorff) · `M05` · A1 |
| **Q2** | 20 ca test–retest **trong** hay ngoài 100 ca? | Bá Thành | `M13` · cỡ mẫu hiệu dụng của G1 |
| **Q3** | `INSUFFICIENT_INFORMATION` vào mẫu số κ không? | Bá Thành · Văn Hoàng | `M02` — bản nào là bản dẫn tới quyết định |
| **Q4** | Test–retest: **một** bác sĩ hay **cả ba** gán lại? | Bá Thành · Văn Hoàng | `M06` (đơn vị và loại CI) · mọi con số power |
| **Q5** 🆕 | Spearman gộp trộn biến thiên trong ca và giữa ca — chấp nhận hạn chế này, hay đổi chỉ số? | Bá Thành | `M07` |

---

## 10. Việc tiếp theo

1. Gửi bản này + Q1–Q5 cho Bá Thành; gửi schema đề xuất cho Văn Hoàng.
2. Có Q1–Q5 và quyết định `M11` → nâng lên **v1.0**, khoá seed, ký dòng Statistics.
3. **H3 không bị chặn hoàn toàn.** `M01`, `M03`, `M04`, `M05`, `M09`, `M10`, `M12` đã đủ
   chặt để cài `experiments/analyze_pilot.py` ngay. Chỗ phụ thuộc Q1–Q5 (`M02`, `M06`,
   `M07`) viết dưới dạng **tham số cấu hình**, không hardcode — để khi có trả lời thì đổi
   cấu hình chứ không sửa mã. Sửa mã sau khi thấy dữ liệu là dạng rò rỉ mà H3 sinh ra để
   tránh.

---

## Phụ lục — tái lập các con số trong tài liệu này

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_power_v0.1.py
```

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260909_WP8_unit_choice_v0.1.py
```

Cả hai đều là liệt kê vét cạn, không Monte Carlo, không seed — tái lập tuyệt đối.
