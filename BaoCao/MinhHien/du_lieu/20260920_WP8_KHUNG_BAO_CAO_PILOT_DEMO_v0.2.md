# Báo cáo pilot WP8 — [ngày]

> 🔴 **DU LIEU GIA - khong mang y nghia thuc nghiem**

> **Khung sinh tự động** bởi `experiments/analyze_pilot.py --report-md`, theo sáu mục của
> mục 10.3 hướng dẫn 31/07. Mọi con số lấy thẳng từ các tệp đầu vào dưới đây — **không
> chép tay, không sửa tay**. Chỗ `[…]` là phần nhóm tự viết; script không bịa phần đó.

| Nguồn | Giá trị |
|---|---|
| Thư mục dữ liệu | `BaoCao/MinhHien/du_lieu/pilot_gia_v0.2` |
| SHA-256 `annotations.csv` | `90c36ed8c4299b7b2e85c63256d9f5e4892016762d0234c14b0491ab954cfab5` |
| SHA-256 `plausibility.csv` | `a96561b696c36fafa0537cf41ac97e7558f94f410076df03d6f90488e2126b85` |
| SHA-256 `adjudication.csv` | `ba3d3b4c8ca4aa77bff2f505782f7574718379375d6e94d9883a91aab78a9455` |
| SHA-256 `debrief.csv` | `10004c97037e01e6a2525a581b795fa604b417caeecf528bdde32cac2b106787` |
| Cấu hình | SAP 1.0 · `_status` = OFFICIAL |
| Bảng đọc G2 | `results/confirmatory/decision_table.csv` |

## 1. Nguồn ca, sổ mã và người gán nhãn

| Mục | Giá trị |
|---|---|
| Số ca `N_ca` | 100 |
| Bác sĩ ở vòng 1 | D01, D02, D03 |
| Bác sĩ chính (test–retest) | *chưa chốt trong cấu hình* |
| Bước phân xử | có |
| Cỡ sổ mã trong cấu hình | 15 (A7 — chờ sổ mã WP4 v1.0) |
| Cờ `OUT_OF_CODEBOOK` (VH-5) | tắt — chưa chốt |

- Nguồn ca: […hồ sơ dữ liệu WP6, tiêu chí chọn ca, thời gian thu…]
- Sổ mã: […phiên bản sổ mã WP4 đã khoá, ngày khoá, danh sách mã…]
- Người gán nhãn: […chuyên khoa, số năm kinh nghiệm, đào tạo 20 ca WP5 — không ghi danh tính…]

## 2. Flowchart số ca qua từng bước

```
100 ca vào vòng 1 (3 bác sĩ)
 ├─ INSUFFICIENT sau phân xử ............... 1
 ├─ ngoài sổ mã (cờ VH-5) .................. cờ tắt
 ├─ |A_sup| = 0 / 1 / 2 / 3 ............... 1 / 40 / 44 / 15
 ├─ bất đồng mức 3 ký tự (N_bd) ............ 72  → đã debrief 72
 └─ test–retest: kế hoạch 20 → gán lại 20 (ca × bác sĩ) → vào mẫu JSD 18
```

## 3. Bảng agreement và stability

| Chỉ số | Giá trị | CI 95 % | Vai trò |
|---|---|---|---|
| κ mức chương | 0.4061 | — | mô tả |
| κ mức mã 3 ký tự | 0.3909 | [0.310, 0.468] bootstrap | **G3** |
| κ mức mã đầy đủ | 0.3728 | — | mô tả |
| κ 3 ký tự — bản nhạy cảm (excluded) | 0.3830 | — | mô tả |
| Agreement nhãn lớp (`M10`) | 47/51 = 0.922 | [0.815, 0.969] Wilson · [0.774, 1.000] bootstrap | **G1** |
| JSD trung vị | 0.0194 | xem G1c, G5a | **G1 · G5** |
| JSD trung bình | 0.0821 | — | mô tả |
| JSD phân vị 90 | 0.1002 | không có cận trên hữu hạn ở `N_tr` = 20 | mô tả (DEV-010) |
| Spearman gộp `q_sup` | 0.6232 | [0.242, 0.908] bootstrap | **G5** |

Phiếu vòng 1 **không có mã chính** mà không `INSUFFICIENT`: 0 — nằm ngoài κ.
Phiếu loại này hợp lệ hay không đang chờ VH-6 (schema v0.3 §4).

⏳ Chưa cài (SAP §7, chỉ số mô tả): raw agreement mã chính ở ba mức · test–retest mã chính ·
Jaccard `A_sup` giữa hai lượt.

## 4. Phân bố `A_sup`, `A_cond`, `q_sup` và insufficient

| \|`A_sup`\| | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| số ca | 1 | 40 | 44 | 15 |

| \|`A_cond`\| | 1 |
|---|---|
| số ca | 100 |

Ca có mã contradicted sau phân xử: 0/100.

Entropy (log₂) của `q_sup`, vòng 1, 294 phiếu có mã supported: nhỏ nhất 0.000 · trung vị 0.811 · lớn nhất 1.578.

`INSUFFICIENT` theo từng bác sĩ, vòng 1, **trước** phân xử (SAP §5.4):

| Bác sĩ | Tỷ lệ | CI 95 % |
|---|---|---|
| D01 | 1/100 = 0.010 | [0.002, 0.054] |
| D02 | 1/100 = 0.010 | [0.002, 0.054] |
| D03 | 1/100 = 0.010 | [0.002, 0.054] |

⏳ Entropy `q_vote` chưa cài — SAP v1.0 chưa định nghĩa `q_vote` bằng công thức.

## 5. Phân tích các ca bất đồng điển hình

`N_bd` = 72. Nguyên nhân debrief trên 72 ca đã debrief:

| Nguyên nhân | Số ca |
|---|---|
| `genuine_clinical` | 24 |
| `guideline_error` | 25 |
| `taxonomy_error` | 23 |

[…3–5 ca điển hình: mã chính từng bác sĩ, nguyên nhân debrief, điều cần sửa ở protocol
hay sổ mã. **Không** chép cột `notes` — schema cấm đưa vào phân tích và vào commit…]

## 6. Quyết định go/no-go

Đọc theo thứ tự **G3 → G6 → G4 → G5 → G2 → G1** (go/no-go §2, SAP §6). Mọi dòng đều in,
kể cả dòng nằm sau dòng đã khớp.

| Dòng | Vế | Đại lượng | Ước lượng | CI 95 % | Cách tính CI | Ngưỡng | Đọc | Quy tắc đọc |
|---|---|---|---|---|---|---|---|---|
| G3 | G3a | Ca bất đồng do lỗi guideline hoặc taxonomy (trên `N_bd`) | 48/72 = 0.667 | [0.552, 0.765] | Wilson | >= 0.50 | khớp | M12 (§1 go/no-go) |
| G3 | G3b | κ mức mã 3 ký tự (Fleiss) | 0.3909 | [0.310, 0.468] | bootstrap theo ca | < 0.35 | **vùng xám** | chỉ theo CI 95 % (DEV-014, §1.1) |
| G6 | G6 | Ca `INSUFFICIENT_INFORMATION` sau phân xử | 1/100 = 0.010 | [0.002, 0.054] | Wilson | > 0.10 và cận dưới > 0.05 | không khớp | quy tắc riêng G6 |
| G4 | G4 | Ca có \|`A_sup`\| > 1 | 59/100 = 0.590 | [0.492, 0.681] | Wilson | < 0.10 và cận trên < 0.20 | không khớp | quy tắc riêng G4 |
| G5 | G5a | Tỷ lệ ca có JSD > 0,25 (⟺ trung vị > 0,25) | 1/18 = 0.056 | [0.010, 0.258] | Wilson | > 0.50 cua ty le | không khớp | chỉ theo CI 95 % (DEV-014, §1.1) |
| G5 | G5b | Spearman gộp của `q_sup` giữa hai lượt | 0.6232 | [0.242, 0.908] | bootstrap theo ca | < 0.50 | **vùng xám** | chỉ theo CI 95 % (DEV-014, §1.1) |
| G2 | G2 | Ô HNCS có lợi trong simulation xác nhận | 2/12 | không áp dụng | đếm trên cả lưới đã định trước, mỗi ô đã có MCSE | < 2/12 hoặc 0 ô mismatch | không khớp | đọc từ simulation |
| G1 | G1a | Bất đồng thực chất (trên `N_ca`) | 18/100 = 0.180 | [0.117, 0.267] | Wilson | >= 0.20 | **vùng xám** | M12 (§1 go/no-go) |
| G1 | G1b | Test–retest agreement trên nhãn lớp | 47/51 = 0.922 | [0.815, 0.969] | Wilson; kiểm chéo bootstrap theo ca [0.774, 1.000] | >= 0.80 | khớp | M12 (§1 go/no-go) |
| G1 | G1c | Tỷ lệ ca có JSD > 0,10 (⟺ trung vị ≤ 0,10) | 2/18 = 0.111 | [0.031, 0.328] | Wilson | <= 0.50 cua ty le | khớp | chỉ theo CI 95 % (DEV-014, §1.1) |
| G1 | G1d | Phân vị 90 của JSD | 0.1002 | không có cận trên hữu hạn | thống kê thứ tự; tỷ lệ JSD > 0,25: 1/18 = 0.056 | - | mô tả | chỉ mô tả (DEV-010) |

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

⚠️ **Vùng xám:** G3b, G5b, G1a. Xử theo go/no-go §4 — thu thêm ca cho tới khi CI đủ
hẹp, hoặc quyết theo hướng thận trọng hơn. Không bao giờ bằng cách nới ngưỡng.

⚠️ **Hai cảnh báo M12** (SAP §5.12): biên 8 điểm phần trăm trơ ở G1 (n = 100) nhưng siết mạnh
ở G3 khi `N_bd` nhỏ; và không ngưỡng nào tự xác nhận được chính nó — khi giá trị thật nằm
đúng tại ngưỡng, P(đạt) ≈ 50 %.

**Quyết định của trưởng nhóm** (go/no-go §4 — script không ký thay):

- Quyết định: […]
- Dòng vùng xám hoặc chưa xác định, và cách xử (thu thêm ca / theo hướng thận trọng hơn): […]

| Vai trò | Người | Ngày | Chữ ký |
|---|---|---|---|
| Trưởng nhóm | Bá Thành | | |
| Statistics | Minh Hiền | | |
| Data + Annotation QC | Văn Hoàng | | |
