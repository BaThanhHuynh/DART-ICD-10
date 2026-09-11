# H4 — Rà soát thống kê WP3-bổ sung của Trí Tâm (v0.1)

- **Ngày:** 2026-09-11
- **Người rà:** Minh Hiền (Statistics) — nhiệm vụ H4, `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.5
- **Đối tượng:** `BaoCao/TriTam/file_nop/20260910_WP3B_BASELINE_REPORT_v0.1.md` ·
  `20260910_WP3B_BASELINE_SPEC_v0.1.md` · khối `results/wp3b_smoke_20260910/` · DEV-008 · DEV-009
- **Nối tiếp:** `20260909_WP8_H4_CHECKLIST_v0.1.md` (rà khối of-record — bản đối chiếu)

> **Phạm vi.** Chỉ **rà soát thống kê**. Không sửa mã, dữ liệu hay báo cáo của Trí Tâm; không
> ghi hay duyệt gì trong `governance/`. Chữ «chấp nhận» dưới đây là **khuyến nghị gửi Bá
> Thành**, không phải phê duyệt — DEV-008 và DEV-009 vẫn `pending` cho tới khi anh ấy duyệt.
>
> Trí Tâm đã tự đánh dấu khối smoke là `exploratory` và **không** dùng nó cho quyết định. Báo
> cáo này không trích con số nào từ khối smoke — lý do ở §3.

---

## 1. Tóm tắt

| Mục | Kết luận |
|---|---|
| **Checklist F4 trên khối smoke** | Cấu trúc **đạt**. Số seed **không đạt, và đúng là phải thế** — smoke `n_paired = 2`, được dán nhãn `exploratory` **tự động** |
| **DEV-008** — định nghĩa grid score, ánh xạ target, mức rủi ro MC | Khuyến nghị **chấp nhận có điều kiện**. Cả ba định nghĩa nhất quán về mặt thống kê. Điều kiện: báo cáo xác nhận phải áp **quy tắc đọc so sánh** ở §4.3 |
| **DEV-009** — sửa F-02 | **Đã kiểm, hoạt động đúng.** `decision_report.py` từ chối `all_runs.csv`, không sinh tệp nào |
| **G2** | **Baseline mới không làm dịch G2.** `PAIRINGS` giữ nguyên; `_cell_decision` vẫn chỉ đọc `hncs` so với `flat` |
| **F-01** | **Vẫn còn** với mã mới: 2/336 dòng lệch ở chữ số thập phân thứ 6 của `baseline_mean`. `decision_table.csv` vẫn tái lập tuyệt đối |

---

## 2. Checklist F4 trên khối smoke `results/wp3b_smoke_20260910/`

| # | Ô kiểm | Kết quả | Bằng chứng |
|---|---|---|---|
| **1** | Mọi hiệu ứng có MCSE | ✅ có — ⚠️ nhưng không đọc được, xem §3 | 1512/1512 dòng có `mcse` |
| **2** | So sánh thật sự ghép cặp | ✅ | Báo cáo Tâm: 12 ô × 2 seed × 19 phương pháp, «full streams, no duplicates»; dữ liệu sinh đúng một lần mỗi split |
| **3** | Họ tập đi qua `build_family_sequence` | ✅ | Họ `lac` mới đăng ký tại `dart_icd_v2/families.py:105`. Các chế độ CP là **quy tắc hiệu chỉnh**, không phải họ tập — dùng chung họ, khác calibrator (đó chính là nội dung DEV-008) |
| **4** | γ đọc từ `LOCKED_PARAMETERS.json` | ✅ | `experiments/prepare_wp3b.py:26` đọc `selected_gamma`; không chạy lại chọn γ |
| **5** | Không verdict/percentile nào từ quá ít seed | ❌ **đúng thiết kế** | **1512/1512 dòng `n_paired = 2`** — nhưng **1512/1512 dòng `analysis_status = exploratory`** |
| **6** | Chênh lệch đúng bằng 0 không bị xếp `worse` | ➖ chưa áp dụng | `compare_baselines.py` **không sinh verdict**. Nó dùng lại `decision_report._paired_difference` — tốt, một nguồn sự thật |
| **7** | Raw run-level được lưu | ✅ | 12/12 `simulation_v2_runs.csv`, có hash trong `comparison_metadata.json` |
| **8** | Ngưỡng resolvability | ➖ chưa áp dụng | Không có verdict nên không có ngưỡng. `decision_report.py` vẫn `2.0 × MCSE` |

**Điểm đáng khen ở ô 5:** nhãn `exploratory` không phải dán tay. `compare_baselines.py:44` gán
tự động mọi khi `(expected_repetitions, seed_offset) ≠ (200, 0)`. Đây là **rào cấu trúc**, không
dựa vào việc ai đó nhớ ghi chú — đúng loại bảo vệ mà bẫy F-02 cho thấy là cần.

---

## 3. Vì sao không được đọc MCSE của khối smoke

Cột `mcse` có đủ 1512 giá trị. Có số **không** có nghĩa là đọc được.

Với `n_paired = 2`, MCSE ước lượng từ phương sai của **hai** hiệu — **1 bậc tự do**. Tỷ số
«chênh lệch / MCSE» khi đó theo phân phối Student t với df = 1 (Cauchy), không phải chuẩn:

| | df = 1 (smoke) | df = 199 (xác nhận) |
|---|---:|---:|
| Độ tin cậy thực của quy tắc «\|chênh\| < 2 × MCSE» | **≈ 70,5 %** | ≈ 95 % |
| Ngưỡng t cho 95 % hai phía | **12,706** | ≈ 1,97 |

Nói cách khác, nếu ai đó áp quy tắc resolvability `2.0 × MCSE` của `decision_report.py` lên khối
smoke thì mỗi kết luận «phân giải được» chỉ có **~70 %** độ tin cậy, không phải 95 % như người
đọc ngầm hiểu.

Thêm: smoke dùng `n_cal = n_test = 30`, trong khi cấu hình xác nhận là 150 / 300. Đó là **một chế
độ mẫu khác**, không chỉ ít seed hơn.

**Kết luận:** khối smoke chứng minh **mã chạy đúng**, không chứng minh gì về hiệu năng. Trí Tâm
đã nói đúng điều này trong báo cáo; §3 chỉ thêm con số cho lý do.

---

## 4. Rà DEV-008 — ba định nghĩa Trí Tâm nhờ rà

Trí Tâm hỏi cụ thể: *chấp nhận định nghĩa grid score, mapping target và MC risk level trước
khi cho lưới bổ sung trở thành xác nhận.*

### 4.1. Từng định nghĩa

| Định nghĩa | Đánh giá |
|---|---|
| **Grid score** — chỉ số đầu tiên nhãn vào tập trên lưới 101 điểm; không đọc nhãn/`q` của ca test | ✅ **Chấp nhận.** CP hợp lệ với **mọi** hàm score cố định trước khi hiệu chỉnh và không nhìn nhãn test. Lưu ý: rời rạc hoá sinh **ties** → CP vẫn hợp lệ nhưng **bảo thủ hơn** (tập có thể to hơn cần thiết). Hệ quả: so sánh hiệu quả có thể **thiệt cho** các comparator CP — phải ghi ra |
| **`set_min_cp`** — thống kê thứ tự hạng `⌈(n+1)(1−α)⌉`; hạng vượt `n` thì trả toàn bộ nhãn | ✅ **Chấp nhận.** Đúng lượng tử CP chuẩn có hiệu chỉnh mẫu hữu hạn; nhánh hạng > n xử lý đúng |
| **Ánh xạ target** — `A_sup` → tập ứng viên của `partial_max_cp`; `set_min_cp` nhắm «giao khác rỗng với supported» | ✅ **Chấp nhận như một bản thích nghi.** Ngữ nghĩa khác bài gốc (tập ứng viên partial-label ≠ `A_sup`), và Tâm đã ghi rõ điều đó |
| **Mức rủi ro MC** — `η = δ` khi m = 1; `η = δ/2` khi m > 1; m ∈ {1, 10} định trước | ✅ **Chấp nhận, và nó đẹp hơn vẻ ngoài.** Nếu nhãn được lấy mẫu `Y ~ q_sup(x)` thì `P(Y ∈ C(X)) = E[Σ_{y∈C} q_sup(y)]` — **đúng bằng khối lượng plausibility được phủ**. Cận `1 − 2η` của MC-CP với `η = δ/2` cho **kỳ vọng khối lượng bỏ sót ≤ δ** — chính là thành phần rủi ro thứ hai của dual CRC |

### 4.2. Điểm then chốt — mỗi comparator CP chỉ khớp **một** thành phần rủi ro

Giá trị của thiết kế WP3 (bẫy **B2**) là: mọi họ tập qua **cùng một** bộ CRC dual-risk, nên
chênh lệch ghép cặp đo **đúng tác động của họ tập**. Các comparator CP phá điều đó ở hai chỗ
cùng lúc — **khác calibrator** và **khác mục tiêu rủi ro**:

| Comparator | Kiểm soát cái gì | Khớp thành phần nào của dual CRC |
|---|---|---|
| `lac_dual` | dual CRC (α **và** δ), cùng calibrator | ✅ **cả hai** — so sánh ghép cặp đúng nghĩa |
| `set_min_cp` | giao khác rỗng với supported ≥ 1 − α | chỉ **α** |
| `partial_max_cp` | chứa **toàn bộ** `A_sup` ≥ 1 − α | **không khớp thành phần nào** — chặt hơn giao |
| MC-CP m = 1 / m = 10 | kỳ vọng khối lượng bỏ sót ≤ δ | chỉ **δ** |

Hệ quả thực tế: một comparator chỉ phải thoả **một** ràng buộc thì **tự nhiên** cho tập nhỏ hơn
một phương pháp phải thoả **cả hai**. Tập nhỏ hơn đó **không phải** lợi thế của họ tập — đó là
vì nó đang giải một bài toán dễ hơn.

### 4.3. Quy tắc đọc so sánh — điều kiện của khuyến nghị

Đề xuất để Bá Thành chốt, **trước** khi chạy lưới 200 seed:

| Loại so sánh | Đọc như thế nào |
|---|---|
| `lac_dual` ↔ `flat` / `hncs` / `crsvp_r3` | **Tác động của họ tập** — đọc được như WP3 |
| CP ↔ CP cùng mục tiêu | Tác động của cách hiệu chỉnh — đọc được, ghi rõ mục tiêu |
| CP ↔ bất kỳ phương pháp dual-CRC nào | **Không phải tác động của họ tập.** Chỉ báo cáo **cạnh nhau**, luôn in kèm rủi ro thực tế của **cả hai** thành phần (`intersection_coverage`, `missed_expert_mass`). Không viết «X tốt hơn / tệ hơn HNCS» về kích thước tập |
| Bất kỳ comparator CP nào ↔ `_cell_decision` / G2 | **Không đưa vào.** G2 giữ nguyên định nghĩa trên `hncs` vs `flat` |

Quy tắc này **không** thay đổi mã hay kết quả nào của Trí Tâm — nó chỉ quy định cách **đọc**.

---

## 5. G2 — baseline mới không làm dịch nó

Báo cáo H4 v0.1 (09/09) và go/no-go §3 cùng lo: thêm baseline mà mất một trong hai ô `q_mismatch`
thì G2 kích hoạt. **Về cơ chế, điều đó không xảy ra được với mã hiện tại:**

- `PAIRINGS` trong `experiments/decision_report.py` **giữ nguyên** 4 cặp cũ sau thay đổi của Tâm.
- `_cell_decision` chỉ được gọi cho cặp `("hncs", "flat")` (`decision_report.py:331–335`).
- Tâm có test chứng minh **thêm/bớt/đổi thứ tự phương pháp không đổi dữ liệu hay kết quả** của
  các phương pháp còn lại.

Nên: rủi ro G2 sát ranh (**2/12**) **vẫn còn** — nhưng nó nằm ở chính so sánh `hncs` vs `flat`
khi chạy đủ 200 seed, **không** ở việc thêm baseline. Chỉ khi nhóm quyết định **đổi `PAIRINGS`**
thì G2 mới có thể dịch.

---

## 6. F-01 và F-02

| # | Trạng thái | Bằng chứng |
|---|---|---|
| **F-02** | ✅ **Đã sửa** (DEV-009, chờ duyệt) | `decision_report.py --runs results/combined/all_runs.csv` → `ValueError: F-02: all_runs.csv is not a decision input.` · **0 tệp** được sinh ra |
| **F-01** | ⚠️ **Vẫn còn** | Tái lập bằng mã mới vào scratchpad: `decision_table.csv` khớp tuyệt đối (`24045bef…`); `paired_comparisons.csv` vẫn lệch **đúng 2/336 dòng**, cùng hai dòng như 09/09 |

Ghi chú: script kiểm của Tâm báo `original comparison rounding differences (existing F-01): []`.
Hai phép kiểm dùng quy tắc so khác nhau — của tôi so byte sau chuẩn hoá LF. Các cột dẫn tới quyết
định (`mean_difference`, `mcse`, `verdict`) khớp ở cả hai. F-01 vẫn chỉ là chuyện tái lập byte,
không phải chuyện kết luận.

---

## 7. Khi có lưới 200 seed — phải kiểm lại

1. Chạy lại **cả 8 ô** F4 trên khối xác nhận mới.
2. Ô 5: **mọi** dòng `n_paired = 200`, và nhãn `exploratory` phải **tự tắt** (quy tắc tại
   `compare_baselines.py:44`).
3. Ô 6: nếu `compare_baselines.py` được thêm cột verdict, phải **dùng lại**
   `decision_report._verdict` để thừa hưởng bản vá DEV-005 — không viết hàm phân loại mới. Bảng
   of-record có **109/336 dòng (32,4 %)** chênh lệch đúng bằng 0; khối mới nhiều khả năng cũng thế.
4. Kiểm bảng kết quả có áp quy tắc §4.3 không.

---

## 8. Điều tôi không làm

- Không sửa mã, cấu hình, dữ liệu hay báo cáo của Trí Tâm.
- Không ghi hay duyệt DEV-008 / DEV-009 trong `governance/DEVIATION_LOG.csv`.
- Không trích con số hiệu năng nào từ khối smoke.
- Không chạy lưới 200 seed — đó là bước của Trí Tâm sau khi DEV-008 được duyệt.
