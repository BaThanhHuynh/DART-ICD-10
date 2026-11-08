# WP2 — Rà báo cáo kappa cũ và script kappa mới, v1.0

Ngày 08/11/2026 · Minh Hiền · việc A4 theo nhận xét GVHD 05/11 (`GUI_MINH_HIEN v1.2` mục 3.3) · DEV-049

**Một dòng nộp:** rà báo cáo kappa 19/10 theo yêu cầu mới và viết script kappa mới đọc hai phiếu A2 đã khoá · kiểm bằng
10 test trên phiếu giả, 5/5 đột biến bị bắt, và tái lập đúng báo cáo 19/10 · **PASS** (script chạy được trên dữ liệu giả);
**PENDING** tính thật (chờ phiếu khoá ở B1/B2).

## 1. Báo cáo cũ: giữ nguyên làm lịch sử

`BaoCao/TriTam/file_nop/20261019_WP2_KAPPA_REPORT_v1.0.md` và JSON đi kèm **không sửa**. κ = 33/173 ≈ 0,19 trên n = 20
(CI 95 % bootstrap [0,077; 0,300]) là số lịch sử. Theo DEV-049, nó không còn là κ của sàng lọc.

**Tái lập:** script mới tính lại từ chính `original_pairs` của JSON cũ, cùng seed 20261019, 100 000 lần lặp → κ, bảng đếm,
CI của κ và CI đồng thuận **khớp đến 1e-12**. Chạy trên Python 3.10.6 / NumPy 1.26.4, còn bản cũ chạy trên 3.12.14 / 2.3.5,
nên luồng PCG64 cho cùng chuỗi lấy mẫu ở hai phiên bản. Lệnh:
`python BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py tai-lap-cu --bao-cao BaoCao/TriTam/du_lieu/20261019_WP2_KAPPA_REPORT_v1.0.json`.

## 2. Đối chiếu với yêu cầu 05/11

| Yêu cầu (thầy · DEV-049) | Báo cáo 19/10 | Đạt? |
|---|---|---|
| Tính trước phân xử | `stage = original_responses_before_adjudication` | ✅ |
| «Chưa chắc» không đổi thành «loại» | nhãn thứ ba, không gộp | ✅ |
| Ma trận 3 nhãn, có trục | hàng Trí Tâm, cột Minh Hiền | ✅ |
| Cohen κ kèm CI 95 % | bootstrap ghép cặp theo bài | ✅ |
| Ghi mẫu số | n = 20 | ✅ |
| **Mọi bản ghi đủ điều kiện, không chọn mẫu** | 20 bài, chọn từ mẫu 30 sau khi loại 10 bài có tiếp xúc | ❌ |
| **Người đọc không thấy AI; tiếp xúc ghi theo từng bản ghi** | Tâm đã thấy quyết định AI (feedback §5.3), báo cáo chỉ kể 3 bài Tâm «đã xem trước»; Hiền biết tổng số câu trả lời của Tâm trước khi đọc (báo cáo §5) | ❌ |
| **Dùng AI dịch/tóm tắt phải ghi công cụ, phiên bản, đoạn nguồn, đầu ra** | chỉ ghi `extraction`; khai báo của Tâm nhận ngày 14/10, sau lượt đọc 23/09 | ❌ |
| Tập huấn tách khỏi κ chính | không có tập huấn | — |

**Đọc con số cũ cho đúng:** κ thấp phần lớn do khác cách dùng «chưa chắc» (Tâm 11/20, Hiền 0/20): ô «Tâm chưa chắc ×
Hiền giữ» có 11 bài. Trên 9 bài cả hai cùng quyết giữ/loại thì khớp 6/9; đây là tập con chọn theo câu trả lời nên chỉ để
mô tả. Ở lượt mới, «chưa chắc» buộc kèm mã U và câu hỏi còn treo; tập huấn B1 phải hiệu chỉnh việc dùng nhãn này trước
lượt chính.

**Không so κ cũ với κ v2 như một «cải thiện».** Hai số khác mẫu, khác quy trình, khác mức tiếp xúc. Đặt cạnh nhau, mỗi số
kèm mẫu số và bối cảnh của nó.

## 3. Script mới

`BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py`, chạy bằng Python chung của máy (cần openpyxl và NumPy):

```bash
python BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py kappa --doc-a <phieu_TriTam.xlsx> --doc-b <phieu_MinhHien.xlsx> --registry <WP2_MASTER_REGISTRY_v2.csv> --log <nhat_ky_khoa.csv> --pham-vi chinh --tap-huan <ma_tap_huan.txt> --output <kappa_chinh.json>
```

`--pham-vi tap-huan` cho con số tập huấn, với mẫu số riêng. Hai số không bao giờ gộp.

| Luật | Cách giữ trong script |
|---|---|
| Trước phân xử | chỉ đọc phiếu có SHA-256 trong nhật ký khoá; sửa phiếu sau khi khoá là bị từ chối |
| Mọi bản ghi đủ điều kiện | phạm vi = registry đủ điều kiện trừ tập huấn; thiếu nhãn của một người là **dừng**, không lọc bớt |
| Ghi mẫu số | `denominator_n`, số bản ghi tập huấn đã tách, số `prior_exposure = true` của từng người |
| Ba nhãn | ma trận 3×3, hàng = người đọc A, cột = người đọc B; «uncertain» giữ nguyên |
| κ không xác định | p_e = 1 thì báo «không xác định», không gán 0; lần lặp p_e = 1 được đếm và chỉ loại khỏi phân vị κ |
| CI 95 % | bootstrap ghép cặp theo bản ghi, PCG64, **seed 20261108 và 100 000 lần, cố định trước khi có dữ liệu thật** |

**Kiểm:** `python BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_test_v1.0.py`: 10 test OK trên phiếu giả, đi đủ các bước dựng →
điền → khoá → tính. κ tính tay 16/31 khớp. Đột biến 5/5 bị bắt (gộp «chưa chắc» vào «loại», bỏ kiểm khoá, κ = 0 khi
p_e = 1, không tách tập huấn, lọc bớt bản ghi thiếu nhãn).

## 4. Còn treo

- Chưa có phiếu thật: phiếu tập huấn (B1) và phiếu chính (B2) chưa khoá; registry v2 (việc 5.1) và mã E (việc 5.2) chưa có.
- Báo cáo kappa v2 (B4) sẽ dùng script này. Trước khi tính số thật phải chạy lại `tai-lap-cu` và bộ test.
- Danh sách tập huấn (30 bài đọc 13/10 + tối đa 20 bài mới) cần chốt thành tệp trước lượt đọc chính.
