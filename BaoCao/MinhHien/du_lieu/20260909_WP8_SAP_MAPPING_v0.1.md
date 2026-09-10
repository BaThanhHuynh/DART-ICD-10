# WP8 — Bản đồ «ngưỡng đã khoá → đại lượng cần công thức» (v0.1)

- **Ngày lập:** 2026-09-09
- **Người lập:** Minh Hiền (Statistics)
- **Trạng thái:** ⚠️ **bản làm việc, chưa phải bản nộp.** Đây là đặc tả đầu vào cho H1
  (`WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md`), không phải bản thân SAP.
- **Nguồn:** `BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md` §1–§2 (khoá 2026-09-05)
- **Nhiệm vụ:** việc 2 của Tuần 1, kế hoạch H1.

---

## 0. Vì sao có tài liệu này

Bảng go/no-go đã khoá **ngưỡng và hệ quả quyết định**, và §1 dòng cuối nói rõ:

> *Công thức tính từng chỉ số do WP8 SAP (Minh Hiền) định nghĩa. Tài liệu này khoá ngưỡng
> và hệ quả quyết định, không khoá công thức.*

Nghĩa là sáu dòng G1–G6 đang tham chiếu tới một loạt đại lượng **chưa ai định nghĩa chính
xác**. Tài liệu này liệt kê đúng danh sách đó, đóng lại, để SAP không viết thiếu và cũng
không viết thừa.

🔴 **Luật tự áp cho tài liệu này:** không đặt thêm ngưỡng số mới. Ngưỡng là của Bá Thành và
đã khoá. Ở đây chỉ ghi «cần một công thức cho X».

---

## 1. Bảng đối chiếu — 6 dòng G, 14 đại lượng

Đọc theo **thứ tự go/no-go** (G3 → G6 → G4 → G5 → G2 → G1), không theo thứ tự số.

| Dòng | Đại lượng SAP phải định nghĩa | Mã | Điều chưa rõ, phải chốt trước khi viết công thức |
|---|---|---|---|
| **G3** | Tỷ lệ ca bất đồng do **lỗi guideline** hoặc **lỗi taxonomy** (hai nhóm cộng lại) | `M01` | Mẫu số là *ca bất đồng* hay *toàn bộ ca*? Phân loại nguyên nhân đến từ debrief WP5 (Văn Hoàng) — SAP phụ thuộc đầu ra đó |
| | κ ở **mức mã 3 ký tự** | `M02` | ① κ nào: Cohen (2 người) hay Fleiss/Krippendorff (panel) → **Q1** · ② ca có \|`A_sup`\| > 1 thì quy về một mã kiểu gì để tính κ · ③ ca `INSUFFICIENT_INFORMATION` có vào mẫu số không → **Q3** |
| **G6** | Tỷ lệ ca `INSUFFICIENT_INFORMATION` | `M03` | Ca tính là INSUFFICIENT khi **một** bác sĩ ghi thế, hay khi **đa số** ghi thế, hay sau phân xử? |
| | Khoảng tin cậy **Wilson 95 %** cho một tỷ lệ | `M04` | Dùng chung cho mọi dòng có ngưỡng tỷ lệ. Chốt: Wilson không hiệu chỉnh liên tục (mặc định) hay có |
| **G4** | Tỷ lệ ca có \|`A_sup`\| > 1 | `M05` | `A_sup` **sau phân xử** hay **hợp của 3 bác sĩ**? Hai cách cho tỷ lệ rất khác nhau |
| **G5** | **JS divergence** của `q_sup` giữa hai lượt test–retest — **trung vị** | `M06` | ① cơ số log (log₂ cho JS ∈ [0,1]) · ② hai lượt có support khác nhau thì hợp support rồi đệm 0 · ③ đơn vị lấy trung vị: mỗi *ca* hay mỗi *(ca × bác sĩ)* |
| | Tương quan **Spearman** của `q_sup` giữa hai lượt | `M07` | ① tính trên vector plausibility toàn bộ sổ mã hay chỉ mã có mặt · ② gộp qua ca bằng cách nào (trung bình các hệ số, hay một hệ số trên dữ liệu gộp) |
| **G2** | Số ô HNCS «có lợi» trong 12 ô mô phỏng | `M08` | **Không cần công thức mới.** Đã cài trong `experiments/decision_report.py::_cell_decision`. SAP phải **trỏ tới đó**, tuyệt đối không định nghĩa lại — định nghĩa lại là tạo ra hai nguồn sự thật |
| **G1** | Tỷ lệ **bất đồng thực chất** | `M09` | Điều kiện **kép**: \|`A_sup`\| > 1 **và** debrief xếp vào «bất đồng lâm sàng thực chất». Phụ thuộc `M05` và đầu ra WP5 |
| | Test–retest agreement trên **nhãn lớp** (supported / conditional) | `M10` | ① đơn vị là *mã* hay *ca* · ② raw agreement hay κ · ③ mã chỉ xuất hiện ở một trong hai lượt xử ra sao |
| | JS divergence `q_sup` — **trung vị** (ngưỡng khác G5) | `M06` | dùng lại `M06`, khác ngưỡng |
| | JS divergence `q_sup` — **phân vị 90** | `M11` | 🔴 **Đây là chỗ đáng lo nhất.** Phân vị 90 trên 20 ca test–retest đọc trên rất ít quan sát. Là câu hỏi power, chuyển sang H2 |
| **§1** | Quy tắc «đạt» / «không đạt rõ ràng» / «vùng xám» theo CI | `M12` | Đã khoá trong go/no-go §1, SAP chỉ cần **hình thức hoá** thành hàm nhận (điểm ước lượng, CI, ngưỡng) → nhãn |
| **§2** | Định nghĩa *test–retest* | `M13` | Go/no-go đã cho: 20 ca, gán lại sau ≥ 7 ngày, cùng bác sĩ, danh sách khoá trước pilot. Còn thiếu: 20 ca lấy **trong** 100 ca hay ngoài → **Q2** |
| **§2** | Định nghĩa *bất đồng thực chất* | `M09` | trùng `M09` |

**Đếm lại:** 13 đại lượng cần công thức (`M01`–`M07`, `M09`–`M13`, cộng `M04` dùng chung),
1 đại lượng chỉ cần trỏ tới mã đã có (`M08`).

---

## 2. Cái gì thuộc SAP nhưng **không** dẫn tới quyết định

§3.5 của bản phân công yêu cầu SAP có đủ bốn khối. Nhưng chỉ một phần trong đó có ngưỡng
go/no-go. Phần còn lại là **mô tả**, phải báo cáo nhưng không tự nó lật quyết định nào.

| Khối | Chỉ số | Có ngưỡng go/no-go? |
|---|---|---|
| Agreement | raw agreement | ❌ mô tả |
| | Cohen κ / Fleiss κ / Krippendorff α — **mức 3 ký tự** | ✅ G3 |
| | — **mức chương (1 ký tự)** | ❌ mô tả |
| | — **mức mã đầy đủ** | ❌ mô tả |
| Ambiguity | tỷ lệ \|`A_sup`\| > 1 | ✅ G4 |
| | kích thước `A_sup` | ❌ mô tả |
| | entropy của `q_vote`, `q_sup` | ❌ mô tả |
| Stability | test–retest mã chính | ❌ mô tả |
| | test–retest **nhãn lớp** | ✅ G1 |
| | độ chồng lấp tập | ❌ mô tả |
| | JS divergence `q_sup` | ✅ G1 + G5 |
| | Spearman `q_sup` | ✅ G5 |
| Label quality | tỷ lệ `A_cond` | ❌ mô tả |
| | tỷ lệ `INSUFFICIENT_INFORMATION` | ✅ G6 |
| | tỷ lệ contradicted | ❌ mô tả |

**Vì sao phải tách hai loại.** Chỉ số có ngưỡng thì cách tính là một cam kết — đổi sau khi
thấy dữ liệu là làm hỏng giá trị chứng minh, phải qua deviation log. Chỉ số mô tả thì
không. Trộn hai loại vào một danh sách phẳng là mời gọi việc lặng lẽ chỉnh công thức của
loại thứ nhất.

---

## 3. Ghi chú về đa so sánh — phải viết vào SAP

Sáu dòng G1–G6 **không** phải sáu phép kiểm độc lập. Go/no-go §2 nói rõ: đọc theo thứ tự
từ trên xuống, **dòng đầu tiên khớp là dòng quyết định**, và thứ tự đó là một phần của quy
tắc (G3, G4 mô tả hỏng hóc ở tầng dữ liệu nên phải chặn trước khi đọc tới kết luận thuận
lợi ở G1).

Đây là một **cây quyết định tuần tự**, không phải một họ giả thuyết. SAP phải nói rõ điều
này, nếu không sẽ có người đòi hiệu chỉnh Bonferroni cho 6 dòng — sai chỗ, và làm mọi
ngưỡng chặt lại vô cớ.

Ngoại lệ đã ghi sẵn trong go/no-go: **G6 không chặn G1** («hai quyết định cộng dồn được»).
Vậy cây không thuần tuý tuần tự. SAP phải vẽ ra đúng: dòng nào chặn, dòng nào cộng dồn.

---

## 4. Ba câu hỏi đang chặn — cần trả lời trước khi viết khối Agreement

| Mã | Câu hỏi | Hỏi ai | Vì sao chặn |
|---|---|---|---|
| **Q1** | Panel pilot là **3 bác sĩ cố định** cho cả 100 ca, hay **xoay vòng**? | Bá Thành (chốt) · Văn Hoàng (khả thi) | Cố định → Fleiss κ. Xoay vòng (dữ liệu khuyết) → Krippendorff α. Hai công thức, hai giá trị, mà ngưỡng G3 chỉ có **một** con số. Chọn sai là ngưỡng đo sai thứ |
| **Q2** | 20 ca test–retest lấy **trong** 100 ca pilot hay **ngoài**? | Bá Thành | Lấy trong thì cỡ mẫu hiệu dụng của G1 không còn là 100, và hai lượt gán của cùng một ca không độc lập với nhau. Ảnh hưởng trực tiếp H2 |
| **Q3** | Ca `INSUFFICIENT_INFORMATION` có vào **mẫu số** khi tính κ không? | Bá Thành · Văn Hoàng | Hai cách đều hợp lý, cho κ khác nhau đáng kể. Ngưỡng G3 là κ < 0,35 — chọn cách nào quyết định dòng G3 có kích hoạt hay không |

🔴 Cả ba đều là **quyết định khoa học**, không phải chi tiết cài đặt. Tôi không tự chọn.
Nếu đến hạn chưa có trả lời, đường xử lý là ghi giả định vào mục 4 của báo cáo tuần kèm
điều kiện làm nó sai, rồi viết SAP theo giả định đó và đánh dấu rõ chỗ phải sửa lại.

---

## 5. Việc tiếp theo

1. Gửi Q1–Q3 cho Bá Thành và Văn Hoàng *(Tuần 1)*.
2. `M11` (phân vị 90 của JS divergence) chuyển thẳng sang H2 — nghi ngờ không đủ quan sát
   ở 20 ca. Tính trước, vì nếu đúng thì đây là kết quả âm phải báo **trước** khi pilot chạy,
   không phải sau *(Tuần 2)*.
3. Có Q1–Q3 rồi thì viết `M01`–`M13` thành SAP *(Tuần 3)*.
