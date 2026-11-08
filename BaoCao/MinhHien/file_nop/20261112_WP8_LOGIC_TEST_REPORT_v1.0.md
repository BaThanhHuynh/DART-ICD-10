# WP8 — Thuật toán go/no-go G1–G6 và bộ test logic, v1.0

Lập 08/11/2026 (hạn 12/11) · Minh Hiền · việc A3 theo nhận xét GVHD 05/11 (`GUI_MINH_HIEN v1.2` mục 3.2)

**Một dòng nộp:** viết thuật toán thầy yêu cầu thành hàm tham chiếu, rồi chạy 29 test và phép so vét cạn với
`experiments/analyze_pilot.py` · kiểm bằng `unittest` trên dữ liệu **giả**, thêm 3/3 đột biến bị phép so vét cạn bắt ·
**FAIL 9 / ok 18 / CẦN QUYẾT 2**. Không sửa mã, không đổi ngưỡng; các chỗ lệch dưới đây chờ Bá Thành.

Test: `BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py`. Chạy từ gốc repo:
`.venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py -v` (Python 3.10.6, 29 test, 0,4 s).
Tệp nằm ngoài `tests/` có chủ ý: FAIL ở đây là phát hiện, không phải suite hỏng.

## 1. Thuật toán theo thầy (mã giả)

```
B1  G3 khớp → SỬA PROTOCOL.                 G3 không đọc được → DỪNG (trưởng nhóm, go/no-go §4)
B2  G1 không đọc được → DỪNG.               G2 chỉ xét khi đã biết G1:
      G1 khớp: G2 khớp → GO với Flat · G2 không khớp → GO · G2 không đọc được → DỪNG
      G1 không khớp: không GO, G2 không áp
B3  G4 khớp → THU HẸP.  G5 khớp → cộng thêm HẠ q_sup.  G5 xám: ghi nhận, đọc tiếp (biên bản v1.5 QĐ5)
B4  G6 khớp → cộng thêm THÊM TẦNG defer, không thay quyết định chính
B5  Không dòng nào quyết → KHÔNG DÒNG NÀO KHỚP (trưởng nhóm)
Vùng xám ở bất kỳ bước nào: dừng, không nới ngưỡng.
```

Giả định đã nêu thành lời (không tự đoán):
- **GT1:** «G6 cộng thêm khi đủ điều kiện» = khi tiêu chí riêng của G6 đạt (go/no-go v1.0: «Không chặn G1 — hai quyết
  định cộng dồn được»). Cách đọc còn lại là câu hỏi Q-C.
- **GT2:** khi đường đọc đã DỪNG, không so các quyết định cộng thêm, vì cả hai bên đều trả cho trưởng nhóm.
- **GT3:** G3 + G6 cùng khớp và G4 + G5 cùng khớp chưa có luật (Q-A, Q-B).

## 2. So với mã hiện tại

Mã đọc theo thứ tự `G3 → G6 → G4 → G5 → G2 → G1`, có G6 và G5 cộng dồn (`analyze_pilot.py:1116–1123`), khớp
`governance/WP8_THRESHOLDS.json` (`reading_order`) và go/no-go v1.0 §2. Thứ tự thầy là `G3 → G1 → G2 → G4/G5 → G6`.

**Hai thứ tự cho cùng quyết định trên mọi dữ liệu có thể xảy ra:**
- **T1 (chứng minh vét cạn, n = 1…200):** G4 khớp thì G1a luôn «không đạt rõ». Lý do: M09 đếm một tập con các ca của
  M05 trên cùng mẫu số `N_ca`, nên cận trên Wilson của M09 ≤ của M05 < 0,20 = ngưỡng G1a. Do đó vị trí G4 trước hay
  sau G1 không đổi quyết định.
- **T0 (vét cạn 3⁶ tổ hợp đọc dòng):** 486 tổ hợp khả thi. **0 lệch quyết định.** 63 tổ hợp chưa có luật (Q-A, Q-B).
  64 tổ hợp chỉ lệch ở **nhãn dòng dừng** (cả hai đều trả cho trưởng nhóm, chỉ khác tên dòng ghi trong báo cáo).
- Đột biến kiểm T0: bỏ G6 khỏi cộng dồn · bỏ luật «G2 cần G1» · cho G5 xám chặn đường đọc → cả **3/3 bị bắt**.

**Mâu thuẫn câu chữ thầy nêu** («dòng đầu khớp là quyết định» và «G6 không chặn G1») nằm ở **tài liệu**, không ở mã:
mã đã giải bằng danh sách cộng dồn `CUMULATIVE = ("G6", "G5")`. Đề xuất: Bá Thành chép mã giả mục 1 vào go/no-go v1.1
§2, thay câu «dòng đầu tiên khớp là dòng quyết định».

## 3. Kết quả từng test

| ID | Tình huống | Mong đợi (thầy) | Thực tế (mã) | KQ |
|---|---|---|---|---|
| T0 | 486 tổ hợp khả thi | cùng quyết định | 0 lệch quyết định | ok |
| T1 | G4 khớp ⇒ G1a | không đạt rõ | đúng, mọi n ≤ 200 | ok |
| T2 | G3 + G6 cùng khớp | chưa có luật (Q-A) | SỬA PROTOCOL, G6 **không** được ghi nhận | CẦN QUYẾT |
| T3 | G6 + G1 cùng khớp | GO + defer | GO + defer | ok |
| T4 | G2 khớp mô phỏng, G1 xám | dừng ở G1 | dừng, nhưng báo «dừng ở dòng **G2**» | **FAIL** (nhãn) |
| T5 | G2 khớp mô phỏng, G1 không khớp | G2 không áp | không GO | ok |
| T6 | G4 + G5 cùng khớp | chưa có luật (Q-B) | THU HẸP, G5 **không** được ghi nhận | CẦN QUYẾT |
| T7 | CI cắt qua ngưỡng | xám, dừng, ngưỡng không đổi | đúng | ok |
| T8 | Thiếu mẫu: `N_bd` = 0 | G3a không xác định | đúng, dừng ở G3 | ok |
| T9 | Mất một lớp: mọi bác sĩ một mã | κ không xác định | κ = NaN → không xác định | ok |
| T10 | Đầu ra rỗng | không crash, không GO | «CHƯA XÁC ĐỊNH — dừng ở G3» | ok |
| M01-a | Đủ debrief | mẫu số `N_bd` | 62 = `N_bd` | ok |
| M01-b | Thiếu debrief 1 ca bất đồng | dừng, hoặc mẫu số vẫn `N_bd` | **40/61**, không báo | **FAIL** |
| M01-c | Không có debrief nào | dừng hoặc không xác định | 0/0 → không xác định | ok |
| M01-d | Mã ngoài sổ WP4 v1.1 | chặn hoặc đánh dấu | lọt qua `validate` | **FAIL** |
| M09-a | Mẫu số | `N_ca − ca ngoài sổ` (DEV-013) | 98 = 100 − 2 | ok (xem Q-D) |
| M09-b | Thiếu 1 dòng phân xử | dừng | **13/97**, không báo | **FAIL** |
| M09-c | Không có debrief nào | dừng hoặc G1a không xác định | **0/98 → G1a «không đạt rõ»** | **FAIL** |
| M09-d | Mã ngoài sổ trong `A_sup` | chặn hoặc đánh dấu | lọt qua | **FAIL** |
| M13-a | Đủ ca hợp lệ | chọn đúng 20 | 20, không có `finding` | ok |
| M13-b | Chỉ 15 ca hợp lệ | báo thiếu | «CHI 15 CA HOP LE < 20» trong bản ghi danh sách | ok |
| M13-c | Không có dữ liệu vòng 1 | dừng có thông báo | dừng | ok |
| M13-d | Ca chỉ có mã ngoài sổ | chặn hoặc đánh dấu | vẫn được tính là ca hợp lệ | **FAIL** |
| M10-a | Mã vắng ở cả hai lượt | không tính là đồng ý | (1, 1) | ok |
| M10-b | Phản ví dụ: nhãn đổi hoàn toàn | M10 thấp | 0/4 → không đạt rõ | ok |
| M10-c | G1b đọc bằng bootstrap theo ca | bootstrap theo ca | **Wilson gộp theo mã**; bootstrap chỉ kiểm chéo | **FAIL** |
| M10-d | Ca retest thiếu nhãn vòng 1 | dừng | `validate` dừng | ok |
| M10-e | Không có vòng 2 | không xác định | đúng | ok |
| M10-f | Mã ngoài sổ trong nhãn lớp | chặn hoặc đánh dấu | lọt qua | **FAIL** |

## 4. Phát hiện cần báo Bá Thành trước khi sửa mã

Xếp theo mức ảnh hưởng tới quyết định. Mỗi mục, nếu sửa, là đổi hành vi → cần dòng `DEV-xxx (mã trống kế tiếp khi dán)`
và go/no-go v1.1 do Bá Thành cập nhật (rào chắn mục 3.2).

1. **G1b đọc sai phương pháp (M10-c) — đổi được quyết định.** Ví dụ có cụm: 15 ca đồng ý cả 5 mã, 3 ca không mã nào.
   Wilson trên 75/90 cho **khớp** (cận dưới 0,743 ≥ 0,72), còn bootstrap theo ca cho cận dưới **0,667**, tức vùng xám.
   SAP 5.10 đã ghi «Wilson hẹp hơn thực tế», nhưng luật đọc vẫn dùng Wilson.
2. **Thiếu toàn bộ debrief biến thành kết luận cứng (M09-c).** M09 = 0/98, nên G1a «không đạt rõ» thay vì «chưa xác
   định». Dữ liệu thiếu không được phép ra kết luận.
3. **Mẫu số co lại không báo (M01-b, M09-b).** `validate` không kiểm (a) mỗi ca trong tập bất đồng D có một dòng debrief,
   (b) mỗi ca vòng 1 có một dòng phân xử. Đề xuất: thêm hai kiểm này vào `validate`, thiếu là dừng.
4. **Không có cổng sổ mã (M01-d, M09-d, M13-d, M10-f — một gốc).** `validate` chưa đối chiếu mã với WP4 v1.1;
   docstring `analyze_pilot.py:522` còn ghi «not locked yet». Muốn sửa phải: thêm đường dẫn sổ mã vào cấu hình, và sửa
   `make_fake_pilot.py`, vì dữ liệu giả đang dùng mã tổng hợp `YY*`/`ZZ*`, không có trong sổ.
5. **Nhãn dòng dừng (T4).** Khi G1 xám, báo cáo ghi «dừng ở dòng G2» trong khi nguyên nhân là G1. Không đổi quyết định,
   nhưng dễ đọc sai.

## 5. Câu hỏi cho Bá Thành

- **Q-A:** G3 và G6 cùng khớp: chỉ SỬA PROTOCOL, hay ghi nhận thêm tầng defer?
- **Q-B:** G4 và G5 cùng khớp: THU HẸP có thay HẠ `q_sup`, hay ghi cả hai?
- **Q-C:** «G6 cộng thêm khi đủ điều kiện»: điều kiện của riêng G6 (cách mã đang làm), hay chỉ khi G1 khớp?
- **Q-D:** Thầy ghi «M09 dùng `N_ca` = 100», mã dùng `N_ca − ca ngoài sổ` theo DEV-013. Giữ DEV-013 hay đổi?

## 6. Rào chắn đã giữ

- Không sửa `analyze_pilot.py`, `governance/WP8_THRESHOLDS.json` hay test có sẵn. `git status` của `experiments/`,
  `governance/`, `tests/` sạch sau khi chạy. Đột biến được ghi tạm vào `analyze_pilot.py` rồi khôi phục trong `finally`; SHA-256 trước và sau
  khớp nhau.
- Mọi số ở đây đến từ dữ liệu giả `make_fake_pilot` hoặc ví dụ dựng tay. **Không phải kết quả thực nghiệm.**
