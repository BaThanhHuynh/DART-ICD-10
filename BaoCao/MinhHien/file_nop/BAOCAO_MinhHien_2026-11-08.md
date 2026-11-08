# Báo cáo Minh Hiền — 2026-11-08

- **Kỳ:** 05/11 → 08/11, các việc đợt A của bản gửi v1.2.
- **Đầu vào:** bản gửi `20261105_GUI_MINH_HIEN_v1.2.docx` của Bá Thành (05/11, thay v1.1 ngày 13/10) · DEV-049 (05/11) ·
  `main` = `fadd9d5` (08/11).
- **Cách làm:** trợ lý AI (Claude) soạn mã, test và văn bản theo chỉ dẫn của tôi, làm trên nhánh `MinhHien`, mỗi việc một
  commit. Không sửa mã hay ngưỡng đã khoá; các chỗ lệch được ghi lại để Bá Thành quyết (mục 3). AI không tham gia đọc
  hay quyết định sàng lọc WP2 nào.

## 1. Đã làm

| # | Việc | Nguồn | Sản phẩm |
|---|---|---|---|
| A1 | Sửa `experiments/analyze_pilot.py:1721`: «(A7 — chờ sổ mã WP4 v1.0)» thành «(A7 — sổ mã WP4 v1.1 đã khoá, DEV-045)». Chỉ đổi chữ trong khung báo cáo, không đổi phép tính. Sổ WP4 hiện hành là v1.1 (15 mã); «sổ mã v1.2, 23 mã» ở `history/2026-11-08.md` là sổ cho bác sĩ của WP5. **Trễ 1 ngày** (hạn 07/11) | bản gửi v1.2 §3 A1 | commit `9af7220` |
| A2 | **Phiếu đọc mù WP2** cho hai người đọc: mẫu xlsx (đủ 10 cột thầy yêu cầu, không có cột `ai_*`, chỉ lấy bản ghi đủ điều kiện) và script `tao` / `kiem` / `khoa`. `kiem` chặn 4 lỗi ở mục 3.1 (exclude thiếu mã E · uncertain thiếu mã U hoặc câu hỏi còn treo · `record_id` ngoài danh mục hoặc trùng · cột `ai_`). `khoa` ghi SHA-256 vào nhật ký và từ chối khoá khi còn lỗi, còn bản ghi chưa đọc, hoặc chưa có mã E | bản gửi v1.2 §3.1 | commit `293708c` · `file_nop/20261108_WP2_READER_FORM_v1.0.xlsx` + `.md` · `du_lieu/20261108_WP2_reader_form_v1.0.py`, `_test_v1.0.py`, `20261108_WP2_MA_LY_DO_v0.1.csv` |
| A3 | **Thuật toán go/no-go G1–G6** theo thứ tự thầy (G3 → G1 → G2 → G4/G5 → G6 cộng thêm), viết thành hàm tham chiếu và đối chiếu với `analyze_pilot.py` bằng 29 test cùng một phép so vét cạn. Kết quả ở mục 2, các chỗ lệch ở mục 3 | bản gửi v1.2 §3.2 | commit `a45b1ec` · `file_nop/20261112_WP8_LOGIC_TEST_REPORT_v1.0.md` · `du_lieu/20261112_WP8_logic_test_v1.0.py` |
| A4 | **Rà kappa 19/10 và viết script kappa mới.** Báo cáo cũ giữ nguyên làm lịch sử: đạt các yêu cầu tính trước phân xử, ba nhãn, có CI, ghi mẫu số; **không đạt** yêu cầu không chọn mẫu, tiếp xúc ghi theo bản ghi và khai báo công cụ AI. Script mới đọc hai phiếu A2 đã khoá; tính ma trận 3 nhãn, đồng thuận thô, Cohen κ kèm CI 95 %; phạm vi chính và tập huấn tách riêng | bản gửi v1.2 §3.3 | commit `548361c` · `file_nop/20261108_WP2_KAPPA_RA_SOAT_v1.0.md` · `du_lieu/20261108_WP2_kappa_v1.0.py`, `_test_v1.0.py` |
| — | Ghi lý do của ba bài bất đồng cũ với Trí Tâm (WP2-610, 141, 589) vào sổ riêng, kèm câu protocol v1.4 §2 mà mỗi bài chạm tới, để mang vào tập huấn B1. Ở cả ba bài: Tâm loại, tôi giữ | bản gửi v1.2 §4 (gợi ý tập huấn) | sổ riêng (không lên git) |

## 2. Cách kiểm chứng

```bash
.venv/Scripts/python.exe -B -m unittest discover -s tests
.venv/Scripts/python.exe -B -m unittest tests.test_analyze_pilot
git diff --numstat fadd9d5 9af7220
python -B BaoCao/MinhHien/du_lieu/20261108_WP2_reader_form_test_v1.0.py
.venv/Scripts/python.exe -B BaoCao/MinhHien/du_lieu/20261112_WP8_logic_test_v1.0.py
python -B BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_test_v1.0.py
python -B BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_v1.0.py tai-lap-cu --bao-cao BaoCao/TriTam/du_lieu/20261019_WP2_KAPPA_REPORT_v1.0.json
```

Kết quả thật (08/11). `.venv`: Python 3.10.6, numpy 2.2.6. Python chung của máy (cho hai script WP2 cần openpyxl):
3.10.6, numpy 1.26.4, openpyxl 3.1.5.

- **Suite:** `Ran 264 tests` · `OK (skipped=1)`. Test WP8: `Ran 165 tests` · `OK`.
- **A1:** `1	1	experiments/analyze_pilot.py`, đúng một dòng.
- **A2:** `Ran 16 tests` · `OK`. Kiểm đột biến: tắt lần lượt 6 luật chặn và luật bỏ cột `ai_` khi dựng phiếu → **7/7 bị bắt**;
  tệp gốc khôi phục đúng SHA-256. Mẫu phiếu SHA-256 `2d181a07…34d7`.
- **A3:** `kha thi 486 · can quyet 63 · lech quyet dinh 0 · chi lech nhan dong dung 64` · `Ran 29 tests` ·
  `FAILED (failures=9, skipped=2)`. **9 FAIL là phát hiện, không phải lỗi của test** (mục 3, mục 5). Kiểm đột biến phép so
  vét cạn: bỏ G6 khỏi cộng dồn · bỏ luật «G2 cần G1» · cho G5 xám chặn đường đọc → **3/3 bị bắt**; `analyze_pilot.py`
  khôi phục đúng SHA-256.
- **A4:** `Ran 10 tests` · `OK`; κ tính tay 16/31 khớp script. Kiểm đột biến **5/5 bị bắt**.
  `TAI LAP BAO CAO 19/10: PASS (kappa, bang dem, hai CI khop)`: κ = 33/173, bảng đếm và hai CI khớp đến 1e-12, dù bản cũ chạy
  trên Python 3.12.14 / numpy 2.3.5.
- Mọi số ở A2–A4 đến từ **dữ liệu giả** hoặc ví dụ dựng tay. Không phải kết quả thực nghiệm.

## 3. Chưa làm được

1. **Chưa tính được kappa thật, phiếu chưa dùng thật được.** Còn thiếu ba thứ: danh sách mã E (thuộc hướng dẫn sàng lọc v2,
   việc 5.2 của Tâm, hạn 12/11; protocol v1.4 không có, tôi không tự đặt), registry v2 (việc 5.1, hạn 10/11), và phiếu đã
   khoá của B1/B2. Vì vậy mẫu phiếu nộp hôm nay để trống bản ghi.
2. **Danh sách tập huấn chưa chốt thành tệp.** Gồm 30 bài đọc mù 13/10 cộng tối đa 20 bài mới (DEV-049). Cần chốt trước
   lượt đọc chính, vì script kappa tách tập huấn theo đúng tệp này.
3. **Chờ Bá Thành quyết các chỗ lệch ở A3.** Theo rào chắn §3.2, tôi chưa sửa mã:
   - G1b đọc bằng Wilson gộp theo mã, trong khi thầy yêu cầu bootstrap theo ca. Lỗi này **đổi được quyết định**: trong ví
     dụ có cụm, Wilson 75/90 cho «khớp», còn cận dưới bootstrap theo ca là 0,667, tức vùng xám.
   - Không có debrief nào thì M09 = 0/98 và G1a ra «không đạt rõ» thay vì «chưa xác định».
   - Thiếu debrief hoặc thiếu dòng phân xử thì mẫu số co lại mà không báo (M01 40/61 với `N_bd` = 62; M09 13/97).
   - Chưa có cổng đối chiếu mã với sổ WP4 v1.1 (4 test FAIL cùng một gốc).
   - Khi G1 xám, báo cáo ghi «dừng ở dòng G2».
   - Bốn câu hỏi: Q-A (G3 + G6), Q-B (G4 + G5), Q-C (nghĩa của «G6 khi đủ điều kiện»), Q-D (mẫu số M09: `N_ca` = 100 hay
     `in_codebook` theo DEV-013).

   Mỗi chỗ, nếu sửa, cần một dòng DEV và go/no-go v1.1.

Ngoài ba việc trên: việc kèm Trí Tâm (5.1, 5.2, 5.5, 5.6) tôi gửi Tâm bằng plan riêng, không nằm trong báo cáo này.

## 4. Giả định đã dùng

Các giả định A1–A13 của các kỳ trước giữ nguyên. Thêm trong kỳ này:

| Giả định | Vì sao | Sai khi nào |
|---|---|---|
| **GT1:** «G6 cộng thêm khi đủ điều kiện» = khi tiêu chí riêng của G6 đạt | go/no-go v1.0: «Không chặn G1 — hai quyết định cộng dồn được» | Thầy muốn G6 chỉ cộng khi G1 khớp (Q-C) |
| **GT2:** khi đường đọc đã dừng, không so các quyết định cộng thêm | cả hai bên đều trả cho trưởng nhóm | Nhóm muốn báo cáo cộng dồn cả khi dừng |
| **GT3:** G3 + G6 và G4 + G5 chưa có luật | bản gửi v1.2 chỉ yêu cầu có test, không nói kết quả | Bá Thành trả lời Q-A, Q-B |
| Seed bootstrap kappa 20261108, 100 000 lần, cố định trong script từ 08/11 | khoá trước khi có dữ liệu thật, cùng thủ tục báo cáo 19/10 | Nhóm muốn seed hay số lần khác: đổi trước khi khoá phiếu |
| Hai script WP2 chạy bằng Python chung của máy | `.venv` không có openpyxl; không tự thêm dependency | Bá Thành muốn test WP2 chạy trong suite chung |

## 5. Kết quả âm / điều không như mong đợi

| Đã thử gì | Kết quả | Rút ra được gì |
|---|---|---|
| Giả thuyết: thứ tự đọc của mã (G4 trước G1) cho quyết định khác thuật toán thầy | **Bác bỏ.** G4 khớp thì G1a luôn «không đạt rõ», vì M09 ⊆ M05 trên cùng `N_ca` (vét cạn với n = 1…200). So vét cạn 486 tổ hợp: 0 lệch quyết định | Mâu thuẫn thầy nêu nằm ở **câu chữ tài liệu**, không ở mã: mã đã giải bằng `CUMULATIVE = ("G6", "G5")`. Đề xuất chép mã giả vào go/no-go v1.1 |
| Tin rằng `validate` đã chặn mọi đường dữ liệu thiếu | **Sai** ở hai chỗ: thiếu debrief và thiếu dòng phân xử đều lọt qua, mẫu số tự co | Kiểm schema từng dòng chưa đủ; còn phải kiểm **đủ bản ghi** giữa các bảng |
| Tin rằng luật đọc G1b đã theo đúng SAP 5.10 | **Sai:** SAP ghi «Wilson hẹp hơn thực tế» nhưng luật đọc vẫn dùng Wilson | Một cảnh báo đã viết trong SAP không có nghĩa là luật đã theo nó |
| Dùng lại báo cáo kappa 19/10 làm số nền cho lượt mới | **Không được:** chọn mẫu 20/30, có tiếp xúc trước, AI chưa khai công cụ | Giữ làm lịch sử; không so với κ v2 như một «cải thiện» |
| Script phiếu A2 bản đầu | Đọc xlsx ở chế độ `read_only` mà không đóng, nên Windows giữ khoá tệp. Lộ ra khi chạy test | Lỗi chỉ thấy khi test dọn tệp tạm; đã sửa (`wb.close()`) |

## 6. Đề xuất việc tiếp theo

1. **Bá Thành quyết G1b trước** (mục 3, việc 3): đây là chỗ duy nhất đổi được quyết định GO. Nên quyết trước pilot,
   kèm một dòng DEV.
2. Thêm vào `validate` hai kiểm đủ bản ghi (debrief cho mọi ca bất đồng; phân xử cho mọi ca vòng 1), và một cổng sổ mã
   có đường dẫn trong cấu hình. Cổng sổ mã kéo theo việc sửa `make_fake_pilot.py`, vì dữ liệu giả đang dùng mã
   `YY*`/`ZZ*`.
3. Ưu tiên 5.1 (registry v2) và 5.2 (mã E) của Tâm trước B1. Không có hai thứ này thì phiếu không khoá được và kappa
   không tính được.
4. Chốt tệp danh sách tập huấn trước 13/11 để B1 bắt đầu đúng lịch.

**Dữ liệu nộp kèm** (`BaoCao/MinhHien/du_lieu/`): ba script và hai bộ test ở mục 1, cùng bảng mã
`20261108_WP2_MA_LY_DO_v0.1.csv`. Kết quả chạy trên dữ liệu giả có ở mục 2 và trong `file_nop/20261112_WP8_LOGIC_TEST_REPORT_v1.0.md`.
