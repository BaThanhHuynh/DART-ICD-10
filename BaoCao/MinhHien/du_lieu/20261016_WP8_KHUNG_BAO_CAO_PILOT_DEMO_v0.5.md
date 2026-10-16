# Báo cáo pilot WP8 — [ngày]

> 🔴 **DU LIEU GIA - khong mang y nghia thuc nghiem**

> **Khung sinh tự động** bởi `experiments/analyze_pilot.py --report-md`, theo sáu mục của
> mục 10.3 hướng dẫn 31/07. Mọi con số lấy thẳng từ các tệp đầu vào dưới đây — **không
> chép tay, không sửa tay**. Chỗ `[…]` là phần nhóm tự viết; script không bịa phần đó.

| Nguồn | Giá trị |
|---|---|
| Thư mục dữ liệu | `BaoCao/MinhHien/du_lieu/pilot_gia_v0.4` |
| Loại dữ liệu | giả (có tệp `DU_LIEU_GIA.txt`) |
| SHA-256 `annotations.csv` | `357bd92d99464706a98eb5a2fca40dddc49b5a3ad34c554c409fca9873df0e97` |
| SHA-256 `plausibility.csv` | `4c1722af8116e0efb9b184b60ca3706f07240b88615d6a3b77b88455a6f0e2e3` |
| SHA-256 `adjudication.csv` | `73ffd42bc9fe5d75f4acddd71322f22d78373c5b24de91bfd6b578a6d2a34d1b` |
| SHA-256 `debrief.csv` | `f64d9584425d33b957b5d7e263168bf36df7d1c7fa9170ad33817450f51b9feb` |
| Cấu hình | SAP 1.0 · `_status` = OFFICIAL |
| Bảng đọc G2 | `results/confirmatory/decision_table.csv` |

## 1. Nguồn ca, sổ mã và người gán nhãn

| Mục | Giá trị |
|---|---|
| Số ca `N_ca` | 100 |
| Bác sĩ ở vòng 1 | D01, D02, D03 |
| Bác sĩ chính (test–retest) | D01 |
| Danh sách test–retest (M13) | ⚠️ **chưa đối chiếu** — chạy lại với `--retest-list` |
| Bước phân xử | có |
| Cỡ sổ mã trong cấu hình | 15 (A7 — chờ sổ mã WP4 v1.0) |
| Cờ `OUT_OF_CODEBOOK` (VH-5) | bật · mẫu số `in_codebook` · 2 ca ngoài sổ mã |

- Nguồn ca: […hồ sơ dữ liệu WP6, tiêu chí chọn ca, thời gian thu…]
- Sổ mã: […phiên bản sổ mã WP4 đã khoá, ngày khoá, danh sách mã…]
- Người gán nhãn: […chuyên khoa, số năm kinh nghiệm, đào tạo 20 ca WP5 — không ghi danh tính…]

## 2. Flowchart số ca qua từng bước

```
100 ca vào vòng 1 (3 bác sĩ)
 ├─ INSUFFICIENT sau phân xử ............... 1
 ├─ ngoài sổ mã (cờ VH-5) .................. 2
 ├─ |A_sup| = 0 / 1 / 2 / 3 ............... 1 / 45 / 40 / 12
 ├─ bất đồng mức 3 ký tự (N_bd) ............ 62  → đã debrief 62
 └─ test–retest: kế hoạch 20 → gán lại 20 (ca × bác sĩ) → vào mẫu JSD 18
```

## 3. Bảng agreement và stability

| Chỉ số | Giá trị | CI 95 % | Vai trò |
|---|---|---|---|
| κ mức chương | 0.4181 | — | mô tả |
| κ mức mã 3 ký tự | 0.4585 | [0.369, 0.544] bootstrap | **G3** |
| κ mức mã đầy đủ | 0.4642 | — | mô tả |
| κ 3 ký tự — bản nhạy cảm (excluded) | 0.4454 | — | mô tả |
| Agreement nhãn lớp (`M10`) | 51/55 = 0.927 | [0.827, 0.971] Wilson · [0.786, 1.000] bootstrap | **G1** |
| JSD trung vị | 0.0477 | xem G1c, G5a | **G1 · G5** |
| JSD trung bình | 0.1072 | — | mô tả |
| JSD phân vị 90 | 0.1877 | không có cận trên hữu hạn ở `N_tr` = 20 | mô tả (DEV-010) |
| Spearman gộp `q_sup` | 0.3958 | [0.052, 0.727] bootstrap | **G5** |

Phiếu vòng 1 **không có mã chính** mà không `INSUFFICIENT`: 3 — nằm ngoài κ.
Hợp lệ theo VH-6 phương án (a) (Văn Hoàng, 21/09): tập supported của phiếu rỗng thì mã chính
để rỗng. Con số này phải báo cáo, vì κ tính trên mẫu hẹp hơn đúng bằng chừng ấy phiếu.

**Chỉ số mô tả SAP §7** — không đọc với ngưỡng nào:

| Chỉ số | Chương | Mã 3 ký tự | Mã đầy đủ |
|---|---|---|---|
| Raw agreement mã chính (P_o của κ, vòng 1) | 0.6970 | 0.5253 | 0.4983 |
| Test–retest mã chính | 18/19 = 0.947 | 18/19 = 0.947 | 18/19 = 0.947 |

Jaccard tập mã supported giữa hai lượt, trung bình trên 18 cặp: **0.9444** (1 cặp không xác định vì cả hai lượt đều không có mã supported).

## 4. Phân bố `A_sup`, `A_cond`, `q_sup` và insufficient

| \|`A_sup`\| | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| số ca | 1 | 45 | 40 | 12 |

| \|`A_cond`\| | 1 |
|---|---|
| số ca | 100 |

Ca có mã contradicted sau phân xử: 0/100.

Entropy (log₂) của `q_sup`, vòng 1, 289 phiếu có mã supported: nhỏ nhất 0.000 · trung vị 0.881 · lớn nhất 1.971.

`INSUFFICIENT` theo từng bác sĩ, vòng 1, **trước** phân xử (SAP §5.4):

| Bác sĩ | Tỷ lệ | CI 95 % |
|---|---|---|
| D01 | 1/100 = 0.010 | [0.002, 0.054] |
| D02 | 1/100 = 0.010 | [0.002, 0.054] |
| D03 | 1/100 = 0.010 | [0.002, 0.054] |

Entropy (log₂) của `q_vote`, vòng 1, mã chính mức đầy đủ, 99 ca: nhỏ nhất 0.000 · trung vị 0.918 · trung bình 0.735 · lớn nhất 1.585.
`q_vote(i)(c) = |{r : y(i,r) = c}| / R_i` trên phiếu vòng 1, định nghĩa duyệt ở biên bản v1.5
QĐ8: `INSUFFICIENT` (và `OUT_OF_CODEBOOK` khi cờ VH-5 bật) là một nhãn; phiếu không có mã chính
(VH-6) không tính vào `R_i`. Chỉ số mô tả (SAP §7), không đọc với ngưỡng nào.
1 ca không có phiếu vòng 1 nào có nhãn — không có `q_vote`, đếm riêng, không tính là 0.

## 5. Phân tích các ca bất đồng điển hình

`N_bd` = 62. Nguyên nhân debrief trên 62 ca đã debrief:

| Nguyên nhân | Số ca |
|---|---|
| `guideline_error` | 20 |
| `substantive_clinical_disagreement` | 21 |
| `taxonomy_error` | 21 |

[…3–5 ca điển hình: mã chính từng bác sĩ, nguyên nhân debrief, điều cần sửa ở protocol
hay sổ mã. **Không** chép cột `notes` — schema cấm đưa vào phân tích và vào commit…]

## 6. Quyết định go/no-go

Đọc theo thứ tự **G3 → G6 → G4 → G5 → G2 → G1** (go/no-go §2, SAP §6). Mọi dòng đều in,
kể cả dòng nằm sau dòng đã khớp.

| Dòng | Vế | Đại lượng | Ước lượng | CI 95 % | Cách tính CI | Ngưỡng | Đọc | Quy tắc đọc |
|---|---|---|---|---|---|---|---|---|
| G3 | G3a | Ca bất đồng do lỗi guideline hoặc taxonomy (trên `N_bd`) | 41/62 = 0.661 | [0.537, 0.767] | Wilson | >= 0.50 | khớp | M12 (§1 go/no-go) |
| G3 | G3b | κ mức mã 3 ký tự (Fleiss) | 0.4585 | [0.369, 0.544] | bootstrap theo ca | < 0.35 | không khớp | chỉ theo CI 95 % (DEV-014, §1.1) |
| G6 | G6 | Ca `INSUFFICIENT_INFORMATION` sau phân xử | 1/98 = 0.010 | [0.002, 0.056] | Wilson | > 0.10 và cận dưới > 0.05 | không khớp | quy tắc riêng G6 |
| G4 | G4 | Ca có \|`A_sup`\| > 1 | 52/98 = 0.531 | [0.433, 0.626] | Wilson | < 0.10 và cận trên < 0.20 | không khớp | quy tắc riêng G4 |
| G5 | G5a | Tỷ lệ ca có JSD > 0,25 (⟺ trung vị > 0,25) | 1/18 = 0.056 | [0.010, 0.258] | Wilson | > 0.50 cua ty le | không khớp | chỉ theo CI 95 % (DEV-014, §1.1) |
| G5 | G5b | Spearman gộp của `q_sup` giữa hai lượt | 0.3958 | [0.052, 0.727] | bootstrap theo ca | < 0.50 | **vùng xám** | chỉ theo CI 95 % (DEV-014, §1.1) |
| G2 | G2 | Ô HNCS có lợi trong simulation xác nhận | 2/12 | không áp dụng | đếm trên cả lưới đã định trước, mỗi ô đã có MCSE | < 2/12 hoặc 0 ô mismatch | không khớp | đọc từ simulation |
| G1 | G1a | Bất đồng thực chất (trên `N_ca`) | 13/98 = 0.133 | [0.079, 0.214] | Wilson | >= 0.20 | **vùng xám** | M12 (§1 go/no-go) |
| G1 | G1b | Test–retest agreement trên nhãn lớp | 51/55 = 0.927 | [0.827, 0.971] | Wilson; kiểm chéo bootstrap theo ca [0.786, 1.000] | >= 0.80 | khớp | M12 (§1 go/no-go) |
| G1 | G1c | Tỷ lệ ca có JSD > 0,10 (⟺ trung vị ≤ 0,10) | 4/18 = 0.222 | [0.090, 0.452] | Wilson | <= 0.50 cua ty le | khớp | chỉ theo CI 95 % (DEV-014, §1.1) |
| G1 | G1d | Phân vị 90 của JSD | 0.1877 | không có cận trên hữu hạn | thống kê thứ tự; tỷ lệ JSD > 0,25: 1/18 = 0.056 | - | mô tả | chỉ mô tả (DEV-010) |

**Đường đọc**

| Dòng | Trạng thái | Vai trò |
|---|---|---|
| G3 | khớp | **quyết định: SỬA PROTOCOL** |
| G6 | không khớp | đã đọc, không dẫn tới quyết định vì dòng G3 khớp trước |
| G4 | không khớp | đã đọc, không dẫn tới quyết định vì dòng G3 khớp trước |
| G5 | **chưa xác định** | đã đọc, không dẫn tới quyết định vì dòng G3 khớp trước |
| G2 | không khớp | đã đọc, không dẫn tới quyết định vì dòng G3 khớp trước |
| G1 | **chưa xác định** | đã đọc, không dẫn tới quyết định vì dòng G3 khớp trước |

**Kết quả đọc tự động:** SỬA PROTOCOL (dòng G3)

Bốn vế **G3b, G5a, G5b, G1c** đọc **chỉ theo khoảng tin cậy 95 %** (go/no-go §1.1,
DEV-014 ngày 16/09): khớp khi **cả** khoảng nằm phía khớp, không khớp rõ ràng khi **cả**
khoảng nằm phía kia, còn lại là vùng xám. **Không** áp biên 8 điểm của §1 cho bốn vế này.

⚠️ **Vùng xám:** G5b, G1a. Xử theo go/no-go §4 — thu thêm ca cho tới khi CI đủ
hẹp, hoặc quyết theo hướng thận trọng hơn. Không bao giờ bằng cách nới ngưỡng.

⚠️ **Hai cảnh báo M12** (SAP §5.12): biên 8 điểm phần trăm trơ ở G1 (n = 100) nhưng siết mạnh
ở G3 khi `N_bd` nhỏ; và không ngưỡng nào tự xác nhận được chính nó — khi giá trị thật nằm
đúng tại ngưỡng, P(đạt) ≈ 50 %.

**Cách xử G5b đã chốt trước khi có dữ liệu** (biên bản v1.5 QĐ5, KQ-11 đường b): giữ 20 ca
test–retest, và G5b (Spearman `q_sup` trên `N_tr` = 20) được chấp nhận trước là sẽ rơi vùng
xám. Khi đó quyết theo hướng thận trọng hơn: giữ `q_sup` làm **phân tích phụ** cho tới khi có
bằng chứng ổn định; không thu thêm ca test–retest. Lý do: power v1.0 KQ-11 — ở `N_tr` = 20,
G5b chỉ quyết được khi ρ thật dưới khoảng 0,17 hoặc trên khoảng 0,83.

→ **Lượt này G5b ở vùng xám** (0.3958, CI 95 % [0.052, 0.727]): áp đúng
cách xử trên. Đây là quyết định đã khoá, không phải lựa chọn sau khi xem số.

**Quyết định của trưởng nhóm** (go/no-go §4 — script không ký thay):

- Quyết định: […]
- Dòng vùng xám hoặc chưa xác định, và cách xử (thu thêm ca / theo hướng thận trọng hơn): […]

| Vai trò | Người | Ngày | Chữ ký |
|---|---|---|---|
| Trưởng nhóm | Bá Thành | | |
| Statistics | Minh Hiền | | |
| Data + Annotation QC | Văn Hoàng | | |
