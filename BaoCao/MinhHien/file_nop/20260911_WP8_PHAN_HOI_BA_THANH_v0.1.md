# WP8 — Phản hồi nhận xét ngày 11/09 (Minh Hiền → Bá Thành)

- **Ngày:** 2026-09-11
- **Người soạn:** Minh Hiền (Statistics)
- **Trả lời:** tám việc anh nêu trong nhận xét ngày 11/09, theo đúng thứ tự anh đưa ra
- **Phạm vi:** chỉ phần việc của tôi. Tôi **không** sửa gì trong `governance/`, trong thư mục
  của Trí Tâm hay Văn Hoàng. Trong tệp của anh, chỉ **một dòng** thay đổi: dòng chữ ký của
  tôi (§1 bên dưới).

## Tóm tắt

| # | Việc | Trạng thái | Cần anh |
|---|---|---|---|
| 1 | Xác nhận các chỗ anh sửa trong tệp của tôi | ✅ đã đọc lại và ký | — |
| 2 | Nối `select_retest_cases` vào lệnh chạy thật | ✅ `experiments/select_retest.py` | chốt **mã ẩn danh bác sĩ chính** trước khi vòng 1 kết thúc |
| 3 | `analyze_pilot.py` tự kiểm ràng buộc schema | ✅ trước đây **chưa kiểm ràng buộc nào**; giờ dữ liệu vi phạm thì dừng | — |
| 4 | Chuẩn bị VH-5 | ✅ cài sẵn cả hai nhánh (đang tắt) · có bản nháp deviation | chốt **mẫu số** (§4.3) |
| 5 | Hai bản sao ngưỡng | ✅ đã sửa phần tối thiểu · có đề xuất tệp ngưỡng | duyệt đề xuất (§5.2) |
| 6 | Chạy lại 8 ô F4 sau lưới 200 seed | ⏳ lưới chưa có trong repo | — |
| 7 | Khung báo cáo pilot theo mục 10.3 | ✅ sinh tự động, in đủ G1–G6 kèm CI | chốt **quy tắc đọc CI cho 4 vế** (§7.3) |
| 8 | Lời commit khi merge | ✅ đã ghi nhận | — |

---

## 1. Xác nhận các chỗ anh sửa trong tệp của tôi

| Tệp | Chỗ anh sửa | Kết quả đọc lại |
|---|---|---|
| SAP v1.0 §5.13 | `M13` bước 4: ≥ 14 ngày, có ghi DEV-011 | ✅ đúng |
| SAP v1.0 §8.1 | ghi chú «Đã xử lý 2026-09-11» | ✅ đúng |
| Schema v0.2 §2.1 | `K = 14`, đã chốt | ✅ đúng — nhưng còn sót hai chỗ chưa cập nhật (câu dẫn «tạm giữ», dòng ở bảng §8). Tôi không sửa v0.2 mà ghi vào **v0.3** |

**Đã ký:** thêm một dòng vào SAP v1.0 §9, ngày 2026-09-11. Ở dòng chữ ký của tôi trong
`WP8_GO_NOGO_RULES_v1.0.md` §5, tôi nối thêm phần «xác nhận lại» vào sau câu cũ. Câu cũ giữ
nguyên để còn lịch sử. `git diff --numstat` cho tệp đó: `1 1`.

**Soát toàn văn:** không còn chỗ nào ghi «≥ 7 ngày» ngoài ba bản lịch sử (SAP v0.1, schema v0.1,
SAP_MAPPING v0.1). Ba bản đó giữ nguyên vì là lịch sử.

---

## 2. Lệnh sinh danh sách 20 ca sau vòng 1

```bash
.venv/Scripts/python.exe experiments/select_retest.py --data <thư mục vòng 1> --output <danh_sach.json>
```

| Chốt chặn | Vì sao |
|---|---|
| Seed, số ca và bác sĩ chính **chỉ đọc từ cấu hình**, không nhận từ dòng lệnh | Nếu nhận bác sĩ chính từ dòng lệnh, ai đó có thể thử lần lượt `D01`, `D02`, `D03` rồi giữ danh sách vừa ý |
| Từ chối chạy khi `retest_primary_annotator` còn `null` | Hiện đang là `null` — **cần anh cùng Văn Hoàng chốt** |
| **Không ghi đè** danh sách đã có | Sinh lại nhiều lần là mở đường cho việc chọn |
| Chạy `validate` trên dữ liệu vòng 1 trước khi chọn | Danh sách sinh ra từ dữ liệu hỏng thì cũng hỏng |
| Ghi SHA-256 của hai tệp đầu vào **và** của chính danh sách | Ai cũng chạy lại được và so được `cases_sha256` |
| Nếu có dưới 20 ca hợp lệ thì ghi vào trường `finding` | SAP `M13` điều kiện 2: đây là phát hiện, không phải lỗi |

**Chạy thử trên dữ liệu giả** (`du_lieu/pilot_gia_v0.2/`, cấu hình demo chỉ khác ở
`retest_primary_annotator = D01`): 20/20 ca, 98 ca hợp lệ, `cases_sha256 = 42c7e863…`. Chạy lại
thì bị từ chối ghi đè; chạy với cấu hình chính thức thì bị từ chối vì bác sĩ chính chưa chốt.

**Đề xuất quy ước:** bác sĩ chính mang mã ẩn danh `D01` (schema v0.3 §6).

---

## 3. `analyze_pilot.py` tự kiểm ràng buộc schema

**Anh hỏi đã có chưa — câu trả lời là chưa có ràng buộc nào được kiểm.** Script chỉ *giả định*
dữ liệu đúng schema. Giờ `validate` chạy trước mọi phép tính, liệt kê **mọi** vi phạm trong một
lượt, thoát với mã 1 và không tính gì.

Ba ràng buộc anh yêu cầu: vòng 2 cách vòng 1 ≥ 14 ngày · mã `conditional` và `contradicted`
có 0 điểm · tổng điểm các mã `supported` bằng 100. Ngoài ba ràng buộc đó, tôi cài thêm phần
schema v0.1–v0.2 đã ghi là «phải kiểm được bằng script»: khoá duy nhất ở cả hai bảng; `class`
đúng tập giá trị cho phép; `points` là số nguyên 0..100; phiếu `INSUFFICIENT` không có mã
`supported`; bảng `adjudication` bắt buộc có. Danh sách đủ ở schema v0.3 §2.

**Bằng chứng là cần làm việc này:** dữ liệu giả v0.1 (nộp 09/09) giờ **bị dừng với 21 vi phạm**:

- 20 vi phạm là cặp retest cách nhau 10 ngày — hợp lệ theo luật cũ, không hợp lệ theo DEV-011.
- **1 vi phạm có sẵn từ 09/09:** mã `ZZ1.2` vừa `supported` vừa `conditional` trong cùng một
  phiếu. `M10` đã âm thầm lấy dòng sau đè lên dòng trước. Lỗi nằm trong bộ sinh dữ liệu giả của
  tôi, và đã được sửa.

**Trong lúc làm, tôi tìm thêm được ba chỗ bỏ qua lặng lẽ khác, đều trong mã của tôi:**

| Chỗ | Trước đây | Giờ |
|---|---|---|
| Thiếu `adjudication.csv` | lặng lẽ chuyển sang nhánh «đa số» → `M03`, `M05`, `M09` đổi mà không ai quyết | **dừng** (schema v0.2 §4) |
| Nhánh không phân xử | ca không có mã `supported` rơi khỏi `N_ca` → `M05`, `M09` bị **đẩy lên** | giữ đủ mọi ca vòng 1 |
| Phiếu không có mã chính mà không phải `INSUFFICIENT` | rơi khỏi κ mà không ai biết | **đếm và in ra**; chưa dừng vì quy tắc đang mâu thuẫn (VH-6, schema v0.3 §4) |

**Test:** thêm 50 test mới. Tôi cố ý cài **8 lỗi** vào code để thử (ví dụ nới 14 thành 13 ngày;
cho mã `contradicted` được có điểm; để G6 chặn đường đọc) — test bắt được cả 8.

**Chưa kiểm:** mã có thuộc sổ mã hay không (sổ mã WP4 chưa khoá) và quy tắc `primary_code`
(VH-6).

---

## 4. VH-5 — chuẩn bị sẵn

### 4.1. Hai nhánh đã cài, đang tắt

`configs/pilot_analysis.json`: `out_of_codebook_flag: false` · `out_of_codebook_denominator: null`.
Khi Văn Hoàng chốt, **chỉ đổi cấu hình**, không sửa mã.

| | Cờ tắt (hiện tại) | Cờ bật |
|---|---|---|
| `M03` (G6) | như SAP v1.0 | ca ngoài sổ mã **không bao giờ** tính là `INSUFFICIENT` |
| `M02` (κ) | như SAP v1.0 | `OUT_OF_CODEBOOK` là hạng mục riêng ở bản chính, bị loại ở bản nhạy cảm — theo đúng quy tắc Q3 |
| Mẫu số `M03`, `M05`, `M09` | `N_ca` | theo `out_of_codebook_denominator`. Còn `null` thì script **từ chối chạy** |
| Cột dữ liệu | không được có | bắt buộc có |

Nếu nhóm chọn phương án kia trong đề xuất của Văn Hoàng — loại ca ngoài sổ mã ngay ở bước chọn
ca — thì cờ để tắt, và không cần deviation nào.

### 4.2. Bản nháp dòng deviation — dùng khi bật cờ

> **Đính chính 15/09/2026:** bản ngày 11/09 ghi **DEV-012**. Ngày 12/09, Trí Tâm đã dùng DEV-012
> cho lỗi phụ thuộc hash seed. Mã của dòng dưới vì vậy đổi thành **DEV-013** (đã kiểm trên mọi
> nhánh ngày 15/09). Đây là lần thứ hai tôi vấp đúng chỗ này: dù đã ghi «kiểm lại sổ trước khi
> dán», một mã soạn sẵn vẫn có thể bị người khác dùng trước khi được dán. Chi tiết:
> `20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` §6.

Mã trống tiếp theo tại thời điểm đính chính (15/09) là **DEV-013**. **Anh kiểm lại sổ trước khi
dán.**

```csv
DEV-013,<ngày>,WP8,analysis,"VH-5: OUT_OF_CODEBOOK flag added to the pilot protocol (configs/pilot_analysis.json out_of_codebook_flag=true). A case adjudicated out of the codebook never counts as INSUFFICIENT_INFORMATION in M03; in M02 an OUT_OF_CODEBOOK vote is its own category in the main analysis and is excluded in the sensitivity variant, as for INSUFFICIENT under Q3; the denominator of every N_ca-based quantity (M03/G6, M05/G4, M09/G1) is <all_cases|in_codebook>","Lumping out-of-codebook cases into INSUFFICIENT moves P(G6 fires) from 1.1% to 66.6% when 5% of cases are genuinely insufficient and 7% are out of the codebook (BaoCao/MinhHien/du_lieu/20260911_WP8_VH5_MAU_SO_OUTPUT_v0.1.txt): G6 would fire on codebook scope, not on missing information","SAP v1.0 M03 changes and M02 gains a category; the chosen denominator moves P(G6), P(G4) and P(G1a) as tabulated in the same output. Both branches installed and tested before any pilot data (tests/test_analyze_pilot.py::OutOfCodebookTests); switching is a config change",pending,<ngày>
```

### 4.3. Câu hỏi: mẫu số

Số liệu tính chính xác bằng liệt kê trong `du_lieu/20260911_WP8_VH5_MAU_SO_OUTPUT_v0.1.txt`
(script cùng tên đuôi `.py`). Kịch bản: 7 % số ca nằm ngoài sổ mã.

| Dòng | Tình huống | Không có cờ | Có cờ, `all_cases` | Có cờ, `in_codebook` |
|---|---|---:|---:|---:|
| **G6** P(kích hoạt) | 5 % ca thiếu thông tin thật | **66,6 %** | 1,1 % | 3,1 % |
| | 8 % ca thiếu thông tin thật | 90,1 % | 17,6 % | 28,9 % |
| **G4** P(THU HẸP) | 10 % ca có \|`A_sup`\| > 1 trong số ca thuộc sổ mã | 54,6 % | 54,6 % | 52,4 % |
| **G1a** P(đạt) | 20 % bất đồng thực chất trong số ca thuộc sổ mã | 39,9 % | 39,9 % | 50,0 % |
| | 23 % bất đồng thực chất trong số ca thuộc sổ mã | 67,1 % | 67,1 % | 75,8 % |

Đọc bảng:

1. **Có cờ hay không mới là quyết định lớn** (66,6 % → khoảng 1–3 %). Chọn mẫu số chỉ là yếu tố
   bậc hai đối với G6.
2. **Mẫu số lại đáng kể đối với G1.** Để ca ngoài sổ mã trong `N_ca` là pha loãng tỷ lệ bất
   đồng: ở mức 20 % thật, P(đạt) là 39,9 % so với 50,0 %. G4 gần như không đổi.
3. **Hai lựa chọn đều hợp lệ**, và mỗi lựa chọn trả lời một câu hỏi khác nhau. Mẫu số nên là
   **quần thể mà quyết định nói tới**. Nếu benchmark WP9 loại ca ngoài sổ mã thì dùng
   `in_codebook`; nếu benchmark giữ lại những ca đó thì dùng `all_cases`.
4. **Dùng cùng một mẫu số cho cả `M03`, `M05`, `M09`.** Trộn hai loại mẫu số thì G6 và G1 sẽ
   nói về hai quần thể khác nhau. Mã đang cài theo đúng nguyên tắc này, và có test giữ nó.

Tôi không chọn thay anh.

---

## 5. Hai bản sao ngưỡng

### 5.1. Đã sửa phần tối thiểu

- Chú thích của `THRESHOLDS["G1_js_p90"]`: giờ ghi rõ «**DEV-010: không còn là điều kiện G1 —
  chỉ mô tả**». Tên khoá giữ nguyên để không làm hỏng chỗ khác đang gọi.
- Vế G1d **luôn** in ở dạng mô tả, và **không** đi vào đường đọc quyết định.
- Cấu hình ghi `js_p90_role` khác `descriptive` thì script **dừng** — tránh trường hợp ai đó
  bật lại vế đã gỡ mà không có deviation.

### 5.2. Đề xuất: một tệp ngưỡng máy đọc được, là nguồn duy nhất

DEV-010 cho thấy rủi ro này có thật: dòng G1 trong tài liệu đã đổi, còn trong mã thì không có
gì báo hiệu. Tôi đề xuất:

| Mục | Đề xuất |
|---|---|
| Vị trí | `governance/WP8_THRESHOLDS.json` — **anh sở hữu**, có mã băm trong `MANIFEST.csv` |
| Ai đọc | `analyze_pilot.py` đọc tệp này; thiếu tệp hoặc tệp sai định dạng thì **dừng**. Hằng `THRESHOLDS` bị xoá |
| Chống lệch | Một test kiểm rằng mỗi giá trị trong JSON **xuất hiện đúng** ở dòng tương ứng của bảng §2 tài liệu go/no-go. Tài liệu và JSON lệch nhau là test đỏ |
| Luật sửa | Sửa JSON, sửa tài liệu, và ghi dòng deviation **trong cùng một commit** |
| Tôi không làm | Tạo tệp này. `governance/` là vùng của anh |

Bản nháp nội dung, lấy từ go/no-go v1.0 **sau** DEV-010 và DEV-011:

```json
{
  "source": "BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md",
  "locked_on": "2026-09-05",
  "amended_by": ["DEV-010", "DEV-011"],
  "reading_rule": {"ci": "wilson_95_no_continuity_correction", "grey_margin": 0.08},
  "reading_order": ["G3", "G6", "G4", "G5", "G2", "G1"],
  "rows": {
    "G3": {"guideline_taxonomy_share_at_least": 0.50, "kappa_3char_below": 0.35},
    "G6": {"insufficient_above": 0.10, "insufficient_ci_lower_above": 0.05},
    "G4": {"multi_support_below": 0.10, "multi_support_ci_upper_below": 0.20},
    "G5": {"js_median_above": 0.25, "spearman_below": 0.50},
    "G2": {"hncs_beneficial_cells_below": 2, "of_cells": 12, "mismatch_group": ["q_mismatch"]},
    "G1": {"substantive_disagreement_at_least": 0.20, "class_label_retest_at_least": 0.80,
           "js_median_at_most": 0.10}
  },
  "descriptive_only": {"js_p90_cut": 0.25, "since": "DEV-010"},
  "protocol": {"retest_min_days": 14, "since": "DEV-011"}
}
```

`retest_min_days` hiện nằm trong cấu hình của tôi. Nếu anh duyệt đề xuất này thì nên chuyển nó
sang tệp ngưỡng, vì nó cũng là số đã khoá qua deviation.

---

## 6. Chạy lại 8 ô F4 — chờ Trí Tâm

Kiểm ngày 11/09: `results/` mới chỉ có `wp3b_smoke_20260910`, chưa có lưới 200 seed. Khi Trí Tâm
nộp, tôi sẽ chạy **cả** checklist, không riêng 8 ô gốc. Ngày 11/09 checklist đã thêm hai ô:
MCSE ở `n_paired` nhỏ, và comparator CP không được vào G2.

---

## 7. Khung báo cáo pilot

### 7.1. Cách dùng

```bash
.venv/Scripts/python.exe experiments/analyze_pilot.py --data <thư mục pilot> --report-md <tệp.md>
```

Lệnh sinh đủ **sáu mục của mục 10.3**: nguồn ca, sổ mã và người gán nhãn · flowchart số ca ·
bảng agreement và stability · phân bố `A_sup`, `A_cond`, `q_sup`, insufficient · ca bất đồng điển
hình · quyết định go/no-go có chữ ký.

- **Mọi con số lấy thẳng từ dữ liệu.** SHA-256 của bốn tệp đầu vào được in ở đầu báo cáo. Phần
  văn bản nhóm phải tự viết để dạng `[…]` — script không bịa phần đó.
- **Mục 6 in đủ sáu dòng — mười vế** — mỗi vế có ước lượng, CI 95 %, cách tính CI, ngưỡng, kết
  quả đọc và quy tắc đọc. Chỗ nào không có CI thì ghi lý do: G2 là số ô đếm trên cả lưới đã định
  trước; phân vị 90 ở `N_tr` = 20 không có cận trên hữu hạn.
- **Đường đọc theo SAP §6:** dòng nằm sau dòng đã khớp ghi «đã đọc, không dẫn tới quyết định vì
  dòng X khớp trước». G6 và G5 được ghi nhận và cộng dồn. Gặp vùng xám thì đường đọc tự động
  dừng lại, và **trưởng nhóm quyết theo §4** — script không ký thay.
- Bản chạy thử trên dữ liệu giả: `du_lieu/20260911_WP8_KHUNG_BAO_CAO_PILOT_DEMO_v0.1.md`, có
  dòng cảnh báo «DỮ LIỆU GIẢ» ở đầu tệp.

### 7.2. Những thứ SAP v1.0 yêu cầu mà script trước đây chưa làm, giờ đã làm

| SAP | Trước | Giờ |
|---|---|---|
| §5.3 CI bootstrap cho κ (10 000 lần, seed 20260909) | chỉ in «CI cần bootstrap» | ✅ |
| §5.7 CI bootstrap cho Spearman | không có | ✅ |
| §5.10 bootstrap theo ca để kiểm chéo `M10` | không có | ✅ |
| §5.11 ước lượng điểm của phân vị 90 | chỉ có tỷ lệ đuôi | ✅ |
| §5.3 κ bản nhạy cảm | có trong cấu hình nhưng **không chạy** | ✅ |
| §5.12 hai cảnh báo M12 «phải in kèm» | không in | ✅ |
| §5.8 G2 | chỉ trỏ tới tệp khác | ✅ đọc từ bảng xác nhận: 2/12, không khớp |

### 7.3. Câu hỏi: quy tắc đọc CI cho bốn vế — cần chốt trước pilot

§1 go/no-go chỉ viết quy tắc cho điều kiện **«vượt ngưỡng»** trên **tỷ lệ**. Bốn vế dưới đây
không thuộc dạng đó:

| Vế | Đại lượng | Vì sao §1 không áp thẳng được |
|---|---|---|
| G3b | κ 3 ký tự < 0,35 | κ không phải tỷ lệ |
| G5b | Spearman < 0,50 | không phải tỷ lệ |
| G1c | tỷ lệ JSD > 0,10 **≤** 50 % | tỷ lệ, nhưng điều kiện chiều «dưới ngưỡng» |
| G5a | tỷ lệ JSD > 0,25 **>** 50 % | tỷ lệ, dấu bất đẳng thức chặt |

Hiện script đọc bốn vế này **theo điểm ước lượng**, đúng câu chữ của từng dòng, và gắn nhãn
⚠️ ở cả bảng lẫn đường đọc. Nhưng đọc theo điểm là giấu mất độ bất định. Trên dữ liệu giả:
CI của κ là [0,310; 0,468] — **chứa** 0,35; CI của Spearman là [0,242; 0,908] — **chứa** 0,50.
Với Spearman, độ rộng đó ở `N_tr` ≈ 20 gợi ý G5b có thể gặp vấn đề cùng loại KQ-1. Đây mới là
một lần rút trên dữ liệu giả, chưa phải kết luận. Nếu anh cần, tôi sẽ tính power cho `M07`.

Ba cách anh có thể chọn:

- **(A) Đối xứng §1:** «khớp» khi điểm ước lượng khớp **và** cận CI ở phía không khớp không
  vượt ngưỡng quá 8 điểm (giống §1); «không khớp rõ» khi cả CI nằm phía không khớp; còn lại là
  vùng xám.
- **(B) Chỉ theo CI:** khớp khi **cả** CI nằm phía khớp; không khớp rõ khi cả CI nằm phía kia;
  còn lại là vùng xám. Không dùng biên 8 điểm — biên này vốn thiết kế cho tỷ lệ ở n = 100.
- **(C) Giữ như hiện nay:** đọc theo điểm ước lượng, CI chỉ in kèm để tham khảo.

Theo SAP §1, việc này là «quy tắc CI» — thuộc go/no-go, tức là của anh, nên tôi không chọn thay.
Chốt sau khi có dữ liệu thì chính là dạng rò rỉ mà cả bộ quy tắc được lập ra để tránh.

---

## 8. Lời commit khi merge

Đã ghi nhận. Lần merge sau tôi dùng `git merge --no-edit` hoặc `-m "..."`, và xem `git log -1`
trước khi push. Commit `b54b046` đã lên `main` qua PR #4 nên để nguyên.

---

## Cách kiểm chứng

```bash
.venv/Scripts/python.exe -m unittest discover -s tests
```
→ `Ran 180 tests … OK` (130 test cũ + 50 test mới).

```bash
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.1
```
→ `DUNG PHAN TICH … 21 vi pham schema`, mã thoát 1.

```bash
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.2
```
→ `Schema: hop le`, in đủ G3 → G1.

```bash
.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260911_WP8_vh5_mau_so_v0.1.py
```
→ dòng g = 0,05, o = 0,07 cho 66,6 % và 1,1 % — **khớp** với bảng power
`20260909_WP8_POWER_OUTPUT_v0.1.txt` mục [3] (p = 0,12 và p = 0,05).

## Việc cần anh chốt — gom lại

| # | Việc | Hạn |
|---|---|---|
| 1 | Mã ẩn danh của bác sĩ chính (cùng Văn Hoàng) | **trước khi vòng 1 kết thúc** |
| 2 | VH-5: mẫu số `all_cases` / `in_codebook` (cờ thì cùng Văn Hoàng) | trước khi thử guideline với bác sĩ |
| 3 | Quy tắc đọc CI cho G3b, G5a, G5b, G1c — (A) / (B) / (C) | **trước pilot** |
| 4 | Đề xuất tệp ngưỡng máy đọc được | khi anh tiện |

Câu cho Văn Hoàng, gửi riêng: **VH-6** — ca chỉ có mã `conditional` thì `primary_code` ghi gì
(schema v0.3 §4).
